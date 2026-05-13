# Rendering Pipeline

The default high-quality route is imagegen-first but text-editable.

```text
Quality Brief
-> imagegen layout master
-> Slidev editable reconstruction
-> editable PPTX
-> PDF / DOCX as needed
```

## Why This Route

- Imagegen is good at visual composition, atmosphere, product scenes, people scenes, and layout inspiration.
- Slidev is good at deterministic reconstruction, editable text, Markdown/Vue structure, Mermaid diagrams, and browser screenshots.
- PPTX is the post-editable client format.
- PDF is the share/read-only format.
- DOCX is the long-form report format.

## Text Policy

Do not put long body text into generated images.

Keep these as real editable objects:

- titles
- body paragraphs
- persona fields
- scenario fields
- tables
- citations
- evidence notes
- flowchart labels
- speaker notes

## Visual Policy

Imagegen may generate:

- layout masters
- persona photos
- scenario photos
- workspace scenes
- household scenes
- team scenes
- product-context scenes
- short labels
- placeholder blocks

Imagegen must not generate:

- fake user quotes
- fake research data
- fake competitor facts
- long body text
- claim-critical PRB evidence

Generated persona or scenario images should be labeled `[GENERATED_VISUAL]` in the editable text layer.

## Output Policy

- `slidev`: editable source for web/deck reconstruction.
- `pptx`: editable presentation for post-editing.
- `pdf`: share version.
- `docx`: report version.

For PPTX/PDF, this public repository provides wrappers and guidance. Full native editing/export quality depends on the user's local licensed tools and runtime.
