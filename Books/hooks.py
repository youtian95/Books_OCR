# MkDocs 构建时读取 Markdown 书稿，处理公式、图表、锚点和交叉引用，再补充题注索引并修补搜索脚本。输出 HTML、按需加载的版本化搜索脚本和 JSON 索引及其 Gzip 副本。
from collections import Counter, defaultdict
import gzip
import hashlib
import html
from pathlib import Path, PurePosixPath
import re

import material.plugins.search.plugin as material_search
from mkdocs.plugins import event_priority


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
TEX_SYMBOLS = {
    r'\alpha': 'α', r'\beta': 'β', r'\gamma': 'γ', r'\delta': 'δ',
    r'\varepsilon': 'ε', r'\zeta': 'ζ', r'\eta': 'η', r'\lambda': 'λ',
    r'\mu': 'μ', r'\rho': 'ρ', r'\sigma': 'σ', r'\tau': 'τ',
    r'\varphi': 'φ', r'\Delta': 'Δ', r'\times': '×',
    r'\lt': ' < ', r'\gt': ' > ', r'\geq': ' ≥ ', r'\geqslant': ' ≥ ',
    r'\leq': ' ≤ ', r'\leqslant': ' ≤ ', r'\infty': '∞',
    r'\prime': '′', r'\min': 'min', r'\circ': '°',
}
WORKER_PATCH_MARKER = '/* lunr-books-patch */'
WORKER_PATCH = (
    f'\n{WORKER_PATCH_MARKER}\n'
    r'self.lunr.TokenSet.prototype.toString=function(){if(this._str)return this._str;for(var e=this.final?"1":"0",r=Object.keys(this.edges).sort(),n=r.length,i=0;i<n;i++){var s=r[i],o=this.edges[s];e+="\0"+s+"\0"+o.id}return e};'
    r'self.lunr.QueryLexer.termSeparator=/\s+/;'
    '\n'
)
book_targets = defaultdict(list)
page_captions = {}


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


def render_caption_math(formula):
    """将题注中的行内公式转换为可安全放入搜索标题的 HTML 文本，formula 为去除了定界符的 TeX 片段。"""
    formula = re.sub(r'\\(?:left|right)\b', '', formula)
    formula = re.sub(r'\\[,:;]', ' ', formula)
    formula = re.sub(r'\\(?:mathrm|text)\{([^{}]*)\}', r'\1', formula)
    formula = re.sub(r'\\[A-Za-z]+', lambda m: TEX_SYMBOLS.get(m[0], m[0]), formula)
    # 先转义比较符再生成 <sub>/<sup>，避免搜索分词器将 < 误判为 HTML 标签起点。
    formula = html.escape(formula, quote=False)
    formula = re.sub(r'\^\s*\{?\s*′\s*\}?', '′', formula)
    formula = re.sub(r'_\{([^{}]+)\}', r'<sub>\1</sub>', formula)
    formula = re.sub(r'_([A-Za-z0-9α-ωΑ-Ω])', r'<sub>\1</sub>', formula)
    formula = re.sub(r'\^\{([^{}]+)\}', r'<sup>\1</sup>', formula)
    formula = re.sub(r'\^([A-Za-z0-9+\-−])', r'<sup>\1</sup>', formula)
    return formula.replace('{', '').replace('}', '')


def format_caption_title(line):
    """清洗图表题注用于独立搜索结果展示，line 为未插入锚点前的原始题注整行文本。"""
    text = html.unescape(re.sub(r'<[^>]+>', '', line)).strip()
    text = re.sub(r'^([图表])\s*', r'\1 ', text)
    parts = re.split(r'(\\\(.+?\\\))', text)
    rendered = ''.join(
        render_caption_math(part[2:-2]) if part.startswith(r'\(') and part.endswith(r'\)') else html.escape(part, quote=False)
        for part in parts
    )
    rendered = re.sub(r'\s+', ' ', rendered).strip()
    rendered = re.sub(r' +(<(?:sub|sup)>)', r'\1', rendered)
    rendered = re.sub(r'([（(]) +', r'\1', rendered)
    return re.sub(r' +([）)、，。；：])', r'\1', rendered)


def process_captions(markdown):
    """为 markdown 中的独立图表题注添加锚点，并记录编号出现次数与展示标题列表。"""
    lines = []
    targets = Counter()
    entries = []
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
            targets[kind, number] += 1
            count = targets[kind, number]
            anchor_id = f'{kind}-{number}' if count == 1 else f'{kind}-{number}--{count}'
            entries.append((anchor_id, format_caption_title(line)))
            start = match.start('kind')
            line = line[:start] + f'<span id="{anchor_id}" class="reference-anchor"></span>' + line[start:]
        lines.append(line)
    return '\n'.join(lines), targets, entries


def prepare_page(markdown, path):
    """处理 markdown 的标题、公式和图表题注。path 为文档相对路径，用于识别章号。"""
    chapter = None
    if match := CHAPTER_FOLDER.match(path.parent.name):
        chapter = match[1] or match[2]
    markdown, section_ids = process_headers(markdown, chapter)
    markdown, equations, explicit_ids = process_equations(markdown)
    markdown, captions, caption_entries = process_captions(markdown)
    return markdown, section_ids, equations, explicit_ids, captions, caption_entries


def on_files(files, config):
    """从 files 中建立各册引用索引。config 为 MkDocs 当前构建配置。"""
    book_targets.clear()
    page_captions.clear()
    for file in files.documentation_pages():
        path = PurePosixPath(file.src_uri)
        if len(path.parts) < 3:
            continue
        _, _, equations, explicit_ids, captions, _ = prepare_page(FENCE.sub('', file.content_string), path)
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
    """从源稿 markdown 生成 page 的交叉引用并缓存本页图表题注，kwargs 接收 MkDocs 其他构建参数。"""
    # 暂存围栏代码块，避免改动示例公式及引用。
    fenced = []

    def hide(match):
        """用占位符暂存 match 匹配到的代码块。"""
        fenced.append(match[0])
        return f'\x02fence-{len(fenced)-1}\x03'

    markdown = FENCE.sub(hide, markdown)
    markdown, section_ids, _, _, _, caption_entries = prepare_page(markdown, PurePosixPath(page.file.src_uri))
    page_captions[page.file.src_uri] = caption_entries
    markdown = process_references(markdown, page.file, section_ids)
    return re.sub(r'\x02fence-(\d+)\x03', lambda m: fenced[int(m[1])], markdown)


@event_priority(-100)
def on_page_context(context, page, config, nav):
    """在搜索插件提取完页面章节后，为本页图表题注追加独立搜索索引条目。context 为模板上下文，page 为当前页对象，config 为站点配置，nav 为导航对象。"""
    search_plugin = config.plugins.get('material/search') or config.plugins.get('search')
    if not search_plugin or not search_plugin.config.enabled:
        return
    if (page.meta.get('search') or {}).get('exclude'):
        return
    captions = page_captions.get(page.file.src_uri)
    if not captions:
        return

    for anchor_id, title in captions:
        if material_search.jieba:
            title = search_plugin.search_index._segment_chinese(title)
        search_plugin.search_index.entries.append({
            'location': f'{page.url}#{anchor_id}',
            'title': title,
            'text': '',
        })


def on_page_content(html, **kwargs):
    """将式号锚点移到公式容器，返回去掉锚点空段落的页面内容。

    html 为 Markdown 转换后的正文，kwargs 接收 MkDocs 的其他构建参数。
    """
    # 等 Arithmatex 生成块级公式后再合并，保留原式号链接和公式分隔符。
    return re.sub(r'<p><span id="(eq-[^"]+)" class="eq-anchor"></span></p>\s*<div class="arithmatex">', r'<div class="arithmatex" id="\1">', html)


def prepare_search(site):
    """读取构建目录 site 的搜索索引，生成预压缩文件，并让主题按需请求带内容版本的索引。"""
    index = site / 'search/search_index.json'
    data = index.read_bytes()
    version = hashlib.sha256(data).hexdigest()[:16]
    index.with_suffix('.json.gz').write_bytes(gzip.compress(data, compresslevel=6, mtime=0))

    # 只保留 Material 原有的搜索框开启事件，移动端、快捷键和带 q 参数的链接共用该事件。
    bundle, = (site / 'assets/javascripts').glob('bundle.*.min.js')
    code = bundle.read_text(encoding='utf-8')
    eager = 'L($(location.protocol!=="file:"),Je("search"))'
    if code.count(eager) != 1 or code.count('"search/search_index.json"') != 1:
        raise RuntimeError('主题搜索加载逻辑已变化，请检查按需加载与缓存版本')
    code = code.replace(eager, 'Je("search")').replace('"search/search_index.json"', f'"search/search_index.json?v={version}"')
    bundle.write_text(code, encoding='utf-8')

    # 同步更新页面引用，避免浏览器复用仍指向旧索引的脚本。
    src = f'/{bundle.name}"'.encode()
    updated = f'/{bundle.name}?v={version}"'.encode()
    for page in site.rglob('*.html'):
        content = page.read_bytes()
        if src in content:
            page.write_bytes(content.replace(src, updated))


@event_priority(-100)
def on_post_build(config):
    """根据 MkDocs 配置 config 预压缩搜索索引、启用按需加载并修复搜索 worker 的中文分词问题。"""
    prepare_search(Path(config.site_dir))
    workers_dir = Path(config.site_dir) / 'assets/javascripts/workers'
    for worker_file in workers_dir.glob('search.*.min.js'):
        code = worker_file.read_text(encoding='utf-8')
        # 修复 mkdocs-material 中文查询分词函数 segment() 的两处末尾边界越界，避免漏掉查询尾词。
        code, n1 = re.subn(r'for\(let (\w+)=(\w+)\+1;\1<(\w+)\.length;\1\+\+\)\3\.slice\(\2,\1\)in (\w+)&&\((\w+)\[\2\]=\1-\2\)', r'for(let \1=\2+1;\1<=\3.length;\1++)\3.slice(\2,\1)in \4&&(\5[\2]=\1-\2)', code, count=1)
        code, n2 = re.subn(r'(\w+)\[(\w+)\]&&\2<(\w+)\.length-1&&', r'\1[\2]&&\2<\3.length&&', code, count=1)
        if n1 != 1 or n2 != 1:
            raise RuntimeError(f'未能匹配搜索 worker 中的 segment 逻辑: {worker_file}')
        if WORKER_PATCH_MARKER not in code:
            if '//# sourceMappingURL=' in code:
                code = code.replace('//# sourceMappingURL=', f'{WORKER_PATCH}//# sourceMappingURL=', 1)
            else:
                code += WORKER_PATCH
        worker_file.write_text(code, encoding='utf-8')
