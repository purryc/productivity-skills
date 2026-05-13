# Call Guide

Use natural language. The key is to name the content engine, mode, style, density, and output target when you know them.

## Universal Pattern

```text
Use [content engine] mode: [mode].
Inputs are [files / notes / pasted text].
Style: [apple_whiteboard / apple_blackboard / huawei_white_gray_red].
Density: [L1 / L2 / L3 / L4].
Output: [slidev / pptx / pdf / docx].
Use imagegen only for layout master and visual assets; keep body text editable.
```

## Design Communication

Design proposal:

```text
用 design-communication mode: design_proposal，把这些想法整理成一个设计方案展示。风格 apple_whiteboard，密度 L3，输出 Slidev + editable PPTX。先生成 Quality Brief，再走 imagegen layout master 和 Slidev 可编辑重建。
```

IXD specification:

```text
用 design-communication mode: ixd_specification，把这个交互方案整理成工程可读的交互规格，包含入口、状态、主流程、异常场景和验收标准。输出 PPTX + PDF。
```

## Paper Research

Single paper:

```text
用 paper-research mode: one_pager，精读这篇论文，整理研究问题、方法、系统机制、实验结果、局限和产品启发。风格 huawei_white_gray_red，输出一页 PPTX。
```

Survey report:

```text
用 paper-research mode: survey_report，把这些论文做成高密度综述报告。每页必须有判断、证据、机制解释和启示。输出 Slidev + PPTX + PDF。
```

## Competitive Research

Product deep dive:

```text
用 competitive-research mode: product_deep_dive，拆解这个产品的商业层、用户层、技术层、能力层和数据基础。风格 huawei_white_gray_red，密度 L4，输出 docx + pdf。
```

Competitor matrix:

```text
用 competitive-research mode: comparison_matrix，比较这些竞品。不要只列功能，要说明用户为什么买、为什么留存、替代方案和预算打开因素。输出可编辑 PPTX。
```

## User Research / Persona / Scenario

Persona and scenarios from AI chat markdown:

```text
用 user-research-synthesis mode: persona_scenario_synthesis，把这些 AI 聊天 markdown 整理成人群画像、场景故事卡和 imagegen 视觉提示。生成图只做代表性视觉，标记 [GENERATED_VISUAL]，正文全部可编辑。
```

Journey opportunity map:

```text
用 user-research-synthesis mode: journey_opportunity_map，把这些访谈和用户反馈整理成用户旅程、断点、证据、机会点和产品动作。输出 Slidev + PPTX。
```

Research report:

```text
用 user-research-synthesis mode: research_report，把这些用户研究材料整理成汇报：核心结论、证据基础、关键发现、用户分群、场景、机会点和下一步验证。
```

## Patent PRB

```text
用 patent-prb mode: prb，把这个功能整理成专利 PRB。包括 prior art、novelty、embodiment、technical benefits、discoverability、avoidability 和机制级 flowchart。风格 huawei_white_gray_red，密度 L4，输出 Slidev + editable PPTX + PDF。
```

## Language Modes

```text
language_mode: zh
language_mode: en
language_mode: zh_en_versions
```

`zh_en_versions` means two full deliverable sets with the same structure, not mixed bilingual text on one page unless explicitly requested.
