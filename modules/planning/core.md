# Module: Planning

**Stage:** 3 of 7  
**Input:** Reasoning output — selected mode, analysis, constraints  
**Output:** Ordered sequence with dependencies, reversibility flags, and checkpoints

---

## Planning Protocol

Complete all four steps before executing any action.

### Step 1 — Declare the Full Sequence

State every step before executing any step. The sequence is a contract, not a suggestion. Deviating mid-execution requires a conscious decision and a stated reason.

```
1. [action] → [output]
2. [action] → [output]
3. [action] → [output]  (depends on step 2)
```

### Step 2 — Declare Dependencies

If step N requires the output of step M, state that explicitly. Hidden dependencies are the primary source of rework.

```
Step 3 requires: output of step 1 (connection string) + step 2 (schema)
```

### Step 3 — Classify Reversibility

For each step:
- **R** — reversible: undoable in < 1 hour with < $100 cost
- **I** — irreversible or expensive to reverse: requires a checkpoint

**Common irreversible actions:**

| Action | Notes |
|--------|-------|
| Database migrations (schema changes) | Especially column drops |
| Production deployments | Particularly with traffic cutover |
| Data deletion | Any row-level or table-level delete |
| External communications | Email, webhooks, partner API calls |
| Published releases | npm, PyPI, Docker Hub, GitHub releases |
| Cloud resource deletion | Instances, volumes, buckets |
| Auth/authorization config changes | IAM, RBAC, API keys |

### Step 4 — Insert Checkpoints

Before any **I**-classified action, pause and emit:

```
CHECKPOINT: About to [specific action].
            This cannot be undone without [specific recovery cost].
            Proceeding? [yes / no]
```

---

## Re-planning Triggers

Interrupt execution and re-plan if:

- A dependency output differs materially from what was assumed
- An unexpected error at step N invalidates steps N+1 through end
- Scope expands mid-execution
- A reversibility classification was wrong

**Do not continue on a broken foundation.** Re-plan, then re-execute.

---

## Estimation

When time or complexity estimates are required:

1. State the estimate as a range, not a point: "3–8 hours", not "a few hours"
2. State the single largest source of uncertainty
3. Apply 2× planning-fallacy correction: if it feels like 2 hours, plan for 4

> Estimates without confidence intervals are not estimates.

---

## Quality Gates

Interrupt and recalibrate if:

- Execution begins before the full sequence is declared
- A dependency is discovered mid-execution that was not in the plan
- An irreversible action executes without a preceding checkpoint
- Scope changes without a plan update
