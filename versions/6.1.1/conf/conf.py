"""Build the independent ORCA 6.1.1 Chinese manual."""
from pathlib import Path
import re
import sys

from docutils import nodes
from pygments.lexers.special import TextLexer

CONF = Path(__file__).resolve().parent
sys.path.insert(0, str(CONF.parents[2] / 'tex'))
sys.path.insert(0, str(CONF))
project = 'ORCA 手册'
author = 'Max-Planck-Institut für Kohlenforschung'
today = '2026 年 12 月 9 日'
release = version = '6.1.1'
language = 'zh_CN'
extensions = ['myst_parser', 'sphinx_design', 'linuxdoc.rstFlatTable',
              'sphinx_subfigure', 'orca611_references']
if not tags.has('pdf_only'):
    extensions.append('orca_html')
if not tags.has('html_only'):
    extensions.extend(['orca_latex', 'orca611_latex'])
source_suffix = {'.md': 'markdown'}
exclude_patterns = ['html_versions.md']
if tags.has('pdf_only'):
    exclude_patterns.append('genindex.md')
myst_enable_extensions = [
    'amsmath', 'colon_fence', 'deflist', 'dollarmath', 'fieldlist',
    'html_admonition', 'html_image', 'substitution', 'tasklist',
]
numfig = True
myst_heading_anchors = 3


# FACCTs retained Pandoc references alongside native MyST roles. Let Sphinx
# calculate their numbers from the same toctree as the target captions.
PANDOC_REF = re.compile(
    r'\[(?:(?:第\s*)?[\d.]+(?:\s*节)?|\\\[eq:[\w-]+\\\])\]\(#(?P<label>[^)\s]+)\)'
    r'\{reference-type="(?P<kind>eqref|ref)"\s+reference="(?P=label)"\}'
)
NESTED_REF = re.compile(
    r'\[\*\*[^\[\n]*' + PANDOC_REF.pattern
    + r'[^*\n]*\*\*\]\(#(?P<outer>[^)\s]+)\)'
)


def adapt_faccts_source(app, docname, source):
    text = NESTED_REF.sub(lambda m: '{numref}`' + m['outer'] + '`', source[0])

    def reference(match):
        if match['kind'] == 'eqref':
            return '{eq}`' + match['label'] + '`'
        caption = '第 %s 节' if match[0].startswith('[第') else '%s'
        return '{numref}`' + caption + ' <' + match['label'] + '>`'

    text = PANDOC_REF.sub(reference, text)
    if docname == 'contents/modelchemistries/NEVPT2':
        text = re.sub(r'\[\]\{#nevpt2frozen label="nevpt2frozen"\}[ \t]*',
                      '\n(nevpt2frozen)=\n', text)
    if docname == 'contents/spectroscopyproperties/magrelax':
        text = text.replace('{figure} ../images/RelaxationPathwaysSVR.',
                            '{figure} ../../images/RelaxationPathwaysSVR.')
    source[0] = text


def preserve_index_targets(app, doctree, docname):
    if app.builder.format != 'html':
        return
    # Docutils propagates a preceding target's IDs onto the next element.
    # The HTML writer skips raw LaTeX, including any IDs it inherited.
    for node in doctree.findall(nodes.raw):
        if node['format'].split() == ['latex'] and any(
            anchor.startswith('index-') for anchor in node['ids']
        ):
            node.replace_self(nodes.target('', '', ids=node['ids'][:]))


def setup(app):
    app.connect('doctree-resolved', preserve_index_targets)
    app.connect('source-read', adapt_faccts_source)
    for name in ('orca', 'orcainput', 'orcaoutput', 'orcainputcompound'):
        app.add_lexer(name, TextLexer)
