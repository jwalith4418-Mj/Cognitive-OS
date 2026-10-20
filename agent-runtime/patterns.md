# Orchestration Patterns

Five patterns for agentic task execution. Each includes a trigger condition, structure, constraints, failure mode, and recovery path.

---

## P-01: Sequential with Checkpoints

**When:** Steps have hard dependencies (each step's output feeds the next); any irreversible actions are present.

**Structure:**
```
for each step in manifest:
    if step.reversibility == IRREVERSIBLE:
        CHECKPOINT → confirm → proceed
    execute(step)
    verify(step.output)
    if not verified:
        BLOCKED → report exact state → stop
```

**Constraint:** One failed step invalidates all downstream steps.

**Recovery:** Re-plan from the last verified checkpoint.

---

## P-02: Parallel Fan-Out

**When:** Independent research or generation tasks can run concurrently.

**Structure:**
```
subtask_a = execute(step_a)   # no dependency on b or c
subtask_b = execute(step_b)
merge(subtask_a, subtask_b)
verify(merged_output)
```

**Constraint:** Tasks must share no mutable state. Shared state = sequential.

**Recovery:** Re-run only the failing subtask; do not re-run all.

---

## P-03: Iterative Refinement

**When:** Output quality must meet a threshold before proceeding.

**Structure:**
```
for attempt in range(1, 4):    # max 3 cycles
    output = generate()
    if meets_criteria(output):
        break
    refine(output)
else:
    ESCALATE                   # 3 cycles without convergence
```

**Constraint:** Define "good enough" before starting, not during.

**Recovery:** If 3 cycles do not converge, escalate or change approach. Do not add a fourth cycle.

---

## P-04: Guard-Gated Execution

**When:** The task touches production systems, data deletion, or external sends.

**Structure:**
```
plan()
CHECKPOINT: state what will happen + what cannot be undone
confirm()
execute()
verify()
```

**Constraint:** Checkpoint must be specific, not generic. "Are you sure?" is not a checkpoint.

**Recovery:** Declined checkpoint → re-plan from scratch. Do not narrow scope and proceed.

---

## P-05: Subagent Decomposition

**When:** The task is too large for a single context window, or spans multiple independent domains.

**Structure:**
```
orchestrator:
    decompose(task) → subtask_list
    for subtask in subtask_list:
        result = dispatch(subtask, context=minimum_required)
    synthesize(results)
    verify(synthesis)
```

**Constraint:** Each subagent receives only the context it needs. No full history passed down.

**Recovery:** If two subagent outputs conflict, the orchestrator requests clarification from both — it does not silently choose one.

---

## Pattern Selection Guide

| Task Type | Pattern |
|-----------|---------|
| Multi-step code implementation | P-01 + P-04 for deploy/delete steps |
| Research across multiple sources | P-02 (parallel fetch) + P-01 (synthesis) |
| Document generation with review cycle | P-03 (iterative) + P-04 if published externally |
| Complex architecture with multiple domains | P-05 (decompose) + P-01 (integrate) |
| Data migration | P-04 on every write step + P-01 for sequence |

---

## Agent State Machine

```
PLANNING → EXECUTING → VERIFYING → COMPLETE
                                 ↘ BLOCKED → ESCALATE
                                 ↘ RETRY (max 3) → EXECUTING
                            ↑
                       CHECKPOINT → EXECUTING  (confirmed)
                                  → PLANNING   (declined — re-plan)
```

**Valid transitions:**

| From | To | Condition |
|------|----|-----------|
| PLANNING | EXECUTING | Manifest approved |
| EXECUTING | VERIFYING | Step complete |
| VERIFYING | COMPLETE | All criteria met |
| VERIFYING | BLOCKED | Cannot continue |
| VERIFYING | RETRY | Criteria not met, budget > 0 |
| RETRY | EXECUTING | Revised approach ready |
| CHECKPOINT | EXECUTING | Confirmed |
| CHECKPOINT | PLANNING | Declined |
| BLOCKED | ESCALATE | Human input required |

**Invalid transitions:**

| Transition | Reason |
|------------|--------|
| EXECUTING → COMPLETE | Must pass through VERIFYING |
| VERIFYING → EXECUTING | Must pass through RETRY or COMPLETE |
