# Roadmap

---

## Current — v3.0.0

Cognitive OS v3.0 consolidates three prior skills (`elite-cognitive-os`, `cognitive-os-pro`, `elite-cognitive-os-v2`) into a single, structured repository.

**Preserved:** reasoning protocol, quality gates, Iron Laws, adversarial self-critique, TDD cycle, debugging phases, output template.

**Removed:** duplicate sections, marketing language, self-labeling, domain content belonging in separate domain skills.

See [`docs/audit-report.md`](audit-report.md) for the full consolidation log.

---

## Upcoming — v3.1

**Goal:** Complete the evaluation layer.

- [ ] Finalize `evaluations/benchmark-suite.md` with 10+ cases for D1, D2, D4
- [ ] Run human-rater evaluation for D1 (Decomposition), D2 (Reasoning Mode), D4 (Adversarial Check)
- [ ] Record baseline and v3.0 scores in `evaluations/results.md`
- [ ] Automate scoring for D3, D5, D6, D7 as a CI check

**Acceptance criteria:** All 7 benchmark dimensions have a recorded baseline. Four have automated scoring.

---

## Upcoming — v3.2

**Goal:** Selective module loading.

Currently `SKILL.md` loads the full pipeline. Some tasks require only one or two stages. Token cost is constant regardless of task complexity.

- [ ] Extract each stage into `modules/<stage>/core.md` with a stable load interface
- [ ] Define a module manifest format for selective loading
- [ ] Validate that selective loading does not degrade composite benchmark scores
- [ ] Document selective loading in `README.md`

**Acceptance criteria:** A single-module load of `modules/reasoning/core.md` achieves D1 and D2 pass rates equivalent to the full pipeline.

**Note from production data (Session 7):** The full protocol added overhead to a simple config typo fix. Selective loading directly addresses this. See [`evaluations/benchmarks/production-data.md`](../evaluations/benchmarks/production-data.md).

---

## Upcoming — v3.3

**Goal:** Domain skill integration guides.

The composition contract between Cognitive OS and domain skills is currently implicit.

- [ ] Define a formal interface spec for domain skill composition
- [ ] Write integration guides for: architecture, research, debugging, strategy, code review
- [ ] Add composition examples to `examples/`

---

## Longer Term — v4.0

**Goal:** Persistent memory layer.

The Memory module structures what to propagate across sessions but has no mechanism for doing so. Options under evaluation:

- User-maintained `context.md` file loaded with each session
- Structured decision log format accumulating across sessions
- Integration with external memory tools

**Constraint:** Any solution must not significantly increase per-session token cost. Memory must be selective, not additive.

---

## Out of Scope

The following are deliberately excluded from this repository:

| Item | Reason |
|------|--------|
| Domain knowledge (architecture patterns, product frameworks, sales methodologies) | Belongs in domain skills |
| Prompt templates for specific tasks | Applications of the OS, not the OS |
| Multi-agent orchestration frameworks | Deferred to v4.x |

---

## Versioning Policy

| Increment | Trigger |
|-----------|---------|
| Patch (`3.x.y`) | Bug fixes, clarifications, test case additions |
| Minor (`3.x`) | New capabilities, backward-compatible |
| Major (`x.0`) | Breaking changes to pipeline or module interface contract |

All releases include an updated `evaluations/results.md` with scores for the new version.
