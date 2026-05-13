---
name: deliverable-director
description: Use when creating, redesigning, planning, or exporting presentation/report deliverables across Slidev, PPTX, PDF, or DOCX, especially when aesthetic quality, content density, editable output, or Huawei/Apple style consistency matters.
---

# Deliverable Director

`deliverable-director` is the single orchestration and quality gate for polished deliverables. Use it before real Slidev, PPTX, PDF, or DOCX output.

It owns:

- aesthetic system selection
- content density level
- evidence and argument completeness
- imagegen-first layout planning
- output route selection
- language/localization route
- final QA gates

It does not replace content engines (`design-communication`, `paper-research`, `competitive-research`, `user-research-synthesis`, `patent-prb`) or file tools (`slidev`, `pptx`, `doc`, `pdf`).

## Quality Brief

Before generating files, produce and follow this brief:

```yaml
content_engine: design-communication | paper-research | competitive-research | user-research-synthesis | patent-prb
content_mode: design_proposal | ixd_specification | one_pager | trend_section | survey_report | strategy_whitepaper | product_deep_dive | comparison_matrix | persona_scenario_synthesis | journey_opportunity_map | research_report | prb
style_system: apple_whiteboard | apple_blackboard | huawei_white_gray_red
density_level: L1 | L2 | L3 | L4
language_mode: zh | en | zh_en_versions
output_targets: [slidev, pptx, pdf, docx]
evidence_ledger:
  - claim:
    evidence:
    source:
    confidence:
    gap:
page_or_section_map:
  - page_or_section:
    judgment:
    evidence_points:
    mechanism:
    implication_or_action:
diagram_plan:
  graph_type:
  flowchart_granularity:
  required_decision_nodes:
  branch_label_policy:
  state_objects:
  output_states:
  editable_connector_policy:
visual_asset_plan:
  persona_photos:
  scenario_photos:
  competitor_visuals:
  generated_visual_prompts:
  source_or_evidence_status:
render_route:
  imagegen:
  slidev:
  pptx:
  pdf:
  docx:
qa_gates:
  content_depth:
  visual_reconstruction:
  editable_text_or_objects:
  format_specific_check:
```

Interpret `ppt` as `.pptx` and `word` as `.docx`.

## Language Modes

All content engines can output in Chinese, English, or two complete localized versions.

| Mode | Meaning | Output rule |
| --- | --- | --- |
| `zh` | Chinese deliverable | Use Chinese body text by default. Keep product names, paper titles, model names, and official terms in original language when needed. |
| `en` | English deliverable | Use English body text and English headings. Keep Chinese source quotes only when evidence requires it, with concise translation. |
| `zh_en_versions` | Chinese + English versions | Produce two full deliverable sets with the same structure, evidence ledger, style system, and density target. Do not mix both languages on one page unless the user explicitly asks for bilingual-on-page layout. |

If the user does not specify language, infer from the user's request language. For this user, default to `zh` unless English output is explicitly requested.

For `zh_en_versions`, duplicate every requested output target:

- Slidev: `slides_CN.md` and `slides_EN.md`
- PPTX: `*_CN.pptx` and `*_EN.pptx`
- PDF: `*_CN.pdf` and `*_EN.pdf`
- DOCX: `*_CN.docx` and `*_EN.docx`

The two versions should share the same argument structure and evidence. Translate/adapt wording for readability rather than mechanically mirroring line breaks. If one language overflows a slide or table, adjust layout while preserving the same information hierarchy.

## Style Systems

Only these three default style systems are allowed.

### apple_whiteboard

Use for design proposals, design concepts, product stories, portfolios, and premium editorial pages.

- white background
- large calm whitespace
- black and gray typography
- high-end editorial grid
- sparse accent color only when it clarifies structure
- large product/UI/photo evidence when useful

### apple_blackboard

Use only when the user asks for black background, keynote, vision, launch, or demo-story drama.

- black or near-black background
- strong contrast
- large statement areas
- few but precise visuals
- never default for dense research or PRB reports

### huawei_white_gray_red

Use for paper research, competitive research, user research, scenario synthesis, Patent PRB, management memo, internal research, and high-density reading decks.

This style pack lives in:

- Reference: `references/huawei-white-gray-red.md`
- Template: `assets/huawei/templates/PPT模板-浅色版16-9.pptx`
- QA script: `scripts/qa_huawei_ppt.py`

Read the reference whenever the output uses Huawei white-gray-red. Preserve its template lock, Microsoft YaHei font, Huawei red/gray palette, light-gray card system, footer/TOC rules, citation rules, density gates, and automated QA.

## Density Levels

Default to `L3` unless the user clearly requests another level.

| Level | Use | Minimum standard |
| --- | --- | --- |
| `L1` | keynote / big visual | one sharp statement and one visual idea; only when explicitly requested |
| `L2` | normal presentation | clear page judgment, a few concrete points, one visual structure |
| `L3` | default research/report | judgment, evidence, mechanism explanation, implication/action on every page |
| `L4` | internal memo / whitepaper / PRB deep dive | denser evidence chain, tables/frameworks, counterpoints, risks, source confidence |

If content has only keywords, slogans, short bullets, or unsourced judgments, do not render. Expand the evidence ledger first.

## Adaptive Layout Archetypes

Use these archetypes as flexible layout patterns. Do not hard-code a fixed number of columns, cards, personas, competitors, or scenarios from any reference deck.

| Archetype | Use | Rule |
| --- | --- | --- |
| `entity_landscape_cards` | Competitors, persona groups, scenario groups, market actors | Card count follows the input entities; each card needs name, positioning, value or behavior, pain/gap, evidence/confidence, and implication. |
| `entity_detail_compare` | Focused comparison across key competitors, users, or scenarios | Use for a small set of important entities that need deeper text, screenshots, or generated visual evidence. |
| `persona_panorama` | Multiple persona or segment overview | Use horizontal or grid rhythm based on count; do not invent demographic fiction to make cards symmetrical. |
| `scenario_story_cards` | Usage scenes, desk/home/team contexts, AI-generated scenario visuals | Each card combines a representative image, current behavior, friction, product intervention, input signals, and output/value. |
| `journey_opportunity_map` | Cross-stage journey, workflow, or opportunity analysis | Show stages, user goals, touchpoints, breaks, evidence, opportunity, and action. |

Layout selection by entity count:

- `1-2` entities: large visual + deep explanation.
- `3-4` entities: larger parallel cards with fuller body text.
- `5-8` entities: compact landscape cards with a consistent field set.
- `8+` entities: grouped pages or a matrix; do not squeeze everything into one unreadable page.

For user/persona/scenario pages, generated visuals are representative communication assets, not research evidence. Mark them as `[GENERATED_VISUAL]` and keep evidence/confidence in editable text.

## Output Routes

### Slidev / PPTX / PDF

Default high-quality route:

1. `Quality Brief`
2. `imagegen layout master`
3. `Slidev editable reconstruction`
4. `editable PPTX`
5. `PDF` for sharing

Rules:

- Use imagegen for layout, mood, visual hierarchy, product/UI/photo scenes, short labels, and placeholder blocks.
- Do not rely on imagegen for long body text.
- For persona and scenario deliverables, imagegen may create photo-real persona, workspace, household, team, or product-context visuals. These images must not contain long body text or fake quotes, and must be rebuilt around editable text fields in Slidev/PPTX.
- For competitor facts, prefer real UI screenshots, official product images, or source-traceable visuals. Use generated visuals only for conceptual or representative scenes.
- Rebuild titles, body text, tables, labels, timelines, and mechanisms in Slidev/PPTX as editable text or objects.
- Treat PDF as a share format, not the editable source.
- Use a readable PPT typography floor: slide titles are 24pt/px, section or card headings are 12pt/px, and body text, table cells, chart labels, flowchart nodes, captions, and footers must not be below 9pt/px. If content does not fit, reduce wording, split structure, or adjust layout; do not solve it by shrinking below the floor.
- For PRB, patent, mechanism, process, and decision flow pages, preserve the graph semantics from the source/spec/Mermaid rather than forcing a fixed layout template. Keep decision nodes, branch labels, fallback/default paths, named state objects, and output states. Render connectors as orthogonal 90-degree horizontal/vertical segments that connect to node-edge center ports. Do not use node-center-to-node-center diagonal lines, curved auto-routing, lines that visibly pass through nodes, or rasterized flowcharts when editable PPTX is required.
- For PRB embodiment pages, do not simplify a detailed Mermaid flow into a shallow decorative process. Mechanism-grade diagrams should usually contain 10-18 meaningful nodes, 2-4 decision nodes when branching exists, concrete branch labels, internal state/data binding, and concrete output states. If space is tight, split into multiple editable pages instead of collapsing the logic.

### DOCX / PDF

Use this route for Word/report outputs:

1. `Quality Brief`
2. structured report outline
3. DOCX generation with real headings, paragraphs, tables, figures
4. DOCX/PDF visual QA

Use the `doc` skill for DOCX file operations and visual checks.

## Content Engines

- `design-communication`: design proposal and IXD specification content structure.
- `paper-research`: paper one-pager, trend section, and survey report content structure.
- `competitive-research`: strategy whitepaper, product deep dive, and comparison matrix content structure.
- `user-research-synthesis`: persona/scenario synthesis, journey opportunity maps, and research reports.
- `patent-prb`: PRB prior art, novelty, embodiment, and claim-angle content structure.

Content engines organize substance and can draft in `zh`, `en`, or `zh_en_versions`. `deliverable-director` controls how that substance becomes polished localized deliverables.

## QA Standard

Before delivery:

- no placeholders or raw HTML leakage
- density level is met
- language mode is satisfied; bilingual mode has separate CN and EN versions unless the user requested mixed bilingual pages
- visuals match the selected style system
- imagegen master and Slidev screenshot are compared when imagegen is used
- persona/scenario generated images are labeled as representative generated visuals and do not replace evidence
- PPTX text/shapes/tables remain editable
- DOCX headings/tables/figures render correctly
- PDF exists and visually matches the intended source
- Huawei output runs `scripts/qa_huawei_ppt.py` when producing PPTX
- WPS/PowerPoint object-level editability is checked when possible
- PPT/Slidev text passes the readability floor: title 24, section heading 12, body/table/chart/footer at least 9.
- Process or patent flowcharts use orthogonal editable connectors, with arrowheads only on the final segment and labels placed on horizontal/vertical segments with enough contrast.
- PRB embodiment flowcharts pass mechanism detail QA: enough nodes, explicit decision conditions, named state/data objects, default/fallback branch when relevant, concrete output states, and a visible link to technical effect or claim angle.

Report any QA gate that could not be executed.
