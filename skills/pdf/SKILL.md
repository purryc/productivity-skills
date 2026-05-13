---
name: pdf
description: Use when a PDF file, PDF export, PDF conversion, PDF visual QA, form filling, or PDF share version is involved.
---

# PDF Public Wrapper

Use this wrapper for PDF operations in the productivity-skills system.

For new deliverables, `deliverable-director` chooses the source of truth first: Slidev, PPTX, or DOCX. PDF is normally the final share/read-only export.

## Role Boundary

- Use PDF for sharing, review, screenshot QA, and final visual comparison.
- Do not treat PDF as the editable source unless the user explicitly asks for PDF editing.
- When converting Slidev/PPTX/DOCX to PDF, compare the rendered PDF against the intended source and report visual drift.

## Public Distribution Note

This repository intentionally ships a wrapper instead of proprietary PDF helper files that may exist in a private agent runtime. Users can connect their own PDF tooling, such as LibreOffice, Poppler, Python PDF libraries, or platform-native preview/export tools.

## Minimum QA

- PDF exists and opens.
- Page count matches the intended source.
- Text is not blank or obviously missing.
- Critical visuals and tables are visible.
- Exported PDF is treated as a share artifact, not the editable master.
