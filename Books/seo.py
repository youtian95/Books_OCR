# MkDocs 构建时读取书稿目录、导航和小节，向模板提供来源链接、分册入口、面包屑与搜索信息，并输出爬虫指引。
import re
from pathlib import Path, PurePosixPath
from urllib.parse import urljoin


# 按标准编号及年份匹配来源，避免新版本沿用旧版链接。公告页中的附件由住建部维护。
MINISTRY = 'https://www.mohurd.gov.cn/gongkai/zc/wjk/art/'
LIBRARY = 'https://ebook.chinabuilding.com.cn/zbooklib/book/detail/show?SiteID=1&bookID='
SOURCES = {
    '55001-2021': ('住建部公告及附件', MINISTRY + '2021/art_17339_761192.html'),
    '55002-2021': ('住建部公告及附件', MINISTRY + '2021/art_17339_761174.html'),
    '55003-2021': ('住建部公告及附件', MINISTRY + '2021/art_17339_761185.html'),
    '55006-2021': ('住建部公告及附件', MINISTRY + '2021/art_17339_761191.html'),
    '55008-2021': ('住建部公告及附件', MINISTRY + '2021/art_17339_762454.html'),
    '50068-2018': ('住建部公告及附件', MINISTRY + '2024/art_17339_239764.html'),
    '50010-2010': ('住建部 2024 年局部修订公告及附件', MINISTRY + '2024/art_17339_778180.html'),
    '50011-2010': ('住建部 2024 年局部修订公告及附件', MINISTRY + '2024/art_17339_778179.html'),
    '50017-2017': ('国标电子书库书目', LIBRARY + '105417'),
    '50007-2011': ('国标电子书库书目', LIBRARY + '61019'),
    '51408-2021': ('国标电子书库书目', LIBRARY + '140744'),
    '50009-2012': ('国标电子书库书目', LIBRARY + '61020'),
    '50003-2011': ('国标电子书库书目', LIBRARY + '60854'),
    '3-2010': ('国标电子书库书目', LIBRARY + '59384'),
    '138-2016': ('国标电子书库书目', LIBRARY + '62630'),
}


def on_nav(nav, config, files):
    """按导航 nav 分册，使用配置 config 的根网址统一首页地址。files 为 MkDocs 传入的文件集合。"""
    nav.books = {}
    for page in nav.pages:
        path = PurePosixPath(page.file.src_uri)
        if page.file.src_uri == 'index.md':
            page.canonical_url = config.site_url
        if len(path.parts) < 3:
            continue
        # 从文件夹提取标准名称和编号，保留原目录页地址。
        folder = path.parts[0]
        name = re.sub(r'GB\s*(?=\d)', 'GB ', folder)
        name = re.sub(r'GB-T\s*', 'GB/T ', name)
        # 两册修订标准沿用旧版路径，目录和面包屑使用公告中的新名称。
        if folder in ('混凝土结构设计规范 GB 50010-2010', '建筑抗震设计规范 GB 50011-2010'):
            name = name.replace('规范 GB ', '标准 GB/T ') + '（含 2024 年局部修订）'
        book = nav.books.setdefault(folder, dict(name=name, chapters=[], entry=None))
        if path.stem in ('目录', '目次'):
            book['entry'] = page
        else:
            book['chapters'].append((path.stem, page))
    for book in nav.books.values():
        if not book['entry']:
            book['entry'] = book['chapters'][0][1]


def summary(page):
    """从页面 page 的小节和表题选取最多四个主题，排除公式与标签。"""
    topics = []
    headings = [item.title for item in page.toc for item in item.children]
    captions = re.findall(r'>(?:图|表)\s*[A-Z0-9.\-]+\s+([^<\\$\n]+)', page.content)
    for text in headings + captions:
        text = re.sub(r'^(?:[A-Z]|\d+)(?:\.\d+)+\s*', '', text).strip()
        if 2 <= len(text) <= 35 and not re.search(r'[<>\\$]', text) and text not in topics:
            topics.append(text)
        if len(topics) == 4:
            break
    return '、'.join(topics)


def on_page_context(context, page, config, nav):
    """根据当前页 page、配置 config 和导航 nav 向模板上下文 context 写入搜索信息。"""
    # 分离浏览器标题与导航短标题。
    name = config.site_name
    title = name + '｜建筑结构设计规范在线查阅'
    description = config.site_description
    crumbs = [(name, config.site_url)]
    path = PurePosixPath(page.file.src_uri)
    book = nav.books.get(path.parts[0])
    home = page.file.src_uri == 'index.md'
    context['home'] = home
    kind = 'WebSite' if home else 'WebPage'
    if book:
        entry = book['entry']
        label = book['name']
        crumbs.append((label, entry.canonical_url))
        if path.stem in ('目录', '目次'):
            kind = 'CollectionPage'
            title = f'{label} 全文目录与在线阅读｜{name}'
            topics = [re.sub(r'^\d+\s*', '', text) for text, _ in book['chapters'] if re.match(r'^\d+\s', text)]
            description = f'《{label}》在线目录。按章查阅{"、".join(topics[2:7] or topics)}等内容及附录。'
            context['directory'] = book
        else:
            # 仅在封面按标准编号和年份查找来源。
            if path.stem == '封面':
                number = re.search(r'\d+-\d{4}$', path.parts[0])
                if number:
                    context['cover_source'] = SOURCES.get(number[0])
            title = f'{path.stem}｜{label}｜{name}'
            topics = summary(page)
            description = f'《{label}》{path.stem}。' + (f'本页包括{topics}。' if topics else '可通过本册目录查阅相关章节和附录。')
            if page != entry:
                crumbs.append((path.stem, page.canonical_url))
    elif not home:
        title = f'{page.title}｜{name}'
        crumbs.append((page.title, page.canonical_url))
    page.meta.setdefault('description', description)
    context['seo_title'] = title
    context['crumbs'] = crumbs
    # 结构化数据与实际展示的面包屑使用相同来源。
    data = {'@context': 'https://schema.org', '@type': kind, 'name': title, 'url': page.canonical_url, 'description': page.meta['description'], 'inLanguage': 'zh-CN'}
    if len(crumbs) > 1:
        data['breadcrumb'] = {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': text, 'item': url} for i, (text, url) in enumerate(crumbs, 1)]}
    context['structured_data'] = data


def on_post_build(config):
    """从配置 config 取得输出路径和网址，向 robots.txt 写入站点地图入口。"""
    sitemap = urljoin(config.site_url, 'sitemap.xml')
    (Path(config.site_dir) / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {sitemap}\n', encoding='utf-8')
