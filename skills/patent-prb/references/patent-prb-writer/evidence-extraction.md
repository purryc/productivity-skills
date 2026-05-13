# Evidence Extraction

## Inputs

Accept any subset of:

- Prototype video: `.mp4`, `.mov`, `.webm`, screen recording, product demo.
- Codebase: repo path, source files, implementation branches, tests, assets.
- PRD/spec: `.md`, `.docx`, `.pdf`, `.pptx`, `.txt`, `.yaml`, `.json`.
- SDD artifacts: `.specify/`, `openspec/`, `specs/`, `docs/`, implementation plan, task list.

## Prototype Video

Extract:

- Key frames and timestamps.
- User action sequence.
- System feedback sequence.
- Device/input modality.
- State transitions before, during, after the interaction.
- Moments where the prototype implies a sensing, routing, recognition, or decision mechanism.

Evidence table:

| Time | User Action | System Response | Mechanism Hypothesis | Evidence Tag | Screenshot |
|---|---|---|---|---|---|
| `00:12` | User drags object toward device edge | Object enters transfer state | Boundary-triggered state transition | `[VIDEO]` | `assets/frame-001.png` |

If audio narration exists, transcribe or summarize it, but do not treat narration as implementation proof unless code/spec confirms it.

## Codebase

Read project rules before repo inspection.

Look for:

- Entry points and app architecture.
- Gesture/input handlers.
- Sensor/device APIs.
- State machines and reducers.
- Routing, handoff, transfer, sync, or command layers.
- Feature flags, mock data, demo-only code, TODOs.
- Tests or fixtures that define intended behavior.

Code-truth table:

| Claim | File / Symbol | Current Behavior | Evidence Strength | Notes |
|---|---|---|---|---|
| Boundary drag enters transfer state | `src/gesture/drag.ts` | Implemented | strong | cite file and line |
| Device relative pose selects target | `docs/spec.md` only | Planned | medium | future embodiment |

Rules:

- Do not claim implementation from UI mockups alone.
- Do not hide demo limitations.
- If code and PRD disagree, code is current truth; PRD is intent.

## PRD And SDD Docs

Extract:

- User goal and scenario.
- Problem statement.
- Acceptance criteria.
- Edge cases.
- System constraints.
- Product metrics.
- Open decisions.

SDD rule:

- Use existing spec artifacts as evidence.
- Do not initialize `.specify/` or run Spec Kit by default.
- If the user asks to "走 spec" or "open spec", use the existing OpenSpec/spec workflow as a source and handoff layer.

## Current Vs Future Embodiment

Always split:

| Item | Current Product Embodiment | Future Protectable Embodiment |
|---|---|---|
| What exists | Verified in video/code | Designed from PRD/spec/inference |
| Evidence tag | `[VIDEO]`, `[CODE]` | `[PRD]`, `[SPEC]`, `[INFERRED]` |
| Wording | "the prototype implements..." | "in some embodiments, the method may..." |

This prevents a common patent-writing failure: blending shipped behavior with broader claim strategy.
