"""Reproduce FACCTs' numbered citations and formatted publication lists in LaTeX.

The public MyST files refer to a private BibTeX database. The published HTML
contains the rendered references, citation numbers, and section-specific lists.
references.json maps the original groups of citation keys to these outputs.
"""
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
import json
import posixpath
import re

from docutils import nodes
from sphinx.util.texescape import escape

DATA = json.loads(Path(__file__).with_name('references.json').read_text())
DIRECTIVE = re.compile(
    r'^(?P<start>`{3,}|:{3,})\{bibliography\}[^\n]*\n'
    r'(?P<body>.*?)^[ \t]*(?P=start)[ \t]*$', re.S | re.M
)


class ReferenceText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.parts.append(r'\href{' + escape(dict(attrs)['href'], 'xelatex') + '}{')
        else:
            self.parts.append({'em': r'\emph{', 'strong': r'\textbf{'}[tag])

    def handle_data(self, data):
        self.parts.append(escape(data, 'xelatex').replace('ₙ', r'\textsubscript{n}').replace('⩾', r'\ensuremath{\geqslant}'))

    def handle_endtag(self, tag):
        self.parts.append('}')


@lru_cache(maxsize=None)
def tex_reference(html):
    parser = ReferenceText()
    parser.feed(html)
    parser.close()
    return ''.join(parser.parts)


def citation_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    numbers = DATA['citations'][text]
    references = ','.join(r'\orcacitelink{%d}' % n for n in numbers)
    latex = r'\textsuperscript{[' + references + ']}'
    here = posixpath.dirname(inliner.document.settings.env.docname) or '.'
    bibliography = posixpath.relpath('bibliography.html', here)
    links = ','.join(f'<a href="{bibliography}#orca-ref-{n}">{n}</a>' for n in numbers)
    return [nodes.raw(rawtext, latex, format='latex'),
            nodes.raw(rawtext, f'<sup>[{links}]</sup>', format='html')], []


def render_list(match, *, html=False):
    body = match['body'].strip().splitlines()
    keys = [s.strip() for s in body if s.strip() and not s.lstrip().startswith(':')]
    if html:
        if keys:
            tag = 'ul' if any(':list: bullet' in line for line in body) else 'ol'
            items = [f'<li>{entry}</li>' for entry in DATA['lists'][' '.join(keys)]]
        else:
            tag = 'ol'
            items = [f'<li id="orca-ref-{n}">{entry}</li>' for n, entry in DATA['entries'].items()]
        return '\n'.join(['```{raw} html', f'<{tag}>', *items, f'</{tag}>', '```'])
    if keys:
        mode = 'itemize' if any(':list: bullet' in line for line in body) else 'enumerate'
        items = [r'\item ' + tex_reference(s) for s in DATA['lists'][' '.join(keys)]]
        latex = [r'\begin{' + mode + '}', *items, r'\end{' + mode + '}']
    else:
        latex = [r'\begin{sphinxthebibliography}{916}']
        for n, html in DATA['entries'].items():
            latex.append(r'\bibitem{orca%s}\hypertarget{orca-ref-%s}{}' % (n, n) + tex_reference(html))
        latex.append(r'\end{sphinxthebibliography}')
    return '```{raw} latex\n' + '\n'.join(latex) + '\n```'


def apply_published_references(app, docname, source):
    html = app.builder.format == 'html'
    if html and docname == 'index':
        source[0] = DIRECTIVE.sub('', source[0])
    else:
        source[0] = DIRECTIVE.sub(lambda m: render_list(m, html=html), source[0])


def setup(app):
    app.add_role('cite', citation_role)
    app.connect('source-read', apply_published_references)
    return {'parallel_read_safe': True, 'parallel_write_safe': True}
