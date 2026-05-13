---
theme: default
title: Patent PRB Presentation
canvasWidth: 1280
aspectRatio: 16/9
class: prb
---

<style>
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
.slidev-layout.prb {
  font-family: "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
  color: var(--prb-text);
  background: #ffffff;
  padding: var(--prb-margin-y) var(--prb-margin-x);
}
.prb h1 {
  color: var(--prb-red);
  font-size: 32px;
  line-height: 1.18;
  margin-bottom: 16px;
}
.prb h2 {
  color: var(--prb-red);
  font-size: 22px;
  margin-bottom: 10px;
}
.prb .kicker {
  color: var(--prb-muted);
  font-size: 13px;
  text-transform: uppercase;
  letter-spacing: 0;
}
.prb .grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: calc(var(--prb-gap) + 4px);
}
.prb .grid-3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: var(--prb-gap);
}
.prb .panel {
  border: 1px solid var(--prb-border);
  border-left: 5px solid var(--prb-red);
  padding: 14px;
  min-height: 118px;
}
.prb .evidence {
  border: 1px dashed #b8b8b8;
  background: var(--prb-bg-soft);
  min-height: 180px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--prb-muted);
  font-size: 14px;
  overflow: hidden;
}
.prb .evidence img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.prb table {
  font-size: 12px;
  width: 100%;
}
.prb th {
  background: var(--prb-red);
  color: white;
}
.prb td, .prb th {
  border: 1px solid var(--prb-border);
  padding: 6px 8px;
  vertical-align: top;
}
.prb .caption {
  color: var(--prb-muted);
  font-size: 11px;
  margin-top: 6px;
}
.prb .footer {
  position: absolute;
  left: var(--prb-margin-x);
  right: var(--prb-margin-x);
  bottom: 18px;
  display: flex;
  justify-content: space-between;
  color: var(--prb-muted);
  font-size: 10px;
  border-top: 1px solid #e6e6e6;
  padding-top: 6px;
}
.prb .archetype-note {
  color: var(--prb-muted);
  font-size: 11px;
}
</style>

# {Invention Title}

<div class="kicker">Patent PRB Presentation / 专利评审材料</div>

**Technical field:** {field}
**Inventors:** {names}
**Version:** {version}
**Source artifacts:** {video / codebase / PRD / spec}

---

# Background / Technical Field

<div class="grid-2">
<div>

## Why Now

{market/platform/workflow shift}

## Technical Constraint

{why the problem is non-trivial}

</div>
<div class="evidence">PRODUCT / SCENARIO IMAGE</div>
</div>

---

# Product Prior Art

| Product / Feature | What It Does | Limitation | Gap For This Invention |
|---|---|---|---|
| {product 1} | {baseline} | {limitation} | {gap} |
| {product 2} | {baseline} | {limitation} | {gap} |
| {product 3} | {baseline} | {limitation} | {gap} |

---

# Academic / HCI Prior Art

| Paper / Technique | Interaction Family | Finding | Remaining Gap |
|---|---|---|---|
| {paper 1} | {drag/stroke/gesture/etc.} | {finding} | {gap} |
| {paper 2} | {taxonomy/evaluation/etc.} | {finding} | {gap} |

---

# Patent Prior Art

| Patent | Assignee | Claim Focus | Differentiation Gap |
|---|---|---|---|
| {publication number} | {assignee} | {claim focus} | {gap} |
| {publication number} | {assignee} | {claim focus} | {gap} |

---

# Pain Point / Opportunity

<div class="grid-2">
<div>

## Current Pain

{user and system pain}

## Opportunity

{what remains unsolved after prior art}

</div>
<div>
<div class="evidence">VIDEO FRAME / PROTOTYPE SCREENSHOT</div>
<div class="caption">{source tag and timestamp}</div>
</div>
</div>

---

# Technical Demo / Prototype Evidence

<div class="grid-3">
<div class="evidence">STEP 1</div>
<div class="evidence">STEP 2</div>
<div class="evidence">STEP 3</div>
</div>

<div class="caption">{video timestamps and source tags}</div>

---

# Patent Solution Overview

<div class="grid-2">
<div>

{one-paragraph core mechanism}

**Trigger:** {trigger condition}
**Decision:** {system decision}
**Result:** {technical output}

</div>
<div>

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart LR
  A[Input Layer] --> B[Intent Recognition]
  B --> C[State Manager]
  C --> D[Context Resolver]
  D --> E[Action Executor]
  E --> F[Feedback Layer]
```

</div>
</div>

<!--
MERMAID_SOURCE
```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart LR
  A[Input Layer] --> B[Intent Recognition]
  B --> C[State Manager]
  C --> D[Context Resolver]
  D --> E[Action Executor]
  E --> F[Feedback Layer]
```
-->

---

# System Architecture

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart LR
  U[User / Input Device] --> S[Sensor or Event Layer]
  S --> R[Recognizer]
  R --> M[State Manager]
  M --> C[Context / Device Resolver]
  C --> X[Execution Layer]
  X --> F[Feedback / UI Layer]
```

<!--
MERMAID_SOURCE
```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart LR
  U[User / Input Device] --> S[Sensor or Event Layer]
  S --> R[Recognizer]
  R --> M[State Manager]
  M --> C[Context / Device Resolver]
  C --> X[Execution Layer]
  X --> F[Feedback / UI Layer]
```
-->

---

# Embodiment 1 / {Mechanism Name}

<div class="grid-2">
<div>

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart TD
  S[Trigger/Input] --> D{System Decision}
  D --> A[Operation Flow]
  A --> R[Output/Result]
```

</div>
<div class="panel">

**Current limitation:** {limitation}
**Trigger/input:** {trigger}
**System decision:** {decision}
**Output/result:** {result}
**Evidence:** {source tags}

</div>
</div>

<!--
MERMAID_SOURCE
```mermaid
%%{init: {'theme':'base', 'themeVariables': {'fontFamily':'Inter, PingFang SC, Microsoft YaHei, sans-serif', 'primaryColor':'#f7f7f7', 'primaryTextColor':'#1f2328', 'primaryBorderColor':'#9b0000', 'lineColor':'#9b0000', 'secondaryColor':'#ffffff', 'tertiaryColor':'#f7f7f7', 'clusterBkg':'#ffffff', 'clusterBorder':'#d8d8d8', 'edgeLabelBackground':'#ffffff'}}}%%
flowchart TD
  S[Trigger/Input] --> D{System Decision}
  D --> A[Operation Flow]
  A --> R[Output/Result]
```
-->

---

# Novelty Points

| Novelty Point | Closest Prior Art | Proposed Mechanism | Difference | Evidence | Risk |
|---|---|---|---|---|---|
| {point} | {source} | {mechanism} | {difference} | {tag} | {risk} |

---

# Technical Benefits

<div class="grid-3">
<div class="panel">
<h2>Benefit 1</h2>
<p>{mechanism-linked benefit}</p>
</div>
<div class="panel">
<h2>Benefit 2</h2>
<p>{mechanism-linked benefit}</p>
</div>
<div class="panel">
<h2>Benefit 3</h2>
<p>{mechanism-linked benefit}</p>
</div>
</div>

---

# Patent / Business Value

<div class="grid-2">
<div class="panel">
<h2>Product Coverage</h2>
<p>{product lines and scenarios}</p>
</div>
<div class="panel">
<h2>Defensive / Ecosystem Value</h2>
<p>{standardization, ecosystem leverage, design-around cost}</p>
</div>
</div>

---

# Discoverability / Avoidability

<div class="grid-2">
<div class="panel">
<h2>Discoverability</h2>
<p>{observable behavior, public demo, UI output, device state, test path}</p>
</div>
<div class="panel">
<h2>Avoidability</h2>
<p>{how competitors could route around it and what claim breadth risk remains}</p>
</div>
</div>

---

# Sources / Open Questions

| ID | Type | Source | Notes |
|---|---|---|---|
| {id} | {VIDEO/CODE/PRD/SPEC/WEB/PATENT} | {source} | {notes} |
