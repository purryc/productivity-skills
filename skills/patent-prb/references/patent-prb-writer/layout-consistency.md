# Layout Consistency

## Core Rule

Guarantee consistency by making layout deterministic. Do not design slides one by one. Build a small layout system first, then fill it.

Required sequence:

1. **Reference inventory**: inspect previous PPTX thumbnails and extract recurring slide archetypes.
2. **Design tokens**: lock aspect ratio, margins, colors, font scale, line weights, borders, image treatment, captions, and footer.
3. **Archetype library**: map every PRB slide to one of 6-8 fixed layouts.
4. **Asset normalization**: crop/search/imagegen outputs into fixed image frames.
5. **Screenshot QA**: render all slides and compare against the reference inventory.

## Reference Inventory

For each provided reference PPTX, capture:

| Dimension | What To Record |
|---|---|
| Canvas | `4:3` or `16:9`, slide width/height |
| Margins | top, left, right, bottom safe area |
| Header | title position, title color, bilingual style |
| Footer | logo/author/confidential/page number pattern |
| Accent | red wedge, red title, red table header, red callout |
| Layouts | cover, prior-art grid, evidence compare, solution overview, architecture, embodiment, novelty, value |
| Image Frame | border, crop style, caption, source tag |
| Tables | header color, density, font size, max rows |
| Diagram | Mermaid/flowchart scale, line weight, red emphasis |

Default from the current reference decks:

- Huawei-style white canvas with restrained grey structure and deep red accent.
- Dense PRB review pages, not marketing hero pages.
- Left/top title area, bottom metadata/footer, content in 2-column or 3-column grids.
- Evidence screenshots are boxed and captioned; they are not decorative backgrounds.
- Red is used for section identity and emphasis, not as a full-page theme.

## Design Tokens

Lock these tokens in Slidev CSS before writing slide content:

```css
:root {
  --prb-red: #9b0000;
  --prb-text: #1f2328;
  --prb-muted: #6f6f6f;
  --prb-border: #d8d8d8;
  --prb-bg-soft: #f7f7f7;
  --prb-margin-x: 48px;
  --prb-margin-y: 34px;
  --prb-gap: 18px;
}
```

Rules:

- Use one title scale across normal slides.
- Use one table style across all prior-art and novelty slides.
- Use one evidence-card style across searched images, video frames, and generated images.
- Use one footer style across the whole deck.
- Change layout archetype, not local spacing, when content does not fit.

## Slide Archetypes

Every slide should use one of these archetypes:

| Archetype | Use For | Fixed Layout |
|---|---|---|
| `cover` | title / metadata | large title, metadata block, restrained red accent |
| `context-two-col` | background, pain point | text left, evidence image right |
| `prior-art-grid` | product / academic / patent | table or 3-card grid |
| `evidence-strip` | demo/prototype sequence | 3-5 equal image frames with captions |
| `system-architecture` | architecture | large Mermaid diagram + concise side notes |
| `embodiment-flow` | each embodiment | Mermaid flow left, mechanism card right |
| `matrix` | novelty / comparison | dense table with red header |
| `value-two-col` | benefits, value, discoverability | paired panels |

If a slide does not fit an archetype, revise content before inventing a new layout.

## Mermaid Design Tokens

Mermaid charts must visually belong to the PRB deck. Use `theme: base` with explicit theme variables in every Mermaid block:

| Mermaid Variable | PRB Token / Value | Purpose |
|---|---|---|
| `fontFamily` | `Inter, PingFang SC, Microsoft YaHei, sans-serif` | match deck typography |
| `primaryColor` | `#f7f7f7` | light node fill |
| `primaryTextColor` | `#1f2328` | normal text |
| `primaryBorderColor` | `#9b0000` | red node border |
| `lineColor` | `#9b0000` | red flow emphasis |
| `secondaryColor` | `#ffffff` | white secondary fill |
| `clusterBorder` | `#d8d8d8` | grey group boundary |
| `edgeLabelBackground` | `#ffffff` | readable labels |

Every Mermaid slide must also include a speaker-note backup:

````md
<!--
MERMAID_SOURCE
```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart LR
  A[Input] --> B[Decision]
```
-->
````

QA rule: if the rendered Mermaid block changes, update the `MERMAID_SOURCE` note in the same edit.

## Image Policy

Use images in this order:

1. **Prototype frames** from the user's video for evidence.
2. **Real screenshots** from codebase, product pages, or prior-art pages.
3. **Web-searched product/prior-art images** with source URL captured.
4. **Imagegen** for conceptual visuals, blank wireframes, device mockups, or missing explanatory visuals.

Generated images must obey:

- No final body text inside the image.
- No fake logos or fake patent screenshots.
- Same aspect ratio as the target frame.
- Same lighting and visual density across a deck.
- Source tag: `[IMAGEGEN]`, plus the prompt saved in `sources.md`.

Search images must obey:

- Preserve URL/source.
- Use screenshots where factual product behavior matters.
- Avoid decorative stock imagery when a UI or device state is the evidence.

## Imagegen Prompt For Consistent PRB Assets

Use this prompt shape for generated images:

```text
Use case: productivity-visual
Asset type: patent PRB presentation evidence/concept visual
Primary request: {describe the missing visual}
Style/medium: clean Huawei-style technical review visual, realistic but restrained
Composition/framing: 16:9 frame, subject centered inside a boxed evidence area, generous margins
Lighting/mood: neutral studio or office lighting, no dramatic shadows
Color palette: white, cool grey, black text-like UI blocks, deep red accent only
Text: no readable body text, no fake labels, no watermark
Constraints: must fit into a PRB slide evidence frame; avoid marketing hero composition
```

If generating blank layout references:

```text
Use case: productivity-visual
Asset type: PRB slide layout wireframe
Primary request: blank slide wireframes matching a Huawei-style patent PRB presentation
Style/medium: clean presentation layout system, white canvas, grey boxes, deep red accent
Composition/framing: create cover, prior-art grid, evidence strip, system architecture, embodiment flow, novelty matrix
Text: only placeholder labels TITLE, TABLE, FLOWCHART, SCREENSHOT, CAPTION
Constraints: no final content, no fake body text, no logos, no watermark
```

## Consistency QA

Before final delivery, render screenshots and inspect:

- All slides use the same title position and title size.
- Footer/caption/source tag behavior is consistent.
- Tables have the same header color, row padding, and density.
- Evidence images share the same frame treatment and crop logic.
- Mermaid diagrams use similar scale and line complexity.
- Mermaid diagrams use the PRB theme directive and have matching source in speaker notes.
- Red accent appears in predictable places.
- No slide uses one-off inline styles unless explicitly matching a reference slide.
- No generated image contains fake readable content.
