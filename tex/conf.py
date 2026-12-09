"""Build the Chinese ORCA 7.0 MyST manual with Sphinx and XeLaTeX."""
from pathlib import Path
import json
import re
import sys

from pygments.lexers.special import TextLexer
from sphinx.transforms.post_transforms.images import ImageConverter
import cairosvg

HERE = Path(__file__).resolve().parent
INDEX_TERMS = json.loads((HERE / 'index-terms.json').read_text())
sys.path.insert(0, str(HERE))
project = 'ORCA 手册'
author = 'Max-Planck-Institut für Kohlenforschung'
release = version = '7.0'
language = 'zh_CN'
root_doc = 'index'
html_theme = 'furo'
html_title = 'ORCA 7.0 中文手册'
html_search_language = 'zh'
templates_path = ['templates']
html_static_path = ['static']
html_css_files = ['official-link.css']
html_js_files = ['official-link.js']
mathjax_path = 'https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js'
mathjax3_config = {
    'tex': {'macros': {'xbar': [r'\bar{#1}', 1], 'bm': [r'\mathbf{#1}', 1]}},
    'chtml': {'mtextInheritFont': True},
}
html_show_copyright = False
html_theme_options = {
    'source_repository': 'https://github.com/KaguraSayuki/ORCA7-Manual/',
    'source_branch': 'main',
    'source_directory': 'zh/',
}
extensions = [
    'myst_parser', 'sphinx_design', 'linuxdoc.rstFlatTable',
    'sphinx_subfigure', 'orca_references',
]
source_suffix = {'.md': 'markdown'}
exclude_patterns = ['html_versions.md']
myst_enable_extensions = [
    'amsmath', 'colon_fence', 'deflist', 'dollarmath', 'fieldlist',
    'html_admonition', 'html_image', 'substitution', 'tasklist',
]
numfig = True
myst_heading_anchors = 3
latex_engine = 'xelatex'
latex_docclass = {'manual': 'book'}
latex_documents = [('index', 'orca7-zh.tex', project, author, 'manual')]
latex_additional_files = [str(HERE / 'cover-graphic.pdf')]
latex_elements = {
    'papersize': 'a4paper',
    'pointsize': '10pt',
    'sphinxsetup': 'verbatimforcewraps=true',
    'maketitle': (HERE / 'cover.tex').read_text().replace('tex/cover-graphic.pdf', 'cover-graphic.pdf'),
    'preamble': (HERE / 'chapter-layout.tex').read_text() + r'''
\setCJKmainfont{FandolSong-Regular.otf}[BoldFont=FandolSong-Bold.otf,ItalicFont=FandolKai-Regular.otf,BoldItalicFont=FandolKai-Regular.otf]
\AtBeginDocument{\hypersetup{pdftitle={ORCA 7.0 中文手册},pdfauthor={Max-Planck-Institut für Kohlenforschung},pdfsubject={ORCA 7.0 手册中文译本}}}
\setCJKsansfont{FandolHei-Regular.otf}[BoldFont=FandolHei-Bold.otf]
\setCJKmonofont{FandolFang-Regular.otf}
\usepackage{physics,bm,tikz,emptypage}
\providecommand{\xbar}[1]{\bar{#1}}
\DeclareRobustCommand{\orcacitelink}[1]{\hyperlink{orca-ref-#1}{#1}}
\addto\captionsenglish{\renewcommand{\contentsname}{目录}\renewcommand{\bibname}{参考文献}\renewcommand{\indexname}{索引}}
\setsansfont{FreeSans.otf}[BoldFont=FreeSansBold.otf,ItalicFont=FreeSansOblique.otf,BoldItalicFont=FreeSansBoldOblique.otf]
\providecolor{darkgreen}{rgb}{0,0.5,0}
\providecolor{pinegreen}{rgb}{0,0.6,0.5}
\providecommand{\frontmatter}{\cleardoublepage\pagenumbering{roman}}
\providecommand{\mainmatter}{\cleardoublepage\pagenumbering{arabic}}
\makeatletter\renewcommand{\@pnumwidth}{2.2em}\makeatother
''',
}


def wrap_table_identifiers(cell):
    def wrap_keyword(match):
        name = match[1]
        name = re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])',
                      lambda _: r'\allowbreak{}', name)
        return match[0].replace(match[1], name.replace(r'\_', r'\_\allowbreak{}'))

    text = re.sub(r'\\sphinxcode\{\\sphinxupquote\{((?:[A-Za-z0-9]|\\_){16,})\}\}',
                  wrap_keyword, cell[0])
    return re.sub(r'(?m)^(ALLATOMS|SCALEQ)/', lambda m: m[0] + r'\allowbreak{}', text)


def configure_latex_build(app, exception):
    if exception is not None or app.builder.name != 'latex':
        return
    rc = Path(app.outdir) / 'latexmkrc'
    with rc.open('a') as f:
        f.write("\n$makeindex = 'upmendex -s python.ist %O -o %D %S';\n")
    # Current and archived TeX Live releases both recognize the release date.
    path = Path(app.outdir) / 'sphinxlatextables.sty'
    data = path.read_text()
    path.write_text(data.replace(r'\RequirePackage{array}[=v2.6]',
                                 r'\RequirePackage{array}[=2024-06-01]'))
    # A longtable reuses its continuation header on every page. Link each
    # repeated footnote mark to its existing note without emitting a new label.
    main = Path(app.outdir) / 'orca7-zh.tex'
    source = main.read_text()
    source = re.sub(
        r'\\endfirsthead\b.*?\\endhead\b',
        lambda header: re.sub(
            r'\\sphinxfootnotemark\[(\d+)\]',
            lambda mark: r'\textsuperscript{\ref{\thesphinxscope.footnote.' + mark[1] + '}}',
            header[0],
        ), source, flags=re.S,
    )
    source = re.sub(r'\\begin\{varwidth\}.*?\\end\{varwidth\}',
                    wrap_table_identifiers, source, flags=re.S)
    # Three unnumbered ESD formulas in the official edition carry source labels.
    # Give each a distinct PDF destination while retaining the printed numbering.
    source = re.sub(
        r'\\begin\{equation\}\\label\{equation:contents/spectroscopyproperties/esd:eq:'
        r'(k_p_qd|kF1|kF4)\}.*?\\end\{equation\}',
        lambda m: (r'\begingroup\renewcommand*{\theHequation}{esd-' +
                   m[1].replace('_', '-') + '}\n' + m[0] + r'\endgroup'),
        source, flags=re.S,
    )
    main.write_text(source)


class VectorFigureConverter(ImageConverter):
    conversion_rules = [('image/svg+xml', 'application/pdf')]

    def is_available(self):
        return True

    def convert(self, source, target):
        cairosvg.svg2pdf(url=str(source), write_to=str(target))
        return True


def localize_index_terms(text):
    def translate(match):
        parts = re.split(r'([,;])', match['terms'])
        for i in range(0, len(parts), 2):
            term = parts[i].strip()
            if term in INDEX_TERMS:
                parts[i] = parts[i].replace(term, INDEX_TERMS[term])
        return match['directive'] + ''.join(parts)
    return re.sub(r'^(?P<directive>[ `:\t]*\{index\}[ \t]+)(?P<terms>[^\n]+)$',
                  translate, text, flags=re.M)


def prepare_print_source(app, docname, source):
    source[0] = localize_index_terms(source[0])
    # Older Pandoc equation links survive in the current FACCTs MyST files.
    source[0] = re.sub(
        r'\[\\\[(eq:[\w-]+)\\\]\]\(#\1\)\{reference-type="eqref"\s+reference="\1"\}',
        lambda m: '{eq}`' + m[1] + '`', source[0],
    )
    source[0] = source[0].replace(r'\mathrm{Å}', r'\text{Å}')
    if docname == 'contents/essentials/symmetry':
        source[0] = source[0].replace(r'/\AA', r'/\text{Å}')
    # Use the destination of the outer link in nested Pandoc section links.
    source[0] = re.sub(
        r'\[\*\*[^\[\n]*\[[^\]]+\]\(#[^)]+\)\{reference-type="ref"\s+'
        r'reference="[^"]+"\}[^*]*\*\*\]\(#([^)]+)\)',
        lambda m: '{ref}`' + m[1] + '`', source[0],
    )
    source[0] = re.sub(
        r'\[[^\[\]\n]+\]\(#([^)]+)\)\{reference-type="ref"\s+reference="\1"\}',
        lambda m: ('{numref}`%s <' + m[1] + '>`' if m[1].startswith('fig:')
                   else '{ref}`' + m[1] + '`'), source[0],
    )
    if docname.endswith('/dispersioncorrections'):
        source[0] = source[0].replace(
            r'\Y{0.40}\Y{0.20}\Y{0.20}\Y{0.20}\Y{0.12}',
            r'\Y{0.36}\Y{0.18}\Y{0.18}\Y{0.18}\Y{0.10}',
        )
    if docname.endswith('/esd'):
        start = source[0].find(r'\chi_{\left(t\right)}=e^{\pm i\omega t}[')
        end = source[0].find('$$ (eq:chi_cp)', start)
        if start >= 0 and end > start:
            formula = source[0][start:end].replace('}=e^', '}&=e^', 1)
            formula = formula.replace('\n+', '\n' + r'\\ &\quad +')
            source[0] = source[0][:start] + formula + source[0][end:]
    # The website prepends card navigation and a version switcher to the print title.
    if docname == 'index' and '<!--- FRONTMATTER --->' in source[0]:
        lines = source[0].splitlines(keepends=True)
        title = next(i for i, line in enumerate(lines) if line.startswith('# ORCA 7.0'))
        source[0] = ''.join(lines[title:])
        if app.builder.format == 'html':
            source[0] = source[0].replace('# ORCA 7.0 手册', '# ORCA 7.0 中文手册', 1)
            source[0] = source[0].replace(
                '**7.0 版**',
                '根据 FACCTs 官方手册翻译的非官方中文版本。\n\n'
                '[下载中文 PDF](https://github.com/KaguraSayuki/ORCA7-Manual/releases/download/'
                'v7.0-zh.1/orca7-zh.pdf) · [英文在线手册](https://www.faccts.de/docs/orca/7.0/manual/)',
                1,
            )
            source[0] = source[0].replace(':caption:', ':maxdepth: 1\n:caption:', 3)
    if app.builder.format == 'html':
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
    app.connect('html-page-context', add_official_links)
    app.connect('source-read', prepare_print_source)
    app.add_post_transform(VectorFigureConverter)
    app.connect('build-finished', configure_latex_build)
    for name in ('orca', 'orcainput', 'orcaoutput', 'orcainputcompound'):
        app.add_lexer(name, TextLexer)
