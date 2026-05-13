# Prior Art Search

## Lanes

Search three lanes independently before writing novelty.

1. **Product Prior Art**
   - OS features, competitor products, platform demos, release notes, manuals, app flows.
   - Capture screenshots when visual behavior matters.

2. **Academic Prior Art**
   - HCI papers, interaction technique papers, taxonomies, user studies.
   - Useful sources: ACM DL, Google Scholar, arXiv, CHI/UIST/CSCW/MobileHCI proceedings.

3. **Patent Prior Art**
   - Patents and applications near the invention.
   - Useful source: `https://patents.google.com`.
   - Capture publication number, assignee, title, abstract/claim focus, and gap.

## Query Builder

Build queries from these slots:

`object + operation + input modality + device relation + system mechanism`

Examples:

- `cross device drag object transfer touch screen patent`
- `multi device drag and drop content sharing patent`
- `stylus window management gesture patent`
- `pen stroke split screen window management`
- `cross device interaction drag HCI CHI`
- `bezel to bezel pen gesture window split`

For Chinese inventions, search both Chinese and English:

- `跨设备 拖拽 对象 传输 专利`
- `手写笔 窗口 管理 手势 专利`
- `多设备 任务 流转 拖拽`

## Source Table

Use this table in `sources.md`.

| ID | Lane | Source | Link | What It Does | What It Does Not Solve | Relevance | Evidence |
|---|---|---|---|---|---|---|---|
| P1 | Patent | `CN...` | URL | Allows drag between devices | no intermediate state after interrupted drag | high | `[PATENT]` |
| A1 | Academic | CHI paper | URL | evaluates cross-device gestures | not OS-level product handoff | medium | `[WEB]` |
| C1 | Product | Apple Universal Control | URL | pointer/keyboard continuity | not direct finger drag transfer | high | `[WEB]` |

## Patent Reading Heuristic

For each patent, extract only what matters for PRB:

- Title, publication number, assignee, date.
- Independent claim focus.
- Trigger/input.
- System decision.
- Output/result.
- Overlap with proposed invention.
- Differentiation angle.

Do not summarize the whole patent unless requested.

## Novelty Matrix

Write novelty only after the prior-art matrix exists.

| Novelty Point | Closest Prior Art | Proposed Mechanism | Difference | Claim Angle | Risk |
|---|---|---|---|---|---|
| Intermediate transfer state | drag-and-drop sharing patent | transfer state persists after interruption | recovers interrupted drag and unifies input devices | state transition + continuation mechanism | prior art may cover generic handoff |

## Browser Use

Use `agent-browser` when:

- A product page is dynamic or screenshot evidence matters.
- Patents pages need rendered inspection.
- Search results need opening, scrolling, text extraction, or screenshots.

Recommended flow:

```bash
agent-browser open "https://patents.google.com/?q=(stylus+window+management+gesture)"
agent-browser wait --load networkidle
agent-browser snapshot -i
agent-browser screenshot --full assets/prior-art-search.png
```

Close the session after collection when no longer needed.
