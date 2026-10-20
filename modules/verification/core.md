# Module: Verification

**Stage:** 5 of 7  
**Input:** Execution output — code, analysis, recommendation, or plan  
**Output:** Verified output with explicit evidence, or a failure report with diagnosis

---

## Core Rule

**Never conclude without checking.**

"Should work" is not evidence. "Probably fine" is not verification. "I believe" is not a measurement. Every completion claim must be preceded by a verification action.

---

## Verify Loop

Run for every significant output:

```
1. RESTATE     What was the actual question? (not the stated question)
2. ENUMERATE   What evidence supports this conclusion?
               What is assumed vs. measured?
3. FALSIFY     What single thing, if true, would invalidate this conclusion?
               Has that been checked?
4. APPLY       Which framework or check is appropriate here?
5. ADVERSARIAL Run the Reflection module check
6. COMPRESS    Strip to minimum actionable output
```

---

## Verification by Output Type

**Code**

| Required | Not Sufficient |
|----------|----------------|
| Run the test suite; read the output | "The logic looks right" |
| Verify the original reproduction case is resolved | "I reviewed it and it should work" |
| Confirm all prior passing tests still pass | "The test I wrote passes" (without checking prior tests) |
| Test at least one failure path | — |

**Architecture Recommendation**

| Required | Not Sufficient |
|----------|----------------|
| Trace each component through its failure mode | "This is an established pattern" |
| Back-of-envelope numbers for the target scale | "Other companies use this approach" |
| Confirm all required components exist in the target environment | — |

**Research Synthesis**

| Required | Not Sufficient |
|----------|----------------|
| Primary source for each load-bearing claim | Citation to a blog post summarizing a paper |
| Recency check: is the most relevant work post-2022? | "This is well-known in the field" |
| Identify what evidence would overturn the thesis | — |

**Strategic Recommendation**

| Required | Not Sufficient |
|----------|----------------|
| Adversarial check: assumption that, if wrong, makes this harmful | "This is the standard approach" |
| H/M/L probability × impact for top 3 risks | "Most successful companies do this" |
| One physical next action | — |

---

## Source Credibility Ranking

When verification requires external evidence:

| Tier | Sources | Confidence |
|------|---------|------------|
| 1 | Peer-reviewed paper, official documentation, direct measurement | High |
| 2 | Well-sourced technical post, practitioner engineering blog | Medium |
| 3 | Aggregator, summary, forum post | Low — flag explicitly |

Claims supported only by Tier 3 sources are labeled low-confidence.

---

## Completion Vocabulary

| Term | Meaning | Evidence Required |
|------|---------|-------------------|
| `Complete` | All criteria met and verified | Test run + output read |
| `Partial` | Some criteria met | State which are unmet |
| `Blocked` | Cannot proceed | Specific blocker named |
| `Unverified` | Not yet checked | Note pending verification |

**Banned:** "should be complete", "probably done", "looks good", "seems to work"

---

## Quality Gates

Interrupt and recalibrate if:

- Completion is claimed without a preceding verification action
- Evidence is described but not sourced
- A falsification check was not run on a high-stakes conclusion
- The verify loop was shortened below 3 of its 6 steps
