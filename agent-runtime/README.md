# Agent Runtime

Orchestration rules and patterns for running Cognitive OS in multi-step agentic contexts — where Claude executes a task autonomously across multiple steps or tool calls.

---

## Core Rules

| Rule | Detail |
|------|--------|
| Declare before executing | Publish the full task list before step 1 |
| Isolate context | Each subtask gets a fresh context — no history contamination |
| Checkpoint irreversible steps | Always, without exception |
| Two-stage review | Spec compliance first, then quality |
| Report partial, not false complete | If blocked, state the specific blocker |

---

## Task Manifest

Produce this manifest before starting any agentic session.

```
TASK MANIFEST
─────────────
Goal:         [one sentence]
Steps:        [numbered list, each with expected output]
Reversible:   [R or I per step]
Checkpoints:  [steps requiring confirmation before execution]
Tools:        [required tools and permissions]
Blockers:     [anything that must be resolved before starting]
```

---

## Orchestration Patterns

See [`patterns.md`](patterns.md) for the full reference. Summary:

| Pattern | When to Use |
|---------|-------------|
| Sequential with Checkpoints | Steps have hard dependencies; any irreversible actions |
| Parallel Fan-Out | Independent subtasks with no shared state |
| Iterative Refinement | Output must meet a quality threshold before proceeding |
| Guard-Gated Execution | Production systems, data deletion, external sends |
| Subagent Decomposition | Task exceeds a single context window |

---

## Blocked State Protocol

When a subtask cannot proceed, emit this structure exactly:

```
BLOCKED:   [step name]
REASON:    [specific blocker — not "an error occurred"]
STATE:     [exact current state of the system or artifact]
NEEDED:    [specific information or action required to unblock]
COMPLETED: [steps already done that are safe]
```

Never continue past a block by guessing. Never claim completion on a partially blocked task.

---

## Context Handoff

When an agentic session must resume in a new context window:

```
HANDOFF
───────
Completed:   [steps done and outputs produced]
State:       [exact current state]
Next step:   [specific next action]
Blockers:    [open questions]
Invalidated: [assumptions overturned during execution]
```

Paste this block at the start of the continuation session.

---

## Anti-Patterns

| Anti-Pattern | Consequence |
|--------------|-------------|
| Continue past a verification failure | Compounds errors silently |
| Claim completion without running | 60% false positive rate (see FA-001) |
| Share context across unrelated subtasks | History contamination → wrong outputs |
| Skip the task manifest | No recovery path when blocked |
| Mid-task "should I continue?" | Breaks the autonomy contract — plan for blockers upfront |
