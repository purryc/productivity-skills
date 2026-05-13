---
name: deliverable-director
description: Use when creating, improving, redesigning, or typesetting PPT, Slidev, PDF, deck, presentation, design review, IXD specification, research deck, paper survey, competitive research, or patent PRB materials, especially when content feels thin or visual quality matters.
---

# PPT Layout Director

This skill is the **Presentation Quality Director**. It is the required quality gate before any real Slidev, PPTX, or PDF delivery.

Do not treat presentation work as decoration or file export. A good deck needs:

- a locked aesthetic system
- enough argument depth
- evidence-backed page logic
- a deterministic route to editable output

If the material is shallow, stop before rendering and build the missing evidence ledger.

## Required Quality Brief

Before generating Slidev, PPTX, or PDF, output and follow a `Quality Brief` with these fields:

```yaml
task_type: design_presentation | ixd_specification | paper_survey | competitive_research | patent_prb
style_system: apple_whiteboard | apple_blackboard | huawei_white_gray_red
density_level: L1 | L2 | L3 | L4
evidence_ledger:
  - claim:
    evidence:
    source:
    confidence:
    gap:
page_argument_map:
  - page:
    judgment:
    evidence_points:
    mechanism:
    implication_or_action:
render_route:
  imagegen:
  slidev:
  editable_pptx:
  pdf:
qa_gates:
  content_depth:
  visual_reconstruction:
  editable_text:
  ppt_wps_check:
```

## Three Aesthetic Systems

Only these three default visual systems are allowed. Do not invent a fourth house style unless the user explicitly provides a reference and asks for it.

### Apple 大白板

Use for design presentation, concept story, portfolio, product framing, or high-end editorial pages.

- white background
- large calm whitespace
- black and gray typography
- premium editorial grid
- sparse accent color only when it clarifies structure
- product/UI/photo evidence can be large and cinematic
- no generic colorful cards, heavy rounded grids, or decorative gradients

### Apple 大黑板

Use only when the user asks for black background, keynote, vision, demo story, or launch-style concept drama.

- black or near-black background
- strong contrast
- large statement areas
- keynote / concept presentation feeling
- few but precise visuals
- never use it as the default for dense research reports

### 华为白灰红

Use for paper survey, competitive research, Patent PRB, management memo, internal research, and high-density reading decks.

- white background
- light gray cards
- Huawei red accents
- Microsoft YaHei / PingFang SC style typography
- dense consulting-report structure
- native tables, diagrams, screenshots, and evidence blocks
- no decorative clutter, neon, gradients, or marketing illustration

For this user, `Patent PRB` is a content organization type, not a separate visual style. It defaults to `huawei_white_gray_red`.

## Task Types

### design_presentation

Design display, product story, concept proposal, demo narrative, portfolio page, or vision page.

Must include: design intent, target user/context, experience mechanism, evidence or rationale, and the design implication.

Default style: `apple_whiteboard`; use `apple_blackboard` only when requested.

### ixd_specification

Interaction specification, flow, state, component behavior, edge case, system response, or handoff material.

Must include: user goal, entry/exit conditions, interaction states, system behavior, error/edge cases, and implementation notes.

Default style: `apple_whiteboard` unless the user asks for Huawei report style.

### paper_survey

Batch paper survey, trend chapter, HCI one-pager, or research insight page.

Use `paper-survey` for batch clustering and chapter synthesis. Use `hci-paper-insight` for single-paper one-pagers and paper-specific evidence. Both must pass this director before real Slidev/PPT/PDF output.

Default style: `huawei_white_gray_red`.

### competitive_research

Competitive analysis, product teardown, product strategy report, market/technology/user/model comparison, or Huawei-style product analysis.

Use `huawei-competitive-research` as the main content engine. Treat `huawei-product-analyzer` as compatibility/product-deep-dive mode under this task type.

Default style: `huawei_white_gray_red`.

### patent_prb

Patent PRB, invention disclosure, patent review, novelty matrix, embodiment deck, prior-art comparison, or claim-angle material.

Use `patent-prb-writer` for PRB content structure: prior art, unsolved pain points, technical solution, architecture, embodiments, novelty, technical benefits, patent/business value, discoverability and avoidability.

Default style: `huawei_white_gray_red`.

## Density Levels

Default to `L3` unless the user clearly requests a different density.

| Level | Use | Minimum content standard |
| --- | --- | --- |
| `L1` | Keynote / big-visual page | one sharp statement, one visual idea, minimal text; only when the user explicitly wants keynote or large whitespace |
| `L2` | Normal presentation | page judgment, a few concrete points, one clear visual structure |
| `L3` | Default research/report deck | every page has judgment, evidence, mechanism explanation, and implication/action |
| `L4` | Internal memo / whitepaper / PRB deep dive | stronger evidence chain, denser tables/frameworks, explicit counterpoints, risks, and source confidence |

Never reduce a research, PRB, or competitive page to slogans or short labels merely to preserve whitespace. If the page becomes visually tight, improve hierarchy; do not delete reasoning.

## Anti-Thin Gate

Before layout or rendering, flag the output as too thin if any slide/page contains:

- only keywords, slogans, or short bullets
- generic claims without source, evidence, or mechanism
- persona labels without budget, trigger, substitute, confidence, or behavior evidence
- competitor lists without why users pay, switch, stay, or churn
- scenario names without pain, frequency, willingness to pay, and action loop
- charts without a decision implication
- many cards that could be rearranged without changing the argument
- source footers but no page-level reasoning
- PRB novelty points without prior-art contrast
- paper summaries that only paraphrase abstracts

If thin, do not render. Build or expand the evidence ledger first.

## Rendering Route

Default route for high-quality PPT/PDF generation:

1. `Quality Brief`
2. `imagegen layout master`
3. `Slidev editable reconstruction`
4. `editable PPTX`
5. `PDF` for sharing

Rules:

- Use imagegen for layout master, mood, visual hierarchy, product/UI/photo scenes, diagrams, short tags, and placeholder blocks.
- Do not ask imagegen to generate long body text. Long text must be reconstructed in Slidev and PPTX as real editable text.
- Rebuild the approved layout in Slidev with deterministic HTML/CSS.
- Use `pptx` or native PPTX generation for editable PPTX reconstruction, file editing, templates, object checks, and WPS/PowerPoint validation.
- Treat PDF as a share format, not the editable source of truth.
- Direct `pptx` generation is acceptable for batch/template/native-shape work, but it is not the preferred aesthetic generator when visual quality matters.

## Workflow

1. Identify `task_type`, `style_system`, `density_level`, audience, and output target.
2. Build the evidence ledger before layout.
3. Build the page argument map: each page needs a judgment, evidence points, mechanism, and implication/action.
4. Select the render route. Prefer imagegen + Slidev when visual quality matters.
5. Apply one of the three aesthetic systems.
6. Verify content depth before visual polish.
7. Export/check Slidev, editable PPTX, and PDF as requested.

## QA Standard

Before saying the deck is good:

- text extraction finds no placeholders or raw HTML leakage
- dense pages have no overflow or incoherent overlaps
- every research/PRB/competitive page meets its density level
- visuals match the selected aesthetic system
- Slidev screenshot is compared with the imagegen layout master when imagegen is used
- PPTX text, labels, tables, and major shapes remain editable
- WPS/PowerPoint object-level editability is checked when possible
- failed QA triggers one fix-and-verify loop

Report any QA rule that could not be executed instead of pretending it passed.
