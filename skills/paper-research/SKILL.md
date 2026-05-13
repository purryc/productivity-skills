---
name: paper-research
description: Use when organizing HCI, CHI, UIST, CSCW, UX, multimodal, AI interaction, accessibility, or smart-device paper content into one-pagers, trend sections, survey reports, or conference-level research deliverables.
---

# Paper Research

This skill organizes academic paper content. It absorbs the former `paper-survey` and `hci-paper-insight` responsibilities.

For Slidev, PPTX, PDF, or DOCX output, always hand the organized content to `deliverable-director`.

It can organize output in Chinese, English, or Chinese + English full versions. Use `language_mode: zh | en | zh_en_versions` in the handoff. Keep original paper titles and official terms when useful; localize explanations, findings, and implications for the target language.

Full legacy rules are preserved in:

- `references/legacy-paper-survey.md`
- `references/legacy-hci-paper-insight.md`
- `references/paper-survey/report-structure.md`
- `assets/templates/PPT模板-浅色版16-9.pptx`

Read the relevant reference before drafting dense paper deliverables.

## Modes

### mode: one_pager

Use for a single-paper deep reading page.

Must include:

- original paper title and source
- red/clear viewpoint title when using Huawei white-gray-red
- research problem and motivation
- method or system/prototype description
- study design, participants/data, tasks, metrics when available
- key findings with evidence strength
- key figure/table/demo evidence
- technical mechanism or interaction mechanism
- limitation and boundary
- product/design implication

This mode inherits the former `hci-paper-insight` one-pager rules.

### mode: trend_section

Use for a chapter-level trend page across a cluster of papers.

Must include:

- trend thesis
- representative paper mapping with complete titles
- shared mechanism or taxonomy
- visual evidence, table, matrix, or small chart
- why the trend matters for design/product/system direction
- boundaries and missing evidence

### mode: survey_report

Use for multi-paper survey reports and conference-level 总分总 reports.

This merges former `survey` and `conference_report`.

Must include:

- opening synthesis
- trend clusters
- trend-section pages
- paper one-pagers inside each section
- final conference-level or corpus-level synthesis
- evidence index and source traceability

This mode inherits the former `paper-survey` batch clustering, chapter synthesis, paper one-pager, and high-density Huawei internal-report rules.

## Evidence Discipline

Every major claim must separate:

- what the paper directly proves
- what the authors infer
- what we infer for product/design

If extraction is thin, use NotebookLM/manual notes/local PDF extraction before drafting. Do not fill a paper page from abstract-only paraphrase.

## Defaults

- Default style: `huawei_white_gray_red`
- Default density: `L3`
- Use `L4` for internal memo, conference survey, or high-density paper deck
- Use imagegen only for layout master or supporting icons/visual mood; paper evidence and long text must remain editable in the final deliverable

## Handoff

Send this to `deliverable-director`:

```yaml
content_engine: paper-research
content_mode: one_pager | trend_section | survey_report
language_mode: zh | en | zh_en_versions
recommended_style_system: huawei_white_gray_red
recommended_density_level: L3 | L4
paper_set:
evidence_ledger:
page_or_section_map:
figure_plan:
source_index:
```
