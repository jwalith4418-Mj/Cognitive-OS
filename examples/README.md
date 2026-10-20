# Examples

Four worked examples showing Cognitive OS applied to real problem types. Each traces the full pipeline and includes a measurable outcome.

| File | Problem Type | Key Protocol |
|------|-------------|--------------|
| [`architecture-decision.md`](architecture-decision.md) | Infrastructure scaling (10k → 500k DAU) | Systems overlay + output template |
| [`debugging-session.md`](debugging-session.md) | Silent data loss (ORM soft-delete bug) | 4-phase debugging protocol |
| [`research-synthesis.md`](research-synthesis.md) | LLM multi-step reasoning failures | Falsifiable thesis first |
| [`production-case-studies.md`](production-case-studies.md) | Three production walkthroughs | Full pipeline, measured outcomes |

---

All examples use the standard output template:

```
SITUATION:          [one sentence — the real problem]
CORE TENSION:       [the actual trade-off]
RECOMMENDATION:     [direct, no hedge]
RATIONALE:          [≤3 reasons, ranked by weight]
RISKS:              [2–3 failure modes, H/M/L probability × impact]
NEXT ACTION:        [single physical next step]
ADVERSARIAL CHECK:  [assumption that, if wrong, makes this advice harmful]
```
