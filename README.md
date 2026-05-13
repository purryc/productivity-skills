# Productivity Skills

Reusable Codex/agent skills for research writing, presentation planning, imagegen-first Slidev decks, editable PPTX/PDF/DOCX delivery, competitive research, user research, and patent PRB preparation.

This repository is organized around one idea:

> Content engines decide what to say. `deliverable-director` decides how dense, how visual, how editable, and how to export it.

## Quick Install

```bash
git clone https://github.com/purryc/productivity-skills.git
cd productivity-skills
bash install.sh
```

By default, skills are installed to:

```text
~/.agents/skills/
```

Use another destination when needed:

```bash
SKILL_ROOT=/path/to/skills bash install.sh
```

Then restart or refresh your agent runtime if it does not detect new skills immediately.

## Skill Architecture

| Layer | Skills | Role |
| --- | --- | --- |
| Director | `deliverable-director` | Quality Brief, style system, density, evidence, layout route, QA gate. |
| Content engines | `design-communication`, `paper-research`, `competitive-research`, `user-research-synthesis`, `patent-prb` | Organize substance and argument structure. |
| Output tools | `slidev`, `doc`, `pptx`, `pdf` | File/rendering layer. `pptx` and `pdf` are public wrappers in this repository. |

Approved style systems:

- `apple_whiteboard`: white background, large whitespace, black/gray typography, editorial grid.
- `apple_blackboard`: black keynote/vision/demo-story style.
- `huawei_white_gray_red`: high-density white/gray/red research and consulting style.

Density levels:

- `L1`: keynote, sparse.
- `L2`: normal presentation.
- `L3`: default research/report density.
- `L4`: internal memo, whitepaper, PRB deep dive.

## Common Calls

Design proposal:

```text
用 design-communication + deliverable-director，把这些设计想法整理成一份 Apple 大白板风格的 Slidev + editable PPTX。
```

Paper survey:

```text
用 paper-research survey_report，把这些论文整理成 L3 华为白灰红研究汇报，输出 Slidev + PPTX + PDF。
```

Competitive research:

```text
用 competitive-research product_deep_dive，分析这个产品的商业层、用户层、技术层和竞品矩阵，最后交给 deliverable-director 输出报告。
```

Persona and scenarios:

```text
用 user-research-synthesis persona_scenario_synthesis，把这些 AI chat markdown 整理成人群画像、场景故事卡和 imagegen 视觉提示，再做成可编辑 PPT。
```

Patent PRB:

```text
用 patent-prb，把这个功能整理成 PRB：prior art、novelty、embodiment、claim angle、flowchart，输出华为白灰红 Slidev + PPTX。
```

## Documentation

- [Writing architecture](docs/writing-architecture.md)
- [Call guide](docs/call-guide.md)
- [Rendering pipeline](docs/rendering-pipeline.md)
- [Dependencies](docs/dependencies.md)
- [Migration from legacy skills](docs/migration-from-legacy.md)
- [License and security](docs/license-and-security.md)

## Validation

```bash
bash scripts/secret_scan.sh
python3 scripts/validate_skills.py skills
bash scripts/check_dependencies.sh
bash scripts/smoke_test.sh
```

## Security Policy

This repository must not contain credentials, local runtime caches, generated outputs, or personal configuration. The included scanner checks common credential shapes before publish.

If a scan reports a possible credential, stop and inspect before committing.
