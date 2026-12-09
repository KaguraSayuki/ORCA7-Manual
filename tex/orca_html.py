"""Web theme, navigation and HTML-only rendering for GitHub Pages."""
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def configure_html(app, config):
    config.html_theme = 'furo'
    config.html_title = 'ORCA 7.0 中文手册'
    config.html_search_language = 'zh'
    config.templates_path = ['templates']
    config.html_static_path = ['static']
    config.html_css_files = ['official-link.css']
    config.html_js_files = ['official-link.js']
    config.mathjax_path = 'https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js'
    config.mathjax3_config = {
        'tex': {'macros': {'xbar': [r'\bar{#1}', 1], 'bm': [r'\mathbf{#1}', 1]}},
        'chtml': {'mtextInheritFont': True},
    }
    config.html_show_copyright = False
    config.html_theme_options = {
        'source_repository': 'https://github.com/KaguraSayuki/ORCA7-Manual/',
        'source_branch': 'main',
        'source_directory': 'zh/',
    }


def prepare_html_source(app, docname, source):
    if app.builder.format != 'html':
        return
    if docname == 'index' and '<!--- FRONTMATTER --->' in source[0]:
        source[0] = source[0].replace('# ORCA 7.0 手册', '# ORCA 7.0 中文手册', 1)
        source[0] = source[0].replace(
            '**7.0 版**',
            '根据 FACCTs 官方手册翻译的非官方中文版本。\n\n'
            '[下载中文 PDF](https://github.com/KaguraSayuki/ORCA7-Manual/releases/download/'
            'v7.0-zh.1/orca7-zh.pdf) · [英文在线手册](https://www.faccts.de/docs/orca/7.0/manual/)',
            1,
        )
        source[0] = source[0].replace(':caption:', ':maxdepth: 1\n:caption:', 3)
    source[0] = source[0].replace(
        'src="../../_static/', 'src="https://orca-manual.mpi-muelheim.mpg.de/_static/',
    )


def add_official_links(app, pagename, templatename, context, doctree):
    # FACCTs' published TOC uses English heading IDs. Section numbers stay
    # shared even when editing a Chinese heading changes its generated ID.
    if not hasattr(app, 'orca_official_sections'):
        app.orca_official_sections = json.loads((HERE / 'official-sections.json').read_text())
    published = app.orca_official_sections.get(pagename, {})
    fragments = {key[1:]: value for key, value in published.items() if key.startswith('#')}
    for anchor, number in app.env.toc_secnumbers.get(pagename, {}).items():
        if anchor and number:
            key = '.'.join(map(str, number))
            if key in published:
                fragments[anchor[1:]] = published[key]
    context['official_fragments'] = fragments


def setup(app):
    app.connect('config-inited', configure_html, priority=100)
    app.connect('source-read', prepare_html_source, priority=600)
    app.connect('html-page-context', add_official_links)
