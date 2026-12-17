# MkDocs 构建钩子。预先建立每册规范的编号索引，再生成带条款标题、公式和引用链接的页面。
from collections import Counter, defaultdict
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
REF_NUMBER = r'(?:[A-Z][ \t]*[.．][ \t]*)?\d+(?:[ \t]*[.．][ \t]*\d+)*(?:[ \t]*[-－−–][ \t]*\d+)?'
MEDIA_NUMBER = REF_NUMBER + r'[a-z]?(?![\d.．]|[ \t]*[-－−–][ \t]*\d)'
CAPTION = re.compile(r'^[ \t]*(?P<tag><(?:div|p|caption|center)\b[^>]*>[ \t]*)?(?P<kind>[图表])[ \t]*(?P<number>' + MEDIA_NUMBER + r')(?P<tail>[^\n]*)$')
REFERENCES = re.compile(
    r'(?P<markup>!?\[[^\n\]]+\]\([^\n)]*\)|<a\b[^>]*>.*?</a>|<[^>\n]+>|(?P<backticks>`+)[^`\n]*?(?P=backticks))'
    r'|(?P<equation>(?P<cue>公式|式)[ \t]*(?:\\\([ \t]*)?[（(][ \t]*(?P<eq>' + REF_NUMBER + r')[ \t]*[）)](?:[ \t]*\\\))?)'
    r'|(?P<math>\$\$[^$\n]+\$\$|\\\([^\n]+?\\\)|\\\[[^\n]+?\\\]|\$[^$\n]+\$)'
    r'|(?P<media>(?P<kind>[图表])[ \t]*(?P<media_number>' + MEDIA_NUMBER + r'))'
    r'|第[ \t]*(?P<clause>[A-Z0-9.]+)[ \t]*条'
)
book_targets = defaultdict(list)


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
    targets = Counter()
    explicit_ids = set()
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

        if number:
            if not targets[number]:
                result.append(f'\n<span id="eq-{number}" class="eq-anchor"></span>\n')
            targets[number] += 1
            if explicit:
                explicit_ids.add(number)
        result.append(f'\n$$ {content} $$\n')
    return '\n'.join(result), targets, explicit_ids


def normalize_number(number):
    """统一 number 中的点号、连字符和 OCR 空格。"""
    return re.sub(r'\s+', '', number).translate(str.maketrans('．－−–', '.---'))


def process_captions(markdown):
    """为 markdown 中的独立图表题注添加锚点，并记录每个编号的出现次数。"""
    lines = []
    targets = Counter()
    for line in markdown.split('\n'):
        match = CAPTION.fullmatch(line)
        if not match:
            lines.append(line)
            continue
        tail = match['tail']
        plain_caption = (
            tail.startswith((' ', '\t'))
            and not tail.lstrip().startswith(('为', '的', '中的', '给出', '显示', '表明', '所示', '～', '、'))
            and not line.rstrip().endswith(('。', '；', '：', ':'))
        )
        if match['tag'] or plain_caption:
            kind = 'fig' if match['kind'] == '图' else 'tbl'
            number = normalize_number(match['number'])
            if kind == 'tbl':
                number = number.rstrip('abcdefghijklmnopqrstuvwxyz')
            if not targets[kind, number]:
                start = match.start('kind')
                line = line[:start] + f'<span id="{kind}-{number}" class="reference-anchor"></span>' + line[start:]
            targets[kind, number] += 1
        lines.append(line)
    return '\n'.join(lines), targets


def prepare_page(markdown, path):
    """处理 markdown 的标题、公式和图表题注。path 为文档相对路径，用于识别章号。"""
    chapter = None
    if match := CHAPTER_FOLDER.match(path.parent.name):
        chapter = match[1] or match[2]
    markdown, section_ids = process_headers(markdown, chapter)
    markdown, equations, explicit_ids = process_equations(markdown)
    markdown, captions = process_captions(markdown)
    return markdown, section_ids, equations, explicit_ids, captions


def on_files(files, config):
    """从 files 中建立各册引用索引。config 为 MkDocs 当前构建配置。"""
    book_targets.clear()
    for file in files.documentation_pages():
        path = PurePosixPath(file.src_uri)
        if len(path.parts) < 3:
            continue
        _, _, equations, explicit_ids, captions = prepare_page(FENCE.sub('', file.content_string), path)
        for number, count in equations.items():
            book_targets[path.parts[0], 'eq', number].append((file, count, number in explicit_ids))
        for (kind, number), count in captions.items():
            book_targets[path.parts[0], kind, number].append((file, count, True))


def reference_href(file, kind, number):
    """为 file 中的引用查询唯一目标。kind 区分公式、图和表，number 为标准化编号。"""
    book = PurePosixPath(file.src_uri).parts[0]
    targets = book_targets[book, kind, number]
    local = [target for target, count, _ in targets if target.src_uri == file.src_uri and count == 1]
    fragment = f'#{kind}-{number}'
    if local:
        return fragment
    if any(target.src_uri == file.src_uri for target, _, _ in targets):
        return None

    # 跨页只引用正文和附录中已有原文编号的目标。条文说明的独立编号在本页使用。
    eligible = [
        (target, count) for target, count, verified in targets
        if verified and CHAPTER_FOLDER.match(PurePosixPath(target.src_uri).parent.name)
    ]
    if len(eligible) == 1 and eligible[0][1] == 1:
        return eligible[0][0].url_relative_to(file) + fragment
    return None


def process_references(markdown, file, section_ids):
    """为 markdown 中的正文编号添加链接。file 为当前页，section_ids 为本页条款编号。"""
    def link(match):
        """转换 match 匹配到的编号，略过旧链接、HTML 标签和数学表达式。"""
        label = match[0]
        href = None
        if match['equation']:
            number = normalize_number(match['eq'])
            label = f'{match["cue"]}（{number}）'
            href = reference_href(file, 'eq', number)
        elif match['media']:
            kind = 'fig' if match['kind'] == '图' else 'tbl'
            number = normalize_number(match['media_number'])
            base_number = number.rstrip('abcdefghijklmnopqrstuvwxyz')
            if kind == 'fig':
                href = reference_href(file, kind, number)
            if not href:
                href = reference_href(file, kind, base_number)
        elif match['clause'] in section_ids:
            href = f'#sec-{match["clause"]}'
        return f'<a href="{href}">{label}</a>' if href else label

    # 题注自身不生成链接，避免对自身或其他同号题注跳转。
    return '\n'.join(line if 'class="reference-anchor"' in line else REFERENCES.sub(link, line) for line in markdown.split('\n'))


def on_page_markdown(markdown, page, **kwargs):
    """从源稿 markdown 生成 page 的交叉引用，kwargs 接收 MkDocs 其他构建参数。"""
    # 暂存围栏代码块，避免改动示例公式及引用。
    fenced = []

    def hide(match):
        """用占位符暂存 match 匹配到的代码块。"""
        fenced.append(match[0])
        return f'\x02fence-{len(fenced)-1}\x03'

    markdown = FENCE.sub(hide, markdown)
    markdown, section_ids, _, _, _ = prepare_page(markdown, PurePosixPath(page.file.src_uri))
    markdown = process_references(markdown, page.file, section_ids)
    return re.sub(r'\x02fence-(\d+)\x03', lambda m: fenced[int(m[1])], markdown)


def on_page_content(html, **kwargs):
    """将式号锚点移到公式容器，返回去掉锚点空段落的页面内容。

    html 为 Markdown 转换后的正文，kwargs 接收 MkDocs 的其他构建参数。
    """
    # 等 Arithmatex 生成块级公式后再合并，保留原式号链接和公式分隔符。
    return re.sub(r'<p><span id="(eq-[^"]+)" class="eq-anchor"></span></p>\s*<div class="arithmatex">', r'<div class="arithmatex" id="\1">', html)
