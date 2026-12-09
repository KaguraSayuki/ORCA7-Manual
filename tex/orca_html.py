"""Web theme, navigation and HTML-only rendering for GitHub Pages."""
from functools import lru_cache
from pathlib import Path

from docutils import nodes
import json
import re

HERE = Path(__file__).resolve().parent


def configure_html(app, config):
    config.html_theme = 'furo'
    config.html_title = f'ORCA {config.release} 中文手册'
    config.html_logo = str(HERE / 'static/orca.svg')
    config.html_favicon = config.html_logo
    config.html_sidebars = {'**': [
        'sidebar/brand.html', 'sidebar/search.html', 'sidebar/scroll-start.html',
        'sidebar/navigation.html', 'sidebar/scroll-end.html', 'manual-tools.html',
    ]}
    config.html_search_language = 'zh'
    config.templates_path = [str(HERE / 'templates')]
    config.html_static_path = [str(HERE / 'static')]
    config.html_css_files = ['official-link.css']
    config.html_js_files = ['official-link.js']
    config.mathjax_path = 'https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js'
    config.mathjax3_config = {
        'tex': {'macros': {'xbar': [r'\bar{#1}', 1], 'bm': [r'\mathbf{#1}', 1]}},
        'chtml': {'mtextInheritFont': True},
    }
    config.html_show_copyright = False
    config.html_theme_options = {
        'light_css_variables': {
            'color-brand-primary': '#007582', 'color-brand-content': '#007582',
            'color-sidebar-item-background--current': '#e1f2f3',
        },
        'dark_css_variables': {
            'color-brand-primary': '#00aec3', 'color-brand-content': '#00aec3',
            'color-sidebar-item-background--current': '#19292c',
            'topic-art-filter': 'invert(1) hue-rotate(180deg)',
        },
        'top_of_page_buttons': [],
        'source_repository': 'https://github.com/KaguraSayuki/ORCA7-Manual/',
        'source_branch': 'main',
        'source_directory': 'zh/' if config.release == '7.0' else 'versions/6.1.1/zh/',
    }


def prepare_html_source(app, docname, source):
    if app.builder.format != 'html':
        return
    if app.config.release == '7.0' and docname == 'index' and '<!--- FRONTMATTER --->' in source[0]:
        source[0] = source[0].replace('# ORCA 7.0 手册', '# ORCA 7.0 中文手册', 1)
        source[0] = source[0].replace(
            '**7.0 版**',
            '根据 FACCTs 官方手册翻译的非官方中文版本。\n\n'
            '[下载中文 PDF](https://github.com/KaguraSayuki/ORCA7-Manual/releases/download/'
            'v7.0-zh.1/orca7-zh.pdf) · [英文在线手册](https://www.faccts.de/docs/orca/7.0/manual/)',
            1,
        )
        source[0] = source[0].replace(':caption:', ':maxdepth: 1\n:caption:', 3)
    if app.config.release == '6.1.1' and docname == 'index':
        source[0] = re.sub(r'^常用主题：.*\n', '', source[0], flags=re.MULTILINE)
        source[0] = source[0].replace(
            '[下载 FACCTs 英文原版 PDF]',
            '[下载 6.1.1 中文 PDF](https://github.com/KaguraSayuki/ORCA7-Manual/releases/download/'
            'v6.1.1-zh.1/orca6.1.1-zh.pdf) · [下载 FACCTs 英文原版 PDF]', 1,
        )
    source[0] = source[0].replace(
        'src="../../_static/', 'src="https://orca-manual.mpi-muelheim.mpg.de/_static/',
    )


def chapter_key(docname):
    """Match counterpart pages while retaining the published spelling in URLs."""
    return (docname.casefold()
            .replace('essentialelements', 'essentials')
            .replace('workflowsautomatization', 'workflowsautomation')
            .replace('modelchemistries/energygradients_fci', 'modelchemistries/fci')
            .replace('preface/changes', 'preface/highlights'))


@lru_cache(maxsize=2)
def chapter_index(root):
    return {chapter_key(name): name for page in root.rglob('*.md')
            if (name := page.relative_to(root).with_suffix('').as_posix()) != 'html_versions'}


def bibliography_landmarks(app, doctree, docname):
    if docname != 'bibliography' or app.builder.format != 'html' or app.config.release != '6.1.1':
        return
    # Keep native searchable text, with the same reading landmarks as the 7.0 list.
    for paragraph in list(doctree.findall(nodes.paragraph)):
        if any(anchor.startswith('orca-ref-') for anchor in paragraph['ids']):
            item = nodes.list_item(ids=paragraph['ids'][:])
            paragraph['ids'].clear()
            listing = nodes.bullet_list(classes=['orca-reference'])
            paragraph.replace_self(listing)
            listing += item
            item += paragraph


def add_official_links(app, pagename, templatename, context, doctree):
    # FACCTs' published TOC uses English heading IDs. Section numbers stay
    # shared even when editing a Chinese heading changes its generated ID.
    if not hasattr(app, 'orca_official_sections'):
        app.orca_official_sections = json.loads((Path(app.confdir) / 'official-sections.json').read_text())
    published = app.orca_official_sections.get(pagename, {})
    fragments = {key[1:]: value for key, value in published.items() if key.startswith('#')}
    for anchor, number in app.env.toc_secnumbers.get(pagename, {}).items():
        if anchor and number:
            key = '.'.join(map(str, number))
            if key in published:
                fragments[anchor[1:]] = published[key]
    if doctree is not None and 'page_number' in published:
        # In partial builds, Sphinx can renumber pages or omit their TOC numbers.
        # Start at the official page number and count only sections within it.
        def map_children(section, number):
            children = (node for node in section.children if isinstance(node, nodes.section))
            for index, child in enumerate(children, 1):
                key = f'{number}.{index}'
                if key in published:
                    fragments[child['ids'][0]] = published[key]
                map_children(child, key)

        roots = [node for node in doctree.children if isinstance(node, nodes.section)]
        if len(roots) == 1:
            map_children(roots[0], published['page_number'])
    current = app.config.release
    if pagename == app.config.root_doc:
        topics = [
            ('DFT', 'dft', 'sec:modelchemistries.dft'),
            ('DLPNO-CC', 'dlpnoccsdt', 'sec:modelchemistries.mdci.localcorrelation'),
            ('构象搜索（GOAT）', 'goat', 'sec:structurereactivity.goat'),
        ]
        if current == '7.0':
            topics.append(('SURFF', 'Surff', 'sec:modelchemistries.surff'))
        labels = app.env.domains['std'].labels
        context['home_topics'] = [(title, image, *labels[label][:2])
                                  for title, image, label in topics]
    other, prefix = ('6.1.1', '6.1.1/') if current == '7.0' else ('7.0', '../')
    peer = HERE.parent / ('versions/6.1.1/zh' if current == '7.0' else 'zh')
    target = chapter_index(peer).get(chapter_key(pagename))
    context['version_fallback'] = target is None
    target = target or 'index'
    context['version_href'] = '../' * pagename.count('/') + prefix + target + '.html'
    context['other_version'] = other
    context['official_version'] = '7.0' if current == '7.0' else '6.1'
    context['official_fragments'] = fragments


def setup(app):
    app.connect('config-inited', configure_html, priority=100)
    app.connect('source-read', prepare_html_source, priority=600)
    app.connect('doctree-resolved', bibliography_landmarks)
    app.connect('html-page-context', add_official_links)
