# Format Specifications & Visual Object Rules

## Word Formatting (Consulting Style)

| Element | Spec |
|---------|------|
| Chinese font | Microsoft YaHei (微软雅黑) |
| English/Numbers font | Arial / Calibri |
| H1 | 18pt bold, Huawei Red |
| H2 | 14pt bold |
| Body | 11-12pt, 1.2-1.35x line spacing |

## Huawei Branding Visual Mode (Default)

Use Huawei Visual Identity Guidelines V2.0 as the default visual baseline.

- Corporate color: **Huawei Red `#C7000B`** (PMS 185C)
- Red is used as **accent/highlight only** (titles, key metrics, emphasis bars)
- Base palette is greyscale + white
- Do not use yellow/green/blue as report accent colors unless the user explicitly requests a themed scenario

### Color Tokens (Strict)

| Role | Hex | Usage |
|------|-----|-------|
| Accent red | `#C7000B` | H1 title, key metrics, emphasis bars |
| Optional red variant | `#CE0E2D` | Secondary emphasis if needed |
| Black text | `#000000` / `#231815` | Body / key labels |
| Dark gray | `#595757` | Secondary text, metadata |
| Mid gray | `#9FA0A0` | Axis/grid/supporting labels |
| Light gray | `#DCDDDD` | Borders/background separators |
| Card gray | `#F5F7FA` / `#EFF2F5` | Box backgrounds |
| White | `#FFFFFF` | Page background |

### Page Components

- **Key Takeaway Card**: 3-5 bullet points at chapter start, gray background highlight + left red accent bar
- **Evidence Box**: Quoted data/reviews/cases, light gray background (`#F5F7FA`)
- **Risk Box**: Red border, marks "risk / assumption / uncertainty"
- **Counter-Argument Block**: Gray border (no orange/blue highlight), marks opposing viewpoints
- **Cover Author Line**: `作者：` keep blank by default; fill only when user explicitly provides a name

### Figure/Table Formatting

- Figure caption: `图X：Title (time range / methodology)`
- Table caption: `表X：Title (comparison dimensions)`
- Source line below every figure/table: `Source: ...`
- Every image needs: Caption + Source + Purpose (what point it proves)

---

## Figure Plan Table Format

Use this as an internal planning template only.  
Do NOT output this table as a standalone chapter in the final report.

| # | Type | Chapter | Conclusion to Express | Required Data Fields | Data Source Candidates | Image Search Keywords |
|---|------|---------|----------------------|---------------------|----------------------|----------------------|
| Fig1 | Line chart | Ch.1 | ... | ... | ... | ... |
| Table1 | Table | Ch.1 | ... | ... | ... | — |
| ... | ... | ... | ... | ... | ... | ... |

---

## Chinese Font Rendering (CRITICAL — prevents □□□ boxes)

Charts and tables in Word often show □□□ instead of Chinese text. This happens when chart images are rendered without CJK font support.

### For python-docx generated charts (via matplotlib/plotly):

```python
# MUST set Chinese font BEFORE any chart rendering
import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'PingFang SC', 'Heiti SC', 'Arial Unicode MS']
matplotlib.rcParams['axes.unicode_minus'] = False  # Fix minus sign display

# For macOS environments where Microsoft YaHei may not exist:
# Fallback order: PingFang SC → Heiti SC → Arial Unicode MS → STHeiti
```

### For tables in python-docx:

```python
from docx.oxml.ns import qn

# Set font for every cell in every table
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.name = 'Microsoft YaHei'
                    run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
```

### For chart images (matplotlib → PNG → docx):

```python
import matplotlib.pyplot as plt

plt.style.use('default')
fig, ax = plt.subplots(figsize=(8, 5))
# ... plot data ...
# Huawei-brand strict color cycle (red + greyscale only)
ax.set_prop_cycle(color=['#C7000B', '#595757', '#9FA0A0', '#DCDDDD'])
# MUST set font for all text elements
ax.set_title('标题', fontproperties='Microsoft YaHei', fontsize=14)
ax.set_xlabel('X轴', fontproperties='Microsoft YaHei')
ax.set_ylabel('Y轴', fontproperties='Microsoft YaHei')
# For tick labels
for label in ax.get_xticklabels() + ax.get_yticklabels():
    label.set_fontproperties('Microsoft YaHei')

plt.savefig('chart.png', dpi=150, bbox_inches='tight')
```

**Verification**: After generating the docx, extract chart PNGs and verify Chinese text renders correctly. If □□□ appears, the font fallback chain failed — try the next font in the list.

---

## Image Embedding Rules

### Types of images in the report:

1. **Generated charts** (matplotlib/plotly → PNG → docx): Market trends, funnels, quadrants
2. **Architecture diagrams** (generated or captured): System architecture, data flow
3. **Product screenshots** (captured via browser): UI evidence for Ch.3/Ch.6
4. **Persona real photos** (when persona/user chapter exists): human-centered evidence
5. **Tables as images** (only if python-docx table rendering fails): Fallback option

### Embedding workflow:

```python
from docx.shared import Inches

# Add image to document
doc.add_picture('assets/fig1_market_trend.png', width=Inches(6.0))
# Add caption paragraph immediately after
caption = doc.add_paragraph('图1：AI语音输入市场规模趋势（2023-2028）')
caption.style = 'Caption'
source = doc.add_paragraph('Source: [S1] IDC报告 + 示意估算')
```

### Screenshot embedding (from browser capture):

```
Save location: assets/screenshots/
Naming: {product}_{page_type}_{date}.png
  e.g., typeless_pricing_20260302.png
Resolution: Minimum 1200px wide
```

### Brand imagery constraints (from Huawei VI)

- Prefer clear subject, simple background, and light/neutral tone
- Avoid dark/cold/cliche/computer-generated-looking visuals
- Avoid low-resolution, watermarked, or source-unknown images
- Natural colors in photos are acceptable; do not recolor natural objects unnaturally
- If persona chapter exists, include real-human photos (not icon-only substitutes)

### Image sizing in docx:

| Image Type | Width | Notes |
|-----------|-------|-------|
| Full-width chart | 6.0 inches | For line charts, area charts, architecture diagrams |
| Half-width comparison | 3.0 inches | Side-by-side screenshots |
| Table image | 5.5 inches | If native table fails |
| Logo/icon | 1.5 inches | Brand logos in competitor matrix |

---

## Chart Type Mapping Rules

| Analysis Scenario | Recommended Chart Type |
|-------------------|----------------------|
| Market trend | Line chart / Area chart |
| Share structure | Stacked bar chart |
| Competitor comparison | Capability matrix (heat-color) |
| User journey | Flow chart (horizontal 4-6 steps) |
| Technical architecture | Architecture diagram (edge/cloud/data flow) |
| Feedback insights | Word frequency Top10 table + sentiment cluster table |
| Multi-device strategy | Device matrix + scenario-capability map |
| Payment conversion | Funnel chart / step-by-step conversion table |
| Strategic quadrant | 2×2 quadrant chart |
| Evolution path | Phase Gantt chart / milestone timeline |

### Chart styling constraints

- Chart palette: red + greyscale only
- No rainbow palettes, no gradient-heavy fills, no neon colors
- Axis/grid lines should use light gray (`#DCDDDD` / `#9FA0A0`)
- Highlight only one primary series with Huawei Red

---

## Image Search Keyword Templates

| Asset Type | Keyword Template |
|-----------|-----------------|
| Logo | `{brand} official logo png transparent` |
| UI Screenshots | `{product} screenshots / press kit / media resources` |
| Scene Photos | `{scenario} high resolution photo` (prefer watermark-free, commercial-use) |
| Architecture | `{tech} architecture diagram` |

---

## Citation Rules

- Inline citations: `[S1]` `[S2]` at paragraph end
- Same source reuses same number
- Appendix I: Full Sources Index table (ID / Source Name / Link / Access Date / Citation Location)
- Appendix II: Methodology Notes (key metric definitions, calculation methods, time ranges, sample sources)
- Appendix III: Glossary (ASR, LLM, RAG, JTBD, NPS, LTV, CAC, TAM, SAM, SOM, etc.)

---

## Self-Check List (20 items — INTERNAL ONLY, do NOT include in the report)

**IMPORTANT**: The self-check is an internal validation step. Do NOT write self-check results into the Word document. Run this checklist silently before delivering the report. If any item fails, fix it before output.

### Structure Checks
- [ ] Parameter Summary output after cover page (with auto-inferred results)?
- [ ] Cover page `作者：` is blank (unless user explicitly asked to display author)?
- [ ] Competitors cover all three camps (Native Giants / Vertical Challengers / Open Source)?
- [ ] Market analysis covers dual markets (China + US/EU) or user-specified market?
- [ ] Output language matches user input language (or follows user override)?
- [ ] Every chapter has 5 elements: judgment / evidence / counter-argument / risk / recommendation?

### Content Depth Checks (NEW — most common failure point)
- [ ] **Total report body ≥ 25,000 Chinese characters?** (excluding tables/appendices)
- [ ] **Each chapter has ≥ 8 paragraphs of narrative prose?** (not counting bullets/headers)
- [ ] No single-sentence subsections? Every subsection has multi-paragraph analysis?
- [ ] Counter-arguments and risk warnings are present and substantive (not just "风险较低")?

### Visual Checks
- [ ] Visual objects ≥ 12?
- [ ] Visual types cover: trend / comparison matrix / flow / architecture / funnel / quadrant?
- [ ] All charts have title + methodology + Source?
- [ ] All chart images render Chinese text correctly (no □□□ boxes)?
- [ ] Report visual palette follows Huawei branding strict mode (red + greyscale + white)?
- [ ] No yellow/green/blue accent blocks in cards, headings, or chart primary series?
- [ ] If persona/user chapter exists, real-human photos are embedded?
- [ ] If product comparison chapter exists, UI screenshots are embedded?
- [ ] Any "示意数据" mistaken for real data? If so, marked "示意"?

### Chapter-Specific Checks
- [ ] Ch.0 answers "Why Now" with 4+ timing factors?
- [ ] Ch.4 reaches "replicable MVP" depth with tech stack names?
- [ ] Ch.4 includes Replication Roadmap (2/4/8 week milestones)?
- [ ] Ch.5 has unit economics model with LTV/CAC numbers?
- [ ] Ch.6 gives per-device strategy?
- [ ] Final Chapter directly answers all 5 strategic questions with reasoning?

### Citation & Appendix Checks
- [ ] All data citations marked [SX]?
- [ ] All 3 appendices (Sources / Methodology / Glossary) complete?

---

## Quality Assurance (QA) Methods

### Method 1: Text extraction (always available)
```python
# Check content depth programmatically
from docx import Document
doc = Document('output.docx')
total_text = ''.join(p.text for p in doc.paragraphs)
print(f'Total chars: {len(total_text)}')  # Must be ≥ 25,000
# Check per-chapter depth — see self-check script
```

### Method 2: Visual verification (when LibreOffice available)
```bash
python scripts/office/soffice.py --headless --convert-to pdf output.docx
pdftoppm -jpeg -r 150 output.pdf slide
# Inspect each page image for: font rendering, layout, image display
```

### Method 3: Font rendering check
```python
# Extract embedded chart images and visually verify Chinese text
import zipfile
with zipfile.ZipFile('output.docx') as z:
    for f in z.namelist():
        if f.startswith('word/media/'):
            z.extract(f, 'qa_check/')
# Open qa_check/word/media/*.png and verify no □□□ boxes
```

### Method 4: One-command QA (recommended for agents)
```bash
python3 /Users/hmi/.agents/skills/competitive-research/scripts/qa_report_docx.py /absolute/path/to/report.docx --brand-mode strict
```
- If you intentionally show an author name (user explicitly requested), append `--allow-author`.
- Validates: text depth, required headings, embedded image count, CJK font availability, and optional DOCX render check.
- Use this as the final gate before delivery.

### When LibreOffice/pdftoppm is NOT available:
- Use Method 1 (text extraction) for content depth verification
- Use Method 3 (image extraction) for font rendering check
- Ask the user to open the docx and visually confirm
