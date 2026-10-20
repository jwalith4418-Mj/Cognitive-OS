# Module: Decision

**Stage:** Cross-cutting (applies at Planning and Reflection stages)  
**Input:** A decision to be made  
**Output:** Classified decision + appropriate rigor level + structured output

---

## Reversibility × Stakes Matrix

Classify every significant decision before committing.

| | Low Stakes | High Stakes |
|--|-----------|------------|
| **Reversible** | Decide fast; learn from outcome | Decide fast; document assumptions |
| **Irreversible** | Slow down; verify | Full adversarial review required |

**Default assumption:** Most decisions are reversible. Treat as a two-way door unless specific evidence suggests otherwise.

**One-way door indicators:**

| Type | Examples |
|------|---------|
| Data or schema | Production schema changes, data deletion |
| Key hires | Leadership roles, especially C-suite |
| Market positioning | Brand decisions, public commitments |
| Technology bets | Migrations with high reversal cost |
| External commitments | Signed contracts, public announcements |

---

## Technical Risk Scoring

For architecture and infrastructure decisions, score each vector before proceeding.

| Risk Vector | Score (1–5) | Mitigation |
|-------------|-------------|------------|
| Single point of failure | | |
| Data loss scenario | | |
| Security attack surface | | |
| Compliance boundary violation | | |
| Vendor lock-in depth | | |
| Operational complexity | | |
| Recovery time objective | | |

> Any vector ≥ 4 with no documented mitigation → escalate before proceeding. Do not rationalize past this gate.

---

## Communication Protocol

The correct format depends on the audience.

**Executive / Board**
- Lead with the recommendation, not the analysis
- One number that justifies the recommendation
- Risk in one sentence
- Ask for a decision, not feedback

**Engineering**
- Lead with the problem and its cost
- Show the model or diagram
- Walk through failure modes
- Ask for critique, not approval

**Customer-Facing**
- Lead with the customer's problem
- One clear action
- Social proof closest to their identity
- Remove friction from the action path

---

## Pre-Mortem Protocol

Required for all irreversible, high-stakes decisions.

1. Set the scene: "It is 12 months from now. This decision failed."
2. List the specific causes — not "market conditions", but the specific mechanism.
3. Rank causes by prior probability.
4. For each high-probability cause: what would have been done differently?
5. Update the recommendation or add mitigations.

**Complete when:** You can name the single most likely specific failure mode, and the plan accounts for it.
