"""Print layout adjustments for the FACCTs 6.1 edition."""
import re

from docutils import nodes


# These keyword columns must fit the longest literal without using space
# needed by the descriptions in adjacent columns.
TABLE_COLUMNS = {
    'contents/essentialelements/finEfield': ('tab:essentialelements.finEfield.keywords.block', (0.21, 0.34, 0.45)),
    'contents/modelchemistries/DensityFunctionalTheory': ('tab:modelchemistries.dft.hybriddft.globlhybrids', (0.24, 0.20, 0.10, 0.46)),
    'contents/spectroscopyproperties/led': ('tab:spectroscopyproperties.led.covaled.keywords.block', (0.16, 0.33, 0.51)),
}


def prepare_print_source(app, docname, source):
    if app.builder.format != 'latex':
        return
    text = source[0]
    if docname == 'index':
        # Print the first level of sections and include the linked bibliography
        # as unnumbered back matter. The printed index comes from upmendex.
        text = text.replace(':maxdepth: 1', ':maxdepth: 2')
        text = text.replace(r'\end{appendix}', r'\end{appendix}' + '\n' + r'\backmatter')
        text = text.replace('.. only:: html', '.. only:: latex').replace('      genindex\n', '')
        text = re.sub(r'^常用主题：.*\n', '', text, flags=re.M)
    elif docname == 'contents/spectroscopyproperties/esd':
        # Break two correlation functions between their additive terms.
        pattern = r'^\$\$\n((?:(?!^\$\$).)*?)\n\$\$ \(eq:(chi_cp|corrfuncaniso)\)'
        def align(match):
            formula = match[1].replace('=', '&=', 1).replace('\n+', '\n' + r'\\ &\quad +')
            return '$$\n' + formula + '\n$$ (eq:' + match[2] + ')'
        text = re.sub(pattern, align, text, flags=re.M | re.S)
    elif docname == 'contents/orcaarchitecture/architecture':
        # MyST otherwise prints the legacy Pandoc image dimensions as prose.
        text = re.sub(r'(!\[[^\]]*\]\([^)]+\))\{width="[^"]+" height="[^"]+"\}', r'\1', text)
    if docname in TABLE_COLUMNS:
        label, fractions = TABLE_COLUMNS[docname]
        anchor = f'({label})='
        columns = ''.join(r'\Y{' + str(fraction) + '}' for fraction in fractions)
        text = text.replace(anchor, ':::{tabularcolumns} ' + columns + '\n:::\n\n' + anchor)
    source[0] = text


def size_wide_equations(app, doctree, docname):
    if app.builder.format != 'latex':
        return
    # Keep the MP2 variational expression and all three EPR tensor components
    # inside the text column. Preserve their equations, numbers and targets.
    for eq in list(doctree.findall(nodes.math_block)):
        key = (eq.get('docname'), eq.get('label'))
        if key in {
            ('contents/modelchemistries/MP2', 'eqn;71'),
            ('contents/spectroscopyproperties/epr', 'eqn:254'),
            ('contents/spectroscopyproperties/epr', 'eqn:255'),
            ('contents/spectroscopyproperties/epr', 'eqn:256'),
        }:
            position = eq.parent.index(eq)
            eq.parent.insert(position, nodes.raw('', r'\begingroup\small', format='latex'))
            eq.parent.insert(position + 2, nodes.raw('', r'\endgroup', format='latex'))


def start_contents_on_recto(app, config):
    config.latex_elements['tableofcontents'] = r'\cleardoublepage\sphinxtableofcontents'


def setup(app):
    app.connect('config-inited', start_contents_on_recto, priority=200)
    app.connect('doctree-resolved', size_wide_equations)
    app.connect('source-read', prepare_print_source, priority=600)
