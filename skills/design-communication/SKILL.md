---
name: design-communication
description: Use when organizing design deliverable content for design proposals, concept presentations, product stories, demo narratives, portfolios, interaction specifications, user flows, states, components, or UX handoff materials.
---

# Design Communication

This skill organizes design content. It does not render final files by itself.

For Slidev, PPTX, PDF, or DOCX output, always hand the organized content to `deliverable-director` for the Quality Brief, style system, density level, route, and QA.

It can organize output in Chinese, English, or Chinese + English full versions. Use `language_mode: zh | en | zh_en_versions` in the handoff.

## Modes

### mode: design_proposal

Use for design presentations, concept proposals, product stories, experience vision, demo narrative, or portfolio pages.

Default content structure:

1. Design intent: what problem or opportunity the concept addresses.
2. Target user/context: who, when, where, and under what motivation.
3. Scenario pain or unmet need: concrete situation, not generic pain.
4. Core design concept: the main interaction or product idea.
5. Experience mechanism: why the concept changes behavior, cognition, workflow, or emotion.
6. Key moments/screens: the few frames that make the concept understandable.
7. Value judgment: why this is better than current behavior or alternatives.
8. Evidence/rationale: research, precedent, user behavior, critique, or product logic.
9. Implication/next step: what should be built, tested, or decided.

Default style: `apple_whiteboard`. Use `apple_blackboard` only for explicit keynote, launch, vision, or dramatic demo requests.

### mode: ixd_specification

Use for interaction specification, user flow, state machine, component behavior, error/edge case, system response, or engineering handoff.

Default content structure:

1. Scope and goal: what interaction is being specified.
2. User entry and exit conditions.
3. Primary flow: user action -> system response -> next state.
4. State model: default, loading, success, failure, disabled, empty, conflict, recovery.
5. Component behavior: controls, gestures, keyboard/voice/touch inputs, affordances.
6. Data and context dependencies.
7. Edge cases and failure modes.
8. Acceptance criteria and verification notes.
9. Open questions or implementation constraints.

Default style: `apple_whiteboard` for design handoff, `huawei_white_gray_red` for formal internal review.

## Depth Rules

- `design_proposal` must not become a mood board. It needs user/context, mechanism, and evidence.
- `ixd_specification` must not become a pretty flow diagram. It needs states, edge cases, and acceptance criteria.
- Default density is `L3`; use `L4` for formal review, complex system handoff, or multi-stakeholder design decisions.

## Handoff

Send this to `deliverable-director`:

```yaml
content_engine: design-communication
content_mode: design_proposal | ixd_specification
language_mode: zh | en | zh_en_versions
recommended_style_system: apple_whiteboard | apple_blackboard | huawei_white_gray_red
recommended_density_level: L3 | L4
content_outline:
evidence_ledger:
page_or_section_map:
```
