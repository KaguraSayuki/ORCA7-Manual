"""Build the Chinese ORCA 7.0 MyST manual with Sphinx and XeLaTeX."""
from pathlib import Path
import json
import re
import sys

from pygments.lexers.special import TextLexer

HERE = Path(__file__).resolve().parent
INDEX_TERMS = json.loads((HERE / 'index-terms.json').read_text())
sys.path.insert(0, str(HERE))
project = 'ORCA 手册'
author = 'Max-Planck-Institut für Kohlenforschung'
release = version = '7.0'
today = '2026 年 12 月 8 日'
language = 'zh_CN'
root_doc = 'index'
extensions = [
    'myst_parser', 'sphinx_design', 'linuxdoc.rstFlatTable',
    'sphinx_subfigure', 'orca_references',
]
# Untagged local builds retain both builders at the original config path.
if not tags.has('pdf_only'):
    extensions.append('orca_html')
if not tags.has('html_only'):
    extensions.append('orca_latex')
source_suffix = {'.md': 'markdown'}
exclude_patterns = ['html_versions.md']
myst_enable_extensions = [
    'amsmath', 'colon_fence', 'deflist', 'dollarmath', 'fieldlist',
    'html_admonition', 'html_image', 'substitution', 'tasklist',
]
numfig = True
myst_heading_anchors = 3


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


def prepare_source(app, docname, source):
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


def setup(app):
    app.connect('source-read', prepare_source)
    for name in ('orca', 'orcainput', 'orcaoutput', 'orcainputcompound'):
        app.add_lexer(name, TextLexer)
