"""Render FACCTs 6.1.1 citation groups and local publication lists for HTML."""
import json
import re
from pathlib import Path

from docutils import nodes
from sphinx import addnodes

DATA = json.loads(Path(__file__).with_name("references.json").read_text())
BLOCK = re.compile(
    r"^(?P<fence>`{3,}|:{3,})\{bibliography\}[^\n]*\n"
    r"(?P<body>.*?)^[ \t]*(?P=fence)[ \t]*$", re.M | re.S
)


def cite(name, rawtext, text, lineno, inliner, options=None, content=None):
    citation = nodes.superscript()
    citation += nodes.Text("[")
    for index, number in enumerate(DATA["citations"][text]):
        if index:
            citation += nodes.Text(", ")
        link = addnodes.pending_xref(refdomain="std", reftype="ref",
                                     reftarget=f"orca-ref-{number}", refexplicit=True)
        link += nodes.inline("", number)
        citation += link
    citation += nodes.Text("]")
    return [citation], []


def replace_lists(app, docname, source):
    def render(match):
        lines = [line.strip() for line in match["body"].splitlines()]
        group = " ".join(line for line in lines if line and not line.startswith(":"))
        if not group:
            return ""
        prefix = "-" if ":list: bullet" in lines else "1."
        return "\n".join(f"{prefix} {entry}" for entry in DATA["publications"][group])
    source[0] = BLOCK.sub(render, source[0])


def setup(app):
    app.add_role("cite", cite)
    app.connect("source-read", replace_lists)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
