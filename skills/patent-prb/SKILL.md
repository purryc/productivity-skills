---
name: patent-prb
description: Use when organizing patent PRB, invention disclosure, patent review, novelty, prior art, embodiments, claims, technical benefits, discoverability, avoidability, or patentable mechanism materials.
---

# Patent PRB

This skill organizes patent PRB content. It absorbs the former `patent-prb-writer` responsibilities.

For Slidev, PPTX, PDF, or DOCX output, always hand the organized content to `deliverable-director`.

It can organize output in Chinese, English, or Chinese + English full versions. Use `language_mode: zh | en | zh_en_versions` in the handoff. Keep claim-critical technical terms stable across languages; avoid changing claim scope during translation.

Full legacy rules are preserved in:

- `references/legacy-patent-prb-writer.md`
- `references/patent-prb-writer/prb-structure.md`
- `references/patent-prb-writer/evidence-extraction.md`
- `references/patent-prb-writer/prior-art-search.md`
- `references/patent-prb-writer/layout-consistency.md`
- `references/patent-prb-writer/slidev-layout.md`
- `references/patent-prb-writer/quality-check.md`
- `assets/prb-document-template.md`
- `assets/prb-slidev-template.md`

Read the legacy reference before drafting PRB deliverables.

## Core Structure

Default PRB spine:

1. Cover / metadata
2. Background or technical field
3. Product prior art
4. Academic/HCI prior art
5. Patent prior art
6. Unsolved pain points and opportunities
7. Technical demo or prototype evidence
8. Patent solution overview
9. System architecture
10. Embodiments, one mechanism per slide/section
11. Novelty points
12. Technical benefits
13. Patent/business value
14. Discoverability and avoidability
15. Sources / appendix

Do not collapse product, academic, and patent prior art into one vague related-work section unless the invention is extremely small.

## Evidence Tags

Every claim should carry a source tag:

- `[VIDEO]`
- `[CODE]`
- `[PRD]`
- `[SPEC]`
- `[WEB]`
- `[PATENT]`
- `[INFERRED]`

Separate current implementation from future protectable embodiment.

## Mechanism Rules

- Recast user-visible features into technical mechanisms.
- For each embodiment, state: limitation -> trigger/input -> system decision -> operation flow -> output/result -> variant -> evidence.
- Novelty needs prior-art contrast.
- Do not overstate legal validity or patentability.

## Flowchart Detail Standard

PRB flowcharts must be mechanism-grade, not presentation-grade. Do not reduce an embodiment to `input -> processing -> output` unless the invention is trivial.

For each core embodiment flowchart:

- Target 10-18 meaningful nodes for a single mechanism page.
- Include 2-4 decision nodes when the mechanism has branching logic.
- Label decision edges with concrete trigger words, thresholds, examples, or user/system conditions.
- Show the chain from trigger/input -> semantic or state judgment -> mode selection -> state/data binding -> operation execution -> output/result -> technical benefit.
- Name real state or data objects when known, such as `annotationIds`, `task item`, `overlay group`, `source document`, `selection set`, `context window`, `voice command`, or `model result`.
- Include the default/fallback branch and explain the reason when patent-relevant, such as avoiding accidental merge, reducing ambiguity, preserving user intent, or keeping objects independently editable.
- End each branch in a concrete system state or output, not a vague label like "完成处理".
- If a flowchart has fewer than 8 nodes, no decision node, or unlabeled branches, stop and expand it unless the page is only a high-level architecture overview.

Use this granularity as the reference pattern:

```mermaid
flowchart TD
  A["收到一个或多个输入对象"] --> B["收到 prompt / voice / UI command"]
  B --> C{"命令是否包含分离语义?"}

  C -->|是：分别 / 各自 / 每个 / 逐个| D["进入 per-object 模式"]
  D --> E["为每个对象生成独立 task item"]
  E --> F["每个 task item 只绑定自己的 objectIds"]
  F --> G["输出多个独立结果或 overlay"]

  C -->|否| H{"operation 是否天然集合型?"}
  H -->|是：排列 / 混排 / 汇总 / 表格 / 参考生成| I["进入 group-object 模式"]
  I --> J["多个对象合并为一个 task item"]
  J --> K["task item 绑定多个 objectIds"]
  K --> L["输出一个 overlay group 或结构化结果"]

  H -->|否：扩写 / 改写 / 翻译 / 替换| M{"对象数量是否 > 1?"}
  M -->|是| N["默认按 per-object 处理"]
  N --> O["避免多个对象被误合并为一个结果"]
  M -->|否| P["普通单对象任务"]
```

For patent pages, the diagram should expose claimable mechanics: input signal, discriminating condition, system decision, internal binding, output form, and technical effect.

## Defaults

- Default style: `huawei_white_gray_red`
- Default density: `L3`
- Use `L4` for deep PRB, internal review, strong prior-art search, or claim-angle analysis
- Use Mermaid for architecture, state machine, and embodiment flows where useful; embodiment flows must follow the Flowchart Detail Standard above
- Use imagegen only for layout/mood frames; PRB evidence and claims must remain editable and source-tagged

## Handoff

Send this to `deliverable-director`:

```yaml
content_engine: patent-prb
content_mode: prb
language_mode: zh | en | zh_en_versions
recommended_style_system: huawei_white_gray_red
recommended_density_level: L3 | L4
evidence_map:
prior_art_matrix:
novelty_points:
embodiments:
page_or_section_map:
source_index:
diagram_plan:
  flowchart_granularity: mechanism_detailed
  target_node_count:
  decision_points:
  branch_labels:
  state_objects:
  output_states:
  technical_benefit:
```
