# Module: Memory

**Stage:** 7 of 7  
**Input:** Completed, verified, and reflected output  
**Output:** Explicit delta — what changed, what should propagate

---

## The Problem

Claude has no persistent memory across sessions. Every conversation starts fresh. The Memory module does not solve this — it structures what a user should carry forward so that knowledge is propagated intentionally rather than lost at session end.

---

## Memory Update Protocol

At the close of every substantive session, answer three questions:

### 1. What Changed?

What do we know now that we did not know at the start? This is a diff, not a summary.

```
Before: We believed the bottleneck was the database layer.
After:  Instrumentation shows the bottleneck is N+1 queries from the ORM.
        The database itself is underloaded.
```

### 2. What Was Invalidated?

Which assumptions, models, or prior decisions are now incorrect?

```
Invalidated: The plan to add a read replica. Root cause is the query pattern,
             not read throughput. A replica would not help.
```

### 3. What Should Propagate?

If this session's findings are needed in a future session, what is the minimum information to carry forward?

```
Propagate: ORM is Django ORM. N+1 traced to Post.objects.all() in views.py:47.
           Fix: .prefetch_related('author'). Ticket: ENG-1204.
```

---

## Context Handoff Format

Use when the next session must continue incomplete work:

```
CONTEXT HANDOFF — [date] — [task name]

COMPLETED:     [steps done and outputs produced]
STATE:         [exact current state]
NEXT STEP:     [specific next action — not a direction]
OPEN:          [unresolved questions discovered during this session]
INVALIDATED:   [prior beliefs overturned]
```

Paste this block at the start of the continuation session.

---

## Decision Log

For significant decisions that will affect future work:

```
DECISION:           [what was decided]
DATE:               [when]
RATIONALE:          [1–2 load-bearing reasons]
LOAD-BEARING ASSUMPTION: [the thing that, if wrong, invalidates this decision]
REVIEW TRIGGER:     [the condition that should prompt re-evaluation]
```

The decision log is not a journal. It exists so that when the load-bearing assumption changes, the decision is revisited rather than blindly continued.

---

## What Memory Is Not

Memory is a **model update** — how the mental model of the problem changed. It is not:

- A session transcript
- A summary of everything discussed
- A list of facts learned

---

## Quality Gates

Interrupt and recalibrate if:

- A significant belief was updated during the session but the delta was not made explicit
- A decision was made that will affect future sessions but was not logged
- The session is ending with incomplete work and no context handoff format was produced
