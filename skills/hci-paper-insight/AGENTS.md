# hci-paper-insight Conventions

## Purpose
- This directory defines one reusable Codex skill for deep HCI paper reading and research-to-design translation.

## Structure
- `SKILL.md`: trigger conditions, workflow, output contract, and fallback rules.
- `agents/openai.yaml`: UI-facing metadata for skill picker and default prompt.
- `references/`: long-form prompt assets and reusable report templates.

## Editing Rules
- Keep `SKILL.md` concise and procedural. Put long prompt blocks in `references/`.
- When the analysis framework changes, update the relevant file in `references/` first, then align `SKILL.md` and `agents/openai.yaml`.
- Prefer stable section names so the skill stays easy to compare across papers.
- Keep deep-reading mode and one-pager PPT mode clearly separated, with explicit trigger cues for each.
- Report mode, trend-section mode, and paper-one-pager mode must stay composable inside one consistent visual system.
- When trend pages need visual support beyond source figures, prefer chart reconstruction first and AI-generated imagery second.
