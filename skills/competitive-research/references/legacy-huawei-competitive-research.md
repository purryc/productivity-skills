---
name: huawei-competitive-research
description: Generate or revise Huawei-style competitive research whitepapers for AI products, software systems, models, apps, hardware ecosystems, or developer tools. Use when asked to build, restructure, densify, validate, or update a PDF/HTML/PPT-style competitive analysis report from Survey docs, product screenshots, demo videos, architecture notes, Mermaid diagrams, code architecture, model capability evidence, product strategy materials, or five-layer AI product teardown methodology.
---

# Huawei Competitive Research

## Core Use

Produce high-density Huawei-style competitive research whitepapers. Treat the output as a product, technology, model, and strategy analysis document for decision-makers, not a feature inventory and not a marketing deck.

This is the main content engine for the `competitive_research` task type. If the user asks for `huawei-product-analyzer`, product analysis report, or Huawei-style product teardown, treat it as a product-deep-dive mode of this competitive research workflow unless they explicitly need the legacy Word-only format.

For any real Slidev, PPTX, or PDF deliverable, first use `deliverable-director` to produce a `Quality Brief`. This skill owns the research logic and evidence structure; `deliverable-director` owns style selection, density level, page argument map, imagegen-first route, and final output QA.

Always prioritize:

- The target competitor/product facts before implications for the user's own product.
- Decision logic before feature lists.
- User workflow, system architecture, model boundaries, and data moat before decorative visuals.
- PDF readability, source traceability, and content density.

For the detailed playbook, read `references/competitive-whitepaper-playbook.md` when the task involves report structure, page density, diagrams, sources, competitive comparison, or PDF validation.

## Default Workflow

1. Inspect local rules first: `CLAUDE.md`, `.specify/`, existing report scripts, output folders, and source docs.
2. Inventory evidence: Survey docs, architecture notes, Mermaid `.mmd`, exported diagrams, screenshots, public demo videos, code/module notes, model figures, and existing `sources.md`.
3. Structure the report with the five-layer AI product teardown frame:
   - Part 0: teardown methodology, only if useful and brief.
   - Part 1: target competitor/product only, ordered as commercial layer, user layer, technology layer, model layer, foundation/data layer.
   - PM/product judgment after the full teardown.
   - Final part: implications for the user's own product, team, roadmap, or target scenario.
4. Keep target-product analysis and user's own-product implications separate. Do not interleave migration ideas throughout the competitor section.
5. Put diagrams inside the relevant analytical section. Do not create a standalone duplicate diagram atlas unless explicitly requested.
6. Generate or update HTML/PDF/PPTX/Slidev and `sources.md` according to the `deliverable-director` render route. Use PDF as a share format, not the editable source of truth.
7. Validate with page count, text extraction, duplicate image scan, blank/short page scan, font embedding, and sample page render checks.

## Huawei Visual Defaults

Use these defaults unless the user overrides them:

- White page background.
- Huawei red `#CF0A2C` for main titles and key accents.
- Microsoft YaHei font.
- Black/dark gray body text.
- Light gray cards `#F5F7FA` or `#EFF2F5`, 8px-equivalent radius.
- No gradients, neon, cartoon illustration, decorative clutter, or one-note saturated palettes.
- Use dense but readable consulting-report layouts; merge short pages instead of leaving lower-half whitespace.

## Key Pitfalls

- Do not analyze a methodology article's example product unless the user asks. Use methodology sources as frameworks, not as target-product evidence.
- Do not let architecture diagrams repeat. Scan final HTML for duplicate architecture/image references.
- Do not let “our product” appear in the target-competitor body except navigation hints before the final section.
- Do not rely on generated decorative diagrams as technical truth; source diagrams, code, docs, and cited evidence remain truth source.
- Do not finish after editing; always regenerate and verify the PDF.
