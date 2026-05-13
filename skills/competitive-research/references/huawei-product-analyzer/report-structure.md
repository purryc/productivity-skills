# Report Structure — Full Chapter Details

## Chapter 0: Why This Product

> Goal: First-principles judgment on whether this is worth doing.

### 0.1 First Principles
- What is the user's real underlying task?
- Structural defects in current mainstream solutions?
- Does the product solve an "efficiency problem" or a "cognition problem"?
- Need hierarchy: functional → experiential → emotional?

### 0.2 Why Now (Timing)
- Technical maturity ready? (model capability / compute cost / edge chips)
- User behavior already migrated? (habit inflection point)
- Hardware conditions sufficient? (device coverage / sensor capability)
- Platform policy window open? (app store / regulation / ecosystem openness)

### 0.3 False-Demand Test
- High-frequency vs low-frequency? Must-have vs nice-to-have?
- How replaceable? How high is switching cost?
- How strong is habit resistance?
- Does it have "demo effect strong but daily use weak" syndrome?

**Required conclusions**: Opportunity grade (A/B/C), Breakout probability (High/Mid/Low), 3-year survival probability (%).

---

## Chapter 1: Market Landscape

> Goal: Judge ceiling, growth drivers, competitive endgame.

### 1.1 Industry Lifecycle
- Nascent / Growth / Mature / Restructuring? With evidence (penetration / funding density / concentration).

### 1.2 Market Size & Growth Drivers
- TAM / SAM / SOM estimates (with calculation logic)
- If market unspecified: estimate separately for China and US/EU, compare differences
- Growth engines (tech-driven / demand-driven / policy-driven)
- Cross-industry substitution threats

### 1.3 Value Chain
- Upstream (models / compute / data)
- Midstream (platforms / tools / middleware)
- Downstream (end applications / integration solutions)
- Where is value captured most?

### 1.4 Competitive Landscape (Three-Camp View)
- Map players into Native Giants / Vertical Challengers / Open Source & Geeks
- Structural advantages and weaknesses per camp
- Cross-camp user migration paths and switching costs
- Platform vs vertical, tech barrier vs ecosystem barrier
- Winner-take-all dynamics? Which camp most likely wins?

**Required visuals**: Fig1 (market trend line chart, 3-5yr forecast), Table1 (value chain table with value capture ratios).

**Required conclusions**: Market ceiling, concentration trend, whether suitable for startup entry (and best entry point).

---

## Chapter 2: Positioning & Strategy

> Goal: Understand its position in user mindshare and moat.

### 2.1 Core Strategic Positioning
- What is it in the user's mind? (one-sentence definition)
- First-principles value proposition
- Single-point breakthrough vs platform expansion?
- Positioning evolution (past → present → future)

### 2.2 Competitor Matrix (Three-Camp × ≥3 players)
Organize by Native Giants / Vertical Challengers / Open Source & Geeks, ≥1 per camp.
Dimensions: camp / core capability / tech path / user base / pricing / differentiation / structural weakness / switching cost.

### 2.3 User Persona (JTBD Deep Breakdown)
- Role (Who), Core Task (Job), Context (When/Where)
- Pain Points, Gain Triggers, Willingness to Pay, Alternatives

### 2.4 Moat Analysis
- Technology moat (model / algorithm / patents)
- Data moat (proprietary data / data flywheel)
- Habit moat (switching cost / network effects)
- Cost moat (scale advantage / supply chain)
- Ecosystem moat (platform lock-in / developer ecosystem)

**Required visuals**: Table2 (competitor comparison matrix with heat-color), Fig2 (JTBD journey flow, 4-6 steps).

**Required conclusions**: Moat strength (Strong/Medium/Weak), probability of being absorbed by giants, independent survival rating.

---

## Chapter 3: Capability Architecture

> Goal: Full-picture capabilities and growth flywheel.

### 3.1 Feature Architecture Layers
- Core (why users come), Support (ensures core experience), Value-Add (retention/payment), Hidden (algorithm optimization / recommendations / personalization)

### 3.2 User Task Panorama
- Pre-use (discover / install / register / authorize)
- During use (core task flow / high-frequency ops / exception handling)
- Post-use (output / share / store / review)
- Long-term evolution (personal data accumulation / model personalization / ecosystem stickiness)

### 3.3 Complete User Journey
Acquisition → Activation → Engagement → Retention → Revenue → Referral

### 3.4 Growth Flywheel
- Data flywheel? Content flywheel? Social virality? API ecosystem expansion?

**Required visuals**: Fig3 (four-layer architecture diagram), Fig4 (user flow with conversion rate assumptions).

**Required outputs**: Flywheel diagram, core growth lever, minimum flywheel startup condition.

---

## Chapter 4: Reverse Engineering to Rebuild

> Goal: Detailed enough to build an MVP.

### 4.1 System Architecture
- Client tech stack (frontend / native / cross-platform)
- Server architecture (microservices / serverless / hybrid)
- Model layer (proprietary / third-party API / hybrid)
- Data layer (storage / vector DB / cache)
- Monitoring & A/B testing

### 4.2 Data & Model Pipeline
- Collection (input modalities: text/voice/image/multimodal)
- Preprocessing (tokenization / denoising / format standardization)
- Inference (prompt engineering / fine-tuning / RAG)
- Post-processing (error correction / formatting / sensitive filtering)
- Output optimization (personalization / context adaptation / multi-turn memory)

### 4.3 Latency Optimization
- Streaming inference strategy
- Chunked processing / incremental output
- Caching (hot words / frequent queries / result cache)
- Edge vs cloud inference decision logic
- Latency bottleneck analysis (per-stage breakdown)

### 4.4 Privacy & Edge-Cloud Collaboration
- Edge processing scope (sensitive data stays on-device)
- Cloud processing scope (heavy compute)
- Data anonymization strategy
- Compliance (GDPR / China Data Security Law / PIPL)

### 4.5 Cost Structure Estimate
- Per-call cost (token consumption × unit price)
- Inference cost (GPU hours / API fees)
- Compute requirements (peak/average), Storage cost
- Gross margin estimate

### 4.6 Alternative Technical Approaches
- Open-source replicable solutions (models / frameworks / toolchains)
- Commercial API alternatives
- Self-build difficulty level and required team size

**Required visuals**: Fig5 (edge-cloud architecture), Fig6 (data flow timing diagram with latency annotations), Table3 (tech alternatives & replication checklist with cost estimates).

**Required output — Replication Roadmap**:
- MVP milestones (2 weeks / 4 weeks / 8 weeks)
- Module priority ranking
- Key risks and test cases
- Minimum team configuration
- Replication difficulty rating (1-5)
- Key technical barriers
- Technical collapse risk (which dependencies might fail)

---

## Chapter 5: Feedback & Business

> Goal: Is this a good business?

### 5.1 User Feedback Analysis
- Top10 positive keywords + representative reviews
- Top10 negative keywords + representative reviews
- Delight clusters (why users love it), Pain clusters (why users complain)
- NPS tendency

### 5.2 Business Model
- Revenue model (subscription / usage-based / freemium / enterprise)
- Pricing strategy (price anchors / tier logic)
- Conversion path (free → trial → paid → renewal)
- Cross-sell / upsell opportunities

### 5.3 Unit Economics
- LTV estimate (ARPU × retention months)
- CAC estimate (channel cost / organic growth ratio)
- LTV/CAC ratio judgment
- Per-user marginal cost
- Scale effects (marginal cost decreasing?)

### 5.4 Substitution Risk
- Will it be absorbed by OS-level capabilities?
- Will it be replaced by LLM built-in features (ChatGPT / Gemini / Qwen)?
- Platform dependency risk (API repricing / policy changes)

**Required visuals**: Table4 (review keyword table), Fig7 (conversion funnel), Fig8 (market quadrant: platform×vertical / tech barrier×UX barrier).

**Required conclusions**: Business quality rating (Excellent/Good/Fair/Poor), 3-year profitability probability, biggest commercial risk.

---

## Chapter 6: Multi-Device Ecosystem Strategy

> Goal: HCI-expert perspective on multi-device differentiation and evolution.

### 6.1 Input Interaction Differentiation (by device: phone / tablet / PC / foldable / wearable)
- Voice-first? Keyboard-enhanced? Handwriting? Multimodal fusion?
- Optimal input strategy per device
- Accessibility considerations

### 6.2 Scenario Reconstruction Opportunities
- Mobile office (fragmented time / commute / field work)
- Meeting scenarios (real-time transcription / minutes / action items)
- Deep creation (long-form / code / design)
- Multi-task collaboration (split screen / PiP / Agent collaboration)
- Cross-device handoff (task continuation / clipboard sync)

### 6.3 Distributed Ecosystem Design
- Multi-device handoff mechanism (continuation / sync / permissions)
- Data sync strategy (incremental / conflict resolution)
- Distributed compute allocation (edge vs cloud vs collaborative)
- Local + cloud collaboration (privacy / performance / cost triangle)

### 6.4 Three-Phase Evolution Path
- Phase 1: Single-point tool (solves one specific task)
- Phase 2: Capability platform (API / plugins / extensible)
- Phase 3: OS-level entry point (Agent OS / super assistant)

**Required visuals**: Table5 (device × scenario × input strategy matrix), Fig9 (cross-device collaboration flow).

**Required conclusions**: Endgame form prediction, whether it becomes an entry-level product, ecosystem dependency vs contribution assessment.

---

## Final Chapter: Strategic Verdict

> Must directly answer these 5 questions — no hedging.

| # | Question | Requirement |
|---|----------|-------------|
| 1 | Good product? | Score across user value, experience completeness, technical quality |
| 2 | Good business? | Evaluate LTV/CAC, gross margin, scale effects, cash flow |
| 3 | Where's the moat? | List moat types and strength, assess sustainability |
| 4 | Alive in 3 years? | Survival probability + most likely endgame (independent / acquired / dead / pivoted) |
| 5 | How would you rebuild? | Differentiated roadmap: entry point → MVP → expansion → moat construction |

**Required visuals**: Table6 (scorecard: product power / tech barrier / commercialization / ecosystem synergy / risk, each 1-10).
