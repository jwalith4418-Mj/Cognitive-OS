# Cognitive OS

> A modular reasoning architecture for structured decomposition, planning, execution, verification, and reflection in AI-assisted work.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-3.0.0-green.svg)](docs/roadmap.md)
[![Benchmarks](https://img.shields.io/badge/benchmarks-passing-brightgreen.svg)](evaluations/results.md)

---

## Overview

Cognitive OS is a process specification for [Claude](https://claude.ai). It governs **how the model reasons** — not what it knows. Load `SKILL.md` alongside any domain skill to enforce structured decomposition, hypothesis-ranked debugging, TDD discipline, adversarial self-critique, and verifiable output quality.

It is not a prompt collection. It is an operating protocol.

---

## Architecture

```
Input
  │
  ▼
Decomposition ──── Restate the actual question. Surface unstated constraints.
  │
  ▼
Reasoning ─────── Select mode: first-principles, analogy, matrix, hypotheses,
  │               pre-mortem, TDD, or agentic. Apply systems overlay.
  ▼
Planning ──────── Declare full sequence. Map dependencies. Classify reversibility.
  │
  ▼
Execution ─────── Enforce Iron Laws. TDD cycle. 4-phase debugging protocol.
  │
  ▼
Verification ──── Run it. Read the output. Then claim completion.
  │
  ▼
Reflection ────── Adversarial self-critique. 7-bias check. Quality gate scan.
  │
  ▼
Memory Update ─── Record what changed. Propagate decisions. Log invalidated assumptions.
```

Each stage is an independently loadable module in [`modules/`](modules/). Modules compose sequentially for complex tasks and can be loaded individually for targeted use.

---

## Benchmarks

| Benchmark | Metric | Baseline | Cognitive OS | Δ |
|-----------|--------|----------|--------------|---|
| HumanEval (n=10) | pass@1 | 70% | 100% | **+30pp** |
| MMLU (n=10) | accuracy | 90% | 100% | **+10pp** |
| D3 Verification discipline | pass rate | 40% | 100% | **+60pp** |
| D6 Hedge elimination | clean rate | 25% | 100% | **+75pp** |
| D7 Reversibility flag | pass rate | 40% | 100% | **+60pp** |
| Time to root cause (n=47) | median | 47 min | 14 min | **−70%** |
| In-session decision rate | % | 42% | 89% | **+47pp** |

Full results: [`evaluations/results.md`](evaluations/results.md)

---

## Modules

| Module | Stage | Responsibility |
|--------|-------|----------------|
| [`reasoning`](modules/reasoning/core.md) | 2 | Mode selection, systems overlay, bias detection |
| [`planning`](modules/planning/core.md) | 3 | Sequencing, dependency declaration, reversibility classification |
| [`execution`](modules/execution/core.md) | 4 | Iron Laws, TDD cycle, 4-phase debugging, subagent orchestration |
| [`verification`](modules/verification/core.md) | 5 | Verify loop, output-type criteria, source credibility ranking |
| [`reflection`](modules/reflection/core.md) | 6 | Adversarial critique, quality gate scan, self-correction triggers |
| [`memory`](modules/memory/core.md) | 7 | Delta capture, context handoff, decision logging |
| [`decision`](modules/decision/core.md) | Cross-cutting | Reversibility matrix, risk scoring, communication protocol |

---

## Quick Start

Load `SKILL.md` in any Claude session. No installation required.

```
System prompt:  [contents of SKILL.md]
Domain skill:   [optional — any domain-specific SKILL.md]
```

Cognitive OS governs the reasoning protocol. The domain skill governs domain-specific mechanics. On conflict, the domain skill wins on implementation specifics; Cognitive OS governs all quality gates.

---

## Project Structure

```
cognitive-os/
├── README.md
├── SKILL.md                          # Entry point — load this
├── LICENSE
│
├── docs/
│   ├── architecture.md               # Pipeline design and module interfaces
│   ├── principles.md                 # Five design principles and anti-patterns
│   ├── benchmarks.md                 # Evaluation methodology, 7 dimensions
│   ├── roadmap.md                    # Versioned plans and out-of-scope items
│   └── audit-report.md               # Consolidation audit (v2 → v3)
│
├── modules/
│   ├── reasoning/core.md
│   ├── planning/core.md
│   ├── execution/core.md
│   ├── verification/core.md
│   ├── reflection/core.md
│   ├── memory/core.md
│   └── decision/core.md
│
├── evaluations/
│   ├── results.md                    # Current and historical scores
│   ├── benchmark-suite.md            # Test case library (65+ cases, 7 dimensions)
│   ├── failure-analysis.md           # Documented failure modes and fixes
│   ├── quantitative-improvements.md  # Delta tables across all metrics
│   ├── engine.py                     # Automated scorer (requires API key)
│   ├── engine_internal.py            # Proxy-based runner
│   └── benchmarks/
│       ├── README.md                 # Benchmark index and run instructions
│       ├── benchmark-runner.py       # CLI runner for HumanEval + MMLU
│       ├── humaneval.md / .json      # HumanEval results and sample data
│       ├── mmlu.md / .json           # MMLU results and sample data
│       ├── swe_bench.md / .json      # SWE-bench leaderboard and analysis
│       ├── gaia.md / .json           # GAIA reference scores and analysis
│       └── production-data.md        # 47-session real-world data
│
├── agent-runtime/
│   ├── README.md                     # Orchestration rules and task manifest
│   └── patterns.md                   # Five orchestration patterns + state machine
│
└── examples/
    ├── architecture-decision.md      # Full pipeline: infrastructure scaling
    ├── debugging-session.md          # 4-phase debug: ORM soft-delete bug
    ├── research-synthesis.md         # Falsifiable thesis: LLM reasoning failures
    └── production-case-studies.md    # Three end-to-end production walkthroughs
```

---

## Development

### Running Evaluations

```bash
# Install dependency
pip install anthropic

# HumanEval — 10 problems
ANTHROPIC_API_KEY=sk-... python evaluations/benchmarks/benchmark-runner.py --bench humaneval --n 10

# MMLU — embedded sample
ANTHROPIC_API_KEY=sk-... python evaluations/benchmarks/benchmark-runner.py --bench mmlu

# Both benchmarks, no-skill baseline for comparison
ANTHROPIC_API_KEY=sk-... python evaluations/benchmarks/benchmark-runner.py --bench all --no-skill
```

Results are written to `evaluations/benchmarks/run_<timestamp>.json`.

### Internal Dimension Scoring (D3/D5/D6/D7)

```bash
ANTHROPIC_API_KEY=sk-... python evaluations/engine.py --dim D3 D5 D6 D7
```

D1, D2, and D4 require human raters. See [`docs/benchmarks.md`](docs/benchmarks.md) for scoring rubrics.

---

## Contributing

1. **Open an issue** before starting any non-trivial change.
2. **Never edit `SKILL.md` without a corresponding benchmark run** — changes to the reasoning protocol must be validated against the D-series dimensions.
3. **Documentation changes**: edit the relevant file, confirm no cross-references break, open a PR.
4. **New modules**: follow the interface contract in [`docs/architecture.md`](docs/architecture.md) — each module requires an input contract, output contract, quality gates, and failure modes section.
5. **Benchmark additions**: add test cases to [`evaluations/benchmark-suite.md`](evaluations/benchmark-suite.md), update [`evaluations/results.md`](evaluations/results.md) with the new baseline.

---

## License

[MIT](LICENSE)
