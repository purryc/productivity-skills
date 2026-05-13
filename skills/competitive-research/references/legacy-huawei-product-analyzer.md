---
name: huawei-product-analyzer
description: "Generate Huawei-style deep competitive product analysis reports as Word documents. Use when: (1) analyzing a product's strategy, technology, and business model, (2) creating competitive insight reports with charts/tables/architecture diagrams, (3) user mentions 'competitive analysis', 'product analysis report', 'Huawei product analyzer', or '华为竞品洞察报告'. Outputs a structured Word report (8 chapters + appendices) with 12+ visual objects, three-camp competitor framework, and dual-market analysis."
---

# Huawei Product Analyzer

Generate consulting-grade competitive product analysis reports in Word format, from the perspective of Product Strategist + AI Architect + Investment Analyst + HCI Designer.

## Compatibility Route

This skill is now a compatibility entry for product-deep-dive competitive research. When the user asks for `huawei-product-analyzer`, `华为竞品洞察报告`, product analysis report, or deep product teardown, route the work as:

`huawei-product-analyzer trigger -> huawei-competitive-research product-deep-dive mode -> deliverable-director Quality Brief -> requested output`

Keep the chapter depth rules, three-camp competitor framework, dual-market analysis, data collection protocol, and 25k-character deep-report standard below. Do not drop these points. The merge only changes ownership: competitive research owns the research workflow; `deliverable-director` owns Slidev/PPT/PDF style, density, imagegen-first layout planning, and output QA.

If the user explicitly requests the legacy Word report, still produce the Word-ready structure. If the user requests Slidev, PPTX, or PDF, do not render directly from this skill; first use `deliverable-director`.

## Quick Start

User only needs to provide one thing: **the target product name**.

```
目标产品：{产品名}              ← REQUIRED (only required field)
对比竞品：{竞品1/竞品2/竞品3}    ← Optional: auto-inferred via three-camp framework
目标市场：{地区/行业}            ← Optional: defaults to China + US/EU dual-market
重点场景：{会议/写作/编程/…}     ← Optional: auto-inferred from product capabilities
输出语言：{中文/English}         ← Optional: matches user's input language
```

## Auto-Inference Rules

When optional fields are omitted, apply these rules strictly:

### Competitors → Three-Camp Framework

| Camp | Definition | Analysis Focus |
|------|-----------|----------------|
| **Native Giants** | Platform players with OS-level access (Apple, Google, Microsoft) | Structural advantage (distribution + free + permissions) vs weakness (shallow semantics, slow iteration) |
| **Vertical Challengers** | Focused startups/indie products | Direct competition: features, pricing, free tier, UX, switching cost |
| **Open Source & Geeks** | OSS, API-DIY, community-driven | Replicability, privacy advantage, experience ceiling |

Select 1-2 representatives per camp. Analyze cross-camp migration paths and predict which camp wins.

### Market → Dual-Market Analysis

| Market | Key Dimensions |
|--------|---------------|
| **China** | Scale, regulation (Data Security Law), local ecosystem (WeChat/HarmonyOS), pricing sensitivity |
| **US/EU** | ARPU, GDPR/CCPA, subscription maturity, open-source influence, enterprise vs consumer |

Output: positioning, pricing, compliance, and growth strategy differences across both markets.

### Scenarios → Auto-detect 3-5 high-frequency scenarios ranked by: usage frequency > monetization strength > differentiation > growth potential.

### Language → Chinese input produces Chinese report; English input produces English report. User override takes precedence.

## Data Collection Protocol (Execute BEFORE writing any chapter)

### Three-Level Escalation Strategy

Always attempt data sources in this order. Escalate when the previous level fails or returns insufficient data.

**Level 1 — Web Search** (fastest, try first)
```
Tool: WebSearch
Use for: market reports, news articles, funding data, industry analysis
Query patterns:
  - "{product} market size TAM 2025"
  - "{product} vs {competitor} comparison"
  - "{product} pricing plans"
  - "{product} user reviews reddit"
  - "{product} architecture tech stack"
```

**Level 2 — Web Fetch** (for specific pages)
```
Tool: WebFetch
Use for: product pages, blog posts, documentation, static content
When to escalate to Level 3: page returns empty/partial content, SPA rendering required
```

**Level 3 — Browser Automation** (for dynamic/visual content)
```
Tools: Browser MCP (Claude_in_Chrome / chrome-devtools-mcp / similar)
Use for:
  - Product UI screenshots → Ch.3 capability analysis, Ch.6 multi-device
  - Dynamic pricing pages (JS-rendered) → Ch.5 business model
  - App Store / Google Play reviews (scroll-to-load) → Ch.5 feedback
  - Network request monitoring → Ch.4 reverse engineering (API endpoints, model calls)
  - Competitor dashboards / onboarding flows → Ch.2 positioning
Workflow:
  1. Navigate to target URL
  2. Wait for full render
  3. Screenshot (for visual evidence in report)
  4. Extract text via get_page_text or read_page
  5. Save screenshots to assets/ for report embedding
```

### Local Document Integration

If the user provides local files via `@file` references or in the conversation:
- **Priority**: Local data > Web data > Model knowledge (local data always takes precedence)
- **Scan first**: Before any web search, check if the user provided relevant local docs
- **Cross-reference**: Use local data as ground truth, web data to fill gaps
- Supported formats: `.md`, `.pdf`, `.docx`, `.txt`, `.csv`, `.xlsx`

### Data Source Tagging

Every piece of data in the report must be tagged with its source type:
- `[S1]` `[S2]` ... — Web sources (full index in Appendix I)
- `[LOCAL]` — User-provided local documents
- `[MODEL]` — Model training knowledge (mark as `「基于模型知识，待核验」`)
- `[BROWSER]` — Captured via browser tools (include screenshot reference)
- `[示意]` — Illustrative/estimated data (mark as `「示意，需替换为真实口径」`)

### Minimum Data Collection Targets

Before writing the report, collect at least:
- [ ] Product official page content (features, pricing)
- [ ] 2-3 competitor pages for comparison
- [ ] 1+ market/industry report or article
- [ ] User reviews or feedback (10+ data points)
- [ ] 3+ UI screenshots (product + key competitors)
- [ ] Pricing/plans page data

If any target cannot be met, note it explicitly in the Parameter Summary as a data gap.

---

## Report Structure

Output a Word-ready report in this exact sequence:

```
1. Cover page (title / version / date / author[blank by default])
2. Parameter Summary (all variables used, including auto-inferred ones)
3. Table of Contents
4. Chapter 0 through Chapter 6 + Final Chapter
5. Appendix I: Sources Index
6. Appendix II: Methodology Notes
7. Appendix III: Glossary
```

**NOTE**: Self-check is an internal validation step — do NOT include self-check results in the report. Run the 20-item checklist silently before delivery. See [references/format-and-visuals.md](references/format-and-visuals.md) for the full checklist and QA methods.

### Chapter Overview

| Chapter | Title | Required Visuals |
|---------|-------|-----------------|
| Ch.0 | Why This Product (first principles, timing, false-demand test) | — |
| Ch.1 | Market Landscape (lifecycle, TAM/SAM/SOM, value chain, three-camp competition) | Fig1: market trend line chart, Table1: value chain |
| Ch.2 | Positioning & Strategy (positioning, three-camp matrix, JTBD, moat analysis) | Table2: competitor matrix, Fig2: JTBD journey |
| Ch.3 | Capability Architecture (feature layers, user journey, growth flywheel) | Fig3: architecture layers, Fig4: user flow |
| Ch.4 | Reverse Engineering to Rebuild (architecture, data pipeline, latency, cost, replication roadmap) | Fig5: cloud-edge architecture, Fig6: data flow timing, Table3: tech alternatives |
| Ch.5 | Feedback & Business (reviews, pricing, unit economics, substitution risk) | Table4: review keywords, Fig7: conversion funnel, Fig8: market quadrant |
| Ch.6 | Multi-Device Ecosystem (input modes, scenarios, distributed design, 3-phase evolution) | Table5: device-scenario matrix, Fig9: cross-device flow |
| Final | Strategic Verdict (5 questions answered, scorecard, reconstruction roadmap) | Table6: scorecard |

**Full chapter details**: Read [references/report-structure.md](references/report-structure.md)

### Every Chapter Must Include (5 Elements × Depth)

Each chapter must contain ALL 5 elements, and each element must be **substantive multi-paragraph prose** — not just a single sentence:

| Element | Minimum Requirement | Bad Example | Good Approach |
|---------|-------------------|-------------|---------------|
| **Core Judgment** | 2-3 sentences with specific scoring/grading | "机会等级B+" (too terse) | State the judgment, explain WHY this grade, what would change it |
| **Evidence & Logic** | 3-5 paragraphs with specific data points, comparisons, quotes | "官网强调4x faster" (one line) | Analyze multiple data sources, compare with competitors, show reasoning chain |
| **Counter-Argument** | 1-2 paragraphs of genuine opposing analysis | Often entirely missing | "However, [opponent view] because [evidence]. This matters because..." |
| **Risk Warning** | 1-2 paragraphs with specific risk scenarios | Often entirely missing | Name the risk, probability, impact, and mitigation |
| **Actionable Recommendation** | 2-3 specific, prioritized actions | "提升B端粘性" (vague) | "Step 1: [specific action] within [timeframe] targeting [metric]" |

### Content Depth Requirements (CRITICAL)

**The #1 failure mode is thin content.** Each chapter must contain substantive analytical prose, not bullet-point summaries.

| Chapter | Minimum Characters (Chinese) | Minimum Paragraphs | Depth Markers |
|---------|------------------------------|--------------------|----|
| Ch.0 | 2,000 | 8+ | Must include: timing analysis with 4+ factors, false-demand test with specific metrics |
| Ch.1 | 3,000 | 12+ | Must include: TAM/SAM/SOM with calculation logic, value chain with % estimates, three-camp analysis with 2+ paragraphs per camp |
| Ch.2 | 3,000 | 12+ | Must include: positioning evolution (past→present→future), JTBD with full context (who/what/when/why), moat analysis with strength ratings per type |
| Ch.3 | 2,500 | 10+ | Must include: 4-layer feature breakdown with examples, complete user journey with conversion assumptions, flywheel with startup conditions |
| Ch.4 | 3,500 | 14+ | Must include: tech stack with specific tool/framework names, per-stage latency breakdown, cost model with $/call estimates, replication roadmap with weekly milestones |
| Ch.5 | 2,500 | 10+ | Must include: 10+ review keywords with representative quotes, pricing tier analysis, LTV/CAC calculation with numbers, substitution risk with probability |
| Ch.6 | 2,000 | 8+ | Must include: per-device input strategy analysis, 3+ scenario deep-dives, three-phase evolution with transition triggers |
| Final | 2,000 | 8+ | Must directly answer all 5 questions with reasoning, not just scores |
| **Total** | **≥ 25,000** | **≥ 80+** | — |

**Writing Style for Depth:**
- Each subsection (e.g., 1.1, 1.2) should have 2-4 paragraphs of narrative analysis BEFORE any bullet list
- Bullet lists supplement prose, they do NOT replace it
- Every claim needs either a data point, a comparison, or a logical derivation
- "分析" means multi-step reasoning, not restating the obvious
- Avoid: single-sentence sections, header-only subsections, judgment without evidence

## Visual Objects Rules

Minimum **12 visual objects** across the report. Read [references/format-and-visuals.md](references/format-and-visuals.md) for:
- **Huawei Branding Strict Mode** (default: `#C7000B` + greyscale/white, red as accent only)
- **Chinese font rendering fix** (CRITICAL — prevents □□□ boxes in charts/tables; must set CJK font before any chart generation)
- **Image embedding workflow** (matplotlib→PNG→docx, browser screenshots, sizing specs)
- **Persona + UI evidence rule** (if user/persona chapter exists, include real-human persona photos; if product comparison exists, include UI screenshots)
- Internal figure planning format (for agent planning only, do not output as a standalone chapter)
- Chart type mapping (trend→line, share→stacked bar, comparison→matrix, journey→flow, etc.)
- Word formatting spec (fonts, heading sizes, Key Takeaway / Evidence Box / Risk Box / Counter-Argument block)
- Image search keyword templates
- QA methods (text extraction, visual verification, font rendering check)
- Internal self-check list (20 items — NOT included in report output)

## Key Rules

- **Data collection protocol is mandatory** — execute the three-level collection strategy before writing any chapter
- Cover page `author` must be left blank by default (`作者：` with no name). Only fill when user explicitly provides an author name.
- All external data must have `Source` attribution with type tag (`[S1]`/`[LOCAL]`/`[MODEL]`/`[BROWSER]`/`[示意]`); if unverifiable, mark `「待核验」`
- Missing real data: use `示例数据（示意）` with Source marked `「示意，需替换为真实口径」`
- Browser-captured screenshots saved to `assets/` should be referenced directly in relevant chapter paragraphs/figure captions
- Citations: mark `[S1]` `[S2]` inline; full index in Appendix I
- Style: restrained, structured, conclusion-first; no empty talk; all judgments must be logic-derived
- Visual style default: Huawei VI strict (no yellow/green/blue accent colors unless user explicitly asks for themed exception)
- Ch.4 must output a **Replication Roadmap** (MVP milestones at 2/4/8 weeks, team config, difficulty rating 1-5)
- Final Chapter must directly answer: (1) Good product? (2) Good business? (3) Where's the moat? (4) Alive in 3 years? (5) How would you rebuild it?

## Dependencies

**Important (multi-agent portability):**
- Agents do **not** auto-install dependencies by default.
- On a new machine/agent runtime, run bootstrap once before first use:
```bash
bash /Users/hmi/.agents/skills/competitive-research/scripts/bootstrap_env.sh
```

**Document generation:**
- Works with the `doc` skill for Word document generation
```bash
uv pip install -r /Users/hmi/.agents/skills/competitive-research/requirements.txt
```

**Rendering verification:**
```bash
brew install libreoffice poppler  # macOS
```

**Browser automation (for Level 3 data collection):**
- Requires one of: `Claude_in_Chrome` MCP / `chrome-devtools-mcp` / equivalent browser MCP
- If no browser MCP available, skill degrades gracefully to Level 1+2 only (web search + fetch)
- Screenshots and dynamic page content will be marked as data gaps in the report

### Font Strategy (CJK-safe)

- You cannot "embed font binaries" by only writing a reference in `SKILL.md`; the font file must exist on the OS.
- Preferred place for portable font assets:
  - `/Users/hmi/.agents/skills/competitive-research/assets/fonts/`
- Bootstrap script will detect available fonts. If preferred fonts are missing, it falls back in this order:
  - `Microsoft YaHei` / `微软雅黑`
  - `PingFang SC`
  - `Noto Sans CJK SC`
  - `SimHei`
- If none of the above exists, QA fails with `no CJK font found`.

### Where to Put Dependencies

- Python deps: `/Users/hmi/.agents/skills/competitive-research/requirements.txt`
- Setup script: `/Users/hmi/.agents/skills/competitive-research/scripts/bootstrap_env.sh`
- Optional local fonts: `/Users/hmi/.agents/skills/competitive-research/assets/fonts/`

## Agent Execution Contract (for reliable multi-agent use)

To avoid common failures (thin prose, missing images, broken QA), follow this exact sequence:

1. **Collect data first, write later**
   - Finish the minimum data targets before writing chapter text.
   - If a source is blocked, record it in Parameter Summary as a data gap and continue.
2. **Write chapter-by-chapter with depth gate**
   - For each chapter, complete all five elements (judgment/evidence/counter/risk/action).
   - Do not move to next chapter if the current chapter is still bullet-only.
3. **Generate charts/screenshots before final assembly**
   - Create visual assets and verify paths exist.
   - Embed all figures in DOCX with caption + source + purpose.
4. **Run QA script before delivery**
   - Command:
   ```bash
   python3 /Users/hmi/.agents/skills/competitive-research/scripts/qa_report_docx.py /absolute/path/to/report.docx --brand-mode strict
   ```
   - If user explicitly requests displaying an author name, add `--allow-author`.
   - Required pass conditions:
     - `chars >= 25000`
     - `media_count >= 12`
     - required headings complete
     - CJK font detected
     - brand color check passed (strict mode by default)
     - cover author field is blank (unless user explicitly requested author name)
5. **Never include self-check section in report output**
   - Self-check is internal only.

## Standard Output Paths

- Final report: `output/doc/{目标产品}_华为竞品洞察报告.docx`
- Render QA images: `tmp/docs/qa_render/`
- Captured screenshots: `tmp/docs/` or `assets/screenshots/`

## Failure Recovery Rules

- **No CJK font found**: install/add a Chinese font, or switch to available fallback (PingFang SC / Microsoft YaHei / SimHei) before chart rendering.
- **No `soffice` / `pdftoppm`**: install LibreOffice + Poppler, otherwise run text/image QA and clearly flag visual QA as partial.
- **Text depth fails (<25k chars)**: add chapter-level deep-dive paragraphs, not a generic appendix dump.
- **Images missing**: fail the run and regenerate with validated image paths.
