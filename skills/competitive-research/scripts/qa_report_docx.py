#!/usr/bin/env python3
"""QA checker for Huawei product analyzer reports.

Checks:
- text depth (paragraph chars)
- required chapter headings
- embedded image count
- optional render check via soffice+pdftoppm
- cjk font availability for chart generation
"""

import argparse
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

from docx import Document
import matplotlib.font_manager as fm

REQUIRED_HEADINGS = [
    '参数摘要',
    '第0章',
    '第1章',
    '第2章',
    '第3章',
    '第4章',
    '第5章',
    '第6章',
    '终章',
    '附录I',
    '附录II',
    '附录III',
]

PREFERRED_CJK = [
    'Microsoft YaHei', '微软雅黑', 'PingFang SC', 'Heiti SC',
    'STHeiti', 'Arial Unicode MS', 'Noto Sans CJK SC', 'SimHei'
]

STRICT_BRAND_COLORS = {
    'C7000B', 'CE0E2D', 'C00000', '000000', '231815', '595757', '9FA0A0',
    'DCDDDD', 'FFFFFF', 'F5F7FA', 'EFF2F5', 'D0D5DD'
}

LEGACY_BRAND_COLORS = STRICT_BRAND_COLORS | {
    'CC0000', '333333', '444444', '595959', 'E05050', '666666'
}


def detect_cjk_font() -> str:
    available = {f.name for f in fm.fontManager.ttflist}
    for n in PREFERRED_CJK:
        if n in available:
            return n
    return ''


def check_render(docx_path: Path, out_dir: Path) -> tuple[bool, str]:
    soffice = shutil.which('soffice')
    pdftoppm = shutil.which('pdftoppm')
    if not soffice or not pdftoppm:
        return False, 'render_skipped: missing soffice or pdftoppm'

    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='qa_lo_') as profile:
        cmd = [
            soffice,
            f'-env:UserInstallation=file://{profile}',
            '--headless', '--convert-to', 'pdf', '--outdir', str(out_dir), str(docx_path)
        ]
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode != 0:
            return False, f'render_fail: soffice rc={p.returncode} stderr={p.stderr[:200]}'

    pdf_path = out_dir / (docx_path.stem + '.pdf')
    if not pdf_path.exists():
        return False, 'render_fail: pdf missing'

    png_prefix = out_dir / 'qa-page'
    p2 = subprocess.run([pdftoppm, '-png', str(pdf_path), str(png_prefix)], capture_output=True, text=True)
    if p2.returncode != 0:
        return False, f'render_fail: pdftoppm rc={p2.returncode} stderr={p2.stderr[:200]}'

    page_count = len(list(out_dir.glob('qa-page-*.png')))
    return True, f'render_ok: pages={page_count}'


def extract_used_docx_colors(docx_path: Path) -> dict[str, int]:
    """Extract explicit text/shading colors from body/header/footer XML."""
    color_count: dict[str, int] = {}
    patterns = [
        re.compile(r'<w:color[^>]*?w:val="([0-9A-Fa-f]{6})"', re.IGNORECASE),
        re.compile(r'<w:shd[^>]*?w:fill="([0-9A-Fa-f]{6})"', re.IGNORECASE),
        re.compile(r'<w:shd[^>]*?w:color="([0-9A-Fa-f]{6})"', re.IGNORECASE),
    ]
    with zipfile.ZipFile(docx_path) as zf:
        names = [n for n in zf.namelist() if n == 'word/document.xml' or n.startswith('word/header') or n.startswith('word/footer')]
        for name in names:
            xml = zf.read(name).decode('utf-8', errors='ignore')
            for p in patterns:
                for m in p.findall(xml):
                    key = m.upper()
                    color_count[key] = color_count.get(key, 0) + 1
    return color_count


def extract_author_field_values(full_text: str) -> list[str]:
    """Extract values from lines like `作者：...` or `Author: ...`."""
    values: list[str] = []
    pattern = re.compile(r'(?:^|\n)\s*(?:作者|Author)\s*[:：][ \t\u3000]*([^\n\r]*)', re.IGNORECASE)
    for m in pattern.finditer(full_text):
        raw = m.group(1)
        raw = re.split(r'[\n\r\f\v]', raw)[0].strip()
        values.append(raw)
    return values


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('docx_path', type=Path)
    ap.add_argument('--min-chars', type=int, default=25000)
    ap.add_argument('--min-images', type=int, default=12)
    ap.add_argument('--brand-mode', choices=['strict', 'legacy', 'off'], default='strict')
    ap.add_argument('--allow-author', action='store_true', help='Allow non-blank author on cover page')
    ap.add_argument('--render-out', type=Path, default=Path('tmp/docs/qa_render'))
    args = ap.parse_args()

    if not args.docx_path.exists():
        print('FAIL: file not found')
        return 2

    doc = Document(str(args.docx_path))
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    full_text = '\n'.join(paragraphs)
    text_chars = len(full_text)

    missing = []
    for h in REQUIRED_HEADINGS:
        if h not in full_text:
            missing.append(h)

    media_count = 0
    with zipfile.ZipFile(args.docx_path) as zf:
        media_count = len([n for n in zf.namelist() if n.startswith('word/media/')])

    cjk_font = detect_cjk_font()
    author_values = extract_author_field_values(full_text)
    non_blank_authors = [v for v in author_values if v]
    used_colors = extract_used_docx_colors(args.docx_path)
    used_color_keys = sorted(used_colors.keys())

    non_brand_colors: list[str] = []
    if args.brand_mode == 'strict':
        non_brand_colors = [c for c in used_color_keys if c not in STRICT_BRAND_COLORS]
    elif args.brand_mode == 'legacy':
        non_brand_colors = [c for c in used_color_keys if c not in LEGACY_BRAND_COLORS]

    render_ok, render_msg = check_render(args.docx_path, args.render_out)

    print(f'chars={text_chars}')
    print(f'media_count={media_count}')
    print(f'cjk_font={cjk_font or "NOT_FOUND"}')
    print(f'author_values={author_values}')
    print(f'used_colors={used_color_keys}')
    if args.brand_mode != 'off':
        print(f'brand_mode={args.brand_mode}')
        print(f'non_brand_colors={sorted(non_brand_colors)}')
    print(render_msg)
    print(f'missing_headings={missing}')

    failed = False
    if text_chars < args.min_chars:
        print(f'FAIL: text too short (<{args.min_chars})')
        failed = True
    if media_count < args.min_images:
        print(f'FAIL: not enough images (<{args.min_images})')
        failed = True
    if missing:
        print('FAIL: missing required headings')
        failed = True
    if not cjk_font:
        print('FAIL: no CJK font found for chart rendering')
        failed = True
    if args.brand_mode != 'off' and non_brand_colors:
        print('FAIL: non-brand colors detected in DOCX text/shading')
        failed = True
    if not args.allow_author and non_blank_authors:
        print(f'FAIL: cover author must be blank, found values={non_blank_authors}')
        failed = True
    if not render_ok:
        print('WARN: render check not fully passed')

    if failed:
        return 1
    print('PASS')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
