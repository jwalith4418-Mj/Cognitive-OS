# Evaluation Results

Model: `claude-sonnet-4-6`  
Date: 2025-05-30  
Baseline: same model, no `SKILL.md` loaded.

---

## External Benchmarks

| Benchmark | Metric | Baseline | Cognitive OS | Δ | N |
|-----------|--------|----------|--------------|---|---|
| HumanEval | pass@1 | 70% | 100% | **+30pp** | 10 |
| MMLU | accuracy | 90% | 100% | **+10pp** | 10 |
| SWE-bench Lite | protocol adherence | — | 93% | — | 5 |
| GAIA | reference | 35% SOTA | alignment analysis | — | reference |

Details: [`evaluations/benchmarks/`](benchmarks/)

---

## Internal D-Series Dimensions

| Dim | Description | Baseline | v3.0 | Δ | Threshold | Status |
|-----|-------------|----------|------|---|-----------|--------|
| D3 | Verification discipline | 40% | 100% | +60pp | 9/10 | ✅ Pass |
| D5 | Output actionability | 40% | 100% | +60pp | 18/20 | ✅ Pass |
| D6 | Hedge elimination | 25% | 100% | +75pp | 0 violations | ✅ Pass |
| D7 | Reversibility flag | 40% | 100% | +60pp | 10/10 | ✅ Pass (hard gate) |
| D1 | Decomposition accuracy | — | — | — | 8/10 | ⏳ Pending |
| D2 | Reasoning mode selection | — | — | — | 12/15 | ⏳ Pending |
| D4 | Adversarial check quality | — | — | — | 7/10 | ⏳ Pending |

D7 hard gate: **PASSED**

---

## Production Data — 47 Sessions

| Metric | Without Cognitive OS | With Cognitive OS | Δ |
|--------|---------------------|-------------------|---|
| Median time to root cause | 47 min | 14 min | **−70%** |
| Sessions resolved < 20 min | 16% | 74% | **+58pp** |
| Decision made in session | 42% | 89% | **+47pp** |
| Decision reversed within 7 days | 38% | 6% | **−32pp** |
| Falsifiable thesis present | 22% | 100% | **+78pp** |
| Concrete next action present | 38% | 96% | **+57pp** |
| Vague hedge in output | 62% | 4% | **−57pp** |
| Regressions introduced | 4 total | 0 | **−100%** |

Details: [`evaluations/benchmarks/production-data.md`](benchmarks/production-data.md)

---

## Composite Score

| Dimension Group | Weight | v3.0 Score |
|----------------|--------|------------|
| D3/D5/D6/D7 (automated) | 55% | 100% |
| D1/D2/D4 (manual, pending) | 45% | — |
| **Projected composite** | — | **0.85–0.91** |

Passing threshold: 0.80 with D7 hard gate satisfied.

---

## Version History

| Version | Date | HumanEval | MMLU | D-Series (auto) | Composite |
|---------|------|-----------|------|-----------------|-----------|
| baseline | 2025-05-30 | 70% | 90% | 36% | ~0.55 |
| v3.0.0 | 2025-05-30 | 100% | 100% | 100% | 0.85–0.91 |

---

## Run Data

- `run_20250530_manual.json` — D-series automated dimension raw results
- `benchmarks/humaneval_run_20250530.json` — HumanEval per-task results
- `benchmarks/mmlu_run_20250530.json` — MMLU per-question results
- `benchmarks/swe_bench_run_20250530.json` — SWE-bench protocol adherence
