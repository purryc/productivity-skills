# PRB Presentation Structure

## Canonical PRB Presentation Spine

Use this structure for `slides.md` by default. This is the unified spine from the two reference PPTX files.

1. **Title / Metadata**
   - Invention title, technical field, inventors, version, date, source artifacts.

2. **Background / Technical Field**
   - Market or platform shift.
   - User workflow pressure.
   - Technical constraint that makes the problem non-trivial.

3. **Product Prior Art**
   - Existing products, OS features, competitor flows, platform demos.
   - Show screenshots or UI snippets when possible.
   - State each product limitation in review-ready language.

4. **Academic / HCI Prior Art**
   - Papers, interaction techniques, taxonomies, evaluations.
   - Use this slide to prove the problem domain exists and the chosen interaction family is credible.

5. **Patent Prior Art**
   - Patents and claims near the invention.
   - Show publication numbers and claim focus.
   - End with the unsolved claim gap.

6. **Pain Points / Opportunity**
   - Current user pain.
   - Current technical limitation.
   - Why conventional UI or normal engineering does not fully solve it.

7. **Technical Demo / Prototype Evidence**
   - Show video frames, screenshots, or prototype flow.
   - Tag evidence with `[VIDEO]`, `[CODE]`, `[PRD]`, or `[SPEC]`.

8. **Patent Solution Overview**
   - Core mechanism in one paragraph.
   - System actors and data/state flow.
   - Trigger conditions.
   - Output/result.

9. **System Architecture**
   - Modules, devices, sensors, recognizers, state machines, routing layer, output layer.
   - Use Mermaid for architecture or state flow.

10. **Embodiments**
   - One slide per protectable mechanism.
   - Required subsection order:
     - Current limitation.
     - Trigger/input.
     - System decision.
     - Operation flow.
     - Output/result.
     - Variants.
     - Evidence.
   - Keep implementation and future embodiment separate.

11. **Novelty Points**
   - Rows: novelty point.
   - Columns: prior art baseline, proposed mechanism, difference, claim angle, evidence, risk.

12. **Technical Benefits**
    - Efficiency, continuity, reduced interaction cost, robustness, multi-device support, sensing precision, recoverability, or system integration.

13. **Patent / Business Value**
    - Product coverage, ecosystem fit, standardization potential, defensive value, reuse across product lines.

14. **Discoverability and Avoidability**
    - Discoverability: whether public product behavior, release videos, UI flows, logs, or device outputs reveal the mechanism.
    - Avoidability: how easily competitors can route around the claim; identify claim breadth risk.

15. **Source Index / Appendix**
    - Local files, video timestamps, code references, web links, patent links.
    - Add open questions for attorney or implementation review.

## Reference Deck Pattern

The Chinese cross-device dragging deck is the stricter reference. Its structure is:

`background -> product prior art -> academic prior art -> patent prior art -> pain points -> technical demo -> patent solution -> architecture -> eight embodiments -> novelty -> technical benefits -> business value -> discoverability/avoidability`.

Why it is stricter:

- It separates prior art into product, academic, and patent lanes instead of collapsing them into generic related work.
- It places demo evidence before the solution, so reviewers can see the real problem before reading the claim angle.
- It gives multiple embodiment slides, each tied to a mechanism.
- It closes with novelty, technical benefits, commercial/patent value, and discoverability/avoidability, which is exactly what PRB needs.

The English pen-window deck is not a different structure. It compresses the same PRB chain:

`technical field -> limitations -> related work -> proposed invention -> trigger modes -> embodiment flowcharts -> benefits -> integration with existing product -> seven novelty points -> discoverability/avoidability`.

Map it into the canonical spine:

| English Deck Section | Canonical PRB Slot |
|---|---|
| Technical field / topic | Cover + Background |
| Background & related work | Product + academic prior art |
| Limitations of pen input | Pain points / opportunity |
| Proposed invention | Patent solution overview |
| Triggering modes | Embodiments |
| Flowcharts | Embodiment flow / system architecture |
| Benefits | Technical benefits |
| Integration with Huawei window management | Patent/business value |
| Patentable novelty | Novelty points |
| Discoverability / avoidability | Discoverability and avoidability |

Default compressed storyline:

`why now -> what exists -> what remains unsolved -> mechanism -> embodiments -> novelty contrast -> value -> proof/avoidance`.

## Writing Style

- Use conclusion-first paragraphs.
- Prefer patent-style language: "A method/system may include...", "in response to...", "determining...", "causing...", "wherein...".
- Explain why each mechanism is not just a UI preference.
- For Chinese output, keep bilingual section titles when useful: `现有技术 Prior Art`, `实施例 Embodiment`, `创新点 Novelty`.
- Avoid marketing words unless tied to technical benefit.

## Slide Count Guidance

- Small invention: 12-15 slides.
- Normal PRB: 18-24 slides.
- Complex multi-embodiment invention: 24-30 slides.

Do not reduce the three prior-art lanes unless the user explicitly wants a very short deck.

## Embodiment Naming

Good embodiment titles name the mechanism:

- "Embodiment 1: Relative-position-aware target device determination"
- "Embodiment 2: Input-state-dependent object selection"
- "Embodiment 3: Intermediate transfer state for interrupted cross-device drag"
- "Embodiment 4: Bezel-initiated global pen gesture mode"
- "Embodiment 5: Voice or handwriting based app assignment after stroke"

Bad embodiment titles only name the feature:

- "Better dragging"
- "Window management"
- "AI mode"
- "New interaction"
