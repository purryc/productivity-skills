---
name: patent-prb-writer
description: Use when producing patent PRB, invention disclosure, patent review, or patent deck materials from prototype videos, codebases, PRD/spec-driven-development artifacts, interaction concepts, prior art, or sample PPTX decks; triggers include 专利PRB, patent proposal, invention disclosure, novelty, embodiments, claims, prior art, 可取证性, or patentable mechanism.
---

# Patent PRB Writer

## Overview

Turn product evidence into patent PRB presentations: a review-ready Slidev/PPT-style deck, Mermaid diagrams, prior-art matrix, novelty points, embodiments, technical benefits, patent value, and discoverability/avoidability analysis. Treat this as invention-framing support, not legal validity advice.

`Patent PRB` is a content organization type, not a separate visual style. The default visual system is `huawei_white_gray_red`.

For any real Slidev, PPTX, or PDF output, first use `$deliverable-director` to produce a `Quality Brief` with `task_type: patent_prb`, default `density_level: L3`, and `L4` when the user asks for deep PRB, internal review, whitepaper-level depth, or stronger prior-art/claim analysis. This skill owns PRB content structure; `$deliverable-director` owns style selection, imagegen-first layout master, Slidev reconstruction, editable PPTX route, and output QA.

## Output Contract

Default output is a PRB presentation. Produce a Markdown PRB document only as a supporting script, source-of-truth draft, or when the user explicitly asks for a written document.

Create these artifacts when relevant:
- `slides.md`: main Chinese or English Slidev PRB presentation source.
- `patent-prb.md`: supporting narrative draft for attorney/product review.
- `assets/`: screenshots, key frames, generated layout references, rendered slide screenshots.
- `sources.md`: prior-art and evidence source index.

Every claim must carry a source tag:
- `[VIDEO]`: prototype video frame/timeline.
- `[CODE]`: repository file or implementation behavior.
- `[PRD]`: product requirement document.
- `[SPEC]`: SDD/spec artifact.
- `[WEB]`: product/prior-art web source.
- `[PATENT]`: patent source.
- `[INFERRED]`: reasoned inference that needs user or attorney confirmation.

## Workflow

1. **Preflight**
   - Read the local `AGENTS.md` first.
   - Identify language, output form, and available inputs: video, codebase, PRD, SDD docs, sample PPTX.
   - If `.specify/`, `openspec/`, `specs/`, `docs/`, or PRD files exist, use them as source material. Do not initialize Spec Kit unless the user explicitly asks.
   - If PPTX files are provided, use the `pptx` skill to extract slide structure before copying patterns.

2. **Evidence Map**
   - Build a timeline from the prototype video.
   - Build a code-truth map from the repo: current behaviors, system modules, event flows, device/input APIs, feature flags, and unimplemented ideas.
   - Build an intent map from PRD/spec docs: user goal, scenario, constraints, edge cases, acceptance criteria.
   - Separate `current product embodiment` from `future protectable embodiment`.
   - Read `references/evidence-extraction.md` for the evidence table shape.

3. **Prior Art**
   - Search in three lanes: product competitors, academic/HCI work, and patents.
   - Use `agent-browser` for dynamic pages, screenshots, source collection, and patents.google.com pages that need browser inspection.
   - Record what prior art already does, what it does not solve, and the claim angle left open.
   - Read `references/prior-art-search.md` before writing novelty or claims.

4. **Invention Extraction**
   - Convert evidence into: problem, technical field, system actors, trigger conditions, core mechanism, embodiments, variants, benefits, and patentable novelty.
   - Prioritize mechanisms over features. A feature says "what users see"; a patent mechanism says "what system state, sensing, routing, decision, or transformation makes it happen."
   - If an idea is only implied by PRD/video but not implemented in code, label it as future embodiment.

5. **Layout First**
   - Start with `$deliverable-director` `Quality Brief` before designing blank composition.
   - Extract a layout inventory from reference PPTX files before making new pages: aspect ratio, margins, title zone, footer, red accent usage, grid patterns, evidence-image placement, table density, and diagram scale.
   - Create or reuse one deck-level design system from the selected style system; default to Huawei white-gray-red for PRB.
   - Use `imagegen` for bitmap layout/mood frames only when a visual direction is useful. Keep text areas blank or labeled as placeholders; do not rely on generated text as final content.
   - Rebuild the approved layout in Slidev with deterministic HTML/CSS.
   - Use Mermaid for system architecture, state machines, interaction flows, and embodiment flowcharts.
   - For every slide containing a Mermaid chart, copy the exact Mermaid source into that same slide's speaker notes under `MERMAID_SOURCE` for later backup and correction.
   - Apply PRB Mermaid theme variables so chart colors, borders, font, and accent color match the deck design tokens.
   - Render screenshots and compare against the layout reference and any sample PPTX.
   - Read `references/layout-consistency.md` and `references/slidev-layout.md`; start from `assets/prb-slidev-template.md`.

6. **Write PRB Presentation**
   - Use the structure in `references/prb-structure.md`.
   - Write conclusion-first, with bilingual headings when useful.
   - Make every slide answer one review question: why now, what exists, what remains unsolved, what mechanism is proposed, why it is new, why it matters, and how it can be detected.
   - Make each embodiment slide self-contained: current limitation -> trigger/input -> system decision -> operation flow -> output/result -> variant -> evidence.
   - Add novelty, technical benefit, patent value, and discoverability/avoidability slides.

7. **QA**
   - Check there are no unfilled placeholders.
   - Check every novelty point has a prior-art contrast.
   - Check every implementation claim has evidence.
   - Check no legal conclusion is overstated as "patentable/valid" without review.
   - For Slidev, run dev/export when possible, inspect screenshots, and fix text overflow or broken Mermaid.
   - Read `references/quality-check.md`.

## Canonical Structure Rule

The two reference PPTX decks serve the same purpose: generating PRB presentations. Use the Chinese cross-device dragging deck as the stricter canonical structure because it separates product, academic, and patent prior art, then closes the loop through pain point, demo, solution, architecture, embodiments, novelty, value, and discoverability. Treat the English pen-window deck as the same structure expressed in a more compact invention-disclosure style.

Use this unified PRB presentation spine by default:

1. Cover / metadata.
2. Background or technical field.
3. Product prior art.
4. Academic/HCI prior art.
5. Patent prior art.
6. Unsolved pain points and opportunities.
7. Technical demo or prototype evidence.
8. Patent solution overview.
9. System architecture.
10. Embodiments, one mechanism per slide.
11. Novelty points.
12. Technical benefits.
13. Patent/business value.
14. Discoverability and avoidability.
15. Sources / appendix / thank-you.

Do not collapse prior art into one vague "related work" slide unless the invention is extremely small. PRB review needs to see what products do, what academia explored, and what patents already claim.

## Common Failure Modes

- Writing a product PRD instead of a patent PRB: fix by recasting user flows as system mechanisms and embodiments.
- Overclaiming from a prototype: fix by separating current implementation from future embodiment.
- Weak prior art: fix by searching product, academic, and patent lanes separately.
- Pretty deck but thin patent logic: fix by completing novelty matrix before layout polish.
- Mermaid-only delivery when the user asked for image/Slidev: fix by rendering visual artifacts and screenshots.

## References

- `references/prb-structure.md`: document and deck spine.
- `references/evidence-extraction.md`: video/code/PRD/spec extraction.
- `references/prior-art-search.md`: product, academic, and patent search playbook.
- `references/layout-consistency.md`: layout inventory, design tokens, image policy, and consistency QA.
- `references/slidev-layout.md`: imagegen -> Slidev -> Mermaid layout workflow.
- `references/quality-check.md`: QA checklist.
- `assets/prb-document-template.md`: starter PRB Markdown.
- `assets/prb-slidev-template.md`: starter Slidev deck.
