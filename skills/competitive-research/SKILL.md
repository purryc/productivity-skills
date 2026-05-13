---
name: competitive-research
description: Use when organizing competitive research, product teardown, industry whitepaper, product deep dive, strategy report, competitor matrix, AI product analysis, or Huawei-style product/market/technology research deliverables.
---

# Competitive Research

This skill organizes competitive and product research content. It absorbs the former `huawei-competitive-research` and `huawei-product-analyzer` responsibilities.

For Slidev, PPTX, PDF, or DOCX output, always hand the organized content to `deliverable-director`.

It can organize output in Chinese, English, or Chinese + English full versions. Use `language_mode: zh | en | zh_en_versions` in the handoff. Keep product names, company names, model names, and source quotes faithful; localize analysis and recommendations for the target language.

Full legacy rules are preserved in:

- `references/legacy-huawei-competitive-research.md`
- `references/legacy-huawei-product-analyzer.md`
- `references/huawei-product-analyzer/report-structure.md`
- `references/huawei-product-analyzer/format-and-visuals.md`
- `scripts/qa_report_docx.py`
- `requirements-huawei-product-analyzer.txt`

Read the relevant reference before drafting dense competitive deliverables.

## Modes

### mode: strategy_whitepaper

Use for competitive/industry whitepapers and management strategy reports.

This merges former `whitepaper` and `strategy_report`.

Must include:

- target product/market facts before implications for the user's own product
- commercial layer
- user/workflow layer
- technology/system layer
- model/capability layer when relevant
- foundation/data layer when relevant
- decision logic before feature lists
- source traceability and confidence
- final implications or strategic recommendations

### mode: product_deep_dive

Use for a single-product deep teardown.

Must preserve the former product analyzer depth:

- three-camp competitor framework
- China + US/EU dual-market analysis
- product official facts, pricing, competitors, reviews, UI screenshots
- chapter-level depth with judgment, evidence, counter-argument, risk, action
- 25k-character / deep-report target when user asks for FULL or deep report
- 12+ visual objects in long-form reports when evidence supports them

### mode: comparison_matrix

Use for compact competitor matrices, decision pages, product positioning grids, or comparative strategy pages.

Must include:

- comparison dimensions that matter to user decision
- facts/evidence behind each score or position
- switching/stickiness logic
- user willingness-to-pay or adoption trigger when relevant
- implication for product, roadmap, or investment decision

## User Scenario Lens

Use `user_scenario_lens` when a competitive deliverable includes persona, user segment, adoption, willingness-to-pay, usage scene, or scenario chapters.

This lens does not replace `user-research-synthesis`. Competitive research owns product/category facts; `user-research-synthesis` owns persona, scenario, JTBD, and journey synthesis. When both are needed, produce competitive evidence here, request or organize the user/scenario structure with `user-research-synthesis`, then hand both to `deliverable-director`.

For each competitor, competitor group, or category pattern, include:

- Who buys or adopts it
- Why users buy, switch, stay, or churn
- The substitute or workaround users used before
- The usage scene where value becomes obvious
- The budget unlock factor: price, trust, content, hardware, ecosystem, education, entertainment, compliance, or productivity
- Evidence and confidence behind the adoption claim
- Implication for the user's product, positioning, roadmap, or go-to-market

Do not stop at product name, feature list, or price. If the page cannot explain user motivation and persistence, the competitive analysis is too thin.

## Defaults

- Default style: `huawei_white_gray_red`
- Default density: `L3`
- Use `L4` for whitepaper, product deep dive, internal memo, or source-heavy research
- Chat/user intuition can be a lead, but evidence pages need traceable sources

## Handoff

Send this to `deliverable-director`:

```yaml
content_engine: competitive-research
content_mode: strategy_whitepaper | product_deep_dive | comparison_matrix
language_mode: zh | en | zh_en_versions
recommended_style_system: huawei_white_gray_red
recommended_density_level: L3 | L4
target_product_or_market:
competitors:
evidence_ledger:
page_or_section_map:
source_index:
visual_plan:
user_scenario_lens:
  target_segments:
  adoption_motivation:
  substitutes_or_workarounds:
  usage_scenes:
  budget_unlock_factor:
  evidence_and_confidence:
```
