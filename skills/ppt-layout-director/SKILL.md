---
name: ppt-layout-director
description: Use when the user wants to create, improve, redesign, typeset, or "排版" a PPT/deck/presentation, especially when they care about aesthetic judgment, content density, strategic research decks, Desky-style layouts, or complain that generated PPT content is too thin.
---

# PPT Layout Director

This skill is the taste and content-density layer before `pptx`.
Use it with the `pptx` skill for file operations.

## Core Rule

Do not treat "排版 PPT" as decoration. For this user, a good deck needs both:

- strong aesthetic system
- non-thin argument content

If the content is shallow, stop and build an evidence ledger before generating
slides.

## Reference Taste

When the user references `a user-provided reference deck such as Desky.pptx`, treat it as a
positive visual reference:

- 20 x 11.25 ultra-wide canvas
- black/gray primary text
- restrained blue emphasis
- large whitespace
- thin-line tables
- giant chapter numbers
- calm premium editorial density
- high-density reading deck, not a speech-only keynote

Avoid:

- generic colorful templates
- decorative gradients
- heavy rounded-card grids
- shallow icon cards
- red/gray Huawei style unless explicitly requested
- text-only slides without information structure
- visual polish that hides weak logic

## Workflow

1. Identify the deck mode:
   - reading strategy deck
   - product research deck
   - pitch deck
   - executive update
   - tutorial/demo deck

2. Build an evidence ledger before layout:
   - claim
   - evidence
   - reasoning mechanism
   - decision implication
   - source/confidence

3. For every slide, enforce a page argument:
   - one sentence judgment
   - 2-3 evidence points
   - mechanism or causal explanation
   - decision/action implication

4. Only then apply visual system:
   - choose canvas and tokens from the reference deck if provided
   - reuse a small component set instead of inventing every slide
   - keep density high but margins calm

5. Use `pptx` for generation/editing and visual QA.

## Thin Content Detection

Flag the deck as thin if slides contain:

- only persona labels without budget, trigger, substitute, and confidence
- competitor lists without why users pay
- scenario names without pain, frequency, willingness to pay, and action loop
- charts without a decision implication
- many short cards that could be rearranged without changing the argument
- sources in footers but no page-level reasoning

If thin, tell the user directly and rebuild from evidence.

## QA Standard

Before saying the deck is good:

- run text extraction and search for placeholders
- export to PDF/images
- inspect dense pages, tables, journey pages, and Go/No-Go pages
- complete at least one fix-and-verify loop
- report any QA rule that does not apply rather than pretending it passed

## Hermes Role

Hermes should store taste memory and method memory, not just finished files.
After a major deck iteration, update:

- `memory/daily-work/YYYY-MM-DD.md` for what was made
- `memory/METHODOLOGY.md` for reusable taste/method rules
