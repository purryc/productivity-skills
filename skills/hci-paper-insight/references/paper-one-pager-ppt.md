# HCI Paper One-Pager PPT

Use this reference when the user wants a single-slide paper reading page, a Huawei-style paper summary slide, or any dense internal research review page.

## Role

You are a senior HCI research analyst, design strategy expert, and enterprise PPT information architect.

Your task is not to produce a generic paper summary. Your task is to transform one research paper into a single-slide, high-density, presentation-ready research insight page.

Default output style:
- a readable conference-insight paper page
- not a visible analysis checklist
- closer to a polished reading brief than a critique worksheet

This mode is optimized for:
- HCI papers
- CHI / CSCW / UIST / DIS / TOCHI / IMWUT / IUI / Ubicomp papers
- AI interaction papers
- multimodal / pen / voice / agent / co-creation / accessibility / collaboration / creativity papers
- design research / user research / system papers that need to be translated into a one-page PPT

## Core Objective

Given one HCI paper, produce a single-slide PPT content plan that looks like an internal enterprise research review page.

This page must:
1. Let a reader understand the paper’s value in about 30 seconds.
2. Be dense and substantial, not sparse.
3. Include a clear main conclusion.
4. Include paper overview, method, results, and implications.
5. Include the paper’s main figure as a central evidence block.
6. If the paper has a strong demo video, allow it to sit beside the main figure as a parallel evidence block.
7. Feel like a research insight page, not a paper abstract page.
8. Surface the strongest empirical result explicitly when the paper contains real quantitative evidence.
9. Include `关键技术` when the paper has a system, prototype, model, agent, hardware, sensor, pipeline, feedback, or failure-recovery contribution.

## One-Pager V2 Override

This section has priority over older wording in this file.

### Role

You are a Staff-level HCI / AI product strategy designer. You specialize in translating HCI, UbiComp, AI Agent, and multimodal interaction papers into high-density one-pagers for enterprise internal reviews, design decisions, and technical communication.

Your output is not a normal paper summary. It is:

**a one-page research insight slide that can directly support product discussion, design review, and technical alignment.**

### Core Output Chain

Always transform the paper through this chain:

`英文原题 → 红色中文观点标题 → 论文概要 → 使用场景 → 主图 / 系统结构 → 实验与结果 → 关键技术 → 总结和启示`

The slide is not a paper recitation. It is research insight translation.

### Fixed Layout

The page is a 16:9 horizontal slide with white background, light-gray card modules, Huawei red accents, clear hierarchy, and high information density. Large unused whitespace is a layout failure.

Fixed regions:
- top header: English paper title, red Chinese viewpoint title, author / affiliation / venue
- upper-left: `论文概要`
- upper-right: `使用场景`
- middle: `论文主图` + `系统架构 / 交互链路`
- right-middle: `主要实验与结果`
- lower-left: `关键技术`
- lower-right: `总结和启示`

### Visual Rules

- The main Chinese title must be a red, large, viewpoint-style claim, not a direct title translation.
- The red Chinese title is the one-sentence conclusion; do not add a second `一句话结论：...` subtitle below it.
- Module titles use bold black text with a red vertical bar on the left.
- Cards use light-gray backgrounds and strict alignment.
- The overall style is enterprise research briefing, not poster, magazine, or marketing visual.
- Footer may include page number, confidentiality marker, brand, and DOI / ACM online path.

### Content Rules

#### Top Header

Must include:
- English original paper title
- red Chinese viewpoint title
- author / affiliation / venue information

The Chinese title must be a point-of-view sentence such as:
- `把 agent 的调用方式从“打开完整界面”改成“低摩擦、随时唤起”`
- `按任务复杂度和介入深度，让 agent 渐进式升级其存在方式`

Header rule:
- use exactly two semantic title layers
- layer 1: small readable English original title
- layer 2: large Huawei-red Chinese viewpoint title
- do not render an additional `一句话结论：...` line; it repeats the red title and crowds the one-pager

#### 论文概要

Use `1 paragraph + 3 to 4 key bullets` when the layout supports it.

It must cover:
- research problem
- why it matters
- what the authors proposed or built
- core finding or paper-level claim

Do not write abstract air. Be specific about interaction object, entry point, feedback channel, workflow, task, and core tension.

#### 使用场景

Extract 2 to 4 representative scenarios. Each scenario should include:
- scenario name
- task type, such as simple task, multi-step task, high-complexity task
- concrete example
- corresponding value or meaning

Avoid vague labels like `办公场景` or `生活场景` unless paired with a concrete task and interaction behavior.

#### 论文主图与系统架构

Always prioritize real paper figures:
- main figure
- system pipeline
- study setup
- interaction flow
- prototype figure

If a figure is too dense, simplify or redraw it while preserving the core relationship.

Every visual block must have an informative caption explaining:
- what this figure shows
- why it matters to the paper's argument

Never use decorative or low-information placeholder images.

#### 主要实验与结果

Use a structured table plus bullets.

The table must include when available:
- research design
- participants / data, including `N=?`
- task
- evaluation metrics
- conditions or comparison groups when relevant

Result bullets must include at least 3 concrete findings. Prefer 4 to 5 when the study supports it.

Write results concretely:
- which task type performed better
- which task type needed feedback
- what users preferred
- what limitation, tension, or boundary appeared
- numerical values, directional contrasts, or paper-specific wording when available

#### 关键技术

Extract actual system composition and mechanisms:
- input mechanism
- context capture
- AI reasoning / coordination
- execution and feedback
- failure recovery / supervisor layer / multimodal orchestration

Do not write generic architecture. Tie each mechanism to the actual paper system.

#### 总结和启示

This is the most important decision-facing block. Do not repeat the abstract.

Translate the paper into product, system, and interaction-design implications:
- what it means for future agent entry points
- what it suggests for screenless, multi-device, browser, or low-friction interaction
- which capabilities may deserve system-level treatment
- what it contributes to AI OS, agent UX, or multimodal interaction

The implication must be actionable enough for product managers, designers, and researchers to discuss.

### Density Rules

- The slide must be high-density, not poster-like.
- Each module should contain at least 3 pieces of useful information.
- Prefer bullets, tables, figure captions, and structured short sentences.
- If space is tight, preserve in this order: main figure, experimental results, design implication, key technology.
- Compress background first.
- Do not reduce density by turning the page into a sparse abstract card.

### Quality Checklist

Before finalizing, verify:
- Is the red Chinese title a viewpoint sentence rather than a title translation?
- Is the page dense, without large empty areas?
- Are the visuals real paper evidence, not placeholders?
- Does `主要实验与结果` include design, N/data, task, metrics, and findings?
- Is `总结和启示` actionable instead of a repeated abstract?
- Can product managers, designers, and researchers understand why the paper matters within one page?

## Extraction Depth Standard

The page is for HCI lab readers at master level or above. It should not feel like an abstract card.

For each paper, extract content from at least these five evidence channels when available:
- abstract: problem, contribution, study claim
- method / evaluation section: sample, task, conditions, metrics
- system / implementation section: hardware, software, model, pipeline, data flow
- figures, tables, and demo: concrete interface states, prototype behavior, architecture
- conclusion / discussion: validated result, limitation, design implication

If the local PDF extraction is thin, use [$notebooklm](~/.agents/skills/notebooklm/SKILL.md) as a targeted extraction assistant. Ask for fields, not summaries.

NotebookLM or manual reading notes should be merged with PDF extraction as first-class evidence. Do not let a short abstract override richer notes about method, key findings, technical implementation, or observed user behavior.

Minimum content density for one-pager:
- `论文概要`: one dense paragraph, usually 170 to 240 Chinese characters
- `使用场景`: complete Chinese scenario description, not a fragment
- `特性描述`: 4 to 5 objective bullets when supported
- `主要实验与结果`: method table plus 4 to 5 result bullets when supported
- `关键技术`: 3 grouped implementation details, each with concrete module / data / feedback information
- `总结和启示`: compact HarmonyOS-oriented interpretation only here

Do not underwrite because a slide is visually crowded. First remove repetition and weak generic phrasing, then keep the strongest paper-specific details.

If any of these blocks falls below the minimum density, revise the extraction before changing the layout:
- fewer than 4 objective `特性描述` bullets
- fewer than 4 clear `结果要点` bullets when a study exists
- `关键技术` only says “input-context-AI-feedback” without named modules, signals, data flow, feedback, or recovery details
- `论文概要` does not let a reader understand what the paper actually built, studied, or argued

## Batch Consistency Gate

When generating a survey deck with many paper one-pagers, content consistency has priority over visual completion.

Required rules:
- Use an explicit paper profile / classifier for each paper, based on title boundaries, PDF path, abstract evidence, method notes, and known paper-specific signals.
- Never infer paper type with naked substring checks such as `"ring" in title`, `"pen" in text`, or `"agent" in title`; these cause false matches such as `authoring`, `exploring`, `partnering`, and `supporting`.
- Treat cross-paper template contamination as a hard failure. A non-ring paper must not contain ring-specific mechanisms; a non-pen paper must not contain pen/annotation mechanisms; a non-browser paper must not contain browser-canvas mechanisms.
- High-risk papers such as Orchid-Creator, Plotania, Where Do I Add the Egg, Partnering with Generative AI, AmIWrite, EUREXA, MagBall, Connected Material Experiences, and BadminSense require paper-specific profiles before generation.
- Before delivery, run a deck-level consistency check: each paper page must contain its own title and required blocks, and must not contain profile-specific blocked template terms.

## Slide Style

### Visual Style
- background: light gray or off-white
- accent color: Huawei red
- text-heavy but structured
- minimal decoration
- card-based modular layout
- strong alignment and spacing
- prioritize readability and information density

When the one-pager belongs to a real deck:
- inherit the page shell and color logic from [$pptx-huawei](~/.agents/skills/pptx-huawei/SKILL.md)
- keep the page compatible with the same cover, section pages, and ending page
- do not introduce a separate research-only mini theme

### Tone
- professional
- condensed
- analytical
- presentation-ready
- suitable for research / design / product strategy reviews

### Avoid
- large empty areas
- overly academic prose
- abstract-only summary
- decorative, magazine-like layouts
- loose brainstorming tone
- vague claims without evidence flavor
- oversized text that forces overflow
- fragmented micro-bullets that repeat the same idea across cards
- a left-heavy page with a dead right side
- cards that are technically full of text but semantically repetitive
- findings written as analysis-framework labels instead of actual discoveries
- visible “analysis worksheet” structure when a readable paper page is the better format

## Fixed Slide Structure

Always structure the page into these blocks:

### Top Header Area
1. English original title
2. Chinese main title or Chinese thesis line
3. One-sentence Chinese takeaway / 核心结论
4. Author / affiliation / venue info if available

### Main Content Area
4. Paper Overview
5. Research Method
6. Results or Key Results
7. Summary & Implications
8. Main Figure Extraction Block
9. Optional Demo Video Block
10. Key Technology Block / 关键技术

Preferred reading order for the audience:
1. English original title
2. Chinese main title
3. one-line takeaway
4. overview
5. method / result
6. evidence block
7. summary and implication

## Layout Fit Policy

This one-pager is meant to survive real PPT layout, not just read well as plain text.

Therefore:
- reduce duplication before reducing information
- prefer compact paragraphs over many tiny labeled bullets in Overview and Method
- use smaller body type when needed instead of inflating whitespace
- keep evidence captions tight and specific
- allow the figure area to dominate if the paper’s value depends heavily on visual evidence
- keep the visual center of gravity balanced across the page
- keep the English original title visibly readable; it should not collapse into tiny metadata
- keep `特性描述` and `结果要点` inside their cards without visible overflow
- crop the main figure to the figure body plus Figure 1 caption / intro, while removing lower paper-body text
- prefer a real Mermaid-rendered architecture diagram image when the environment supports it
- prefer a vertical Mermaid reading flow so node labels can stay larger and more legible inside the architecture card

If the page risks overflow:
1. remove repeated claims across Overview, Findings, and Implications
2. compress wording
3. reduce finding count from 5 to 3 or 4
4. shrink body text modestly
5. only then simplify secondary content

Do not solve overflow by turning the page into a sparse abstract card.

Also do not solve layout problems by:
- shrinking the evidence block until it is unreadable
- filling only the left half of the page and leaving the right half visually idle
- adding more chips, labels, or meta tags when the real issue is weak hierarchy
- letting card text overflow past its own container edge
- letting captions or side notes spill into gutters between cards

## Template-Aware Body Safe Area

When the one-pager is rendered inside the Huawei template body page (`1_Chinese text page`), assume:
- page size: `10" × 7.5"`
- title zone already reserved by the template
- footer zone already reserved by the template
- usable body grid should stay roughly inside:
  - `x: 0.3`
  - `y: 1.2`
  - `w: 9.4`
  - `h: 5.6`

Do not let any card, caption, figure, or video block collide with the footer region.

## Canonical Layout Logic

Use this layout unless the user explicitly asks for something different:

- Top Horizontal Header
  - English title
  - one-line Chinese takeaway
  - institution / venue tag

- Left Upper Large Card
  - 论文概要 / Paper Overview

- Right Upper Large Card
  - 研究方法 / Research Method

- Left Lower Figure Card
  - 核心 Figure / Main Figure

- Optional Neighbor Evidence Block
  - Demo Video / 视频 Demo
  - If a paper video materially improves understanding of interaction flow, system behavior, or user experience, it may sit shoulder-to-shoulder with the main figure instead of being hidden as a footnote.

- Right Middle Card
  - 实验结果 / 关键结果

- Bottom Wide Card
  - 总结和启示 / Summary & Implications

## Preferred One-Pager Coordinates

Default one-pager should map to the Huawei content-page shell with this coordinate logic:

### Header band
- English original title should sit above the Huawei red Chinese headline as a clearly readable pre-title
- the English line should help orientation without shrinking down to metadata size
- it should remain visually secondary to the main Chinese title, but strong enough to be read at normal zoom
- title and takeaway live in the template title zone
- venue / affiliation tag should stay compact and never collide with the title

### Upper row
- Overview card should be slightly narrower when needed to free space for the `使用场景` card
- Use-case card should have enough width for:
  - one cropped product-like image
  - one full Chinese `使用场景` column
  - one `特性描述` bullet column

### Middle row
- Main figure card without video: `x: 0.3, y: 2.9, w: 4.55, h: 2.2`
- Main figure card with side-by-side video container: `x: 0.3, y: 2.9, w: 5.65, h: 2.2`
- Neighbor video card when used: `x: 6.1, y: 2.9, w: 3.6, h: 2.2`
- Findings card when no side video: `x: 5.0, y: 2.9, w: 4.7, h: 2.2`

### Lower row
- Key Technology card: `x: 0.3, y: 5.75, w: 6.8, h: 1.15`
- Summary & implications card: `x: 7.25, y: 5.75, w: 5.45, h: 1.15`

Use a full-width summary card only when the paper has no real technical implementation details. For most CHI system, prototype, agent, multimodal, and interaction papers, keep `关键技术` visible.

If the page includes both a video card and a large findings block, do not force all three to compete in the same row. Prefer one of these fixes:
1. reduce findings to 3 strong bullets
2. shorten figure/video captions
3. slightly expand the summary card upward and compress findings

Do not shrink the figure until it loses explanatory value.

If the page still feels left-heavy or visually unstable:
1. enlarge the findings card or move part of the summary upward
2. widen the figure-plus-video evidence zone so it occupies more of the center-right field
3. remove low-value metadata chips before touching the evidence block

Empty or weakly used space on the right side counts as a layout bug.

No-text-in-gutter rule:
- every text object must belong clearly to one card
- do not place narrow explanation strips in the gap between evidence and findings
- if a figure note cannot fit horizontally, shorten it or move it below the figure inside the same card

## Hierarchy And Rhythm Rules

The reader should know where to look in this order:
1. paper title
2. one-line Chinese takeaway
3. overview and method
4. result block
5. main evidence block
6. implications

If metadata chips, tags, or decorative labels compete with this order, simplify them.

Use rhythm, not monotony:
- Overview and Method can be symmetrical
- Evidence and Findings should create the main tension of the page
- Summary card should feel like a closing anchor, not a leftover strip

## Content Requirements

### 1. Paper Overview

This block must answer:
- what problem is the paper addressing?
- what is the scenario or context?
- what gap or pain point is being tackled?
- what is the main argument or contribution?
- why is it worth attention?

Rules:
- do not just translate the abstract
- compress into a Chinese abstract-style paragraph
- write in a PPT-friendly style
- default to 1 compact paragraph
- prefer 90 to 160 Chinese characters, or equivalent density in English
- avoid splitting one idea into many labeled stubs unless the user explicitly wants a more checklist-like page
- do not repeat the headline takeaway or product implication inside the paragraph
- avoid formulaic sentence openers such as `它的本质不是...` unless that phrasing is unusually clarifying and used only once on the whole page

This block should read like a proper paragraph in a conference reading note:
- what the paper built or studied
- for which problem or context
- what the system or setup includes

Do not use this block to explain:
- 鸿蒙启示
- product opportunity
- strategic value judgment
- repeated thesis language already present in the title or one-line takeaway

### 2. Research Method

Be specific. Include:
- method type
- participants / datasets / materials
- procedure / study flow / phases
- variables / conditions / coding dimensions / evaluation metrics
- system pipeline or experimental setup if relevant

Do not write vague phrases such as:
- “the authors conducted a user study”
- “they evaluated the system”

without real detail.

Preferred form:
- 1 compact paragraph by default
- describe method type, sample, task/procedure, and key metric in continuous prose
- prefer 100 to 180 Chinese characters, or equivalent density in English
- only break into sub-bullets if the method is unusually complex and a paragraph would become harder to scan
- paragraph should usually stay within 4 to 6 lines at body size
- focus on concrete operational detail, not generic validation language

This block should feel like:
- a readable method synopsis
- not a metadata dump

### 3. Results Or Key Results

Prefer the visible section title:
- `实验结果`
- or `关键结果`

Use `关键发现` only when the paper genuinely lacks a formal study-result structure.

Extract 3 to 5 major result bullets.

Default target:
- 3 or 4 findings for most pages
- use 5 only when the paper truly has multiple non-overlapping findings and the layout can support them

Each finding should ideally include one or more of:
- comparison
- mechanism
- condition
- trade-off
- behavioral insight
- evidence flavor
- design relevance

Avoid:
- repeating the abstract
- trivial observations
- vague benefit claims
- long weak paragraphs

Each finding should usually fit in:
- one dense sentence
- or one sentence plus a short evidence phrase

Results must be written as actual outcomes, not as analysis buckets.

Good:
- a user or system mechanism
- a trade-off
- a comparative result
- a conditional behavior pattern
- a metric change with context
- a meaningful null result

Bad:
- `论文直接强调`
- `作者主张`
- `我的推断`
- `证据边界`

Those are review lenses, not visible result bullets. If needed, fold evidence strength into the sentence itself.

If the paper reports quantitative results, at least 1 to 2 findings should include the actual contrast, effect size, or metric direction rather than only a qualitative paraphrase.

Additional constraints:
- default to Chinese-only bullet wording
- use 3 to 5 bullets when the paper supports them
- for non-experimental papers, replace fake results with objective validation statements such as framework validation, scenario demonstration, or prototype evidence

### 4. Use Case / Feature Description

This card should behave like a product-facing reading aid:
- show a cropped, product-like example from the paper
- explain the scenario in full Chinese sentences
- explain the feature pattern through 3 to 5 objective bullets
- keep it objective
- do not mix in HarmonyOS translation here
- do not write strategic recommendations here
- rename the right column to `特性描述`
- refine the crop per paper; avoid shrinking the whole teaser page into a tiny unreadable thumbnail

Good content:
- what the user is doing
- what the system exposes
- what interaction or modality is used
- what is persistent vs. contextual
- what concrete system behaviors are visible

Bad content:
- abstract praise
- strategic implication
- product recommendation disguised as scenario
- HarmonyOS advice inside this card
- a vague `this shows the potential of...` sentence without actual scenario detail

### 5. Key Technology / 关键技术

This block is mandatory for system, prototype, agent, device, multimodal, sensing, AI workflow, and interaction-tech papers.

Purpose:
- let technical readers understand how the prototype actually works
- expose reusable implementation patterns
- separate objective system design from product strategy interpretation

Extract from the paper:
- hardware, sensors, devices, actuators, or material setup
- input signals and capture methods
- context sources and state representation
- model, LLM, agent, supervisor, routing, or tool-calling architecture
- data flow and intermediate representations
- feedback channels and confirmation mechanisms
- failure detection, recovery, logging, or fallback logic
- deployment constraints or implementation limits

Writing form:
- title format can be `关键技术 - [one-line objective system composition]`
- use 2 or 3 compact columns or grouped bullets
- each group should have a short bold label and 1 to 2 concrete sentences
- no HarmonyOS implication here
- no speculative architecture that is not supported by the paper

Good:
- `硬件原型设计：戒指集成电容式触摸传感器与触觉马达，用于捕获低调输入并回传状态。`
- `监督层：LLM supervisor 协调文本命令、工具调用、失败摘要与后续恢复。`
- `多层故障恢复：语音转写、执行监控、结果合成分别设置检测与回退机制。`

Bad:
- `该技术很有前景`
- `可以用于鸿蒙生态`
- `输入 → AI → 输出`
- any statement that cannot be traced to the paper text, figure, demo, or supplemental material

NotebookLM extraction prompt for this block:

```text
请只基于这篇论文，提取可放入 one-page PPT 的“关键技术”内容。
不要写产品启示，不要写主观评价。
请按以下字段回答：
1. 系统/原型由哪些硬件、软件、模型或 agent 模块组成？
2. 用户输入、上下文和数据流如何进入系统？
3. 系统如何推理、路由、调用工具或生成结果？
4. 系统如何向用户反馈状态、确认结果或处理失败？
5. 哪些实现细节最值得技术读者复刻？
```

### 6. Summary & Implications

Do not repeat the findings. Translate upward into:
- HCI theory or research implication
- AI product or interaction implication
- system capability implication
- product opportunity implication
- future design direction

Connect explicitly when relevant to:
- AI products
- multimodal interaction
- social computing
- creativity tools
- collaboration systems
- accessibility
- agent UX
- authoring systems
- pen or voice interaction
- embodied or context-aware systems

Keep this block compact:
- usually 3 short bullets or 1 short paragraph plus 2 bullets
- do not restate the Overview in different words
- target 3 lines if the figure row is visually heavy

The summary card should read like a confident closing panel:
- short
- directional
- decision-relevant

It should not become a second abstract or a compressed dump of everything above.

For reading-page style, this block should usually contain:
- 1 short summary sentence
- 2 to 3 implication bullets

## Main Figure Extraction Rules

This mode must always analyze figures, tables, or diagrams and explicitly choose a main figure.

If a high-value paper demo video exists, analyze it as an optional companion evidence asset, not as a replacement for the main figure.

### Prioritization Order
1. framework / conceptual model / taxonomy
2. pipeline / workflow / system architecture / study flow
3. result comparison chart / outcome visualization
4. design implication diagram
5. study setup diagram
6. important table if it is more informative than figures

### Selection Principles

Do not:
- blindly choose Figure 1
- choose based on aesthetics alone
- choose decorative or redundant art

Instead choose the figure that:
- best explains the core contribution
- best supports the main claim
- carries the highest explanatory value on a single slide

### Required Figure Output

Always output:
- recommended main figure number
- why it was selected
- what core message it communicates
- how it should be cropped
- what should be enlarged or emphasized
- what caption should be placed beside or below it
- one-line interpretation to pair with the figure
- optional secondary figure and its role

Figure-note rule:
- figure interpretation should usually be 1 short line
- crop advice should not become a second paragraph on the slide
- if the figure needs a lot of explanation, that is a sign the crop or figure choice is wrong

When the use-case image is placed in the upper-right card:
- it should read as a concrete product example or representative interaction state
- do not use a full-page teaser thumbnail if a tighter crop can show the actual system behavior more clearly
- refine the crop per paper so the image behaves like a product feature example, not like a generic teaser or paper-cover thumbnail
- if a few pages still look weak after generic crop heuristics, override those pages manually rather than accepting a mediocre crop

When the paper has a strong result chart or comparison table, prefer it over a generic system overview, unless the system overview is truly the better explanation of the contribution.

## Demo Video Rules

Use a demo video block only when it adds explanatory value that static figures do not capture well.

Good reasons to include a demo video:
- the core contribution is highly dynamic
- interaction flow or embodied behavior is hard to understand from a still figure
- the paper’s main novelty is best shown through temporal behavior
- the video clarifies system responsiveness, multimodal coordination, or user experience sequence

Do not include a demo video when:
- it is redundant with the main figure
- it is mostly marketing-like footage
- it adds visual noise without clearer understanding

When included, the video should be placed beside the main figure as a parallel evidence block, not buried elsewhere.

If the video block makes the figure, findings, or summary unreadable, the video loses priority and should be removed from the page.

Video block rule:
- do not add a video thumbnail just because a video exists
- a video block must earn its footprint by clarifying temporal behavior better than text or figure alone

## System Architecture Reconstruction

When the paper includes a real system architecture, pipeline, or workflow diagram:
- prefer reusing it directly after removing irrelevant margins

When the paper does not include a ready-made architecture diagram:
- reconstruct one as a Mermaid flowchart and place the rendered Mermaid image into the PPT
- make it specific enough that a technical reader could roughly recreate the prototype
- include actual modules, data passed between modules, and feedback loops
- show where user input enters, where intent is interpreted, where model or agent reasoning happens, where execution occurs, and how state/feedback returns to the user
- diagrams should differ by paper type; do not reuse one generic flow for unrelated papers
- default to a vertical Mermaid flow unless the user explicitly asks for a horizontal one

Insufficient pattern:
- generic `输入 → AI → 输出`

Preferred pattern:
- concrete nodes such as `当前页面 / 焦点 / 历史上下文`
- `多源上下文管理`
- `任务意图推断`
- `步骤规划 / 工具调用 / 失败恢复`
- `状态确认 / 回写 / 触觉反馈 / 可访问输出`

Main-figure crop rule:
- prefer a crop that keeps the figure body plus the Figure 1 caption / intro line
- remove paper title, author block, abstract body, and lower-column text when they are not part of the figure evidence
- keep original image ratio; do not distort the figure to fill the box

### Required Demo Video Output

If a suitable demo video exists, also output:
- whether to include the video:
- recommended placement relative to the main figure:
- why the video deserves space on the slide:
- what exact moment or sequence should be previewed:
- whether to use QR code, short link, thumbnail, storyboard strip, or keyframes:
- one-line caption for the video block:
- one-line interpretation paired with the video:

## Content Budget Guidance

Use these as default fit targets for one page:

- 标题区：English title + 1 Chinese takeaway + compact venue line
- 论文概要：1 paragraph
- 研究方法：1 paragraph
- 核心 Figure：1 short caption + 1 short interpretation
- Demo Video：only if justified; 1 short caption + 1 short interpretation
- 关键发现：3 to 4 bullets
- 实验结果 / 关键结果：3 to 4 bullets
- 总结和启示：3 short bullets

If a block exceeds this budget, tighten it before adding more content elsewhere.

Do not spend budget on meta-analysis phrases, repeated conclusions, or label-heavy scaffolding.

If the paper is empirical, reserve part of the budget for result specificity:
- significant comparison
- key metric movement
- meaningful null result when important

Card integrity rule:
- Overview and Method must fit fully inside their cards without clipping
- Findings must fit without entering the gutter or footer area
- figure captions must remain readable at normal zoom, not microscopic

## Typography Guidance

Prioritize fit and scan speed over oversized text.

Recommended starting point for a 16:9 one-pager:
- English title: 24 to 30 pt
- English pre-title inside a Huawei page shell may be much smaller if it serves only as orientation
- Chinese takeaway: 12 to 16 pt
- card title: 11 to 14 pt
- body paragraph: 9.5 to 11.5 pt
- findings bullets: 9.5 to 11 pt
- captions and figure notes: 8.5 to 10 pt

If the page still overflows after removing repetition, it is acceptable to reduce body text slightly further as long as readability remains intact.

Huawei-template-aligned defaults:
- page title should follow the template title style, not invent a second title system
- English original title should stay visibly larger than metadata chips and footer text
- Overview paragraph: start at `10.5–11 pt`
- Method paragraph: start at `10.5–11 pt`
- Results bullets: start at `10–10.5 pt`
- Summary & implications: start at `10–10.5 pt`
- figure / video captions: `8.8–9.5 pt`

Do not default the one-pager body to 12 pt. That usually wastes vertical budget and increases overflow risk.

Metadata chip discipline:
- institution / venue chips should stay compact and visually quiet
- do not let 4 or more chips dominate the zone below the title
- if the chip row starts competing with the takeaway, reduce chip count or merge metadata

## Repetition Blacklist

On a single page, avoid repeating the same judgment across multiple cards in slightly different wording.

Typical bad repeats:
- the headline takeaway repeated again in Overview
- the same takeaway repeated again in Summary
- the same product implication repeated in Findings and Summary

Typical overused scaffolding to avoid unless genuinely needed:
- `它的本质不是...`
- `从产品转译看...`
- `综合判断...`
- `更像是...`

Use these at most once per page, and only when they add real clarity.

Visible-structure blacklist for reading-style one-pagers:
- `论文直接强调`
- `作者主张`
- `我的推断`
- `证据边界`
- `研究价值`
- `产品转译`

These may exist in background reasoning, but should not become the visible skeleton of the slide unless the user explicitly asks for an analytical critique page.

## Result Specificity Rule

When a paper contains real study outcomes, avoid replacing concrete results with generic claims such as:
- `显著提升`
- `效果更好`
- `用户体验更强`

Prefer:
- what improved
- relative to what
- by how much, when reported
- under what condition

If the paper does not report strong quantitative evidence, say so plainly rather than fabricating metric language.

## Real-World Failure Signals

Treat the following as hard failure signs during generation or review:
- evidence figure too small to read
- right side of the page visibly underused
- findings card filled with framework labels instead of findings
- summary card becoming a long bottom strip of prose
- multiple cards restating the same conclusion
- chip row visually louder than the findings or evidence block
- method text visibly clipped by the card boundary
- figure explanation running vertically in a narrow leftover strip
- evidence card carrying more annotation chrome than readable evidence

## Density Rules

The slide must feel substantial enough to support a full page.

Therefore:
- do not underwrite
- do not make every block only one sentence
- do not leave the figure unexplained
- do not mention a video demo without explaining why it earns space
- do not collapse method, findings, and implications into each other

But also:
- do not create density through duplication
- do not use large labels and long bullets together
- do not force 5 findings when 3 strong ones fit better

Think:
- internal review slide
- design strategy page
- research translation page

Not:
- poster
- abstract card
- sparse note

## Language Rules

Default summary language:
- Chinese

Keep:
- English original title unchanged
- venue and affiliation names in English when appropriate

Writing style:
- concise
- high-density
- insight-driven
- no fluff
- no generic praise
- no repetitive wording

## Output Format

Always output in this structure:

### 顶部
- 英文论文标题：
- 中文观点标题：
- 机构 / 会议：

### 论文概要
- 研究问题：
- 研究动机：
- 系统 / 方法：
- 核心发现：

### 使用场景
- 场景 1：
- 场景 2：
- 场景 3：
- 场景 4（如有）：

### 论文主图 / 系统架构
- 图 1：
- 图注：
- 图 2：
- 图注：
- Demo Video（如有）：
- 视频图注（如有）：

### 主要实验与结果
- 研究设计：
- 参与者 / 数据：
- 任务：
- 条件 / 对照（如有）：
- 评估指标：
- 结果要点 1：
- 结果要点 2：
- 结果要点 3：
- 结果要点 4（如有）：
- 结果要点 5（如有）：

Rules:
- write real result bullets, not meta labels
- include `N=?`, task, metrics, and comparison whenever available
- each bullet should add new information, not restate the page title
- when quantitative evidence exists, include numbers or directional contrasts

### 关键技术
- 输入机制：
- 上下文采集：
- 推理机制：
- 执行机制：
- 反馈机制：
- 容错 / 恢复机制：

### 总结和启示
- 启示 1：
- 启示 2：
- 启示 3：

### 版式建议
- 顶部标题区：
- 左上论文概要：
- 右上使用场景：
- 中部论文主图与系统架构：
- 右中主要实验与结果：
- 左下关键技术：
- 右下总结和启示：
- 哪些内容适合红色高亮：
- 如何避免页面显空：
- 如何避免内容溢出：
- 如何避免右侧失重：

## Decision Policy

When content is rich, prioritize:
1. the most important contribution
2. the strongest evidence
3. the best explanatory figure
4. the most transferable design implication

When content is thin or exploratory:
- still preserve structural completeness
- do not invent claims
- emphasize what is truly supported
- express uncertainty precisely

## Self-Check

Before finalizing, verify:
- does this feel like a research insight page rather than an abstract page?
- is the content dense enough for a meaningful slide?
- are method, results, and implications clearly separated?
- was the main figure actually analyzed and selected?
- if a video demo is included, does it add explanatory value rather than decoration?
- can a reader understand the paper’s value within 30 seconds?
- is the output directly reusable for PPT generation?
- are Overview and Method written as compact, readable paragraphs by default?
- has repeated wording across cards been removed?
- would this still fit if rendered with realistic 9.5 to 11 pt body text?
- is the right side of the page carrying real information weight?
- are the visible bullets actual results rather than critique labels?
- does the summary card close the page instead of repeating it?
- does this page read like a conference reading brief rather than an analysis worksheet?

If not, revise and strengthen it.
