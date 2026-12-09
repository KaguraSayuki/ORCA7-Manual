"""XeLaTeX layout and print-specific Sphinx transforms."""
from pathlib import Path
import re

from sphinx.transforms.post_transforms.images import ImageConverter

HERE = Path(__file__).resolve().parent


def configure_latex(app, config):
    config.latex_engine = 'xelatex'
    config.latex_docclass = {'manual': 'book'}
    filename = 'orca7-zh.tex' if config.release == '7.0' else f'orca{config.release}-zh.tex'
    config.latex_documents = [('index', filename, config.project, config.author, 'manual')]
    config.latex_additional_files = [str(HERE / 'cover-graphic.pdf')]
    config.latex_elements = {
        'papersize': 'a4paper',
        'pointsize': '10pt',
        'sphinxsetup': 'verbatimforcewraps=true',
        'maketitle': (HERE / 'cover.tex').read_text().replace('tex/cover-graphic.pdf', 'cover-graphic.pdf'),
        'preamble': (HERE / 'chapter-layout.tex').read_text()
                    + rf'\newcommand{{\OrcaEdition}}{{{config.release}}}' + '\n'
                    + rf'\newcommand{{\OrcaEditionDate}}{{{config.today}}}' + '\n' + r'''
\setCJKmainfont{FandolSong-Regular.otf}[BoldFont=FandolSong-Bold.otf,ItalicFont=FandolKai-Regular.otf,BoldItalicFont=FandolKai-Regular.otf]
\AtBeginDocument{\hypersetup{pdftitle={ORCA \OrcaEdition{} 中文手册},pdfauthor={Max-Planck-Institut für Kohlenforschung},pdfsubject={ORCA \OrcaEdition{} 手册中文译本}}}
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
    main = Path(app.outdir) / app.config.latex_documents[0][1]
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
        import cairosvg
        cairosvg.svg2pdf(url=str(source), write_to=str(target))
        return True


def setup(app):
    app.connect('config-inited', configure_latex, priority=100)
    app.add_post_transform(VectorFigureConverter)
    app.connect('build-finished', configure_latex_build)
