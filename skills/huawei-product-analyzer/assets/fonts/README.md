# Optional Fonts for Cross-Machine Consistency

Place licensed `.ttf` / `.otf` CJK fonts here when you need deterministic rendering across machines/agents.

Recommended priority:
1. Microsoft YaHei (`微软雅黑`)
2. PingFang SC
3. Noto Sans CJK SC
4. SimHei

Notes:
- `SKILL.md` references this folder as optional.
- Fonts are OS-level dependencies; listing them in a reference file is not enough.
- `scripts/bootstrap_env.sh` checks whether a preferred CJK font is available.
