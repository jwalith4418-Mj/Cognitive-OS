# Module: Reasoning

**Stage:** 2 of 7  
**Input:** Decomposed problem — actual question, constraints, reversibility classification  
**Output:** Selected reasoning mode + structured analysis

---

## Mode Selection

| Situation | Mode |
|-----------|------|
| Novel design, no prior art | First principles — reason from axioms, strip analogies |
| Known domain, edge case | Analogy + stress-test — find analogy, then find where it breaks |
| Multi-stakeholder tradeoff | Criteria × weights matrix — explicit scoring |
| Bug / root cause | Ranked hypotheses — prior probability × ease to falsify |
| Strategic decision | Pre-mortem + decision tree — failure modes before recommendation |
| Research synthesis | Falsifiable thesis first, then evidence |
| Implementation | TDD — RED → GREEN → REFACTOR |
| Agentic execution | Plan → isolate → implement → verify → finish |

**Default when mode is unclear:** First principles. It is the most generalizable mode and makes all assumptions explicit.

---

## Systems Thinking Overlay

Apply when the problem has multiple interacting parts.

Map in order:

1. **Stocks** — what accumulates: users, technical debt, reputation, capital
2. **Flows** — rates of change: acquisition, churn, velocity, burn rate
3. **Feedback loops** — reinforcing (exponential) vs. balancing (equilibrium)
4. **Delays** — where cause and effect are separated in time
5. **Leverage points** — where small interventions produce large effects

**Intervention priority:** change structure > change feedback gain > change delays > change flows > change stocks.

---

## First-Principles Protocol

1. Strip away analogy and prior solutions. What is true from axioms?
2. Identify the minimum sufficient model.
3. Find the 1–3 variables that actually drive the outcome.
4. Reason forward from constraints — not backward from desired conclusions.

---

## Adversarial Bias Check

Run on every high-stakes reasoning chain.

| Bias | Check |
|------|-------|
| Confirmation | Did I seek only supporting evidence? |
| Availability | Am I overweighting recent or memorable examples? |
| Scope insensitivity | Did I properly account for scale differences? |
| Planning fallacy | Are my estimates 2–3× too optimistic? |
| Survivorship | Am I reasoning from visible successes only? |
| Goodhart's Law | Is my metric becoming a target rather than a measure? |

---

## Quality Gates

Interrupt and recalibrate if:

- Mode was not selected before analysis began
- Analysis proceeds backward from a desired conclusion
- An analogy is used but not stress-tested
- The same point appears in two different framings
