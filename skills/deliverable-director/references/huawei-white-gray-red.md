---
name: huawei-white-gray-red
description: "华为白灰红 style pack：用于高密度研究、竞品、用户研究和 PRB 交付物的模板、配色、卡片、图表、流程图与 QA 规则。"
---

# Huawei Style Universal Layout Engine (V2.1)

> **核心理念：内容与样式分离。** 本系统不审阅内容主题，仅根据输入素材的逻辑结构自动匹配布局模板。无论用户提供的是AI行业报告、医疗市场分析还是产品竞品对比，统一按本系统的卡片化规范输出华为咨询风格PPT。

## Role Boundary

This file is the visual/token/template authority for the `huawei_white_gray_red` style system only. It is not the global presentation aesthetic router.

For new or redesigned Slidev/PPTX/PDF work, first use `$deliverable-director` to produce the `Quality Brief`: task type, style system, density level, evidence ledger, page argument map, imagegen-first route, and QA gates. Then apply this style pack only when the selected style is `huawei_white_gray_red`.

Default high-quality route: `deliverable-director -> imagegen layout master -> Slidev editable reconstruction -> editable PPTX -> PDF`. Direct `pptx` generation remains valid for template operations, batch decks, native shape reconstruction, existing PPT editing, and file-level QA, but it is not the first-choice aesthetic generator when visual quality matters.

## Quick Reference

| Task | Guide |
|------|-------|
| Technical PPT API (create/edit) | Read `/Users/hmi/.agents/skills/pptx/` |
| Visual design system | This file |
| Execution protocol (pre-generation) | [Execution Protocol](#2-execution-protocol) |
| Content-to-layout mapping | [Dynamic Logic Mapping](#3-dynamic-logic-mapping) |
| Color tokens | [Color Palette](#5-color-palette) |
| Typography scale | [Typography](#6-typography) |
| Card layout rules | [Card Architecture](#7-card-architecture) |
| Process flow pattern | [Process Flows](#8-process-flow-pattern) |
| Data & Charts | [Data & Charts](#10-data--charts) |
| Theme & template lock | [Template Light 16:9](#181-template-light-169-封面目录封底页脚) / [Dark Theme](#183-dark-theme-mode-仅用户明确指定时启用) |
| Bundled template path | `skills/deliverable-director/assets/huawei/templates/PPT模板-浅色版16-9.pptx` |
| Web assets & images | [Web Assets](#11-web-assets--image-workflow) |
| Citations & compliance | [Citations & Compliance](#12-citations--compliance) |
| Construction rules | [Native PPT Rules](#13-construction-rules) |
| Page build order | [Page Build Logic](#14-page-build-logic) |
| Pre-delivery QA | [QA Checklist](#15-qa-checklist) |
| Automated QA gate | [QA Script](#17-automated-qa-script) |
| Standalone execution | [Standalone PPT Workflow](#16-standalone-ppt-workflow-无需外部-pptx-skill) |

---

## 1. Design Principles (设计原则)

- **Style**: Serious, professional, restrained — consulting-grade strategic report. Keywords: 简约大气 / 高信息密度 / 卡片式结构 / 强逻辑分区 / 专业克制.
- **Core Strategy**: 内容与样式分离。AI 需将用户素材拆解为逻辑模块，而非机械填充。本系统是一个"排版引擎"，不限定内容主题。
- **Structure Ownership**: 章节结构由用户提供的 structure prompt 决定；本 skill 只负责视觉实现与密度达标，不得擅自改章序、改章名、增删章节。
- **Purpose**: Standalone readable document, not a presentation aid. Treat every slide as a report page that must be fully understood without a speaker.
- **Content density**: High. Cards must be filled with substantive analysis, data points, or explanatory text. Never leave near-empty cards. High density but structure must not feel crowded.
- **Source fidelity**: Strictly organize, condense, merge, and restate the user-provided material. Do not invent facts, numbers, dates, product capabilities, customer quotes, citations, benchmarks, or case studies that are not supported by the source pack.
- **Color discipline**: Maximum 4 distinct colors per slide. Build every slide from the palette below — do not introduce new colors.
- **Harmony rule**: White + card-grey + dark-grey + brand-red. Lighter near-variants of these anchors are permitted as supporting tones. Keep it cohesive.
- **Visual hierarchy**: White page background does not mean white naked layout. Content modules should still be grouped into light-grey cards to create strong reading hierarchy on the white canvas.
- **Theme policy**: Default to the light Huawei template with white content pages. Dark theme is opt-in only and must follow the Huawei branding guideline dark palette rather than an arbitrary blue conference theme.
- **Template lock**: In default mode, cover / contents / content pages / ending page must come from the bundled Huawei template masters. If the template cannot be found or loaded, stop and report the problem instead of improvising a new cover.
- **Footer integrity**: In template mode, page numbers and footer text must come from the template master. Never draw a manual page number, never reuse a rasterized background that bakes in a static page number, and never allow all content pages to show the same page number.
- **TOC integrity**: The TOC must map 1:1 to top-level sections in order and include each section's start page number. Never generate a decorative TOC that is out of sync with the actual section sequence.
- **Standalone operation**: This skill is expected to complete Huawei PPT work on its own. Do not wait for another PPT skill before starting. Only consult an external PPT reference if blocked on a low-level file-format issue.
- **Output hygiene**: Intermediate renders, QA screenshots, extracted slide JPGs, markitdown text dumps, and temporary asset copies must go into a temporary working directory and be deleted before delivery. Final delivery keeps only the finished `.pptx` and `.pdf` unless the user explicitly asks to retain intermediates.
- **Prohibited**: emoji, decorative illustrations, visual effects, ornate layouts, emotionally charged expressions, gradients, neon, and high-saturation colors outside the approved palette.

---

## 2. Execution Protocol (执行协议 — 强制流程)

在生成任何 `pptxgenjs` 代码之前，必须在对话中显式输出以下"规划清单"。此协议确保AI先规划再动手，避免盲目填充内容。

### Step 0: Template & Theme Lock（模板与主题锁定，最高优先级）

在做任何内容拆解前，先锁定模板与主题：

- 默认主题为 `LIGHT`，且**必须**使用 `skills/deliverable-director/assets/huawei/templates/PPT模板-浅色版16-9.pptx`
- 默认模板页序：封面=`探索` → 目录=`1_Contents page` → 正文=`1_Chinese text page` → 封底=`End page`
- 未经用户明确要求，**禁止**改用深色封面、深蓝色会议风封面、渐变背景封面
- 若用户明确要求 `dark / 深色`，才允许切换为深色主题，并必须参考华为 branding guideline 第 106 页；不得自由发挥成“科技蓝”大屏发布会风格
- 若模板资源缺失、布局名不匹配、或母版无法读取：立即报告问题；**禁止**跳过模板直接白板作画

### Step 0.5: User-Specified Source Roles（多素材来源角色，以用户指定为准）

当输入包含多个常见文档类型（如 `pptx / md / pdf / docx`）时，优先级**由用户指定**，不是由 skill 自行猜测。

可接受的用户指定方式：

- `Structure Source`：哪个文件决定章节结构、页序、章名
- `Evidence Source`：哪个文件决定事实、数据、引用、口径
- `Reference-only Source`：哪个文件只做风格、表达、示例参考，**不作为事实来源**
- `Template Source`：哪个文件只提供模板、视觉骨架或页面形式

执行规则：

- 若用户明确指定来源角色，必须严格遵守，不得重判
- 若多个来源冲突，按用户指定的 `Evidence Source` 优先，不得拿 `Reference-only Source` 覆盖事实
- 旧 PPT 默认不自动视为事实来源，除非用户明确指定
- 若用户未指定，才允许在计划阶段提出默认推断，但输出时必须说明该推断
- 若结构来自 A、数据来自 B、表达参考来自 C，最终 deck 必须按 A 的结构组织、按 B 的证据落页、只参考 C 的呈现方式

### Step 0.6: Information Completeness Gate（缺信息先补，避免返工）

在开始生成之前，先判断用户是否已经提供了**足以稳定出片**的信息。
若缺少会显著影响结构、风格、密度或事实边界的关键参数，**先提示补充，再开始生成**；不要带着高返工风险直接做。

#### 0.6.1 必查字段

| 字段 | 说明 | 缺失时动作 |
|------|------|-----------|
| `Task Type` | proposal / 洞察报告 / 汇报稿 / 评审材料 / 路演稿 | 若缺失，必须先问 |
| `Audience` | 面向谁：专家、管理层、工程团队、设计师等 | 若缺失，必须先问 |
| `Mode` | `EXEC` 或 `FULL` | 若缺失，可推断，但必须显式确认 |
| `Structure Source` | 哪个文件决定章节结构 | 多素材时若缺失，必须先问 |
| `Evidence Source` | 哪个文件决定事实、数据、引用 | 多素材时若缺失，必须先问 |
| `Theme` | 浅色/深色 | 若缺失，默认浅色，不必追问 |
| `Template Source` | 用哪个模板 | 若缺失，默认华为浅色模板，不必追问 |
| `Density Target` | 普通密度 / 高密度阅读型 / 参考某张图 | 若缺失，可按华为阅读型默认，但建议追问 |
| `Output Count / Budget` | 目标页数或大致范围 | 若缺失，可按 mode 推断，不必阻塞 |

#### 0.6.2 哪些情况必须先补问

遇到以下任一情况，必须先暂停生成并向用户索取补充信息：

- 多素材输入，但没有说明 `Structure Source` 和 `Evidence Source`
- 用户要求“按某种风格做”，但没有说明是 `EXEC` 还是 `FULL`
- 用户要求“做 proposal / 汇报 / 洞察总结”，但未说明目标受众
- 用户给了参考图或参考 PPT，但没有说明它是 `Reference-only` 还是事实来源
- 用户提到“不要返工/严格按我说的来”，但输入中仍存在结构、证据来源或模板归属不清

#### 0.6.3 哪些情况可以默认，但要显式回显

以下信息可以默认，不必阻塞，但必须在开工前回显给用户：

- `Theme` 未指定：默认 `LIGHT`
- `Template Source` 未指定：默认华为浅色模板
- `Mode` 未指定：短材料默认 `EXEC`，长报告默认 `FULL`
- `Density Target` 未指定：默认“华为阅读型高密度”

#### 0.6.4 补问信息格式（固定模板）

若缺信息，使用最短模板回显，不要散问：

```text
生成前还缺 2-4 项关键信息，请补充：
- Task Type:
- Audience:
- Structure Source:
- Evidence Source:
- Mode: EXEC / FULL
- Density Target: 普通 / 高密度阅读型 / 参考某张图
```

规则：

- 只问会影响结果的缺口，不要把默认项也一起追问
- 一次最多追 6 项，优先问最影响返工的字段
- 若用户已经隐含表达了答案，先用回显确认，不要重复追问
- 用户补充后，先回显“已锁定参数”，再开始生成

### Step 1: Logic Mapping（逻辑拆解）
将用户提供的原始素材（无论主题）强制拆解为逻辑模块：
- 识别其中的 **事实(Fact)**、**洞察(Insight)**、**流程(Process)**、**对比(Comparison)**、**策略(Strategy)** 模块
- 输出结构化清单：每个模块对应一个 Slide Title + Card A/B/C

### Step 1.5: Canvas Visual Lock（画布视觉锁定，新增强制）

在内容排版前，先锁定整套画布视觉语言。不要把“清理模板残留”误解为“取消卡片层次”。

- 页面底色：纯白 `#FFFFFF`
- 内容容器：分析模块默认进入浅灰色直角卡片，不裸露漂浮在白底上
- 主卡片底色：`#F5F7FA`
- 辅卡片 / Visual Card 底色：`#EFF2F5`
- 正文：深黑 `#000000`
- 强调色：红色，仅用于页标题、关键结论、KPI、箭头、左侧强调条
- 卡片之间必须有清晰物理间隔，不得粘连；白底本身就是留白层级的一部分
- 若页面存在 `Fact / Value / Insight / Comparison / Strategy` 模块，优先做成并列或栅格卡片，而不是白底散点文本
- 若页面存在流程或用户链路，优先用水平灰色流程块 + 红色连接箭头
- 若页面存在截图或配图，图片应嵌入灰色 Visual Card，或作为独立卡片并列展示
- 如果对象是抽象概念，可用 Material Design 风格 flat icon 高度概括；颜色不超过两种
- 如果是场景/人物/产品界面，优先真实照片、真实 UI 截图或写实渲染图

### Step 1.6: HCI / AI Hardware Analysis Lens（行业分析子模式，按任务触发）

当任务属于以下任一类型时，自动启用本分析镜头：

- `竞品分析`
- `展商 / 产品 / 方案对比`
- `论文 feature / 技术能力拆解`
- `下一代 HCI / AI 硬件 / I/O 设备分析`

启用后，默认人格与方法如下：

#### Role

你是一位深耕 **下一代人机交互（HCI）与 AI 硬件协同** 领域的资深战略专家。
分析对象不限于屏幕或头显，而涵盖任意输入/输出（I/O）设备：可穿戴、环境计算硬件、具身智能终端、交互外设、感知与反馈模块。

#### Core Logic

从三个维度做拆解：

1. **Fact（事实 / 技术底座）**
   - 硬件形态（Form Factor）
   - 传感模组（Sensors）
   - 执行器 / 显示层（Actuators / Display）
   - 算力与 OS / Agent 架构
2. **Value（价值 / 效能与商业）**
   - 是否比传统 GUI / 触控更高效
   - 解决的是认知负荷过载、操作链路冗余，还是物理世界数字化问题
   - 是一次性 demo，还是具备规模化商业落地确定性
3. **Insight（洞察 / I/C/F 模型）**
   - `Input`：显性 / 隐性输入带宽
   - `Context`：环境、用户状态、位置、任务语义感知
   - `Feedback`：视觉 / 音频 / 触觉 / 物理反馈闭环
   - `Agentic`：被动等待指令，还是主动预测需求并触发服务

#### Tone & Style

- 名词化、克制、专业、反营销腔
- 关键词优先：`交互带宽 / 认知负荷 / 多模态融合 / 意图预测 / 体验闭环`
- 禁止空洞评价：如“震撼”“完美”“颠覆一切”

#### 适用页面模板

若单页聚焦一个产品 / 技术方向，优先使用以下结构：

- `标题：厂商 / 产品名 - 一句话结论`
- `Fact：技术底座`
- `Value：用户价值与场景重构`
- `Insight：交互范式深度解构`
- `战略判断与评价`

#### HCI 行业分析专用约束

- 一句话结论必须定义其属性：`感知层突破 / 交互范式重构 / 形态微创新 / 系统集成增强`
- `Value` 段必须回答“是否比传统 GUI / 触控更高效”，不能只写功能清单
- `Insight` 段优先显式写出 `Input / Context / Feedback / Agentic`
- 若素材不足以支持“减少了 X 步操作”这类量化判断，明确写“未给出量化证据”，不要脑补
- 对论文 feature 拆解，优先判断其属于：`输入增强 / 上下文感知增强 / 反馈闭环增强 / Agentic 前移`

### Step 1.7: Concept Proposal Mode（概念型 proposal / demo 叙事，按任务触发）

当任务包含以下目标时，自动启用本模式：

- `proposal / 新方案提案 / 概念设计汇报`
- `竞品类分析 + 自家方案提出`
- `demo story / 演示脚本 / 场景旅程`
- `论文 feature -> 产品化方案`

启用后使用以下排版与叙事规则：

#### 总分结构

- 先总后分：先给总判断 / 理想旅程 / 总体架构，再展开分案例、分模块、分演示
- 提案章节优先顺序：
  - `Why now / 用户痛点与机会`
  - `Ideal journey / To-be 目标体验`
  - `System architecture / Capability stack`
  - `Demo case A / Demo case B`
  - `Roadmap / Risks / Next step`

#### 去重与合页

- 若两页复用同一张图或承担相同分析功能，优先合并为一页，而不是机械保留双页
- 合并时保留信息密度更高的文本叙述，删除重复视觉
- 同一对象若已在前文充分展示，后续再出现时必须承担新功能：如“证据”“流程”“架构”“风险”，否则不应重复放图

#### 图形选择优先级

- 若没有真实数值比较或柱高不承载定量意义，**禁止**为了“像报告”硬塞 bar chart
- 顺序、职责、阶段、依赖关系：优先 `flow chart / architecture diagram / journey map`
- 只有真实可比数据时才用 `bar / line / pie`
- 表格若信息已经足够，且同页仍偏枯燥，可补一张架构图或流程图承担“关系解释”

#### Journey / Proposal 页模板

当页面目标是“理想用户旅程 / To-be 方案”时，优先采用：

- 上半区：横向旅程流程（带 icon）
- 下半区：按阶段对应的结构化说明，至少包含：
  - `用户输入`
  - `用户感知`
  - `系统生成对象`
  - `必须支持的操作`
  - `技术底座`

#### Demo Case 三页模板

若页面目标是“主观任务 / 结构化任务”的 demo 提案，优先采用三页结构：

1. `Overview page`
   - 左半：`As-is` 当前痛点与用户流程
   - 右半：`To-be` 新 propose 路径
   - 配一张面向目标人群和使用场景的说明图
2. `Storyboard / Flow page`
   - 用 6 个连续画面或 6 个模块展示完整演示链路
   - 每张小图下方必须有 1 行用途说明
3. `Video / Motion page`
   - 说明视频如何把 6 张图串成故事
   - 若需要生成新视频，可调用 `veo` 或 `remotion-video-toolkit`

#### 视觉增强

- 用户需求、场景旅程、能力模块页可使用 Material Design 风格 flat icon 增强信息辨识
- 若现有素材中没有合适 icon / 插图 / 代表性 persona 或场景图，可调用 `imagegen` 或 `nano-banana` 生成克制、写实、无正文长文本的视觉资产
- icon 只承担结构提示，不得喧宾夺主；优先放在流程节点、模块标题、journey 阶段标签处
- 生成的人物/场景图必须标记为 `[GENERATED_VISUAL]`，只代表场景表达，不替代研究证据或用户原话

### Step 2: Asset Planning（素材规划）
- 每一个包含"数据/趋势/百分比"的模块 → 规划为 **Chart Card**（必须用 `addChart`）
- 每一个包含"品牌名/产品名/场景描述"的模块 → 规划为 **Visual Card**（搜索 Logo/UI/场景图）
- 提取所有数值数据点（KPI、时间序列），记录用于填入 `addChart`
- 输出前必须有 **Image Coverage Matrix**，至少包含：
  - `Persona 真人图`（若内容含用户画像章节）
  - `竞品 UI 截图`（若内容含产品/定价/流程对比）
  - `产品或场景图`（若页面有视觉卡片）
- 若任一应有图片类别缺失，视为生成失败，必须回到素材检索步骤补齐。

### Step 3: Search Strategy（检索策略）
显式列出需要检索的关键词（遵循 [Web Assets](#11-web-assets--image-workflow) 章节模板），格式：

```
Asset Name | 类型(Logo/UI/场景/数据截图) | 建议页码 | 搜索关键词 | 使用目的
```

### Step 4: Layout Choice（布局决策）
根据逻辑映射结果，为每页确定布局类型：1x2 图文、2x2 四矩阵、三列并排、全宽分析等。

### Step 5: Output Mode Lock（输出模式锁定，新增强制）

在生成前必须锁定输出模式和页数预算。**不同 agent 不能自行决定页数**。

| Mode | 适用场景 | 页数预算 | 要求 |
|------|----------|----------|------|
| `EXEC`（汇报版） | 管理层汇报/短会 | 12–16 页 | 高层结论优先，图表与证据页保留 |
| `FULL`（详版） | 完整报告上会/归档 | 24–32 页 | 全章节展开，含复刻、商业、生态与附录 |

**默认规则（若用户未指定）**：
- 输入是完整报告（如 docx/pdf 长文）时，默认 `FULL`。
- 输入是提纲或短文时，默认 `EXEC`。

生成前必须在计划中显式写出：
- `Mode`
- `Target slide count`
- `Expected chart count (native addChart)`
- `Expected image/screenshot count`

### Step 5.1: Structure Lock（结构锁定，新增强制）

当用户提供章节结构（structure prompt / 大纲）时，必须执行以下约束：

- 按用户给定顺序生成，不允许自动重排章节。
- 不允许新增“补充页/深度拆解页”等新章节类型来改变结构语义。
- 若需增强密度，只能在该章节内部扩写（同章新增页允许，但必须归属该章）。
- 标题命名遵循用户结构，不自行改成固定模板标题。

### Step 6: Narrative Density Plan（叙述密度计划，新增强制）

为防止“卡片有框无内容”，在生成前必须给出每章的密度计划：

- 每章至少包含：`章节结论页` + `证据/拆解页`
- 每个正文页至少满足以下结构之一：
  - `结论句(1) + 论据点(3-5) + 管理含义(1-2)`
  - `图表(1) + 图表解读(3条以上) + 决策含义(1-2)`
  - `框架/表格(1) + 关键发现(3条以上) + 风险或行动(1-2)`
- 每页优先从用户素材抽取长句事实、数字、约束、因果关系，而不是把素材压缩成短词堆叠
- 每条 bullet 建议 18–36 个中文字符，避免“短词堆叠”
- `FULL` 模式下，正文页平均有效字符建议 >=190；`EXEC` 模式建议 >=145
- 低密度页占比建议：`FULL` <25%（阈值<135字），`EXEC` <25%（阈值<105字）
- 叙述行中“具体证据行”占比建议：`FULL` >=33%，`EXEC` >=28%
- 文本页硬阈值：当页内有效文本行 >=6 时，`FULL` 单页应 >=190 字、`EXEC` 单页应 >=150 字
- 文本页弱密度占比：`FULL` <=20%，`EXEC` <=25%
- 严禁通过“页脚/底部补字”刷密度；低密度时必须回填到本页主卡片正文（结论、证据、推理、行动）中

若无法满足上述结构，优先补充事实与推理，不要先加装饰性图形。

### Step 7: Evidence Ledger（证据台账，新增强制）

在输出 PPT 之前，必须先形成“证据台账”，避免泛化结论和空话复述。台账最少包含：

| 字段 | 说明 |
|------|------|
| Chapter | 章节编号/主题 |
| Claim | 页面主结论（一句话） |
| Evidence A/B/C | 支撑证据（数据、事实、机制、对比） |
| Source File | 来源文件（md/docx/pdf） |
| Source Anchor | 来源定位（章节/段落/标题） |
| Slide Mapping | 将被使用到的页码 |

约束：
- `FULL` 模式每章至少 8 条台账记录；`EXEC` 每章至少 4 条。
- 每页至少 2 条来自台账的证据，禁止只写“观点性判断”。
- 同一句“结论模板语”跨页重复不得超过 2 次（避免灌水）。
- 若源文档不支持某个判断，直接保留为“信息不足/待补证据”，不要脑补补齐。

### Step 8: Multi-Document Distillation（多文档提炼，新增强制）

当输入为“多份文档（如 2+ md + 1 docx/pdf）”时，禁止只抽摘要，必须做三段式提炼：

1. **对齐层（Merge）**
按章节主题对齐多个文档中的同类内容，合并成统一章节包（而非按文件逐页转写）。

2. **去重层（Dedup）**
删除同义重复结论；保留“新增事实、新增机制、新增风险”。

3. **增厚层（Deepen）**
每章补齐三类信息：
- `事实密度`：至少 3 条可验证事实（数字/时间/对象）
- `机制密度`：至少 2 条因果机制（为什么会这样）
- `动作密度`：至少 2 条可执行建议（怎么做）

如果某章只剩“观点”没有“证据”，该章不可进入制图阶段，必须回到源文档继续提炼。

---

## 3. Dynamic Logic Mapping (内容逻辑 → 布局映射)

系统根据输入文本的逻辑特征自动分配模块类型和布局策略，**与内容主题无关**：

| 输入内容特征 | 推荐模块类型 | 视觉表现 (pptxgenjs 实现) |
| :--- | :--- | :--- |
| 包含百分比/增长率/规模数字/趋势 | **Fact (Chart)** | `addChart` (Line/Bar) + 红灰色调 + Source 标注 |
| 核心观点、金句、战略建议 | **Insight / Strategy** | 浅灰底色卡片 + 0.06" 红色左侧装饰条 |
| "因为…所以…"、"建议"类推论 | **Insight** | 带红色装饰条的强调卡片 |
| 时间先后、步骤、用户路径 | **Process** | 水平灰色块 + 红色连接箭头 + 16pt 步骤序号 |
| 品牌名/产品名/物理场景描述 | **Visual (Image)** | `#EFF2F5` 底色卡片嵌入图片，留 0.1" Padding |
| A 与 B 的性能/价格/参数对比 | **Framework (Table)** | 全宽卡片嵌入 `addTable`，表头加底色 |
| 包含 KPI 数字（营收/用户数等） | **Value (KPI)** | 28–36pt 红色大字 + 12pt 灰色标签 |

### 3.1 HCI / AI Hardware 专用映射（按任务触发）

当输入是交互硬件、展商方案、竞品设备、论文 feature 或 AI 外设能力时，除通用映射外，优先补充以下拆解：

| 输入内容特征 | 推荐分析标签 | 页面上必须回答的问题 |
| :--- | :--- | :--- |
| 描述硬件外形、佩戴方式、交互部件 | **Form Factor** | 这是什么形态创新，为什么不是旧设备的简单缩放 |
| 描述摄像头、IMU、眼动、肌电、麦克风等 | **Sensors / Input** | 输入带宽是否提升，显性输入是否被压缩 |
| 描述环境理解、用户状态识别、位置感知 | **Context** | 系统感知了什么上下文，这些上下文如何改变交互流程 |
| 描述显示、声音、震动、物理反馈 | **Feedback** | 反馈是否构成体验闭环，是否减少用户确认成本 |
| 描述 AI 助手、预测触发、自动执行 | **Agentic** | 是主动服务还是被动命令响应 |
| 描述量产、价格、市场、生态、开发框架 | **Commercial Readiness** | 是 demo 还是可规模化产品，落地阻力在哪里 |

### 3.2 Concept Proposal 专用映射（按任务触发）

| 页面意图 | 推荐结构 | 禁用做法 |
| :--- | :--- | :--- |
| 用户痛点 / 机会判断 | `Pain point + evidence + implication` 三段 | 只引用聊天内容当证据 |
| 理想用户旅程 | 上流程、下能力映射 | 纯大段文字、无阶段关系 |
| 系统方案 / 技术栈 | 架构图 + 职责说明 | 只有表格、没有关系图 |
| Demo case 介绍 | `As-is vs To-be` 对照页 | 只有概念口号 |
| Demo 演示链路 | 6-step storyboard / flow chart | 重复放同一张图凑页数 |
| 视频说明页 | 故事线 + 镜头连接 + 媒体路径 | 只放视频链接无解释 |

### 布局自动匹配规则

| 模块组合 | 推荐布局 |
|----------|----------|
| 1 Chart + 1 Insight | 1x2 布局（左图表右洞察） |
| 多个并列 Fact/Value / Persona / Scenario / Competitor | 自适应卡片布局，数量随输入实体变化 |
| 1 Framework (对比表) | 全宽单卡片 |
| 1 Visual + 2 Text cards | 右侧 1/3 图片 + 左侧 2/3 文字 |
| 2 Chart + 2 Insight | 2×2 网格 |

### 自适应实体 / 用户 / 场景 Archetypes

Do not copy a reference deck's exact card count. Learn the information organization and image/text relationship, then adapt to the actual number of competitors, personas, or scenarios.

| Archetype | 适用对象 | 结构要求 |
| --- | --- | --- |
| `entity_landscape_cards` | 竞品、用户类型、场景类型的全景页 | 每张卡包含名称、定位、核心行为/价值、痛点/缺口、证据/信心等级、产品启示。 |
| `entity_detail_compare` | 重点竞品/用户/场景深挖 | 允许更大图片、更多正文、事实/证据/局限/启示并列。 |
| `persona_panorama` | 多 persona 概览 | 真人或代表性图像 + 高密度字段；不为了卡片对称编造人口属性。 |
| `scenario_story_cards` | 多场景故事页 | 大图 + 当前行为链路 + 关键断点 + 产品介入点 + 输入信号 + 输出价值。 |
| `journey_opportunity_map` | 跨阶段旅程/机会 | 阶段、目标、触点、摩擦、证据、机会、行动建议。 |

Entity count rules:

- `1-2`: large visual + deep explanation.
- `3-4`: larger parallel cards with more body text.
- `5-8`: compact landscape cards with a consistent field set.
- `8+`: grouped pages or matrix page; do not squeeze all entities into one unreadable slide.

---

## 4. Universal Layout Templates (通用坐标参考)

所有布局严格遵循以下坐标系统（以 pptxgenjs 10"×7.5" 幻灯片为准）：

| 属性 | 值 |
|------|-----|
| 标准卡片间隙 | 0.15" |
| 页边距 | 0.3" |
| 全宽卡片 | `x: 0.3, w: 9.4` |

### A. 二分布局 (1x2 — Chart + Insight)

用于"左侧数据分析 + 右侧关键洞察"：

| 区域 | 坐标 |
|------|------|
| Card L (Chart) | `x: 0.3, y: 1.2, w: 6.2, h: 3.2` |
| Card R (Insight) | `x: 6.65, y: 1.2, w: 3.05, h: 3.2` |

### B. 三列等宽布局 (Three-Column Grid)

用于横向对比或并列观点：

| 区域 | 坐标 |
|------|------|
| Card 1 | `x: 0.3, y: 1.2, w: 3.0, h: 3.2` |
| Card 2 | `x: 3.45, y: 1.2, w: 3.0, h: 3.2` |
| Card 3 | `x: 6.6, y: 1.2, w: 3.0, h: 3.2` |

### C. 2×2 网格布局

| 区域 | 坐标 |
|------|------|
| Top-L | `x: 0.3, y: 1.2, w: 4.55, h: 2.4` |
| Top-R | `x: 5.0, y: 1.2, w: 4.7, h: 2.4` |
| Bot-L | `x: 0.3, y: 3.75, w: 4.55, h: 2.4` |
| Bot-R | `x: 5.0, y: 3.75, w: 4.7, h: 2.4` |

### D. 图文混排布局 (Text + Visual Card)

用于"左侧文字分析 + 右侧配图"：

| 区域 | 坐标 |
|------|------|
| Card L (Text) | `x: 0.3, y: 1.2, w: 6.8, h: 3.2` |
| Card R (Image) | `x: 7.25, y: 1.2, w: 2.45, h: 3.2` |

---

## 5. Color Palette

| Role | Name | Hex | Usage |
|------|------|-----|-------|
| Page background | White | `#FFFFFF` | Full slide background |
| Card background (primary) | Light grey | `#F5F7FA` | Main content cards, Chart Card backgrounds |
| Card background (alternate) | Soft grey | `#EFF2F5` | Visual Cards (images), secondary/nested cards |
| Primary text | Black | `#000000` | All body text |
| Accent / emphasis | Brand red | `#CC0000` | Page titles, KPI callouts, arrows, key data, card accent bars, chart highlight |
| Secondary text | Dark grey | `#333333` | Subheadings, labels, captions, chart axis labels |
| Secondary text (alt) | Mid grey | `#444444` | Secondary labels when a lighter grey is needed |
| Divider / border | Medium grey | `#D0D5DD` | Subtle separators, chart gridlines |
| Muted caption | Warm grey | `#595959` | Footnotes, metadata, Source 标注 |

**Per-slide color budget**: White + card-grey + brand-red + one supporting grey = 4 colors. Do not exceed.

**Allowable near-variants** (count as the base color):
- Lighter red `#E05050` for secondary red emphasis
- `#666666` for tertiary labels if a fourth grey tone is needed

**Strictly prohibited color types**: gradients, neon tones, high-saturation colors, multi-color fills, blue/green/purple. Every color must map to a token in the table above.

### 5.1 Huawei Branding Strict Mode（默认）

当用户要求“以华为 branding 为主 / 不要偏黄绿 / 主题色锁定”时，默认启用本模式（除非用户明确放开）：

- Brand red 改为 `#C7000B`（Huawei Red / PMS 185C）
- 灰阶优先：`#595757`, `#9FA0A0`, `#DCDDDD`, `#FFFFFF`
- 卡片底色维持：`#F5F7FA` / `#EFF2F5`
- **禁用黄色/绿色/蓝色作为主题色或强调色**
- 红色仅用于强调（标题、重点数字、引导线、强调条），不可大面积满版铺色

说明：
- 品牌手册允许在特定主题使用黄/绿/蓝，但在通用咨询汇报模板中默认不启用。
- 如果用户明确要求行业主题色（如环保主题绿色），再按例外规则放开。

### 5.2 Template Light 16:9 覆盖色（默认启用内置模板）

默认模板路径：
- `skills/deliverable-director/assets/huawei/templates/PPT模板-浅色版16-9.pptx`

当使用该模板（或用户提供同名/同结构模板）时，颜色与母版样式以模板为准：

- 页面底色：目录页 `#EBEBEB`，正文页/封底页 `#FFFFFF`
- 文字主色：`#1D1D1B`
- 品牌红：`#C7000B` / `#C00000`（模板中都出现，视作同一红系）
- 图表灰阶：`#666666` / `#929292` / `#C5C5C5`
- 图表暖色辅助：`#FBA000`（仅用于图表序列，不用于大面积背景）

约束：
- 模板模式下允许 `#FBA000` 出现在图表，但仍禁止黄/橙用于大面积卡片背景。
- 若模板和通用规范冲突，**模板优先**（尤其封面、目录、封底、页脚样式）。

---

## 6. Typography

**Global font: 微软雅黑 (Microsoft YaHei)** — apply to every text element without exception.

| Element | Size | Weight | Color | Placement |
|---------|------|--------|-------|-----------|
| Page title | 24pt | Bold | `#CC0000` | White zone, top of slide |
| Section label / date | 10pt | Regular | `#595959` | Top-right corner (optional) |
| Card subtitle | 14pt | Bold | `#000000` | Top-left inside card |
| Body text | 12pt | Regular | `#000000` | Inside card, below subtitle |
| Dense body (high-density fallback) | 9–11pt | Regular | `#000000` | Only when content volume demands it |
| KPI / data callout | 28–36pt | Bold | `#CC0000` | Centered in data card |
| KPI label | 12pt | Regular | `#333333` | Below KPI number |
| Process step number | 16pt | Bold | `#CC0000` | Inside step block |
| Process step label | 12pt preferred, 9pt absolute floor | Regular | `#000000` | Inside step block |
| Chart title | 14pt | Bold | `#000000` | Top-left inside Chart Card |
| Chart axis labels | 11pt | Regular | `#333333` | Chart axes |
| Chart data label | 11pt | Regular | `#333333` | Data points on chart |
| Chart footnote / Source | 10pt | Regular | `#595959` | Bottom of Chart Card |
| Image caption | 10pt | Regular | `#595959` | Below image inside Visual Card |
| Image source | 9pt | Regular | `#595959` | Below caption |
| Table header | 11pt | Bold | `#FFFFFF` or `#000000` | Header row |
| Table body | 11pt | Regular | `#000000` | Data rows |
| Caption / footnote | 9–10pt | Regular | `#595959` | Below content |

**Inline emphasis rule（新增强制）**:
- 当正文为段落叙述而非 bullet 时，段内关键小标题应使用 `加粗短语 + 冒号` 形式显式标出
- 推荐写法：`结论：...` `痛点：...` `机制：...` `建议：...`
- 禁止整段同权重平铺，导致信息扫描困难

**Alignment rules**:
- Body text, lists, and card subtitles: left-align
- Page title: left-align
- KPI callouts: center
- Never center-align large blocks of body text

**Spacing rules**:
- Paragraph spacing must be greater than line spacing
- Strict grid alignment — all elements align to a consistent invisible grid
- Consistent inter-card gaps are more important than maximizing content area

**Minimum size**: 9pt is the absolute floor for PPT/Slidev/PDF output, including dense body text, table cells, flowchart labels, captions, and footers. Prefer 11–12pt for normal body text when space permits. If content does not fit at 9pt, reduce wording, split structure, or change layout; do not shrink below the floor.

---

## 7. Card Architecture

Cards are the core layout unit. Every content module must be wrapped in a card.

### Module Types

Every card must be assigned one of the following module types. The type determines the content structure inside the card:

| Type | 中文 | Content Structure |
|------|------|-------------------|
| **Fact** | 事实 | Data, statistics, verified findings — cite source if applicable |
| **Insight** | 洞察 | Analytical conclusion drawn from facts — "What it means" |
| **Value** | 价值 | Business outcome, benefit, or impact statement |
| **Strategy** | 策略 | Recommended approach, direction, or decision |
| **Framework** | 框架 | Structural model, matrix, or classification system |
| **Process** | 流程 | Step-by-step workflow — use the horizontal flow pattern |
| **Chart** | 图表 | Data visualization — native `addChart`, always inside Chart Card |
| **Visual** | 视觉 | Image/Logo/Screenshot — always inside Visual Card with Source |

Label each card's subtitle with the module type when appropriate (e.g., "洞察：市场集中度加速提升").

### Card Construction (pptxgenjs)

```javascript
// Card background — ALWAYS use RECTANGLE
// Huawei reading-first mode forbids rounded cards and decorative shadows.
slide.addShape(pres.shapes.RECTANGLE, {
  x: 0.3, y: 0.9, w: 4.5, h: 2.8,
  fill: { color: "F5F7FA" },
  line: { color: "F5F7FA" }   // no visible border
});

// Optional red left-accent bar — card remains RECTANGLE
// Card:
slide.addShape(pres.shapes.RECTANGLE, {
  x: 0.3, y: 0.9, w: 4.5, h: 2.8,
  fill: { color: "F5F7FA" }, line: { color: "F5F7FA" }
});
// Accent bar:
slide.addShape(pres.shapes.RECTANGLE, {
  x: 0.3, y: 0.9, w: 0.06, h: 2.8,
  fill: { color: "CC0000" }, line: { color: "CC0000" }
});

// Card subtitle (top-left inside card)
slide.addText("卡片标题", {
  x: 0.45, y: 0.95, w: 4.2, h: 0.35,
  fontFace: "Microsoft YaHei", fontSize: 14, bold: true,
  color: "000000", align: "left", margin: 0
});

// Card body text
slide.addText("正文内容……", {
  x: 0.45, y: 1.38, w: 4.2, h: 2.2,
  fontFace: "Microsoft YaHei", fontSize: 12,
  color: "000000", align: "left", valign: "top",
  margin: [0, 4, 0, 4],
  paraSpaceAfter: 6  // paragraph spacing > line spacing
});
```

### Card Spacing Rules

| Property | Value |
|----------|-------|
| Internal padding (text from card edge) | ≥ 0.15" |
| Gap between adjacent cards | ≥ 0.15" (cards must never touch) |
| Slide margin from edge | ≥ 0.3" |
| Gap below page title to first card | ≥ 0.2" |

### Common Card Layouts Per Slide

| Layout | Description |
|--------|-------------|
| 2-column equal | Two cards side by side, each ~4.5" wide |
| 3-column equal | Three cards, each ~3.0" wide |
| 1 wide + 1 narrow | Chart/text card (~6.2") + insight/image card (~3.05") |
| Full-width single | One card spanning nearly the full slide width |
| 2×2 grid | Four equal cards in a grid |

---

## 8. Process Flow Pattern

Use for user journeys, operational workflows, and step-by-step chains.

### Layout

```
[步骤 1]  →  [步骤 2]  →  [步骤 3]  →  [步骤 4]
```

- **Direction**: Strictly horizontal, left-to-right.
- **Step blocks**: Grey card rectangles, same width and height.
- **Connector arrows**: Red (`#CC0000`), horizontal line with arrowhead, or `→` text symbol between blocks.
- **Step number**: 16pt bold red, top of block.
- **Step label**: 12pt regular near-black, center of block.
- **Sub-description** (optional): 11pt grey below label.

### Patent / PRB / Mermaid-defined Flows

For patent PRB, mechanism, decision, and source-spec/Mermaid-defined flow pages, do not force the simple horizontal template above. Preserve the source graph semantics: branch count, decision nodes, merge points, loops, and labels should follow the spec.

- **PRB detail level**: core embodiment diagrams should be mechanism-grade, usually 10-18 meaningful nodes with 2-4 decision nodes when branching exists. Preserve concrete branch labels, named internal objects, default/fallback paths, and concrete output states.
- **Do not compress**: if a PRB Mermaid source contains detailed decision logic, do not redraw it as a generic 4-step process. Split into multiple pages or use a wider diagram area before removing claim-relevant logic.
- **Connector geometry**: use orthogonal 90-degree horizontal/vertical segments only.
- **Ports**: connect from node-edge center points (top/bottom/left/right), never from center to center.
- **Editability**: in PPTX, render nodes and connectors as native editable shapes/lines, not rasterized screenshots.
- **Labels**: place labels on horizontal/vertical segments with a white or light background patch if needed.

**PROHIBITED in process sections**:
- Curved or diagonal connectors
- Node-center-to-node-center straight lines
- Decorative or styled paths that reduce readability
- Lines that visibly pass through nodes
- Rasterized flowcharts when editable PPTX is required

### pptxgenjs Implementation

```javascript
const steps = ["需求分析", "方案设计", "开发测试", "上线验收"];
const blockW = 2.0, blockH = 1.2, gap = 0.15, arrowW = 0.25;
const startX = 0.4, startY = 2.2;
const totalW = steps.length * blockW + (steps.length - 1) * (gap + arrowW);

steps.forEach((label, i) => {
  const x = startX + i * (blockW + gap + arrowW);

  // Step block
  slide.addShape(pres.shapes.RECTANGLE, {
    x, y: startY, w: blockW, h: blockH,
    fill: { color: "F5F7FA" }, line: { color: "D0D5DD", width: 0.5 }
  });

  // Step number
  slide.addText(`0${i + 1}`, {
    x, y: startY + 0.05, w: blockW, h: 0.35,
    fontFace: "Microsoft YaHei", fontSize: 16, bold: true,
    color: "CC0000", align: "center", margin: 0
  });

  // Step label
  slide.addText(label, {
    x, y: startY + 0.42, w: blockW, h: 0.55,
    fontFace: "Microsoft YaHei", fontSize: 12,
    color: "000000", align: "center", valign: "middle", margin: 0
  });

  // Arrow (except after last step)
  if (i < steps.length - 1) {
    slide.addShape(pres.shapes.LINE, {
      x: x + blockW + 0.03, y: startY + blockH / 2,
      w: arrowW - 0.06, h: 0,
      line: { color: "CC0000", width: 2, endArrowType: "triangle" }
    });
  }
});
```

---

## 9. Slide Anatomy

```
┌─────────────────────────────────────────────────────────────┐  ← Slide (white background)
│  [Page Title — 24pt Bold Red]          [Section Label 10pt] │  ← Top zone (white)
├─────────────────────────────────────────────────────────────┤
│  ┌───────────────────────────┐  ┌──────────────────────────┐│
│  │ [Card A — Chart Card]     │  │ [Card B — Insight]       ││
│  │  ▌Chart Title 14pt        │  │  ▌洞察 14pt              ││
│  │  ┌─────────────────────┐  │  │  Body text 12pt...       ││
│  │  │  addChart (Line/Bar) │  │  │  Body text 12pt...       ││
│  │  └─────────────────────┘  │  │                          ││
│  │  Source: xxx, 2026  10pt  │  │                          ││
│  └───────────────────────────┘  └──────────────────────────┘│
│  ┌──────────────────────────┐  ┌───────────────────────────┐│
│  │ [Card C — Full Width KPI] │  │ [Card D — Visual Card]   ││
│  │  [42.7% 36pt red] [¥3.2B]│  │  ┌─────────────────────┐ ││
│  │  label    12pt    label   │  │  │  Image (addImage)   │ ││
│  └──────────────────────────┘  │  └─────────────────────┘ ││
│                                 │  Caption 10pt / Src 9pt  ││
│  [Source: [1] xxx; [2] yyy — page footer 10pt]             ││
└─────────────────────────────────────────────────────────────┘
```

`▌` = optional red left-accent bar (0.06" wide rectangle)

---

## 10. Data & Charts (数据与图表体系)

### 10.1 Chart First 规则（强制）

- 每个包含 **3 个以上数据点** 的分析模块，**必须**包含至少 1 个图表卡片（Chart Card）
- 图表必须满足 **三件套**：标题（14pt Bold）+ 口径说明（10pt）+ Source 来源（10pt），否则视为不合格
- 样式约束：仅限灰阶 + 品牌红（用于强调最新年份/关键拐点/主线）

### 10.1.1 Deck-level 配额（新增强制）

为避免不同 agent 产出风格漂移，整套 PPT 必须满足最低配额：

| Mode | Native Charts (`addChart`) | Images/Screenshots (`addImage`) | Tables |
|------|-----------------------------|----------------------------------|--------|
| `EXEC` | ≥2 | ≥4 | 2–6 |
| `FULL` | ≥4 | ≥8 | 4–12 |

补充约束：
- **禁止用截图替代图表**：图表必须是原生 `addChart`。
- **禁止全表格化输出**：任何 deck 中，“纯表格页”不得超过总页数的 40%。
- 同一页最多 1 张大表（避免读不完）。
- 正文章节若出现数据、结构、流程、对比四类信息之一，优先转成图表 / 表格 / 流程图，而不是全部写成长段文字。

### 10.2 图表类型与场景映射（固定映射）

| 数据场景 | 推荐图表 | 禁用/慎用 |
|----------|----------|-----------|
| 市场规模/增长趋势 | 折线图 Line / 面积图 Area | 3D 图 |
| 多主体横向对比 / 排名 | 条形图 Bar / Clustered Bar | 过多系列堆满一页 |
| 份额结构 / 组成占比 | 饼图 Pie（2–5 类） / 堆叠条形 Stacked Bar | >5 类饼图、彩虹配色 |
| 竞品能力对比 / 参数对照 | 矩阵表 + 热度标记（红/灰） | 花哨雷达图（少用） |
| 漏斗/转化率 | Funnel 漏斗图 | 复杂漏斗艺术化 |
| 路线图/里程碑 | 时间轴/甘特（简化版） | 过密甘特图 |
| 机制链路 / 业务流程 / 用户路径 | 水平流程图 Flow（`addShape` + `LINE`） | 蓝色流程图模板、泳道过多 |
| KPI 单值 | 28–36pt 红色大数字 | 仪表盘 gauge |

### 10.3 华为风格图表样式约束

| 属性 | 规范 |
|------|------|
| 颜色 | 只允许灰阶 + 品牌红（关键数据点/主线/强调用红） |
| 字体 | Microsoft YaHei |
| 图表卡片背景 | `#F5F7FA` 或 `#EFF2F5` |
| 图表内文字 | ≥ 11pt |
| 网格线/边框 | 浅灰 `#D0D5DD`，尽量淡化 |
| 图例 | 尽量隐藏（showLegend: false），用数据标签代替 |

### 10.3.1 模板图表配色（PPT模板-浅色版16-9）

当用户指定该模板时，图表优先采用以下主色序列（按优先级）：

1. `#C00000`（主强调）
2. `#666666`
3. `#929292`
4. `#C5C5C5`
5. `#FBA000`（末位辅助，仅图表）

使用规则：
- 趋势主线/核心对象：`#C00000`
- 对比辅助系列：`#666666`、`#929292`
- 背景参考系列：`#C5C5C5`
- 需要突出单个离散类别时可用 `#FBA000`，不连续滥用

### 10.4 Chart Card pptxgenjs 模板（可直接复制）

替换 `data` 和标题即可。适用于任何主题的图表。

```javascript
// ── Chart Card Container ──
slide.addShape(pres.shapes.RECTANGLE, {
  x: 0.3, y: 1.2, w: 6.8, h: 3.2,
  fill: { color: "F5F7FA" }, line: { color: "F5F7FA" }
});
// Red accent bar (left edge)
slide.addShape(pres.shapes.RECTANGLE, {
  x: 0.3, y: 1.2, w: 0.06, h: 3.2,
  fill: { color: "CC0000" }, line: { color: "CC0000" }
});

// ── Chart Title (三件套之一) ──
slide.addText("事实：[主题] 趋势分析（20XX–20XXE）", {
  x: 0.45, y: 1.25, w: 6.6, h: 0.35,
  fontFace: "Microsoft YaHei", fontSize: 14, bold: true,
  color: "000000"
});

// ── Chart (Line Example) ──
const chartData = [
  { name: "指标名", labels: ["2022","2023","2024","2025E","2026E"], values: [12, 18, 25, 33, 42] }
];
slide.addChart(pres.ChartType.line, chartData, {
  x: 0.55, y: 1.65, w: 6.4, h: 2.3,
  showLegend: false,
  catAxisLabelColor: "333333", catAxisLabelFontSize: 11,
  valAxisLabelColor: "333333", valAxisLabelFontSize: 11,
  valGridLine: { color: "D0D5DD", width: 0.5 },
  dataLabelColor: "333333", dataLabelFontSize: 11,
  lineDataSymbol: "circle",
  lineSize: 2
  // 关键数据线用红色: chartColors: ["CC0000"]
});

// ── Source 脚注 (三件套之三) ──
slide.addText("Source: XXX 报告/官网, 20XX-XX-XX；口径：单位=亿元，E=预测。", {
  x: 0.45, y: 3.95, w: 6.6, h: 0.3,
  fontFace: "Microsoft YaHei", fontSize: 10,
  color: "595959"
});
```

### 10.5 Bar Chart 模板

```javascript
// Stacked/Clustered Bar — 用于份额/结构对比
const barData = [
  { name: "A 品牌", labels: ["Q1","Q2","Q3","Q4"], values: [30, 35, 28, 40] },
  { name: "B 品牌", labels: ["Q1","Q2","Q3","Q4"], values: [20, 25, 32, 28] }
];
slide.addChart(pres.ChartType.bar, barData, {
  x: 0.55, y: 1.65, w: 6.4, h: 2.3,
  barDir: "bar",          // horizontal bars
  barGrouping: "clustered",
  showLegend: true, legendPos: "b", legendFontSize: 10,
  catAxisLabelColor: "333333",
  valAxisLabelColor: "333333",
  valGridLine: { color: "D0D5DD", width: 0.5 },
  chartColors: ["CC0000", "D0D5DD"]  // red for primary, grey for secondary
});
```

模板模式（PPT模板-浅色版16-9）下可改为：

```javascript
chartColors: ["C00000", "666666", "929292", "C5C5C5", "FBA000"]
```

---

## 11. Web Assets & Image Workflow (素材检索与嵌入)

### 11.1 检索关键词模板（复制即用）

| 素材类型 | 搜索关键词模板 |
|----------|---------------|
| Logo | `{Brand} logo official png transparent` |
| 产品图/Press Kit | `{Brand} press kit` / `{Product} media resources` |
| UI 截图 | `{App/Service} user interface screenshot` / `site:apple.com {Product} screenshots` |
| 使用场景 | `{Concept} professional photography high resolution` （优先可商用图库） |
| 技术概念配图 | 优先自己画流程图/架构图（`addShape`），避免拿他人技术图 |

### 11.2 选图与裁切规则（防"图片污染咨询风"）

- **只选**：干净背景 / 信息明确 / 不花哨 / 无水印
- **UI 截图**：只截必要区域（不要整屏长截图）
- **统一比例**：尽量 16:9、4:3、1:1 三类之一
- **清晰度**：放到卡片尺寸仍清晰（宁可少图，不要糊图，<500px 禁止使用）

### 11.3 布局规则：图片禁止悬浮

所有图片 **必须嵌入在卡片（Visual Card）内**，禁止悬浮在白色背景上。
Visual Card 必须为直角矩形，禁止圆角、投影、发光、毛玻璃和贴纸式悬浮标签。

| 属性 | 规范 |
|------|------|
| Visual Card 背景色 | `#EFF2F5` |
| 图片到卡片边缘 Padding | ≥ 0.1" |
| 下方必须有 | Caption（10pt）+ Source（9pt） |

### 11.4 Visual Card pptxgenjs 模板（可直接复制）

```javascript
// ── Visual Card Container ──
slide.addShape(pres.shapes.RECTANGLE, {
  x: 7.25, y: 1.2, w: 2.45, h: 3.2,
  fill: { color: "EFF2F5" }, line: { color: "EFF2F5" }
});

// ── Image inside card (leave padding) ──
slide.addImage({
  path: "assets/example_image.png",   // 由素材下载流程放到本地 assets/
  x: 7.35, y: 1.35, w: 2.25, h: 2.5
});

// ── Caption ──
slide.addText("图：[描述]（[具体内容]）", {
  x: 7.35, y: 3.9, w: 2.25, h: 0.25,
  fontFace: "Microsoft YaHei", fontSize: 10, color: "595959"
});

// ── Source ──
slide.addText("Source: [官网/应用商店链接], 20XX-XX-XX", {
  x: 7.35, y: 4.12, w: 2.25, h: 0.25,
  fontFace: "Microsoft YaHei", fontSize: 9, color: "595959"
});
```

### 11.5 Logo 嵌入模板

Logo 通常放在卡片内做品牌标识，尺寸较小：

```javascript
// Logo inside a card (top-right corner for branding)
slide.addImage({
  path: "assets/brand_logo.png",
  x: 4.0, y: 1.0, w: 0.6, h: 0.6   // small, unobtrusive
});
```

---

## 12. Citations & Compliance (引用与版权合规)

### 12.1 页脚 Source 强制规则

- 任何外部图片 / 外部数据 / 外部结论引用：**必须**在页脚或卡片底部出现 `Source: ...`
- 若同页多来源：`Source: [1] A; [2] B; [3] C`（最多 3 个，超过放附录）
- Chart Card 的 Source 放在图表卡片内部底部（10pt）
- Visual Card 的 Source 放在图片下方（9pt）

### 12.1.1 Lead vs Evidence（新增强制）

- 用户聊天记录、口头描述、头脑风暴、教学示例 **只能作为 lead / 引子**，不能直接当作外部证据页的“呈堂证供”
- 若用户给出的是启发性线索，必须去补充可追溯证据：官网、论文、产品文档、公开评论、 issue、社区反馈、评测、可验证数据
- 用户需求 / 痛点页若缺少一手研究材料，可补充：
  - 产品公开评论 / issue / 讨论区
  - 使用频次 / 引用频次 / 社区讨论热度
  - 官方文档中对高频用例与能力边界的描述
- 若仍无足够证据，只能写“线索性判断 / 待补证据”，不能伪装成已证实结论

### 12.2 禁用来源

- 来源不明的二次转载图
- 带明显水印或版权声明"不可复用"的图
- "看起来像报告截图但无法定位原文出处"的图
- 低分辨率图（<500px）

### 12.3 对外发布策略（降低风险）

- 对外版本：优先自绘流程图/框图（`addShape`）+ 可商用图库场景图 + 官方 press kit
- UI 截图只保留必要范围，避免误导性改造

### 12.4 Appendix 附录页（Sources 索引）

报告最后 **必须生成一个 Sources 索引页**，列出所有引用来源：

```javascript
// Sources Appendix Page
const slide = pres.addSlide();
slide.addText("附录：Sources 索引", {
  x: 0.3, y: 0.3, w: 9.0, h: 0.5,
  fontFace: "Microsoft YaHei", fontSize: 24, bold: true, color: "CC0000"
});

const sourceRows = [
  [{ text: "编号", options: { bold: true, color: "FFFFFF", fill: { color: "333333" } } },
   { text: "来源", options: { bold: true, color: "FFFFFF", fill: { color: "333333" } } },
   { text: "访问日期", options: { bold: true, color: "FFFFFF", fill: { color: "333333" } } },
   { text: "引用页码", options: { bold: true, color: "FFFFFF", fill: { color: "333333" } } }],
  ["[1]", "XXX 报告 — URL", "20XX-XX-XX", "P3, P5"],
  ["[2]", "YYY 官网 — URL", "20XX-XX-XX", "P7"],
];

slide.addTable(sourceRows, {
  x: 0.3, y: 1.0, w: 9.4,
  fontFace: "Microsoft YaHei", fontSize: 11,
  border: { color: "D0D5DD", pt: 0.5 },
  colW: [0.8, 5.0, 1.8, 1.8]
});
```

---

## 13. Construction Rules

### REQUIRED — Native PPT Objects Only

| Element | Method |
|---------|--------|
| Cards | `addShape(pres.shapes.RECTANGLE, ...)` |
| Text | `addText(...)` in text boxes |
| Lines / connectors | `addShape(pres.shapes.LINE, ...)` |
| Tables | `addTable(...)` |
| Charts | `addChart(...)` — **必须用原生图表，禁止插入图表截图** |
| Images | `addImage(...)` — 仅用于 Logo/UI/场景图，必须在 Visual Card 内 |
| Icons | SVG/EMF embedded, or high-res PNG via `addImage` |

### PROHIBITED

- Inserting a screenshot or PNG of the entire slide layout as a background image
- Using a single grouped image to represent a page section
- Compressing the full slide into one image object
- Flattening any card or content block to an image after design
- **Using chart screenshots instead of native `addChart`**
- **Images floating outside of cards**

### Grouping Policy

- Groups are permitted for **logical organization** only (e.g., grouping a card with its accent bar and title)
- Do NOT lock or flatten groups into single image objects
- Every card, text box, shape, and line must remain **individually selectable, moveable, recolorable, and text-editable** in PowerPoint

---

## 14. Page Build Logic

When generating each slide, follow this sequence strictly:

1. **Page title** — white background, 24pt bold red, left-aligned
2. **Module decomposition** — identify which module types (Fact / Insight / Value / Strategy / Framework / Process / Chart / Visual) belong on this slide
3. **Card layout decision** — choose a grid layout from [Universal Layout Templates](#4-universal-layout-templates) before placing any content
4. **Chart planning** — if the slide has data, determine chart type from [10.2 映射表](#102-图表类型与场景映射固定映射) and prepare `addChart` data
5. **Asset check** — if the slide references brands/products/scenes, ensure a Visual Card is planned with search keywords
6. **Populate each card** — card subtitle first, then body text / chart / image; ensure every card has substantive content
7. **Source annotation** — add Source footnotes for every chart and every image
8. **Alignment pass** — verify all cards align to the same grid; confirm inter-card gaps are uniform and ≥0.15"
9. **Color count check** — count distinct colors on the slide; must not exceed 4
10. **Logical hierarchy review** — confirm card titles communicate the module type; body text supports the title claim
11. **Density check** — content must be dense and detailed but not visually crowded; use 11–12pt when possible, but never below the 9pt floor. If content still does not fit, adjust card height/layout or reduce wording.
12. **Anti-filler check** — remove generic reusable句式，确保关键句来自该页证据而非模板复读
13. **Dedupe check** — if a slide repeats the same image / chart / function as another slide, merge or reframe it instead of keeping a redundant page
14. **Paragraph emphasis check** — if a paragraph carries multiple ideas, add bold inline subheads so the page remains scannable

Template override:
- Default to bundled template: `skills/deliverable-director/assets/huawei/templates/PPT模板-浅色版16-9.pptx`
- If a user-supplied Huawei template is provided, run the above sequence **inside the provided template layout**, not on a blank canvas.
- Never rebuild cover/TOC/end-page visuals from scratch when the template already defines them.

### 14.1 Structure-Driven Page Map（结构驱动页序）

页序与章节命名由用户 structure prompt 决定，本 skill 不提供固定章序模板。

强约束：
- 保持用户章节顺序和层级语义。
- 同一章节内容应连续呈现，不将该章节内容拆到报告后部拼接。
- 若需增厚，使用“章内扩写”而不是“章外补丁”。

阅读型报告（用户自行阅读）建议（可在任意结构下套用）：
- 每章建议至少 2 页：`结论页 + 证据页`
- 深度章节可用 3 页：`结论页 + 证据页 + 行动页`
- `FULL` 模式建议 24–32 页，正文占比 >=85%

### 14.2 High-Density Writing Pattern（高密度写作模板）

每个正文页优先按以下“3层叙事”组织，保证信息密度与逻辑连贯：

1. **结论层（So What）**：1句，直接回答“这页要传达什么判断”
2. **证据层（Why）**：3–5条，含数据点/事实/对比证据
3. **行动层（Now What）**：1–2条，给出决策动作、风险动作或资源动作

建议卡片分工：
- 左卡：证据（图表/表格/截图）
- 右卡：结论 + 行动（避免只有“描述”没有“判断”）

禁用写法：
- 仅列名词短语（如“增长快、竞争激烈、机会大”）
- 只有图，没有解释
- 只有结论，没有证据
- 多页复用同一句“万能结论/万能行动”
- 用“战略闭环/价值闭环”等抽象词替代具体事实

### 14.3 Reader-First Logic Rhythm（阅读优先逻辑节奏）

参考高密度咨询报告编排，正文建议按“宏观 → 产品 → 技术 → 经营 → 战略”推进：

1. **市场变局**：先给趋势判断，再给结构证据与影响外溢
2. **产品定位**：回答“为谁创造什么价值”，避免泛功能罗列
3. **能力拆解**：展示任务链路与模块能力，不只列名词
4. **技术解构**：解释架构原理、瓶颈和复刻边界
5. **数据洞察**：聚焦反馈、漏斗、单位经济、风险矩阵
6. **策略建议**：给优先级、路径、里程碑与资源动作

每个模块都要形成“判断句 + 证据串 + 决策动作”，确保读者离线阅读也能完整理解。

---

## 15. QA Checklist

Run after every slide is generated. Do not ship without completing this list.

**Typography**
- [ ] All text uses Microsoft YaHei
- [ ] Page title: 24pt bold `#CC0000`
- [ ] Card subtitles: 12–14pt bold `#000000`
- [ ] Body text: 12pt preferred; 9pt absolute floor in dense sections
- [ ] No visible text element below 9pt, including tables, chart labels, captions, footers, and process nodes

**Color**
- [ ] No slide uses more than 4 distinct colors
- [ ] Red appears only as accent (titles, KPIs, arrows, accent bars, chart highlight) — not as fill for large backgrounds
- [ ] Card backgrounds are `#F5F7FA` or `#EFF2F5`
- [ ] Default mode is light theme with white content pages; no self-invented deep-blue cover/background
- [ ] Dark theme appears only when the user explicitly asked for it, and then follows `#232424 + #FFFFFF + #C7000B`
- [ ] No blue, green, purple or other non-palette colors anywhere

**Layout**
- [ ] All cards have ≥0.15" internal padding
- [ ] All cards are separated by ≥0.15" gaps (no touching)
- [ ] Slide edges have ≥0.3" margin
- [ ] If template mode is enabled: cover/TOC/content/end page layouts match template masters
- [ ] If template mode is enabled: content pages keep footer (`page number + Huawei Confidential + logo`)
- [ ] If template mode is enabled: content page numbers are sequential and not all identical
- [ ] No manual page-number text is drawn on content pages when the master footer already exists
- [ ] No template placeholder text remains visible (e.g. `单击此处添加标题`, `单击此处添加文本`, `Click to add title`)
- [ ] No template sample/demo objects remain behind user content on content slides
- [ ] Cover title / subtitle / metadata blocks do not overlap
- [ ] Right-top chip or status label does not overlap the main title
- [ ] 目录页不得出现重复序号（如 `1. 1. ...`）
- [ ] 目录页 `目录` 标题只出现一次
- [ ] 模板目录页（`1_Contents page`）正文条目不手写 `1./2./3.` 前缀（交给母版编号样式）
- [ ] 目录项与一级 section 一一对应，顺序一致，并带 section 起始页码

**Data & Charts**
- [ ] Every data-heavy module (≥3 data points) has a native `addChart`
- [ ] Every chart has the 三件套: title (14pt) + data description (10pt) + Source (10pt)
- [ ] Chart colors only use grey + red palette
- [ ] No 3D charts, no gradient fills; pie charts are allowed only for 2–5 categories with restrained Huawei palette
- [ ] Deck-level chart quota satisfied (`EXEC>=2`, `FULL>=4`)
- [ ] If template mode is enabled: chart primary palette follows `C00000/666666/929292/C5C5C5/FBA000`

**Images & Assets**
- [ ] No floating images — all images inside Visual Cards
- [ ] Every image has Caption (10pt) + Source (9pt)
- [ ] No watermarked, low-res (<500px), or source-unknown images
- [ ] Logo images are small and unobtrusive
- [ ] Deck-level image quota satisfied (`EXEC>=4`, `FULL>=8`)
- [ ] If persona module exists, deck contains persona real-photo assets
- [ ] If product comparison module exists, deck contains UI screenshots for key products/pages

**Citations**
- [ ] Every external data point has a Source footnote
- [ ] Every external image has a Source annotation
- [ ] Sources indexed page exists as last slide (for multi-slide decks)

**Content**
- [ ] No near-empty cards — every card has substantive content
- [ ] Every card is assigned a module type
- [ ] Process flows are horizontal (left-to-right), no curves or decision diamonds
- [ ] 页面叙述严格来自用户素材与可追溯证据；无臆造数字、案例、引言、结论
- [ ] 用户聊天记录仅作为 lead，不直接充当外部证据；证据页已补充可追溯来源
- [ ] No emoji anywhere
- [ ] No decorative illustrations, cartoon imagery, or low-resolution images
- [ ] Paragraph spacing is greater than line spacing
- [ ] 段落内关键小标题已加粗，页面可快速扫描
- [ ] `FULL` 模式正文页平均有效字符 >=190；`EXEC` 模式 >=145
- [ ] 低密度正文页占比受控（`FULL` <25%，`EXEC` <25%）
- [ ] 具体证据行占比达标（`FULL` >=33%，`EXEC` >=28%）
- [ ] 文本页（有效文本行>=6）单页字量达标（`FULL` >=190，`EXEC` >=150）
- [ ] 文本页弱密度占比达标（`FULL` <=20%，`EXEC` <=25%）
- [ ] 长句跨页复用受控：同一长句（>=14字符）重复不超过总正文页数的20%
- [ ] 无“模板灌水句”大面积复用（如“本页围绕…分析闭环”）
- [ ] 密度评估忽略页脚区文本（防止通过底部补字“刷密度”）

**Construction**
- [ ] Every card is a native `addShape RECTANGLE` (not an inserted image)
- [ ] All text is in native `addText` text boxes
- [ ] All charts are native `addChart` (not chart screenshots)
- [ ] Qualitative stage / responsibility relationships are rendered as flow / journey / architecture diagrams, not meaningless bar charts
- [ ] PRB embodiment flowcharts preserve mechanism detail: decision nodes, branch labels, state/data objects, fallback behavior, output states, and technical effect
- [ ] All elements are individually selectable in PowerPoint
- [ ] No full-slide or full-section image flattening
- [ ] Table-heavy slide ratio <= 40%

**Verification command**
```bash
python -m markitdown output.pptx
```
Confirm all expected content appears. If text is missing, the element may have been rendered as an image — fix with native objects.

**Style QA gate (新增强制)**
```bash
python3 /Users/hmi/.agents/skills/deliverable-director/scripts/qa_huawei_ppt.py output.pptx --mode FULL --theme light
```
If QA fails, do not deliver.

模板模式（默认模板：`skills/deliverable-director/assets/huawei/templates/PPT模板-浅色版16-9.pptx`）请加：

```bash
python3 /Users/hmi/.agents/skills/deliverable-director/scripts/qa_huawei_ppt.py output.pptx --mode FULL --template light169 --theme light
```

---

## 16. Huawei PPT Workflow（作为 `deliverable-director` style pack）

The public productivity-skills repository no longer exposes a standalone legacy Huawei PPT skill skill. Huawei-style work should start from `deliverable-director`, then apply this style pack for template, typography, card, chart, flow, and QA rules.

### 16.1 标准工作流

1. **读取素材**
   读取用户给定的 `md / pdf / docx / pptx` 素材，并按 [Step 0.5](#step-05-user-specified-source-roles多素材来源角色以用户指定为准) 锁定来源角色。

2. **确认模板**
   默认使用 `skills/deliverable-director/assets/huawei/templates/PPT模板-浅色版16-9.pptx`。
   必须先确认关键 layout：`探索 / 1_Contents page / 1_Chinese text page / End page`。

3. **规划 deck**
   先输出：主题模式、页数预算、章节映射、证据台账、图表计划、图片计划。

4. **生成或改版 PPT**
   优先使用模板母版和原生 PPT 对象：`addText / addShape / addChart / addTable / addImage`。
   不允许把整页做成图片，不允许用截图替代图表。

5. **内容校验**
   运行：

   ```bash
   python -m markitdown output.pptx
   ```

   检查是否有缺字、错页、残留占位符、目录重复编号。

6. **视觉校验**
   渲染整份 PPT 为图片后逐页检查：

   ```bash
   soffice --headless --convert-to pdf output.pptx
   pdftoppm -jpeg -r 150 output.pdf slide
   ```

   重点看：遮挡、溢出、页脚碰撞、图表是否原生、封面封底是否走模板、页码是否递增、目录是否只出现一个标题、目录与 section 是否对齐、右上角标签是否遮挡标题。

7. **华为 QA 闸门**
   最后运行本 skill 自带 QA：

   ```bash
   python3 /Users/hmi/.agents/skills/deliverable-director/scripts/qa_huawei_ppt.py output.pptx --mode FULL --template light169 --theme light
   ```

8. **交付清理（强制）**
   所有中间文件必须放入临时目录，例如：

   ```text
   .huawei-ppt-tmp/
   ```

   其中包括但不限于：
   - `markitdown` 提取文本
   - `pdftoppm` 导出的逐页 JPG
   - `qa-*` 检查目录
   - 临时封面/目录背景图
   - 仅用于 QA 的截图、裁图、缓存图

   交付前必须执行：
   - 保留最终 `output.pptx`
   - 保留最终 `output.pdf`
   - 删除临时目录及其中全部过程文件
   - **不得删除用户原始素材**

   默认交付物规则：
   - 若用户未特别要求，目录中最终只应新增 `.pptx` 和 `.pdf`
   - 若用户明确要求保留过程文件，才允许保留临时目录或 QA 图片

### 16.2 最小技术实现规则

- **文本提取**：优先 `python -m markitdown`
- **视觉导出**：优先 `soffice + pdftoppm`
- **图表**：优先原生 `addChart`
- **表格**：优先原生 `addTable`
- **流程图**：优先 `addShape + LINE` 自绘
- **图片**：只作为 Visual Card 内容，不做整页底图替代排版
- **模板复用**：优先母版 layout，不重画封面/封底

### 16.3 何时才需要 `pptx` 工具层

仅在以下情况，才把 `pptx` 工具层当作**补充实现层**：

- 需要直接修改解包后的 slide XML
- 需要处理极少见的 PowerPoint 兼容性异常
- 需要查非常细的 `pptxgenjs` API 边角参数

可选参考路径：

```
/Users/hmi/.agents/skills/pptx/SKILL.md
/Users/hmi/.agents/skills/pptx/pptxgenjs.md
/Users/hmi/.agents/skills/pptx/editing.md
```

原则：

- 默认先完成 `deliverable-director` 的 Quality Brief 和 Huawei style pack 规则
- 卡在底层格式问题时，才去查上述文档
- 不要因为“涉及 PPT”就跳过内容密度、证据和视觉 QA

---

## 17. Automated QA Script

Run this after deck generation. If it fails, revise before delivery.

```bash
python3 /Users/hmi/.agents/skills/deliverable-director/scripts/qa_huawei_ppt.py output.pptx --mode FULL --theme light
```

Mode selection:
- `--mode EXEC` for 12–16页汇报版
- `--mode FULL` for 24–32页详版

---

## 18. Template Light 16:9（封面/目录/封底/页脚）

默认使用模板 `skills/deliverable-director/assets/huawei/templates/PPT模板-浅色版16-9.pptx`。
若用户明确提供其他模板，则切换到用户模板并进入**模板锁定模式**：

- 优先使用模板母版，不重画封面/目录/封底框架
- 仅替换文字和内容区对象
- 保留模板 Logo、页脚、免责声明位置
- 若默认模板不存在或打不开：停止生成并提示修复模板路径；不要回退为通用深色封面

模板关键布局（实测）：

### 封面（layout: `探索`）

- 背景：整页场景图（母版自带）
- 左上信息块：`部门：` / `作者：` / `日期：`
  - 位置约：`x=1.02, y=2.13, w=7.15, h=0.70`
- 页脚白底条 + 左下 `Security Level:` + 右下 Huawei Logo（母版自带）

#### 封面标题安全区（新增强制）

- 封面标题必须独立于 `部门 / 作者 / 日期` 信息块，不得压到该信息区
- 标题优先放在左上主视觉空白区，建议安全区：`x≈1.00, y≈1.10, w≈5.80, h≈1.20`
- 长标题允许 2 行，但不得与副标题、信息块、页脚白条重叠
- 当标题超过 24 个中文字符时，必须自动缩字或扩宽文本框；禁止保持大字号硬挤导致堆叠
- 若封面还含副标题，副标题与主标题之间留至少 `0.12"` 垂直间距

### 目录页（layout: `1_Contents page`）

- 背景：`#EBEBEB`
- 标题：`目录`
  - 位置约：`x=1.00, y=0.69, w=1.25, h=0.71`
  - 字号约：36pt，微软雅黑
- 红色短线（标题下划线）：
  - 位置约：`x=1.13, y=1.48, w=0.97`
  - 颜色：`#C7000B`

#### 目录页生成规则（新增强制）

- `目录` 标题只允许出现 1 次；若母版已自带大标题，禁止再手写第二个 `目录`
- 目录项必须与 deck 的一级 section **一一对应**，顺序必须完全一致
- 每条目录项必须带该 section 的起始页码，页码右对齐
- 目录页码必须来自最终成稿后的实际页序，禁止先写占位页码后忘记回填
- 若目录项与 section 数量或顺序不一致，必须回到成稿页序重新同步

### 正文页（layout: `1_Chinese text page`）

- 页面背景：`#FFFFFF`
- 标题与正文占位：沿用母版占位符
- 页脚（每页强制）：
  - 左下页码：`x≈0.80, y≈7.00`
  - 左下文字：`Huawei Confidential`（Arial 约9.7pt，`#1D1D1B`）
  - 右下 Huawei Logo（母版自带）

#### 正文页标题与右上角标签安全区（新增强制）

- 正文主标题必须保留完整可读，不得被右上角标签、章节 chip、状态标签遮挡
- 右上角标签仅在确有必要时出现；默认可省略，不要为了装饰强行加
- 若使用右上角标签，必须放在标题安全区之外，建议：`y <= 0.28`，并与标题右缘至少保留 `0.20"` 间距
- 标签宽度必须随文本自适应，不得压住标题末尾
- 标题若过长，应优先缩短标签、上移标签或取消标签，而不是牺牲标题可读性

#### 正文页模板残留清理（新增强制）

- 当用户已有正文内容时，正文页只允许保留母版结构元素：页脚、logo、模板边线/标题占位框架
- 禁止保留模板自带的示例图表、示例表格、示例卡片、示例正文、示例标题或演示页内容
- 若正文 layout 或复制页中出现 `单击此处添加标题 / 副标题 / 文本 / 图片 / 图表` 或 `Click to add ...`，必须在交付前删除或替换，禁止可见残留
- 不得在模板原有标题占位词之上再叠加一个新标题；必须直接替换原占位标题，或删除原占位对象后再放入正式标题
- 若模板示例对象与用户内容冲突，优先删除模板示例对象；不要压缩用户内容去迁就模板范例

#### 页脚页码规则（新增强制）

- 页码必须使用模板母版的自动页码机制
- 禁止手动画页码文本
- 禁止把带静态页码的 PNG/JPG 作为正文页背景
- 成稿后必须抽查至少 3 页正文页，确认页码递增而非全部相同

### 封底页（layout: `End page`）

- 左侧主文案：`Thank you.`（大号）
- 右侧固定文案区：中英使命 + 版权声明（母版自带）
- 右下 Huawei Logo（母版自带）

### 18.1 模板模式执行步骤（强制）

1. 读取模板并确认 layout 名称：`探索 / 1_Contents page / 1_Chinese text page / End page`
2. 新建封面时使用 `探索`，不手动画底图和 logo
3. 目录页使用 `1_Contents page`
4. 正文统一使用 `1_Chinese text page`（确保页脚自动一致）
5. 封底使用 `End page`
6. 每次插入正文页前，先清理模板示例对象与占位词；只保留母版结构元素，不保留模板范例内容
7. 正式标题必须写入标题占位符或干净标题框，禁止与模板默认标题文字重叠
8. 仅在内容区插入图表/表格/卡片，避免覆盖页脚区域
9. 禁止使用 `Blank` layout 自绘封面/目录/封底；禁止手动画白底浮层替代母版信息区
10. 全 deck 禁止圆角卡片、阴影、发光、毛玻璃、贴纸式标签和悬浮装饰框
11. 每页生成后必须检查文本框是否溢出、互相重叠、压图或压到页脚；发现即返工，不得交付
12. 目录页必须在全稿完成后回填 section 页码，不得提前写死
13. 正文页若存在右上角标签，必须做“标题遮挡复查”

### 18.1.1 目录页序号规则（新增强制）

模板 `1_Contents page` 常带自动编号样式，目录文本不得再手写编号前缀。

正确写法（文本仅章节名）：

```text
执行摘要与战略判断
市场格局与竞争演进
产品定位与用户画像
技术架构与复刻路线
商业模型与风险评估
鸿蒙落地与行动建议
```

错误写法（会出现“1. 1. …”重复序号）：

```text
1. 执行摘要与战略判断
2. 市场格局与竞争演进
...
```

若需自定义编号风格，请改用普通文本框并关闭占位符自动编号。

### 18.2 模板图表主色系（来自模板配色示意页）

- 主强调：`#C00000`
- 灰阶层次：`#666666`, `#929292`, `#C5C5C5`
- 暖色辅助：`#FBA000`（图表专用）
- 文本/坐标轴建议：`#1D1D1B`

推荐 chartColors：

```javascript
chartColors: ["C00000", "666666", "929292", "C5C5C5", "FBA000"]
```

### 18.3 Dark Theme Mode（仅用户明确指定时启用）

深色主题不是默认模式，只有用户明确要求“深色 / dark / 发布会风”时才允许启用，并需参考 Huawei branding guideline 第 106 页。

强制规范：

- 背景主色：`#232424`（RGB 35/36/36）
- 文字主色：`#FFFFFF`
- 品牌红：`#C7000B`
- 深色辅助灰：`#595757` / `#9FA0A0` / `#DCDDDD`
- 图表仍以红 + 灰 + 白为主，不引入蓝紫渐变
- 深色主题优先用于正文内容页；若没有官方深色模板，不要伪造新版华为封面，只能在用户明确接受的情况下做简化深色正文排版

适用规则：

- 若用户未说深色，永远使用浅色模板
- 若用户只说“更酷 / 更科技感”，也不要自动切深色
- 深色主题下依然遵守“阅读型报告”原则，不做大面积炫光、渐变、透视、发光线框
