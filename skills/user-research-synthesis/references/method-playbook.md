# UX Research Method Playbook

Use this file when the task needs method-level rigor, study design, or a research operations plan.

## Intake Rubric

Before choosing a method, identify:

| Question | Why it matters |
|---|---|
| What decision will this research change? | Prevents research theater |
| Which users are in scope? | Controls recruitment and interpretation |
| What do we already know? | Avoids rediscovering old findings |
| What is the riskiest assumption? | Focuses the study |
| What evidence exists now? | Determines whether to synthesize or collect |
| What is the time/budget constraint? | Shapes method and sample |
| What would count as success? | Connects findings to product impact |

## Method Selection

| Situation | Method | Notes |
|---|---|---|
| Unknown needs or workflows | Semi-structured interviews, contextual inquiry | Ask about recent behavior and workarounds |
| Validate a concrete flow | Moderated usability test | Use realistic tasks and observable success criteria |
| Check IA or navigation | Tree testing, card sorting | Good for labels, grouping, findability |
| Size a known issue | Survey, product analytics | Report segment cuts and uncertainty |
| Explain metric movement | Funnel/cohort analysis + interviews | Quant identifies where; qual explains why |
| Track change over time | Diary study, longitudinal analytics | Useful for habits, retention, recurring workflows |
| Compare alternatives | A/B test, concept test, preference test | Match method to risk: behavior beats preference |
| Evaluate inclusivity | Accessibility audit + assistive-tech user sessions | Include screen reader, keyboard, motor, cognitive contexts |
| Understand market expectations | Competitive UX analysis | Compare workflows and trust cues, not feature counts |

## Research Planning

A strong plan includes:

- Objective: the product decision and user outcome.
- Research questions: 3-5 questions that can be answered with available methods.
- Hypotheses: what the team believes and how it could be wrong.
- Participants: segment, screening criteria, exclusion criteria, sample target.
- Method: why this method fits the decision and constraints.
- Stimulus: prototype, live product, concept, script, or data source.
- Metrics: task success, error rate, time, confidence, SUS/SEQ, conversion, retention, NPS, etc.
- Ethics: consent, recording, incentive, privacy, sensitive topics.
- Analysis: coding plan, segment cuts, evidence strength, decision criteria.
- Deliverables: report, readout, clips, journey map, opportunity backlog, research repository update.

## Interviews

Use interviews for:

- Motivations and mental models.
- Purchase, adoption, churn, and trust decisions.
- Workarounds and hidden costs.
- Vocabulary and category framing.
- Early discovery before a solution exists.

Guide structure:

1. Warm-up and role/context.
2. Recent real situation.
3. Step-by-step workflow reconstruction.
4. Pain, stakes, constraints, and workarounds.
5. Existing alternatives and switching criteria.
6. Reaction to concept or prototype, if relevant.
7. Wrap-up and permission to follow up.

Avoid:

- "Would you use this?" without a real context.
- Leading users toward the team's preferred answer.
- Asking users to rank features they have not experienced.
- Treating one vivid quote as a validated finding.

## Usability Testing

Use for:

- Task completion and learnability.
- Navigation, copy, and interaction clarity.
- Prototype comparison.
- Error recovery and feedback quality.
- Accessibility and assistive-technology behavior.

Plan:

- Define task goal and start state.
- Specify success, partial success, failure, and critical error.
- Use realistic data and constraints.
- Ask participants to think aloud without coaching.
- Observe behavior before asking interpretation questions.

Metrics:

- Completion rate.
- Time on task.
- Error count and type.
- Assistance needed.
- Confidence or SEQ.
- Severity and recoverability.

Severity rubric:

| Severity | Meaning |
|---|---|
| Critical | Blocks task or causes harmful decision |
| High | Major friction, repeated error, or trust loss |
| Medium | Recoverable confusion or inefficient path |
| Low | Minor polish, copy, or expectation mismatch |

## Survey Design

Use surveys for:

- Measuring prevalence.
- Segment comparisons.
- Ranking known needs.
- Tracking attitudes over time.

Design rules:

- Ask one thing per question.
- Avoid leading, double-barreled, loaded, or jargon-heavy wording.
- Randomize where order bias matters.
- Pilot before distribution.
- Include "not applicable" when valid.
- Use open-ended questions sparingly and analyze them thematically.

Analysis rules:

- Report distributions, not just means.
- Break down by segment.
- State response rate and sampling bias.
- Avoid false precision for small samples.
- Treat correlations as hypotheses, not causal proof.

## Analytics and Funnel Diagnosis

Use analytics to identify:

- Drop-off points.
- Activation and retention patterns.
- Feature adoption.
- Segment differences.
- Frequency and intensity.
- Cohort changes after releases.

Workflow:

1. Define the expected user journey.
2. Map events to actual behavior.
3. Check instrumentation quality.
4. Segment by user type, plan, device, acquisition source, geography, or experience level.
5. Identify where behavior diverges from expectation.
6. Generate qualitative hypotheses.
7. Recommend experiments or follow-up research.

## A/B Test Interpretation

Check:

- Hypothesis and expected mechanism.
- Primary metric and guardrail metrics.
- Randomization unit.
- Sample size and exposure.
- Practical significance, not only statistical significance.
- Segment interactions.
- Novelty effects or seasonality.
- Whether the result changes the product decision.

## Personas, JTBD, and Segmentation

Evidence-based personas should be defined by behavior:

- Context and constraints.
- Goals and jobs.
- Decision criteria.
- Workflows and tool ecosystem.
- Pain intensity and workarounds.
- Adoption or churn triggers.

JTBD format:

```
When [context], the user wants to [make progress], so they can [desired outcome], but [constraint/anxiety] gets in the way.
```

## Journey Mapping

Map:

- Stage.
- User goal.
- Touchpoints.
- Actions.
- Thoughts and emotions.
- Pain points.
- Backstage/system causes.
- Evidence.
- Opportunities.
- Metrics.

Use journey maps when the problem crosses screens, teams, channels, or time.

## Accessibility and Inclusive Research

Consider:

- Screen reader behavior.
- Keyboard navigation.
- Touch target and motor control.
- Color contrast and visual load.
- Cognitive load and memory burden.
- Plain language and localization.
- Captions, transcripts, and audio alternatives.
- Device, network, and situational constraints.

Pair heuristic review with real user testing when risk is high.

## Competitive UX Analysis

Analyze:

- Entry points and onboarding.
- Core task flow.
- Information architecture.
- Trust, safety, and privacy cues.
- Pricing and value comprehension.
- Empty states, errors, and recovery.
- Accessibility and mobile behavior.
- Category conventions and differentiation.

Output should identify expectation gaps and opportunities, not just screenshots.

## Research Ops

For ongoing practice:

- Maintain a research repository with raw data, tags, findings, and decisions influenced.
- Create participant panels and consent/incentive standards.
- Review stale insights quarterly.
- Link each insight to evidence and product decisions.
- Track research impact: roadmap changes, metric improvements, risk reductions, and avoided work.

## Confidence Levels

| Confidence | Use when |
|---|---|
| High | Multiple sources, enough sample, behavior observed, segment-consistent |
| Medium | Plausible pattern, some triangulation, limited sample or segment coverage |
| Low | Single source, self-reported only, unclear sample, or unvalidated interpretation |

Always state what would raise confidence.
