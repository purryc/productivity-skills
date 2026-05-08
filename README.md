# Productivity Skills

Reusable Codex/agent skills for presentation production, Huawei-style consulting decks, paper insight synthesis, and product analysis workflows.

## Included skills

| Skill | Purpose |
| --- | --- |
| `pptx` | General `.pptx` reading, editing, generation, thumbnailing, and Office XML utilities. |
| `pptx-huawei` | Huawei-style reading-first consulting deck layout engine with templates, chart/table rules, and QA script. |
| `paper-survey` | Batch academic-paper survey deck workflow: trend clustering plus one-page deep paper reviews. |
| `hci-paper-insight` | HCI/UX/AI-interaction paper deep-reading and one-pager content framework. Included because `paper-survey` depends on it. |
| `slidev` | Slidev markdown/Vue presentation reference skill. |
| `ppt-layout-director` | Taste, density, evidence-led narrative, and layout direction layer for decks. |
| `huawei-product-analyzer` | Huawei-style competitive product analysis report workflow with Word report QA scripts. |

## Install

From the repository root:

```bash
bash install.sh
```

By default the script copies every skill into:

```text
~/.agents/skills/
```

You can override the target:

```bash
SKILL_ROOT=/path/to/skills bash install.sh
```

## Dependency notes

- This repository includes skill-local references, scripts, requirements files, and bundled PPT templates required by the listed skills.
- External tools are still installed by the target machine or agent runtime, not by the skills automatically. Examples include `pnpm`, `pptxgenjs`, `markitdown`, `LibreOffice`, `poppler`, `uv`, and browser automation tooling.
- Optional companion skills mentioned in prompts, such as `notebooklm`, `nano-banana`, `veo`, or `remotion-video-toolkit`, are intentionally not bundled here unless they are direct dependencies of the included deck/insight skills.

## Secret policy

No personal API keys, tokens, `.env` files, or credential files should be committed. The repository `.gitignore` excludes common secret and runtime artifacts.

