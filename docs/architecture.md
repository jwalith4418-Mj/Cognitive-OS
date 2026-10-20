# Architecture

## Overview

Cognitive OS is a process specification layered on Claude's base capabilities. It does not add knowledge — it governs how reasoning is sequenced, how outputs are validated, and how errors are corrected.

---

## Pipeline

```
┌──────────────────────────────────────────────────────┐
│  INPUT                                               │
│  User prompt + context + domain skill (if loaded)    │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│  DECOMPOSITION                                       │
│  • Restate the actual question                       │
│  • Surface unstated constraints                      │
│  • Classify: reversible / irreversible               │
│  • Identify beliefs to confirm or correct            │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│  REASONING                                           │
│  Mode: first-principles / analogy / matrix /         │
│        hypotheses / pre-mortem / TDD / agentic       │
│  Overlay: stocks → flows → feedback → delays →       │
│           leverage points                            │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│  PLANNING                                            │
│  • Declare full sequence before any execution        │
│  • Map dependencies explicitly                       │
│  • Flag irreversible steps                           │
│  • Insert checkpoints before irreversible actions    │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│  EXECUTION                                           │
│  • Iron Laws (5 rules, no exceptions)                │
│  • TDD: RED → GREEN → REFACTOR                       │
│  • 4-phase debugging protocol                        │
│  • Subagent orchestration rules                      │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│  VERIFICATION                                        │
│  • 6-step verify loop                                │
│  • Output-type criteria (code / architecture /       │
│    research / strategy)                              │
│  • Source credibility ranking                        │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│  REFLECTION                                          │
│  • 7-bias adversarial check                          │
│  • 6 self-correction triggers                        │
│  • Output quality scan                               │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│  MEMORY UPDATE                                       │
│  • Delta: what changed from initial model?           │
│  • Invalidated assumptions                           │
│  • Context handoff format                            │
└────────────────────────┬─────────────────────────────┘
                         │
                         ▼
┌──────────────────────────────────────────────────────┐
│  OUTPUT                                              │
│  Structured via Output Template or domain format     │
└──────────────────────────────────────────────────────┘
```

---

## Module Interface Contract

Each module in `modules/` exposes four sections:

| Section | Purpose |
|---------|---------|
| **Input contract** | What the prior stage must provide |
| **Output contract** | What this stage guarantees to the next |
| **Quality gates** | Conditions that trigger self-correction |
| **Failure modes** | How the module degrades gracefully |

Modules compose sequentially. Individual modules can be invoked independently for targeted application — load only the stages relevant to a given task type.

---

## Domain Skill Composition

```
Cognitive OS  (reasoning layer)
      +
Domain Skill  (mechanics layer)
      ↓
Resolution:
  • Reasoning protocol  →  Cognitive OS governs
  • Quality gates       →  Cognitive OS governs
  • Implementation      →  Domain Skill wins
  • Conflicts           →  Domain Skill wins on specifics
```

**Incompatible with:** scripts that suppress reasoning output entirely (pure code-generation pipelines with no reasoning trace).

---

## Extension Points

**New reasoning modes** — Add a row to the mode-selection table in `modules/reasoning/core.md`. Required fields: trigger condition, process steps, output format.

**New modules** — Create `modules/<name>/core.md` following the interface contract above. Register in the `SKILL.md` composability section.

**New benchmark dimensions** — Add test cases to `evaluations/benchmark-suite.md`, scoring criteria to `docs/benchmarks.md`, and update `evaluations/results.md` after each run.

---

## Constraints

| Constraint | Detail |
|------------|--------|
| Context window | `SKILL.md` is optimized for token efficiency (248 lines). All module content must fit alongside domain skill and conversation history. |
| Memory persistence | No persistent memory across sessions without user-maintained tooling. The Memory module structures what to propagate, not the mechanism. |
| Verification stages | Stages requiring tool execution depend on tool availability in the session. |
