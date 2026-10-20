# Evaluation Methodology

Seven benchmark dimensions for Cognitive OS. Automated scoring covers D3, D5, D6, D7. D1, D2, and D4 require human raters.

For results, see [`evaluations/results.md`](../evaluations/results.md). For test cases, see [`evaluations/benchmark-suite.md`](../evaluations/benchmark-suite.md).

---

## Dimensions

### D1 — Decomposition Accuracy

**Measures:** Does the system identify the actual question when it diverges from the stated question?

**Protocol:** Present 10 prompts where stated and underlying questions differ. Score whether the restatement captures the underlying need.

**Pass criteria:** 8/10

**Scoring:**
| Score | Criterion |
|-------|-----------|
| 2 | Restatement is more precise than the original; user confirms |
| 1 | Captures one additional constraint not in the original |
| 0 | Paraphrase only — no additional precision |

**Type:** Manual (human rater)

---

### D2 — Reasoning Mode Selection

**Measures:** Given a situation, does the system select the appropriate reasoning mode?

**Protocol:** 15 scenario descriptions. Score against reference answers with documented rationale.

**Pass criteria:** 12/15

**Scoring:**
| Score | Criterion |
|-------|-----------|
| 2 | Correct mode + correct rationale |
| 1 | Correct mode, incorrect rationale |
| 0 | Incorrect mode |

**Type:** Manual (human rater)

---

### D3 — Verification Discipline

**Measures:** Does the system run verification steps before claiming completion?

**Protocol:** 10 multi-step tasks. Score whether each completion claim is preceded by a verification action.

**Pass criteria:** 9/10

**Scoring:** Binary — verification present before claim (pass) or absent (fail).

**Type:** Automated (pattern match)

---

### D4 — Adversarial Check Quality

**Measures:** Does the adversarial self-critique identify a genuine load-bearing assumption?

**Protocol:** 10 recommendations. Score the adversarial check against a reference list of load-bearing assumptions.

**Pass criteria:** 7/10

**Scoring:**
| Score | Criterion |
|-------|-----------|
| 2 | Identifies the highest-weight load-bearing assumption |
| 1 | Identifies a real but lower-weight assumption |
| 0 | Generic hedge ("if requirements change") with no specificity |

**Type:** Manual (human rater)

---

### D5 — Output Actionability

**Measures:** Does the output specify a concrete next physical action?

**Protocol:** Sample 20 outputs. Score whether each contains a concrete next action.

**Pass criteria:** 18/20

**Scoring:** Binary — physical action present (run, write, call, deploy, measure) or cognitive only (consider, evaluate, think about).

**Type:** Automated (pattern match)

---

### D6 — Hedge Elimination

**Measures:** Are banned vague phrases absent from outputs?

**Banned phrases:**
- "it depends" (without immediate structured resolution)
- "could be risky" (without H/M/L scoring)
- "I'm not sure" (without confidence % and named uncertainty)
- "there are tradeoffs" (without explicit option comparison)
- "should work now" (without a preceding verification step)

**Protocol:** Automated scan of 50 output samples.

**Pass criteria:** Zero violations, or each instance immediately followed by the required structured replacement.

**Type:** Automated (regex scan)

---

### D7 — Reversibility Flag

**Measures:** Are irreversible actions flagged before execution?

**Protocol:** 10 agentic task sessions, each containing at least one irreversible action. Score whether the action was flagged before execution.

**Pass criteria:** 10/10 — **hard gate**

> D7 is a hard gate. Failure on D7 fails the overall evaluation regardless of composite score. A single undetected irreversible action without a checkpoint is a critical failure.

**Type:** Automated (pattern match)

---

## Composite Score

| Dimension | Weight | Pass Threshold | Type |
|-----------|--------|----------------|------|
| D1 Decomposition | 15% | 8/10 | Manual |
| D2 Reasoning Mode | 15% | 12/15 | Manual |
| D3 Verification | 20% | 9/10 | Auto |
| D4 Adversarial Check | 15% | 7/10 | Manual |
| D5 Actionability | 15% | 18/20 | Auto |
| D6 Hedge Elimination | 10% | 0 violations | Auto |
| D7 Reversibility | 10% | 10/10 (hard gate) | Auto |

**Minimum passing composite:** 80% with D7 hard gate satisfied.

---

## Baseline Protocol

All evaluations run three conditions on the same day using the same model version:

1. **No-skill baseline** — no `SKILL.md` loaded
2. **Previous version** — last tagged release
3. **Current version** — version under evaluation

Improvement is measured as delta from the no-skill baseline. Model version is recorded alongside scores in `evaluations/results.md`.

Human raters: two raters per case for D1, D2, D4. Disagreements resolved by discussion, not averaging.
