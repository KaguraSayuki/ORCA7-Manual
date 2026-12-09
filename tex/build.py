"""Build the complete ORCA 7 Chinese manual from its MyST chapters."""
from pathlib import Path
import argparse
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'zh'
OFFICIAL = ROOT / 'faccts-7.0'
OUTPUT = ROOT / 'build' / 'latex'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tex-only', action='store_true',
                        help='Generate the TeX project for compilation on another runner.')
    args = parser.parse_args()
    missing = sorted(p.relative_to(OFFICIAL) for p in OFFICIAL.rglob('*.md')
                     if not (SOURCE / p.relative_to(OFFICIAL)).is_file())
    if missing:
        sys.exit('全本仍缺少以下中文源文件\n' + '\n'.join(str(p) for p in missing))
    subprocess.run([sys.executable, '-m', 'sphinx', '-b', 'latex', '-t', 'pdf_only',
                    '-c', str(ROOT / 'tex'), str(SOURCE), str(OUTPUT)], check=True)
    if args.tex_only:
        return
    subprocess.run(['latexmk', '-xelatex', '-halt-on-error',
                    '-interaction=nonstopmode', 'orca7-zh.tex'], cwd=OUTPUT, check=True)
    print(OUTPUT / 'orca7-zh.pdf')


if __name__ == '__main__':
    main()
