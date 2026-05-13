# Quality Check

## Logic QA

- The invention is framed as a method/system/mechanism, not only a feature list.
- Every novelty point contrasts against closest prior art.
- Every implementation claim has `[VIDEO]`, `[CODE]`, `[PRD]`, `[SPEC]`, `[WEB]`, `[PATENT]`, or `[INFERRED]`.
- Current implementation and future embodiment are separated.
- Benefits follow from mechanisms, not marketing adjectives.
- Discoverability and avoidability are concrete and testable.
- Open legal questions are marked for attorney review.

## Flowchart QA

Run for every PRB embodiment, mechanism, or decision-flow page:

- The flowchart is mechanism-grade, not `input -> process -> output`.
- Core embodiment diagrams usually have 10-18 meaningful nodes; fewer than 8 nodes requires a clear reason.
- At least one decision node exists when the mechanism makes a system choice.
- Decision branches carry concrete conditions, thresholds, examples, or semantic triggers.
- The diagram names internal state/data objects where known, such as `annotationIds`, `task item`, `selection set`, `overlay group`, `context window`, or `model result`.
- The default/fallback branch is explicit when the system could interpret the same input in multiple ways.
- Each branch ends in a concrete output or system state.
- The slide links the flow to a technical effect or candidate claim angle.

## Source QA

- Local source files are listed.
- Video timestamps exist for video-derived claims.
- Code references include file paths and line numbers when possible.
- Web and patent links are preserved.
- Unverified model knowledge is not presented as current fact.

## Slidev QA

Run when producing a deck:

```bash
pnpm run dev
pnpm run export
```

If the project has no Slidev setup, create a minimal Slidev project or use the user's existing one. Confirm:

- Slides render.
- Mermaid diagrams render.
- Every Mermaid block starts with the PRB `%%{init: ...}%%` theme directive.
- Every slide containing Mermaid has a same-slide speaker note block labeled `MERMAID_SOURCE`.
- The `MERMAID_SOURCE` block matches the rendered Mermaid source after edits.
- PRB embodiment Mermaid passes Flowchart QA before rendering or export.
- Screenshots export.
- No title/body overflow.
- No placeholder boxes or fake generated text remain.
- Layout consistency passes: same title zone, footer, red accent behavior, image frame treatment, table style, and Mermaid scale.
- Any generated image is source-tagged and contains no fake final body text.

Use `agent-browser` for browser screenshots or visual comparison when a local Slidev server is running.

## Patent-Risk QA

Avoid these phrases unless confirmed by counsel:

- "this is patentable"
- "guaranteed novel"
- "not infringing"
- "covered by the claim"

Prefer:

- "candidate novelty point"
- "potential claim angle"
- "requires attorney/prior-art review"
- "appears differentiated based on collected sources"

## Final Answer Shape

When finishing a PRB task, report:

- Output files.
- Evidence sources used.
- Prior-art lanes searched.
- Unverified assumptions.
- Verification performed.
