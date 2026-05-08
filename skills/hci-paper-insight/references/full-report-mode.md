# Full Report Mode

Use this reference when the user wants a full HCI report built from multiple papers, a trend-based deck, or a chapter opener page before paper one-pagers.

## Purpose

This mode turns a batch of HCI papers into one coherent report rather than a pile of isolated summaries.

For actual deck generation, the visual system must be inherited from [$pptx-huawei](~/.agents/skills/pptx-huawei/SKILL.md), especially the cover, contents page, content-page shell, ending page, and Huawei branding palette.

The default macro structure is:

`总 → 分 → 总`

- first `总`: opening thesis, major trends, why this corpus matters
- `分`: trend chapters, each followed by paper one-pagers
- final `总`: synthesis, design translation, product and system implications

## Three-Layer Report Logic

### 1. Report Layer

Goal:
- define the report thesis
- cluster papers into trends
- create chapter order
- maintain narrative continuity

Expected sections:
- 封面
- 会议概览 / Conference Context（when applicable）
- 总览结论 / Executive Thesis
- 趋势总览 / Trend Overview
- 趋势章节 1..N
- 每个章节下的论文 one-pager
- 全局总结 / Final Synthesis
- 封底

Cover and ending-page rule:
- use the `pptx-huawei` template cover and end page
- do not invent a separate research-report cover language
- the report should look like one Huawei deck from first page to last page

Conference-context rule:
- when all papers come from the same conference or venue, add 1 to 2 pages of conference context before entering the paper chapters
- these pages should explain the venue, year, submission or acceptance signal if available, and major topic shifts
- they should not repeat the later trend chapters; they should orient the reader at corpus level

### 2. Trend-Section Layer

Goal:
- explain why these papers belong together
- define the trend and the underlying interaction shift
- give the reader a visual anchor before entering paper details

Each trend section page should answer:
- this trend is about what?
- why is it emerging now?
- what interaction contradiction does it address?
- which papers represent it?
- what system or product direction does it imply?

### 3. Paper Layer

Goal:
- provide one dense one-pager for each paper
- preserve paper-specific evidence and nuance

Use [paper-one-pager-ppt.md](paper-one-pager-ppt.md) for the paper page itself.

## Trend Clustering Rules

Cluster papers by one or more of:
- interaction modality
- usage scenario
- technical path
- research question
- design tension
- user mechanism

Good trend titles are:
- specific
- interpretable
- useful for product and design teams

Avoid trend titles that are:
- too broad
- just keyword bags
- only method labels without insight

## Conference Context Pages

When the corpus is a single conference, journal special issue, or tightly bounded venue slice, add conference-context pages such as:

1. 会议概览
   - venue positioning
   - year, place, scale, or participation signal when available
   - what makes this year worth reading

2. 主题演化 / Topic Shift
   - compare this year with prior year or prior framing when source evidence exists
   - surface newly strong directions such as multimodality, accessibility, embodied interaction, trust, or agent UX

Good conference-context visuals:
- year-over-year topic shift matrix
- venue track map
- submission / acceptance / attendance trend when supported
- theme evolution comparison

Avoid:
- generic venue introduction copied from the website
- decorative conference filler pages with no analytical role
- unsupported numbers added just to make a chart

## Trend Section Page Requirements

Each chapter opener page must include:

1. 章节标题
2. 一句话章节判断
3. 趋势定义
4. 代表论文列表或映射
5. 至少一个图表或视觉结构
6. 章节级设计 / 产品 / 系统启示
7. 过渡到后续论文页的连接句

It must not rely on:
- tiny concept cards with only one short phrase each
- a row of paper-name chips as the main mapping device
- separate cards for labels that should have been merged into a stronger synthesis block

Default manually refined survey structure:
- title line: `范式 N 综述 · [中文范式名]`
- subtitle line: concise English paradigm name
- top-left card: `本章总结`, written as 2 dense paragraphs that define the interaction shift and why it matters
- top-right card: `代表论文映射`, a table with full paper titles and complete mechanism sentences
- lower row: four `关键机制` cards, each with a black line icon or icon pair, bilingual mechanism title, and 2 to 3 concrete mechanism notes

The lower mechanism cards should explain the chapter, not merely decorate it. Each card should capture one reusable design or system pattern surfaced across the papers.

If icons are needed:
- prefer simple black line icons
- use [$nano-banana](~/.agents/skills/nano-banana/SKILL.md) for custom icon generation when the built-in visual vocabulary is insufficient
- keep icons small, monochrome, and concept-matched
- do not use colorful illustrative icons that break the Huawei report style

## Visual Requirements For Trend Pages

Trend pages should not be text-only. They need visual information that helps scanning and reasoning.

Preferred visual forms:
- paper-to-trend matrix
- taxonomy
- capability map
- timeline
- comparison chart
- quadrant
- interaction loop diagram
- scenario map
- signal-strength table

Use visuals to express:
- cluster membership
- contrasts between paper families
- maturity or evidence strength
- capability implications
- device or scenario coverage

The visual language of these charts must stay inside the Huawei deck system:
- Huawei red as primary emphasis
- white page background
- light-grey cards
- restrained grayscale support tones
- no off-system theme colors

Trend pages must justify every visual block. A chart or table is not useful merely because it fills space.

## Template-Aware Layout Budget

When building real PPT slides inside the Huawei template shell, assume the content page is a 10" × 7.5" canvas with:
- page margin: `0.3"`
- standard card gap: `0.15"`
- title zone above the content grid
- footer zone reserved by the template master

Preferred safe area for trend-section body content:
- `x: 0.3`
- `y: 1.2`
- `w: 9.4`
- `h: 5.6`

Do not push chapter graphics or text into the footer region.

## Preferred Trend-Section Layouts

### Layout D: Manual Survey Synthesis Page

Use this as the default for paper-survey section pages.

- Header: `x: 0.35, y: 0.42, w: 12.3, h: 0.65`
- English subtitle: `x: 0.6, y: 1.02, w: 7.5, h: 0.24`
- Top-left synthesis card: `x: 0.3, y: 1.32, w: 5.25, h: 2.45`
- Top-right mapping card: `x: 5.75, y: 1.28, w: 7.25, h: 2.5`
- Bottom mechanism cards: four equal cards from `x: 0.3` to `x: 13.0`, `y: 3.9`, `h: 2.9`, with even gaps

Recommended mapping:
- top-left = `本章总结`
- top-right = `代表论文映射`
- bottom four cards = reusable mechanisms, each with icon, bilingual mechanism title, and concrete notes

This layout should feel like a chapter-level synthesis page. It should be denser than a divider page and less fragmented than a dashboard.

### Layout A: 1x2 Analysis + Visual

Use when the chapter has one dominant chart and one dominant interpretation block.

- Card L: `x: 0.3, y: 1.2, w: 6.2, h: 3.2`
- Card R: `x: 6.65, y: 1.2, w: 3.05, h: 3.2`
- Bottom full-width card: `x: 0.3, y: 4.55, w: 9.4, h: 1.95`

Recommended mapping:
- left = matrix / taxonomy / chart
- right = trend definition + one-line judgment
- bottom = chapter implications + transition line

### Layout B: 2x2 Grid

Use when the chapter needs balanced treatment of trend definition, paper mapping, chart, and implication.

- Top-L: `x: 0.3, y: 1.2, w: 4.55, h: 2.4`
- Top-R: `x: 5.0, y: 1.2, w: 4.7, h: 2.4`
- Bot-L: `x: 0.3, y: 3.75, w: 4.55, h: 2.4`
- Bot-R: `x: 5.0, y: 3.75, w: 4.7, h: 2.4`

Recommended mapping:
- Top-L = trend definition
- Top-R = paper mapping
- Bot-L = chart or visual structure
- Bot-R = chapter implication

### Layout C: Full-Width Visual Anchor + Lower Insights

Use when the trend really depends on one larger chart, quadrant, timeline, or capability map.

- Top full-width visual card: `x: 0.3, y: 1.2, w: 9.4, h: 2.7`
- Bottom-L: `x: 0.3, y: 4.05, w: 4.55, h: 2.1`
- Bottom-R: `x: 5.0, y: 4.05, w: 4.7, h: 2.1`

Recommended mapping:
- top = chart / taxonomy / roadmap
- bottom-left = narrative interpretation
- bottom-right = implications + next-page bridge

Do not use these layouts mechanically. If the top row becomes three weak label cards, merge them.

## Merge-Or-Strengthen Rule

Trend-section pages should prefer fewer, stronger blocks over many weak ones.

Merge cards when:
- one card contains only a short label or alias
- one card repeats another card’s judgment in fewer words
- the top row starts to feel like three metadata chips blown up into cards

Typical merges that are preferred:
- merge `机制别名` into `趋势定义`
- merge `章节判断` into the title or trend-definition block
- merge paper count and representative count into a stronger mapping or implication block

If a card cannot support at least one real interpretive paragraph, a structured comparison, or a meaningful visual, it probably should not be a standalone card.

## Trend-Page Content Discipline

Trend pages are synthesis pages, not mini one-pagers and not dashboard filler.

Therefore:
- the trend definition should be concise and high-signal, usually 2 short paragraphs or fewer
- the paper mapping block should help compare papers, not just list them
- paper titles inside mapping tables should be written in full and may wrap to multiple lines
- do not truncate representative paper titles into `...` when the point is to help the reader identify the actual paper
- mechanism sentences in paper mapping must be semantically complete; never end with `...`
- lower mechanism cards must include concrete mechanisms such as trigger, input, feedback, routing, context capture, control boundary, or failure recovery
- the implication block should interpret the cluster, not restate the trend definition
- the chapter opener should feel denser than a title divider page, not just prettier than one

Avoid:
- long explanatory prose that eats half the page
- tiny low-value charts built from trivial counts
- tables that only repeat labels without revealing structure
- generic captions like `count`
- top-row cards that each carry only one shallow phrase
- paper-name chips used as a substitute for real mapping
- isolated `机制别名` or `章节判断` cards that contribute less than a merged narrative block

If a chart only says “there are 6 papers and 3 are representative,” it is usually too weak to deserve chart space unless it supports a stronger comparison.

Better chapter visuals:
- role vs. evidence matrix
- paper family taxonomy
- modality vs. context map
- contribution-type distribution
- maturity vs. transferability quadrant
- capability coverage map

If the deck already includes conference-context pages, chapter pages should go one level deeper than venue overview. Do not reuse the same general claims twice.

Better chapter opener structures:
- one strong definition card + one mapping card + one implication card
- one full-width synthesis card + one comparison table + one implication block
- one visual taxonomy + one supporting narrative block + one transition block

Weak chapter opener structures:
- three short cards across the top with little substance
- large bottom card used only to hold paper chips
- aliases and labels separated into their own boxes without analytical gain

## Typography Budget For Trend Pages

Start from the Huawei template typography discipline:
- page title: follow the template shell
- card title: `12–14 pt`
- body text: `11–12 pt`
- dense labels: `10–11 pt`
- captions / source: `9–10 pt`

If the chapter page starts to overflow:
1. reduce text duplication
2. simplify paper list wording
3. move detail from the chapter page into the following one-pagers
4. only then reduce body type toward `10.5–11 pt`

Do not let the chapter page become a mini-paper page.

Keep tables and chart labels readable:
- avoid truncating paper titles so aggressively that rows stop being useful
- shorten titles intentionally or use stable aliases rather than accidental ellipsis fragments
- if a paper list is too long for readable rows, group papers into families instead of shrinking them into chips

## Visual Priority Order

When building a trend page, choose visuals in this order:

1. reconstruct charts or matrices from actual paper attributes
2. adapt or combine paper-native figures if they genuinely help synthesis
3. generate a supporting illustration only when the section still lacks a strong visual anchor

Generated imagery should never replace evidence-bearing charts when evidence can be charted.

## Image Generation Policy

If the trend section needs a hero visual, metaphor image, or background support:
- prefer the available `imagegen` skill in this environment
- keep prompts aligned with the report style: gray-white base, restrained enterprise look, red accent, minimal clutter
- use generated imagery as supporting context, not as the primary evidence block

If another image-generation skill is installed later, it may be used as an optional alternative. Do not assume it exists.

## Style Consistency

All report layers must share one visual system:
- `pptx-huawei` cover and page-shell language
- Huawei red accent
- white + light-grey card system
- high-density cards
- consistent title hierarchy
- consistent labeling for papers and chapters
- consistent chart color logic

Trend pages can be slightly more visual than paper pages, but they should still feel like the same deck.

Template lock for real PPT:
- cover / contents / content pages / ending page should follow `~/.agents/skills/pptx-huawei/assets/templates/PPT模板-浅色版16-9.pptx`
- if a user explicitly switches to another Huawei-compatible template, that template becomes the new shell
- do not mix multiple cover styles in one report

## Recommended Output For Full Report Requests

### 1. 报告级规划
- 报告主命题
- 趋势章节划分
- 章节顺序
- 每章包含论文

### 2. 开场总论
- 会议或语料最重要的总体判断
- 关键趋势概览
- 对产品 / 交互 / 系统的总启示

### 3. 每个趋势章节页
- 章节标题
- 一句话判断
- 趋势定义
- 代表论文
- 视觉图表建议
- 章节级启示

### 4. 每篇论文页
- 用 one-pager 结构输出

### 5. 结尾总论
- 横向比较
- 研究空白
- 可落地方向
- 中长期能力建设方向

## Recommended Output For Trend-Section Requests

### 页面标题
- 章节标题：
- 一句话章节判断：
- 章节内代表论文：

### 卡片1｜趋势定义
- 这个趋势在回答什么问题：
- 核心交互矛盾：
- 为什么现在重要：

### 卡片2｜论文映射
- 论文分组：
- 各组代表贡献：
- 相互差异：

### 卡片3｜图表或视觉结构
- 推荐图表类型：
- 纵轴 / 横轴 / 维度：
- 图中要表达的核心关系：
- 高亮建议：

### 卡片4｜章节启示
- 对 HCI 的启示：
- 对 AI / 交互设计的启示：
- 对产品 / 系统能力的启示：

### 卡片5｜承上启下
- 本章之后为什么要看这些论文：
- 后续 one-pager 应该分别证明什么：

## Decision Rules

When the corpus is large:
- compress the number of trends
- keep chapter titles sharper
- avoid one chapter becoming a dumping ground

When the corpus is small:
- still preserve the `总 → 分 → 总` logic
- use fewer trend chapters
- make the chapter pages more interpretive rather than mechanically clustered

## Quality Check

Before finalizing, verify:
- does the report have a real thesis instead of only summaries?
- does each chapter page help the reader enter the section quickly?
- do chapter visuals carry information rather than decoration?
- do one-pagers inherit the same visual language?
- does the deck end with a real synthesis rather than a weak recap?
- is the chapter chart genuinely explanatory rather than filler?
- is the mapping table readable enough to support comparison?
- is the chapter definition shorter and sharper than a paper overview would be?
- are weak label cards merged instead of inflated into standalone blocks?
- is the paper list doing real mapping work instead of behaving like a tag cloud?
