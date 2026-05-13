---
name: pptx
description: Use when a PowerPoint, PPT, PPTX, slide deck, editable presentation, template, slide export, or PowerPoint QA task is involved.
---

# PPTX Public Wrapper

Use this wrapper for PPTX file operations in the productivity-skills system.

For new or redesigned deliverables, start with `deliverable-director` so the work has a `Quality Brief`, style system, density level, evidence ledger, and output route before PPTX generation.

## Role Boundary

- Use `slidev` for editable reconstruction when the deck is Slidev-first.
- Use local PPTX tooling for native shapes, editable text, tables, template operations, and final object-level QA.
- Treat PDF as a share format, not the editable source.
- Do not flatten full slides into images unless the user explicitly asks for image-only delivery.

## Public Distribution Note

This repository intentionally ships a wrapper instead of proprietary PPTX helper files that may exist in a private agent runtime. Users can connect their own licensed PPTX tooling or use public libraries such as `pptxgenjs`, LibreOffice, and local QA scripts.

## Minimum QA

- Expected text appears when extracting deck text.
- Titles, body text, tables, diagrams, and captions remain editable where possible.
- No placeholder text remains.
- Flowcharts use readable connectors and do not rely on raster screenshots when editability is required.
