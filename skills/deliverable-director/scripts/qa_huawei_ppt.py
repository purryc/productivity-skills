#!/usr/bin/env python3
"""QA gate for Huawei-style PPT skill outputs.

Checks:
- slide count by mode (EXEC/FULL)
- font consistency (Microsoft YaHei)
- palette compliance (shape fill/line + text color)
- native chart/image/table quotas
- table-heavy deck ratio
"""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.util import Inches

ALLOWED_COLORS = {
    # Legacy palette (existing skill outputs)
    'FFFFFF', 'F5F7FA', 'EFF2F5', '000000', 'CC0000', '333333',
    '444444', 'D0D5DD', '595959', 'E05050', '666666',
    # Huawei VI branding strict-mode palette (from VI v2.0)
    'C7000B', '595757', '9FA0A0', 'DCDDDD', '231815',
    # Dark PPT mode (branding guideline p.106)
    '232424',
    # Huawei template (PPT模板-浅色版16-9) related colors
    'C00000', '1D1D1B', '1D1D1A', 'EBEBEB', 'C7000A', 'E9002F',
    'F4A100', 'FBA000', 'C5C5C5', '929292'
}

MODE_RULES = {
    'EXEC': {
        'slide_min': 12, 'slide_max': 16, 'chart_min': 2, 'image_min': 4, 'table_min': 2, 'table_max': 6,
        'min_avg_content_chars': 145, 'low_density_chars': 105, 'max_low_density_ratio': 0.25,
        'min_concrete_ratio': 0.28,
        'text_slide_line_min': 6, 'text_slide_min_chars': 150, 'max_weak_text_slide_ratio': 0.25
    },
    'FULL': {
        'slide_min': 24, 'slide_max': 32, 'chart_min': 4, 'image_min': 8, 'table_min': 4, 'table_max': 12,
        'min_avg_content_chars': 190, 'low_density_chars': 135, 'max_low_density_ratio': 0.25,
        'min_concrete_ratio': 0.33,
        'text_slide_line_min': 6, 'text_slide_min_chars': 190, 'max_weak_text_slide_ratio': 0.20
    },
}

TEMPLATE_LIGHT169_CHART_ALLOWED = {
    'C00000', '666666', '929292', 'C5C5C5', 'FBA000',
    '1D1D1B', '1D1D1A', 'FFFFFF', 'EBEBEB', 'D0D5DD', 'DCDDDD'
}

THEME_LIGHT_DISALLOWED = {'232424'}
THEME_DARK_REQUIRED = {'232424', 'FFFFFF'}

CONCRETE_MARKER_RE = re.compile(
    r'(\d+[%％]|\d+\s*(ms|s|秒|分钟|小时|天|周|月|年|万|亿|k|m|b|x)|'
    r'同比|环比|增长|下降|渗透率|留存|转化|成本|定价|LTV|CAC|ARPU|ROI|'
    r'风险|策略|结论|建议|路线图|里程碑|阶段|P0|P1|P2|Typeless|Wispr|Superwhisper|'
    r'Apple|Microsoft|Whisper|HarmonyOS|鸿蒙)'
)

GENERIC_FILLER_RE = re.compile(
    r'(本页围绕|分析闭环|避免只展示事实|确保策略可执行|结论先行|证据支撑|行动落地|'
    r'通过数据对比与场景链路验证关键假设)'
)
DENSITY_BOTTOM_CUTOFF = Inches(5.9)
PLACEHOLDER_TEXT_RE = re.compile(
    r'(单击此处添加(标题|副标题|文本|内容|图片|图表)|click to add (title|subtitle|text|content|picture|chart))',
    re.IGNORECASE,
)


def normalize_line(line: str) -> str:
    s = re.sub(r'\s+', ' ', line.strip())
    s = re.sub(r'^[\-\u2022•·\d一二三四五六七八九十]+[\.、:：\)]*\s*', '', s)
    return s


def rgb_of_color(color) -> str | None:
    try:
        if color and color.type == 1 and color.rgb:
            return str(color.rgb)
    except Exception:
        return None
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('pptx_path', type=Path)
    ap.add_argument('--mode', choices=['EXEC', 'FULL'], default='FULL')
    ap.add_argument('--font', default='Microsoft YaHei')
    ap.add_argument('--template', choices=['none', 'light169'], default='none')
    ap.add_argument('--theme', choices=['auto', 'light', 'dark'], default='auto')
    ap.add_argument('--max-table-page-ratio', type=float, default=0.4)
    args = ap.parse_args()

    if not args.pptx_path.exists():
        print('FAIL: file not found')
        return 2

    prs = Presentation(str(args.pptx_path))
    slides = len(prs.slides)
    rules = MODE_RULES[args.mode]

    colors = Counter()
    fonts = Counter()
    images = 0
    charts = 0
    tables = 0
    table_pages = 0
    all_text = []
    slide_texts = []
    chart_srgb = set()
    content_char_counts = []
    content_slide_metrics = []
    toc_lines = []
    content_slide_lines = []
    all_content_lines = []
    rounded_shapes = 0
    placeholder_hits = []

    for slide_idx, slide in enumerate(prs.slides, start=1):
        has_table = False
        has_chart = False
        slide_text_fragments = []
        slide_lines = []
        layout_name = (slide.slide_layout.name or '').strip()
        for sh in slide.shapes:
            # text fonts + text colors
            if getattr(sh, 'has_text_frame', False):
                if sh.text:
                    slide_text_fragments.append(sh.text)
                    hit = PLACEHOLDER_TEXT_RE.search(sh.text)
                    if hit:
                        placeholder_hits.append((slide_idx, hit.group(0)))
                    sh_top = getattr(sh, 'top', 0) or 0
                    for ln in sh.text.splitlines():
                        s = ln.strip()
                        if s:
                            slide_lines.append((s, sh_top))
                for p in sh.text_frame.paragraphs:
                    for run in p.runs:
                        if run.font.name:
                            fonts[run.font.name] += 1
                        c = rgb_of_color(run.font.color)
                        if c:
                            colors[c] += 1

            # shape fill/line colors
            if hasattr(sh, 'fill') and sh.fill and sh.fill.type == 1:
                c = rgb_of_color(sh.fill.fore_color)
                if c:
                    colors[c] += 1
            if hasattr(sh, 'line') and sh.line and sh.line.fill and sh.line.fill.type == 1:
                c = rgb_of_color(sh.line.fill.fore_color)
                if c:
                    colors[c] += 1
            try:
                if getattr(sh, 'shape_type', None) == 1 and getattr(sh, 'auto_shape_type', None) == MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE:
                    rounded_shapes += 1
            except Exception:
                pass

            if sh.shape_type == 13:  # picture
                images += 1
            if getattr(sh, 'has_chart', False):
                charts += 1
                has_chart = True
                try:
                    xml = sh.chart._chartSpace.xml
                    for c in re.findall(r'<a:srgbClr[^>]*val=\"([0-9A-Fa-f]{6})\"', xml):
                        chart_srgb.add(c.upper())
                except Exception:
                    pass
            if getattr(sh, 'has_table', False):
                tables += 1
                has_table = True
                try:
                    sh_top = getattr(sh, 'top', 0) or 0
                    for row in sh.table.rows:
                        for cell in row.cells:
                            txt = (cell.text or '').strip()
                            if txt:
                                slide_text_fragments.append(txt)
                                for ln in txt.splitlines():
                                    s = ln.strip()
                                    if s:
                                        slide_lines.append((s, sh_top))
                except Exception:
                    pass
        if has_table:
            table_pages += 1
        if slide_text_fragments:
            all_text.append(' '.join(slide_text_fragments))
        slide_texts.append(' '.join(slide_text_fragments))

        # Content-density baseline: exclude cover/TOC/end template pages.
        if layout_name not in {'探索', '1_Contents page', 'End page'}:
            content_lines = []
            for ln, top in slide_lines:
                # Ignore footer/bottom-zone text when evaluating narrative density.
                if top >= DENSITY_BOTTOM_CUTOFF:
                    continue
                low = ln.lower()
                if low.startswith('source:') or low.startswith('来源'):
                    continue
                nln = normalize_line(ln)
                if len(nln) >= 4:
                    content_lines.append(nln)
            content_blob = ' '.join(content_lines)
            # Count CJK + Latin + digits as content-bearing characters.
            content_chars = len(re.findall(r'[\u4e00-\u9fffA-Za-z0-9]', content_blob))
            content_char_counts.append(content_chars)
            content_slide_metrics.append({
                'chars': content_chars,
                'line_count': len(content_lines),
                'has_chart': has_chart,
                'has_table': has_table,
            })
            content_slide_lines.append(content_lines)
            all_content_lines.extend(content_lines)

        # TOC hygiene checks.
        toc_text_blob = ' '.join([ln for ln, _ in slide_lines])
        if 'contents' in layout_name.lower() or '目录' in toc_text_blob:
            toc_lines.extend([ln for ln, _ in slide_lines])

    distinct_colors = {k for k, v in colors.items() if v > 0}
    non_palette = sorted([c for c in distinct_colors if c not in ALLOWED_COLORS])
    allowed_fonts = {args.font}
    if args.template == 'light169':
        allowed_fonts.update({'Microsoft YaHei', 'Arial', '+mn-lt', '+mj-lt'})
    non_font = {k: v for k, v in fonts.items() if k not in allowed_fonts}
    table_ratio = (table_pages / slides) if slides else 0
    deck_text = ' '.join(all_text).lower()
    has_persona_module = any(k in deck_text for k in ['persona', '画像', '用户画像'])
    has_ui_comparison_module = (
        any(k in deck_text for k in ['定价', 'pricing', '竞品', '产品对比'])
        and any(k in deck_text for k in ['typeless', 'wispr', 'superwhisper'])
    )
    template_non_chart = []
    if args.template == 'light169' and chart_srgb:
        template_non_chart = sorted([c for c in chart_srgb if c not in TEMPLATE_LIGHT169_CHART_ALLOWED])
    avg_content_chars = (sum(content_char_counts) / len(content_char_counts)) if content_char_counts else 0
    low_density_count = sum(1 for n in content_char_counts if n < rules['low_density_chars'])
    low_density_ratio = (low_density_count / len(content_char_counts)) if content_char_counts else 0
    toc_double_prefix = [ln for ln in toc_lines if re.search(r'^\d+\s*[\.、]\s*\d+\s*[\.、]', ln)]
    toc_manual_prefix = [ln for ln in toc_lines if re.search(r'^\d+\s*[\.、]\s*', ln)]
    line_counter = Counter([ln for ln in all_content_lines if len(ln) >= 14])
    repeated_long_lines = {k: v for k, v in line_counter.items() if v >= 3}
    concrete_lines = sum(1 for ln in all_content_lines if CONCRETE_MARKER_RE.search(ln))
    total_lines = len(all_content_lines)
    concrete_ratio = (concrete_lines / total_lines) if total_lines else 0
    filler_hits = [ln for ln in all_content_lines if GENERIC_FILLER_RE.search(ln)]
    text_candidate = [
        m for m in content_slide_metrics
        if m['line_count'] >= rules['text_slide_line_min']
    ]
    weak_text_slides = [m for m in text_candidate if m['chars'] < rules['text_slide_min_chars']]
    weak_text_ratio = (len(weak_text_slides) / len(text_candidate)) if text_candidate else 0

    print(f'slides={slides}')
    print(f'charts={charts}')
    print(f'images={images}')
    print(f'tables={tables}')
    print(f'table_pages={table_pages}')
    print(f'table_page_ratio={table_ratio:.3f}')
    print(f'top_fonts={fonts.most_common(5)}')
    print(f'distinct_colors={sorted(distinct_colors)}')
    print(f'non_palette_colors={non_palette}')
    print(f'rounded_shapes={rounded_shapes}')
    print(f'theme={args.theme}')
    if chart_srgb:
        print(f'chart_srgb_colors={sorted(chart_srgb)}')
    if content_char_counts:
        print(f'avg_content_chars={avg_content_chars:.1f}')
        print(f'low_density_pages={low_density_count}/{len(content_char_counts)} '
              f'(threshold<{rules["low_density_chars"]})')
        print(f'concrete_line_ratio={concrete_ratio:.3f} ({concrete_lines}/{total_lines})')
    if text_candidate:
        print(f'text_slide_density={len(text_candidate)-len(weak_text_slides)}/{len(text_candidate)} '
              f'(min_chars={rules["text_slide_min_chars"]}, weak_ratio={weak_text_ratio:.3f})')
    if repeated_long_lines:
        top_rep = sorted(repeated_long_lines.items(), key=lambda kv: kv[1], reverse=True)[:3]
        print(f'repeated_long_lines_top={top_rep}')
    if placeholder_hits:
        print(f'placeholder_hits={placeholder_hits[:8]}')

    failed = False
    if not (rules['slide_min'] <= slides <= rules['slide_max']):
        print(f'FAIL: slide count out of range for {args.mode} ({rules["slide_min"]}-{rules["slide_max"]})')
        failed = True
    if charts < rules['chart_min']:
        print(f'FAIL: charts below minimum for {args.mode} ({charts} < {rules["chart_min"]})')
        failed = True
    if images < rules['image_min']:
        print(f'FAIL: images below minimum for {args.mode} ({images} < {rules["image_min"]})')
        failed = True
    if not (rules['table_min'] <= tables <= rules['table_max']):
        print(f'FAIL: table count out of range for {args.mode} ({tables} not in {rules["table_min"]}-{rules["table_max"]})')
        failed = True
    if table_ratio > args.max_table_page_ratio:
        print(f'FAIL: table-heavy ratio too high ({table_ratio:.3f} > {args.max_table_page_ratio})')
        failed = True
    if content_char_counts and avg_content_chars < rules['min_avg_content_chars']:
        print(f'FAIL: average content density too low ({avg_content_chars:.1f} < {rules["min_avg_content_chars"]})')
        failed = True
    if content_char_counts and low_density_ratio > rules['max_low_density_ratio']:
        print(f'FAIL: low-density page ratio too high ({low_density_ratio:.3f} > {rules["max_low_density_ratio"]})')
        failed = True
    if total_lines and concrete_ratio < rules['min_concrete_ratio']:
        print(f'FAIL: concrete evidence line ratio too low ({concrete_ratio:.3f} < {rules["min_concrete_ratio"]})')
        failed = True
    if text_candidate and weak_text_ratio > rules['max_weak_text_slide_ratio']:
        print(f'FAIL: text-slide density too low ({weak_text_ratio:.3f} > {rules["max_weak_text_slide_ratio"]}); '
              f'min chars per text slide is {rules["text_slide_min_chars"]}')
        failed = True
    if repeated_long_lines:
        rep_limit = max(2, int(len(content_char_counts) * 0.20))
        too_repeated = {k: v for k, v in repeated_long_lines.items() if v > rep_limit}
        if too_repeated:
            print(f'FAIL: repeated generic lines detected (>{rep_limit} slides): '
                  f'{list(too_repeated.items())[:3]}')
            failed = True
    if len(filler_hits) > max(2, int(len(content_char_counts) * 0.10)):
        print('FAIL: generic filler narrative too frequent; replace with source-derived, '
              f'concrete statements ({len(filler_hits)} hits)')
        failed = True
    if non_font:
        print(f'FAIL: non-standard fonts detected: {non_font}')
        failed = True
    if non_palette:
        print(f'FAIL: non-palette colors detected: {non_palette}')
        failed = True
    if args.template == 'light169' and rounded_shapes:
        print(f'FAIL: rounded rectangles detected ({rounded_shapes}); Huawei light template requires square-corner cards')
        failed = True
    if placeholder_hits:
        print('FAIL: visible template placeholder text detected; replace or delete all "单击此处添加..." / '
              f'"Click to add ..." residues: {placeholder_hits[:8]}')
        failed = True
    if args.theme == 'light':
        light_bad = sorted([c for c in distinct_colors if c in THEME_LIGHT_DISALLOWED])
        if light_bad:
            print(f'FAIL: light theme should not use dark background colors: {light_bad}')
            failed = True
    if args.theme == 'dark':
        missing_dark_tokens = sorted([c for c in THEME_DARK_REQUIRED if c not in distinct_colors])
        if missing_dark_tokens:
            print(f'FAIL: dark theme missing required palette tokens: {missing_dark_tokens}')
            failed = True
    if has_persona_module and images < 3:
        print(f'FAIL: persona module detected but image count too low ({images} < 3)')
        failed = True
    if has_ui_comparison_module and images < 5:
        print(f'FAIL: UI/competitor module detected but image count too low ({images} < 5)')
        failed = True
    if toc_double_prefix:
        print(f'FAIL: TOC contains duplicated numeric prefixes (e.g., "1. 1. ..."): {toc_double_prefix[:3]}')
        failed = True
    if args.template == 'light169':
        layout_names = [s.slide_layout.name for s in prs.slides]
        all_layout_names = set()
        master_text = []
        layout_text = []
        for m in prs.slide_masters:
            for sh in m.shapes:
                if getattr(sh, 'has_text_frame', False) and sh.text:
                    master_text.append(sh.text)
            for l in m.slide_layouts:
                all_layout_names.add(l.name)
                for sh in l.shapes:
                    if getattr(sh, 'has_text_frame', False) and sh.text:
                        layout_text.append(sh.text)
        master_blob = ' '.join(master_text).lower()
        layout_blob = ' '.join(layout_text).lower()

        required_layouts = {'探索', '1_Contents page', '1_Chinese text page', 'End page'}
        missing_layouts = sorted([n for n in required_layouts if n not in all_layout_names])
        if missing_layouts:
            print(f'FAIL: template light169 missing required layouts: {missing_layouts}')
            failed = True
        if 'security level' not in master_blob:
            print('FAIL: template light169 requires master footer text "Security Level:"')
            failed = True
        if 'huawei confidential' not in master_blob:
            print('FAIL: template light169 requires master footer text "Huawei Confidential"')
            failed = True
        if '目录' not in layout_blob:
            print('FAIL: template light169 requires TOC layout title "目录"')
            failed = True
        if 'thank you' not in layout_blob:
            print('FAIL: template light169 requires end layout text "Thank you."')
            failed = True
        if layout_names:
            blank_layouts = sum(1 for name in layout_names if name == 'Blank')
            if blank_layouts:
                print(f'FAIL: template light169 should not use "Blank" layout slides ({blank_layouts} found)')
                failed = True
            if layout_names[0] != '探索':
                print(f'FAIL: template light169 first slide should use layout "探索", got "{layout_names[0]}"')
                failed = True
            if layout_names[-1] != 'End page':
                print(f'FAIL: template light169 last slide should use layout "End page", got "{layout_names[-1]}"')
                failed = True
            if '1_Contents page' not in layout_names:
                print('FAIL: template light169 requires at least one "1_Contents page" slide')
                failed = True
        if template_non_chart:
            print(f'FAIL: template light169 chart colors out of palette: {template_non_chart}')
            failed = True
        if toc_manual_prefix:
            print('FAIL: template TOC should not contain manual numbering prefixes; '
                  f'remove "1./2./3." from lines: {toc_manual_prefix[:3]}')
            failed = True

    if failed:
        return 1

    print('PASS')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
