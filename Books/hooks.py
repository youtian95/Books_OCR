# MkDocs 构建钩子。输入规范 Markdown，统一条款标题和公式边界，输出带页内跳转链接的 Markdown。
from pathlib import PurePosixPath
import re


NUMBER = r'(?:[A-Z]\.)?\d+(?:\.\d+)*(?:-\d+)?'
EQUATION_TAG = re.compile(r'\\tag\{(' + NUMBER + r')\}\s*$')
HEADING = re.compile(r'^ {0,3}(?P<level>#{1,6}[ \t]*)?(?P<number>(?:[A-Z]|\d+)(?:[ \t]*[.．][ \t]*\d+){1,2})(?![\d.A-Za-z_．]|[ \t]*[-–]\d)')
CLAUSE_HEADING = re.compile(r'^#### .+?\{:\s*#sec-(' + NUMBER + r')\s*\}$')
CHAPTER_FOLDER = re.compile(r'^(\d+)\s|^附录\s*([A-Z])(?:\s|$)')
FENCE = re.compile(r'(?ms)^ {0,3}(?P<marker>`{3,}|~{3,})[^\n]*\n.*?(?:^ {0,3}(?P=marker)[ \t]*(?=\n|$)|\Z)')
DISPLAY = re.compile(r'^ {0,3}\$\$[ \t]*(.+?)[ \t]*\$\$[ \t]*$')
MULTILINE_DISPLAY = re.compile(r'(?m)^ {0,3}\$\$[ \t]*\n((?:[^$\n][^\n]*\n)*?) {0,3}\$\$[ \t]*$')
INLINE = re.compile(
    r'(?P<code>(?P<tick>`+)[^`\n]*?(?P=tick))'
    r'|\$\$(?P<display>[^$\n]+)\$\$'
    r'|(?<!\\)\\\((?P<round>[^\n]+?)\\\)'
    r'|(?<![\\$])\$(?!\$)(?P<dollar>[^$\n]+?)(?<!\\)\$(?!\$)'
)


def process_headers(markdown, chapter=None):
    """规范化节和条的标题。markdown 为页面文本，chapter 为数字章号或字母附录号。"""
    lines = []
    section_ids = set()
    for line in markdown.split('\n'):
        match = HEADING.match(line)
        if not match:
            lines.append(line)
            continue

        number = re.sub(r'\s+', '', match['number']).replace('．', '.')
        prefix, *parts = number.split('.')
        if (chapter and prefix != chapter) or (len(parts) == 1 and prefix != chapter):
            lines.append(line)
            continue

        title = line[match.end():].strip()
        clause = len(parts) == 2
        if not clause and not title:
            lines.append(line)
            continue

        # 已标为标题的术语名称放在同一标题内，条文正文另起段落。
        level = '####' if clause else '###'
        if number in section_ids:
            lines.append(line)
            continue
        section_ids.add(number)
        anchor = f'{{: #sec-{number} }}'
        if clause and not match['level']:
            lines.append(f'\n{level} {number} {anchor}\n')
            if title:
                lines.append(title)
        else:
            lines.append(f'\n{level} {number} {title} {anchor}\n')
    return '\n'.join(lines), section_ids


def protect_tex(formula):
    """将 formula 中的明文比较符转换为等价 TeX 命令，防止 Markdown 识别成 HTML 标签。"""
    return formula.replace('&lt;', '<').replace('&gt;', '>').replace('<', r'\lt ').replace('>', r'\gt ')


def normalize_inline_math(line):
    """处理 line 中的行内公式及 HTML 内的数学片段，保留内联代码。"""
    def replace(match):
        if match['code']:
            return match[0]
        if match['display']:
            return r'\[' + protect_tex(match['display'].strip()) + r'\]'
        formula = match['round'] or match['dollar']
        if not formula.strip():
            return match[0]
        return r'\(' + protect_tex(formula.strip()) + r'\)'
    return INLINE.sub(replace, line)


def process_equations(markdown):
    """处理 markdown 中的独立公式并生成编号锚点。markdown 为已规范化标题的页面文本。"""
    markdown = MULTILINE_DISPLAY.sub(lambda m: '$$ ' + ' '.join(m[1].splitlines()).strip() + ' $$', markdown)
    lines = markdown.split('\n')
    verified_sections = set()
    section = ''
    for line in lines:
        if heading := CLAUSE_HEADING.fullmatch(line):
            section = heading[1]
        if (display := DISPLAY.fullmatch(line)) and EQUATION_TAG.search(display[1]):
            verified_sections.add(section)

    result = []
    generated_ids = set()
    section = ''
    formula_index = 0
    for line in lines:
        if heading := CLAUSE_HEADING.fullmatch(line):
            section = heading[1]
            formula_index = 0

        display = DISPLAY.fullmatch(line)
        if not display:
            result.append(normalize_inline_math(line))
            continue

        # 公式边界从列首开始并独占 Markdown 块，防止下标被识别成斜体。
        content = protect_tex(display[1].strip())
        explicit = EQUATION_TAG.search(content)
        number = explicit[1] if explicit else None
        if not explicit and r'\tag' not in content and section and section not in verified_sections:
            formula_index += 1
            number = f'{section}-{formula_index}'
            content += r' \tag{' + number + '}'

        if number and number not in generated_ids:
            result.append(f'\n<span id="eq-{number}" class="eq-anchor"></span>\n')
            generated_ids.add(number)
        result.append(f'\n$$ {content} $$\n')
    return '\n'.join(result), generated_ids


def process_references(markdown, equation_ids, section_ids):
    """转换页内引用。markdown 为页面文本，equation_ids 和 section_ids 为已生成的编号集合。"""
    def equation(match):
        number = match[1] or match[2]
        return f'[{match[0]}](#eq-{number})' if number in equation_ids else match[0]

    def clause(match):
        number = match[1]
        return f'[{match[0]}](#sec-{number})' if number in section_ids else match[0]

    markdown = re.sub(r'(?<!\[)式(?:（(' + NUMBER + r')）|\((' + NUMBER + r')\))', equation, markdown)
    return re.sub(r'(?<!\[)第\s*([A-Z0-9.]+)\s*条', clause, markdown)


def on_page_markdown(markdown, page=None, **kwargs):
    """MkDocs 页面入口。markdown 为源稿，page 提供文件路径，kwargs 接收构建器的其他参数。"""
    chapter = None
    if page:
        path = PurePosixPath(page.file.src_uri)
        if match := CHAPTER_FOLDER.match(path.parent.name):
            chapter = match[1] or match[2]

    # 暂存围栏代码块，避免改动其中的标题、示例公式及引用。
    fenced = []

    def hide(match):
        fenced.append(match[0])
        return f'\x02fence-{len(fenced)-1}\x03'

    markdown = FENCE.sub(hide, markdown)
    markdown, section_ids = process_headers(markdown, chapter)
    markdown, equation_ids = process_equations(markdown)
    markdown = process_references(markdown, equation_ids, section_ids)
    return re.sub(r'\x02fence-(\d+)\x03', lambda m: fenced[int(m[1])], markdown)
