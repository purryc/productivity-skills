# Slidev Layout Workflow

## Principle

Use image generation for visual direction, not final textual content. Use Slidev for deterministic rendering and Mermaid for diagrams.

Layout consistency comes from `references/layout-consistency.md`: use a single token system and slide archetype library before adding content.

## Layout-First Sequence

1. Extract a layout inventory from the reference deck: slide archetypes, margins, heading positions, footer behavior, red accent placement, table density, image frame ratios, diagram scale.
2. Lock design tokens in Slidev CSS before content writing.
3. Create a blank visual layout reference with `imagegen` only if the deck needs a new visual direction.
4. Leave text blocks empty or labeled with simple placeholders such as `TITLE`, `TEXT`, `FLOWCHART`, `EVIDENCE IMAGE`.
5. Convert that layout into Slidev using HTML/CSS grids and stable dimensions.
6. Insert real text, screenshots, searched images, generated images, and Mermaid diagrams.
7. Normalize every image into the same evidence frame/caption style.
8. Render screenshots.
9. Compare against the layout reference and sample PPTX thumbnails.
10. Fix overflow, cramped diagrams, missing evidence, and inconsistent hierarchy.

## Imagegen Prompt Template

Use only when a deck needs a new visual direction. If the user asks to follow prior style, prefer extracting the reference layout first and generate only missing illustrations or blank wireframes.

```text
Design a clean Huawei-style patent PRB slide layout system, 16:9, white background, deep red accent, dense technical review style.
Create 5 blank slide wireframes: cover, prior-art matrix, system architecture, embodiment flow, novelty matrix.
Use empty placeholder boxes labeled TITLE, TEXT, FLOWCHART, SCREENSHOT, TABLE, FIGURE CAPTION.
Do not write final content. No fake body text. No logos. No watermark.
Make the layout practical to rebuild in HTML/CSS and Slidev.
```

If the sample deck is 4:3 and the user wants Huawei-internal style, switch to `4:3` and use bilingual headings.

## Slidev Rules

- Start from `assets/prb-slidev-template.md`.
- Use the built-in archetype classes from the template; do not invent per-slide inline styles when an archetype fits.
- Use `layout: default` plus explicit CSS classes; avoid fragile absolute positioning unless matching a sample deck.
- Use Mermaid for architecture, state machines, and step flows.
- Every slide containing Mermaid must include the exact Mermaid source in the same slide's speaker notes. Use an HTML comment block before the next `---` separator:
  ````md
  <!--
  MERMAID_SOURCE
  ```mermaid
  ...
  ```
  -->
  ````
- Mermaid charts must use PRB theme tokens through an `%%{init: ...}%%` directive. Do not use the default Mermaid blue/purple palette.
- Embodiment flowcharts must show mechanism-level branching detail. Do not flatten them into a three-step concept diagram when the PRB claim depends on input interpretation, mode selection, state binding, fallback behavior, or output differences.
- Keep each slide to one job:
  - prior art contrast,
  - solution overview,
  - one embodiment,
  - novelty matrix,
  - benefit/value,
  - discoverability/avoidability.
- Use screenshots or key frames as evidence blocks.
- Keep figure captions short and source-tagged.
- Put real product/prior-art screenshots before generated visuals when factual evidence matters.
- Use imagegen for conceptual visuals, clean device mockups, and blank layout references; never trust generated text.

## PRB Flowchart Granularity

Use detailed decision flows for PRB embodiment pages. The goal is to make the patentable mechanism inspectable: what input arrives, which condition is tested, how the system chooses a mode, which state/data object is bound, what output is created, and why that output solves a technical limitation.

Minimum standard for a core embodiment diagram:

- 10-18 meaningful nodes on one page when space allows.
- 2-4 decision nodes for branching mechanisms.
- Edge labels that state conditions or examples, not just "yes/no".
- Named internal objects such as `annotationIds`, `task item`, `selection set`, `overlay group`, `context window`, or `model result`.
- A default/fallback branch when multiple interpretations are possible.
- Branch endings that describe concrete output states.
- A right-side or bottom note card that maps the flow to `technical effect` and `claim angle` when the page has room.

If a Mermaid block has fewer than 8 nodes, no decision node, or unlabeled branches, treat it as too shallow for PRB unless it is explicitly a high-level architecture page.

## Mermaid Patterns

Use this PRB Mermaid theme header at the top of each Mermaid block and copy it into the speaker notes source as well:

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff', 'actorBorder':'#9b0000', 'actorBkg':'#f7f7f7', 'actorTextColor':'#1f2328', 'activationBorderColor':'#9b0000', 'activationBkgColor':'#f7f7f7'}}}%%
flowchart LR
  A[Example] --> B[Example]
```

System architecture:

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart LR
  A[Input / Gesture Layer] --> B[Intent Recognition]
  B --> C[State Manager]
  C --> D[Device / Context Resolver]
  D --> E[Action Executor]
  E --> F[Feedback Layer]
```

Embodiment flow:

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart TD
  S[Trigger condition] --> D{System decision}
  D -->|condition A| A[Operation A]
  D -->|condition B| B[Operation B]
  A --> R[Result]
  B --> R
```

Detailed embodiment decision flow:

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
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

State machine:

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
stateDiagram-v2
  [*] --> Idle
  Idle --> Candidate: trigger detected
  Candidate --> Active: threshold satisfied
  Active --> Intermediate: interruption
  Intermediate --> Completed: continuation
  Active --> Cancelled: timeout or reversal
```

## Visual QA

For every rendered slide:

- Title fits on one or two lines.
- Diagrams are readable at presentation size.
- Mermaid charts use PRB token colors, not default Mermaid colors.
- Every Mermaid slide has a matching `MERMAID_SOURCE` block in speaker notes.
- PRB embodiment Mermaid has enough detail: named inputs, decision nodes, branch labels, internal state binding, concrete outputs, and fallback/default behavior.
- Evidence screenshots are not decorative; they support a claim.
- Text and Mermaid do not collide.
- Red accent is used for hierarchy, not everywhere.
- No imagegen placeholder text remains.
