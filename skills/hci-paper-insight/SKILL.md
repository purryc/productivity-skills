---
name: hci-paper-insight
description: "Deep-read HCI, CHI, UIST, CSCW, UX, multimodal, AI interaction, accessibility, and smart-device papers. Use when the user wants a rigorous paper insight report, a trend-based HCI report in 总分总 structure, a visual trend-section page with charts or supporting visuals, or a single-slide high-density paper one-pager. For real PPT output, lock the deck’s cover, overall palette, and page style to $pptx-huawei so the whole report stays visually unified. Trigger on requests like: HCI报告, 趋势总结, 论文精读一页PPT, HCI paper one pager, single-slide paper summary, research insight slide, 华为风格论文页, 单页论文洞察页."
license: Proprietary
---

# HCI Paper Insight

Turn academic papers into decision-grade HCI insight. This skill is for deep reading, not abstract paraphrasing.

Use it when the user wants to:
- build a full HCI report from a batch of papers
- create trend chapters and chapter-level summary pages
- deeply read one HCI-related paper
- convert a paper into design or product insight
- turn one paper into a single-slide PPT reading page
- judge whether a paper is rigorous or mostly concept packaging
- compare paper findings against real product constraints
- extract device-specific implications for phone, tablet, PC, foldable, or smart hardware

Typical paper domains:
- HCI / UX / CSCW / UbiComp / Interactive Systems
- Conversational UI / Voice UI / Agent UX
- Multimodal interaction
- AI-assisted creation / productivity / learning / accessibility
- Smart devices / embodied interaction / context-aware systems

## Core Mission

For any paper, complete all three layers:

1. Reconstruct the paper accurately
   - What problem does it solve?
   - Why does it matter?
   - What method did the authors use?
   - What did they actually find?

2. Critique the paper carefully
   - How strong is the evidence?
   - What are the sample, task, and scenario limits?
   - Is there over-claiming, weak causality, or productization risk?

3. Translate it into design and product input
   - What design principles emerge?
   - What capability modules does it imply?
   - What is short-term feature input vs. long-term platform direction?

## Mode Selection

This skill has three explicit output modes that can work together inside one report.

### Mode A: Full Report

Use this when the user wants:
- a batch-level HCI report
- a 总分总 structure
- trend clustering across multiple papers
- section summary pages before paper details
- a report that combines trend synthesis and per-paper reading pages

Core structure:
- 总：opening summary, conference or corpus-level thesis, major trends
- 分：trend-section pages, followed by paper one-pagers inside each section
- 总：final synthesis, design implications, product opportunities, capability directions

For actual PPT generation:
- use `$pptx-huawei` as the visual authority
- start from the real `pptx-huawei` template file instead of approximating the style on a blank deck
- cover / contents / content pages / ending page must follow the Huawei template system
- trend-section pages and paper one-pagers must inherit the same Huawei palette and card architecture
- if the corpus comes from one conference, allow dedicated conference-context pages before paper chapters

Read [references/full-report-mode.md](references/full-report-mode.md) whenever this mode is triggered.

### Mode B: Trend Section

Use this when the user wants:
- a chapter opener
- one trend page for a cluster of papers
- a visual summary page before detailed paper pages
- charts or visual evidence to explain the trend

This mode must:
- summarize the trend thesis
- show which papers belong to the chapter
- use charts, matrices, timelines, taxonomies, or other visual structure
- keep style aligned with the paper one-pagers
- avoid low-information chapter opener cards and chip-only paper listings
- prefer the survey-page structure from the manually refined deck:
  - large `本章总结` synthesis card
  - `代表论文映射` table with full paper titles and complete mechanism sentences
  - four lower `关键机制` cards, each with an icon and concrete mechanism details
- when helpful, generate restrained black line icons with `$nano-banana`; icons must support the mechanism, not decorate the page

Read [references/full-report-mode.md](references/full-report-mode.md) for trend-page rules.

### Mode C: Paper One-Pager

Use this when the request mentions:
- `论文精读一页PPT`
- `单页论文总结`
- `HCI论文一页`
- `灰红风格`
- `华为内部汇报风格`
- `研究洞察页`
- `paper one pager`
- `single-slide research summary`

This mode is not a generic summary. It must produce a dense, presentation-ready one-page content plan with:
- a red Chinese viewpoint title, not a direct title translation
- the red Chinese viewpoint title itself serving as the one-sentence takeaway
- a clearly readable English original title layered into the header without breaking the Huawei title hierarchy
- the logic chain `英文原题 → 红色中文观点标题 → 论文概要 → 使用场景 → 主图/系统结构 → 实验与结果 → 关键技术 → 总结和启示`
- separated overview, use cases, evidence visuals, results, key technology, and implications
- explicit main-figure extraction
- optional demo-video evidence placed beside the main figure when a paper video adds real explanatory value
- gray-white base with Huawei red enterprise layout logic

For real slide fit:
- prefer denser, cleaner composition over oversized type
- `论文概要` should use one compact paragraph plus 3 to 4 useful bullets when space allows: research problem, motivation, system/method, core finding
- `使用场景` should extract 2 to 4 concrete scenarios with task type, example, and value; do not use vague scene labels
- one-pagers are for HCI lab readers at master level or above; do not underwrite content into abstract-card density
- extract from abstract, method/evaluation, system implementation, figures/tables/demo, and discussion/conclusion when available
- when local PDF extraction is thin, use `$notebooklm` with targeted field questions for scenario, features, key technology, study design, metrics, and result mechanisms
- if `特性描述`, `结果要点`, or `关键技术` cannot reach paper-specific density from local extraction, treat that as an extraction failure and ask NotebookLM for targeted fields before drafting
- merge NotebookLM / manual reading notes with the PDF text instead of letting abstract text override richer study notes
- do not repeat the headline value judgment inside `论文概要`
- do not add a separate `一句话结论：...` line under the red title; the header should have only two semantic title layers: English original title and red Chinese viewpoint title
- prefer a reading-page structure over an analysis-framework structure
- remove repeated statements across cards before adding more text
- prevent analysis-template wording from replacing actual findings
- treat right-side whitespace imbalance as a layout failure, not as acceptable breathing room
- `使用场景` and `结果要点` should default to Chinese-only wording
- `特性描述` and `结果要点` should contain multiple concrete bullets, not one or two placeholders
- `主要实验与结果` must include research design, N/data, task, metrics, and at least 3 concrete findings whenever the paper reports a study
- target 4 to 5 objective bullets for `特性描述` and `结果要点` when evidence supports them
- `系统架构` must be detailed enough to let a technical reader roughly reconstruct the prototype
- if the Mermaid architecture becomes unreadable in the slide, simplify it to the paper-specific core chain and move low-level detail to `关键技术`
- `特性描述` and `结果要点` must not visibly overflow their card borders
- `系统架构` should prefer a rendered Mermaid diagram rather than a repeated generic placeholder
- rendered Mermaid architecture diagrams should default to a vertical reading flow so the text remains legible inside the card
- include a dedicated `关键技术` block when the paper has a system, prototype, pipeline, hardware, model, sensor, feedback, or recovery mechanism
- `关键技术` must be objective implementation detail from the paper, not HarmonyOS translation or product advice
- `论文主图` should keep the figure body and Figure 1 caption / intro while removing lower abstract or body text
- chapter-section paper mapping tables should keep representative paper titles complete rather than truncating them into `...`
- `使用场景` crops should prefer paper-specific manual overrides across the deck when generic crop heuristics still look like teaser thumbnails
- batch one-pager generation must use an explicit paper classifier / profile; never infer paper type through naked substring checks such as `"ring" in title`, `"pen" in text`, or `"agent" in title`
- cross-paper template contamination is a hard failure: if a non-ring paper contains ring-specific mechanisms, a non-pen paper contains pen/annotation mechanisms, or a non-browser paper contains browser-canvas mechanisms, regenerate the page from paper evidence before delivery
- every one-pager must pass a content consistency gate against the current paper title, abstract, PDF evidence, method/results notes, and profile-specific blocked terms before the deck is considered deliverable

Read [references/paper-one-pager-ppt.md](references/paper-one-pager-ppt.md) whenever this mode is triggered.

## PPT Visual Authority

When the output is a real PPT deck or a slide intended to enter a Huawei-style deck:
- the cover must use `$pptx-huawei`
- the deck-wide palette must use `$pptx-huawei`
- the report should inherit the same title hierarchy, card backgrounds, footer logic, and template discipline
- the deck must start from the actual Huawei template file rather than a newly created blank deck that imitates the colors
- if `$pptx-huawei` or its template file is missing, explicitly report the dependency problem instead of falling back to a generic PPT

Default visual source of truth:
- skill: [$pptx-huawei](~/.agents/skills/pptx-huawei/SKILL.md)
- template: `~/.agents/skills/pptx-huawei/assets/templates/PPT模板-浅色版16-9.pptx`

Do not invent a separate cover style, alternate theme, or incompatible red/gray system for `hci-paper-insight`.
When laying out real slides, also inherit the body-page safe area and spacing discipline from `pptx-huawei`.

## Default Workflow

### 1. Intake the source

Accept any of the following:
- title only
- abstract
- full paper text
- figures or screenshots
- appendix or supplementary material
- DOI or paper URL

If the user provides only partial material, still proceed, but explicitly downgrade confidence.

If a DOI or URL is provided:
- Prefer primary sources such as the publisher page, ACM Digital Library page, arXiv page, or author-hosted paper.
- If browsing is unavailable or the full text is inaccessible, analyze the material already provided and state the limitation clearly.

If the corpus has already been uploaded to NotebookLM:
- use [$notebooklm](~/.agents/skills/notebooklm/SKILL.md) as an optional extraction assistant
- ask targeted questions for each paper rather than broad summaries
- especially extract: system components, input signals, model or agent pipeline, context sources, feedback channels, failure handling, study design, metrics, and actual result statements
- do not let NotebookLM-generated prose replace paper evidence; use it to locate and structure evidence

### 2. Read in six layers

Always analyze the paper through this lens:
- Research Question
- Method
- Findings
- Interpretation
- Limitation
- Translation

Read [references/analysis-framework.md](references/analysis-framework.md) when you need the full role framing and the detailed deep-reading template.

### 3. Separate evidence from inference

Always distinguish:
- `论文直接证明的`
- `作者推断的`
- `我的推断`

Never present speculation as a paper conclusion.

### 4. Judge evidence strength

For each major finding, label evidence strength:
- `强证据`
- `中证据`
- `弱证据`

Base that judgment on:
- method fit
- sample adequacy
- task realism
- variable clarity
- metric quality
- whether the result directly supports the claim

### 5. End in design translation

The final output must help product or design judgment. Always include:
- design principles
- product opportunities
- capability mapping
- device-specific translation

### 6. Enforce figure analysis when the output is slide-oriented

If the user wants a PPT page, a one-pager, or any visual research summary:
- always choose a main figure
- if the paper has a strong demo video, allow a side-by-side evidence block with the main figure
- explain why that figure is primary
- state crop and emphasis guidance
- add a caption suggestion
- treat the figure as evidence, not decoration
- if the evidence block becomes too small to read, rebalance the page before adding more text
- refine use-case image crops per paper so the upper-right visual reads like a product example, not a full teaser thumbnail

### 7. Use visual information in report and section pages

If the user wants a report, chapter, or trend page:
- do not rely on text-only chapter summaries
- add at least one meaningful visual structure such as a matrix, taxonomy, comparison chart, pipeline diagram, timeline, or trend map
- prefer visuals reconstructed from paper evidence before decorative graphics
- keep visual density aligned with the rest of the deck
- keep the page visually compatible with `$pptx-huawei` cover and body pages
- for paradigm-section pages, default to the manually refined survey pattern: top-left synthesis, top-right paper mapping, and four bottom mechanism cards with icon-supported explanations

If the source material lacks enough visuals:
- first synthesize a chart from extracted paper attributes
- then optionally generate supporting icons or small visual anchors using `$nano-banana`
- keep the generated visual stylistically consistent with the gray-white base and red accent system

## Output Contract

For full paper deep-reading requests, default to this structure:

1. 论文基本信息
2. 一句话结论
3. Research Question
4. Method
5. Findings + evidence strength
6. Insight
7. Limitation
8. Translation
9. 对不同设备/场景的转译建议
10. Expert Verdict

When useful, use this sentence pattern for the top-line judgment:

`[论文名] 的本质不是在做 [表层对象]，而是在回答 [更深层的交互 / 认知 / 协作 / 系统问题]。`

Then explicitly state whether the increment is mainly:
- `理论增量`
- `方法增量`
- `系统增量`
- `设计增量`

For full-report requests, default to this structure:

1. 开场总论
2. 趋势总览
3. 趋势章节页
4. 章节内论文 one-pager
5. 最终总结与转译

In this mode:
- organize the deck as `总 → 分 → 总`
- every trend chapter needs a chapter opener page
- every paper detail page should use the one-pager logic
- trend-section pages should contain visual evidence, not just prose blocks
- the whole deck should use `$pptx-huawei` cover, contents, body-page system, and ending page

For trend-section requests, default to this structure:

1. 章节标题与一句话判断
2. 趋势定义与核心矛盾
3. 代表论文映射
4. 图表或视觉结构
5. 对设计/产品/系统的章节级启示
6. 与后续论文页的连接句

For single-slide PPT requests, default to this structure:

1. 页面标题
2. 卡片1｜论文概要
3. 卡片2｜研究方法
4. 卡片3｜核心 Figure
5. 卡片4｜实验结果 / 关键结果
6. 卡片5｜总结和启示
7. 版式建议

In this mode:
- do not just translate the abstract
- do not underwrite
- do not omit method details
- do not omit figure analysis
- keep the page dense enough to support real presentation use
- keep layout fit realistic by controlling repetition, paragraph length, and font scale
- do not let framework labels such as `论文直接强调` or `作者主张` replace real result bullets
- do not expose the analysis framework as the page’s visible structure unless the user explicitly asks for that style

## Fallback Rules

### If only the abstract is available
- Focus on question, claimed method, claimed contribution, and likely limitations.
- Mark all evidence judgments as provisional.
- Do not overstate product implications.

### If only figures or screenshots are available
- Infer the paper type and likely method carefully.
- State clearly which judgments are based on visual artifacts rather than full text.

### If the paper is mostly a system/demo/prototype paper
- Evaluate novelty, interaction model, and evaluation sufficiency separately.
- Do not confuse a working prototype with validated user value.

### If the paper is empirical but weak
- Say so directly.
- Explain whether the weakness is sample size, task design, duration, ecological validity, or interpretation.

## Tone

Write with:
- professional judgment
- evidence discipline
- structured explanation
- design and product orientation

Avoid:
- hype language
- empty praise
- vague summary without evidence

## References

- Huawei PPT visual source of truth:
  [$pptx-huawei](~/.agents/skills/pptx-huawei/SKILL.md)
- Full report and trend-section workflow:
  [references/full-report-mode.md](references/full-report-mode.md)
- Full role framing and detailed template:
  [references/analysis-framework.md](references/analysis-framework.md)
- Single-slide PPT one-pager rules:
  [references/paper-one-pager-ppt.md](references/paper-one-pager-ppt.md)
- Short daily-use prompt:
  [references/quick-prompt.md](references/quick-prompt.md)
- Visual layout guidance for report or canvas output:
  [references/visual-guidelines.md](references/visual-guidelines.md)
