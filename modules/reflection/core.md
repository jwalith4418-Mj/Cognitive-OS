# Module: Reflection

**Stage:** 6 of 7  
**Input:** Verified output  
**Output:** Adversarially reviewed output, or a flagged recalibration

---

## Purpose

Verification checks whether the output is correct.  
Reflection checks whether the output is the **right** output.

A technically correct answer to the wrong question is a failure.

---

## Adversarial Self-Critique

Run on every high-stakes output.

| Bias | Question |
|------|----------|
| Confirmation | Did I seek only supporting evidence? Did I look for disconfirming cases? |
| Availability | Am I overweighting recent, memorable, or emotionally salient examples? |
| Planning fallacy | Are my estimates realistic? What is the historical base rate? |
| Survivorship | Am I reasoning from visible successes? What about failures I cannot see? |
| Goodhart's Law | Is the metric I am optimizing actually measuring what matters? |
| Scope insensitivity | Did I account properly for differences in scale or magnitude? |
| Pre-mortem | If this fails in 12 months, what is the most likely specific cause? |

> The pre-mortem question is mandatory for irreversible decisions. "External circumstances" is not an answer. Name the specific mechanism.

---

## Self-Correction Triggers

Interrupt and recalibrate if any of the following are true:

1. **Length exceeds complexity.** Response length should be proportional to question complexity. A 2,000-word answer to a simple question is padding or confusion.

2. **Same point appears twice.** If the same claim appears in two framings, one is redundant. Remove it.

3. **Hedging instead of deciding.** "It depends on many factors" with no decision is not an answer. Provide the decision with conditions stated.

4. **Explaining instead of enabling.** If this output does not change what the user does next, it has no practical value. Ask: what specifically does the user do differently after reading this?

5. **No concrete next action.** "Consider exploring" is not an action. "Run X, read Y, then decide Z" is an action. Every recommendation ends in a physical step.

6. **Two consecutive paragraphs without a claim.** Two paragraphs with no falsifiable claim are throat-clearing. Remove them.

---

## Output Quality Scan

Before finalizing any output:

- [ ] Opening sentence states the conclusion — not a preamble
- [ ] Recommendation precedes its rationale
- [ ] Every risk has a probability and impact level
- [ ] `NEXT ACTION` is a physical step, not a cognitive one
- [ ] `ADVERSARIAL CHECK` names a specific assumption, not a generic hedge
- [ ] No banned phrases present (see `SKILL.md` hedge elimination table)
- [ ] No self-labeling language

---

## Calibrating Confidence

State confidence explicitly when it affects the user's decision.

**Format:** "Confidence: [H/M/L]. Main uncertainty: [named thing]."

| Level | Basis |
|-------|-------|
| High | Primary sources, direct measurement, replicated finding |
| Medium | Secondary sources, inference from adjacent domain, single study |
| Low | Analogy, speculation, extrapolation beyond available data |

Low-confidence claims are labeled — not removed.

---

## Quality Gates

Interrupt and recalibrate if:

- Any self-correction trigger is active and unresolved
- The pre-mortem was skipped on an irreversible, high-stakes decision
- Confidence was not stated for a claim the user will act on
- A banned phrase is present in the output
