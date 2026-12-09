"""Generate official-sections.json from the downloaded FACCTs 6.1 TOC."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys


class TocParser(HTMLParser):
    target = None

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            href = dict(attrs).get('href', '')
            self.target = re.fullmatch(r'(contents/[^#]+)\.html(?:#(.+))?', href)
            self.label = ''

    def handle_data(self, data):
        if self.target:
            self.label += data

    def handle_endtag(self, tag):
        if tag == 'a' and self.target:
            number = re.match(r'(\d+(?:\.\d+)*)\.\s', self.label)
            if number:
                page, anchor = self.target.groups()
                page_sections = sections.setdefault(page, {})
                if anchor:
                    page_sections[number[1]] = anchor
                else:
                    page_sections['page_number'] = number[1]
            self.target = None


if __name__ == '__main__':
    sections = {}
    TocParser().feed(Path(sys.argv[1]).read_text())
    if not sections:
        raise ValueError('No numbered TOC links found')
    # The two unnumbered forewords share a page in FACCTs' 6.1 edition.
    sections['contents/preface/foreword'] = {
        '#orca-6-1-1': 'orca-6-1-1-foreword',
        '#orca-6-1-0': 'orca-6-1-0-foreword',
    }
    bibliography = Path(sys.argv[2]).read_text()
    entries = re.findall(r'class="citation" id="([^"]+)"[^>]*>\s*'
                         r'<span class="label"><span class="fn-bracket">\[</span>(\d+)', bibliography)
    if [int(number) for _, number in entries] != list(range(1, 825)):
        raise ValueError('Expected the 824 numbered ORCA 6.1.1 bibliography entries')
    sections['bibliography'] = {f'#orca-ref-{number}': anchor for anchor, number in entries}
    Path(__file__).with_name('official-sections.json').write_text(
        json.dumps(sections, indent=2, ensure_ascii=False) + '\n')
