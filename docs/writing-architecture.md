# Writing Architecture

The productivity-skills system separates writing decisions from rendering decisions.

- Content engines organize argument and evidence.
- `deliverable-director` chooses density, style, image plan, output route, and QA gates.
- Rendering tools create Slidev, editable PPTX, PDF, or DOCX outputs.

```mermaid
flowchart TD
  A["Input materials<br/>hand notes / voice transcript / AI chat markdown / local files / screenshots / papers / competitor evidence / PRB material"] --> B["Material organization<br/>facts, claims, evidence, gaps, visual needs"]

  B --> C{"Writing task type"}

  C --> D["design-communication<br/>design writing"]
  C --> E["paper-research<br/>paper research"]
  C --> F["competitive-research<br/>competitive / industry research"]
  C --> G["user-research-synthesis<br/>user research / persona / scenario"]
  C --> H["patent-prb<br/>patent PRB"]

  D --> D1["design_proposal<br/>design concept / proposal"]
  D --> D2["ixd_specification<br/>interaction spec / states / flows"]

  E --> E1["one_pager<br/>single paper deep read"]
  E --> E2["trend_section<br/>trend section"]
  E --> E3["survey_report<br/>multi-paper survey"]

  F --> F1["strategy_whitepaper<br/>industry / strategy report"]
  F --> F2["product_deep_dive<br/>single product teardown"]
  F --> F3["comparison_matrix<br/>competitor matrix / decision page"]
  F --> F4["user_scenario_lens<br/>adoption, retention, substitutes, budget unlock"]

  G --> G1["persona_scenario_synthesis<br/>persona + scenario cards"]
  G --> G2["journey_opportunity_map<br/>journey + opportunity map"]
  G --> G3["research_report<br/>user research report"]

  H --> H1["prb<br/>prior art / novelty / embodiment / claim angle"]

  D1 --> Q["deliverable-director<br/>unified writing and delivery director"]
  D2 --> Q
  E1 --> Q
  E2 --> Q
  E3 --> Q
  F1 --> Q
  F2 --> Q
  F3 --> Q
  F4 --> Q
  G1 --> Q
  G2 --> Q
  G3 --> Q
  H1 --> Q

  Q --> QB["Quality Brief<br/>content_engine / content_mode / style_system / density_level / language_mode / output_targets"]
  QB --> EL["evidence_ledger<br/>claim / evidence / source / confidence / gap"]
  QB --> PM["page_or_section_map<br/>judgment / evidence / mechanism / action"]
  QB --> VP["visual_asset_plan<br/>persona photo / scenario photo / competitor visual / generated prompts"]
  QB --> DP["diagram_plan<br/>flowchart / journey / architecture / PRB mechanism"]

  EL --> WR["Writing draft<br/>real headings, body text, tables, captions, mechanism notes"]
  PM --> WR
  VP --> VG["Visual planning<br/>imagegen layout master / people scenes / product atmosphere"]
  DP --> DG["Diagram planning<br/>Mermaid / native shapes / editable flowchart"]

  WR --> L["Adaptive layout archetypes"]
  VG --> L
  DG --> L

  L --> L1["entity_landscape_cards<br/>competitor / user / scenario overview"]
  L --> L2["entity_detail_compare<br/>focused deep comparison"]
  L --> L3["persona_panorama<br/>persona overview"]
  L --> L4["scenario_story_cards<br/>scenario story cards"]
  L --> L5["journey_opportunity_map<br/>journey opportunity map"]

  L1 --> S["Style systems"]
  L2 --> S
  L3 --> S
  L4 --> S
  L5 --> S

  S --> S1["apple_whiteboard<br/>white / editorial / premium"]
  S --> S2["apple_blackboard<br/>black / keynote / vision"]
  S --> S3["huawei_white_gray_red<br/>dense research / consulting / PRB"]

  S1 --> R["Rendering and delivery"]
  S2 --> R
  S3 --> R

  R --> R1["imagegen layout master<br/>visuals, scenes, short labels only"]
  R1 --> R2["Slidev editable reconstruction<br/>real editable text"]
  R2 --> R3["editable PPTX<br/>post-editable deck"]
  R2 --> R4["PDF<br/>share version"]
  R2 --> R5["DOCX<br/>document version"]

  R3 --> QA["QA gates<br/>content depth / evidence / editable text / generated visual labels / WPS or app checks"]
  R4 --> QA
  R5 --> QA
```

## Source of Truth

For polished visual work, the recommended source of truth is:

```text
Quality Brief -> structured content -> imagegen layout master -> Slidev editable reconstruction -> PPTX/PDF/DOCX
```

Long body text, tables, citations, and claims should remain editable. Generated images provide visual atmosphere and scenario representation; they do not replace evidence.
