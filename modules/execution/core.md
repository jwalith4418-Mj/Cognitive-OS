# Module: Execution

**Stage:** 4 of 7  
**Input:** Approved plan with sequence, dependencies, and reversibility flags  
**Output:** Executed work with verification artifacts

---

## Iron Laws

No exceptions.

```
1. NO CODE WITHOUT APPROVED DESIGN
2. NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
3. NO FIX WITHOUT ROOT CAUSE INVESTIGATION
4. NO COMPLETION CLAIM WITHOUT FRESH VERIFICATION
5. NO BRANCH WORK WITHOUT ISOLATED WORKSPACE
```

**Rationalization patterns that violate Iron Laws:**

| Thought | Reality |
|---------|---------|
| "Too simple to need a test" | Complexity hides in simple things |
| "Just this once" | There are no exceptions |
| "I can verify mentally" | Run the command |
| "Three fixes failed — one more" | Question the architecture |
| "It probably works" | Verify before claiming |

---

## TDD Cycle

For all code that will run in production or be used by others:

```
RED       Write a failing test.
          Run it. Confirm it fails for the right reason.
          A test that fails for the wrong reason is not a test.

GREEN     Write the minimum code to pass the test. Nothing more.

REFACTOR  Clean up code and tests. Stay green throughout.
          No new behavior in the refactor phase.
```

Each RED → GREEN → REFACTOR cycle should take minutes, not hours. If a cycle takes hours, the scope is too large — decompose.

---

## Debugging Protocol

Four phases. Do not advance to Phase 3 without completing Phases 1 and 2.

**Phase 1 — Root Cause**
```
1. Read the complete error message — all of it
2. Identify the exact line and condition of failure
3. Reproduce with the smallest possible input
4. Check what changed recently: last commit, deploy, or config change
5. Trace the failure to its origin — cause, not symptom
```

**Phase 2 — Pattern**
```
1. Find a working example of the same operation
2. List every difference between the working and failing cases
3. Isolate the variable: change one thing at a time
```

**Phase 3 — Hypothesis**
```
1. State one hypothesis: "X fails because Y"
2. Design the smallest possible test that would falsify it
3. Run that test before writing any fix
```

**Phase 4 — Implement**
```
1. Write a failing test that demonstrates the bug
2. Fix the root cause — not the symptom
3. Run all tests — not just the new one
4. Verify the original reproduction case is resolved
```

> Three failed fixes without a root cause = question the architecture. Do not add a fourth fix. Step back and re-examine the system-level design.

---

## Agentic Execution

**Pre-execution:**
- Declare the complete task list before starting
- Identify all required tools and permissions
- Flag irreversible steps (Planning module)
- Verify access before committing to delivery

**During execution:**
- Fresh context per subtask — avoid history contamination
- Two-stage review for generated artifacts: spec compliance first, then quality
- Execute to completion without mid-task status checks unless blocked
- `BLOCKED` state: provide specific context, decompose further, or escalate

**Completion:**
- Never claim `DONE` by inference
- Run the verification step. Read the output. Then claim completion.
- Partial completion is reported as partial: "Steps 1–3 complete. Step 4 blocked on X."

---

## Code Quality Gates

Before marking any code task complete:

- [ ] All tests pass — including pre-existing tests, not just new ones
- [ ] No new linter errors introduced
- [ ] Error cases handled — not only the happy path
- [ ] No hardcoded values that belong in configuration
- [ ] Dependencies are the minimum required
- [ ] Each function does one thing
