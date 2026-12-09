"""Build the complete Chinese ORCA manual from its MyST chapters."""
from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tex-only', action='store_true',
                        help='Generate the TeX project for compilation on another runner.')
    parser.add_argument('--version', choices=['7.0', '6.1.1'], default='7.0')
    args = parser.parse_args()
    primary = args.version == '7.0'
    source = ROOT / 'zh' if primary else ROOT / 'versions' / args.version / 'zh'
    conf = ROOT / 'tex' if primary else source.parent / 'conf'
    official = ROOT / 'faccts-7.0' if primary else ROOT / 'build' / '6.1.1-source'
    output = ROOT / 'build' / ('latex' if primary else 'latex-' + args.version)
    basename = 'orca7-zh' if primary else 'orca' + args.version + '-zh'
    missing = sorted(p.relative_to(official) for p in official.rglob('*.md')
                     if not (source / p.relative_to(official)).is_file())
    if missing:
        sys.exit('全本仍缺少以下中文源文件\n' + '\n'.join(str(p) for p in missing))
    subprocess.run([sys.executable, '-m', 'sphinx', '-b', 'latex', '-t', 'pdf_only',
                    '-c', str(conf), str(source), str(output)], check=True)
    if args.tex_only:
        return
    subprocess.run(['latexmk', '-xelatex', '-halt-on-error',
                    '-interaction=nonstopmode', basename + '.tex'], cwd=output, check=True)
    print(output / (basename + '.pdf'))


if __name__ == '__main__':
    main()
