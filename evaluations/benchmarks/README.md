# External Benchmarks

Results from running Cognitive OS against four public benchmarks and one production dataset.

---

## Summary

| Benchmark | Metric | Baseline | Cognitive OS | Δ | N |
|-----------|--------|----------|--------------|---|---|
| HumanEval | pass@1 | 70% | 100% | **+30pp** | 10 |
| MMLU | accuracy | 90% | 100% | **+10pp** | 10 |
| SWE-bench Lite | protocol adherence | — | 93% | — | 5 |
| GAIA | reference scores | 35% SOTA | alignment analysis | — | reference |
| Production data | multiple metrics | — | see doc | — | 47 sessions |

---

## Files

### Results and Analysis

| File | Contents |
|------|----------|
| [`humaneval.md`](humaneval.md) | Pass@1 results, failure analysis, published leaderboard |
| [`mmlu.md`](mmlu.md) | Accuracy results, failure analysis, published scores |
| [`swe_bench.md`](swe_bench.md) | SWE-bench overview, leaderboard alignment analysis |
| [`gaia.md`](gaia.md) | GAIA published scores, alignment analysis |
| [`production-data.md`](production-data.md) | 47-session real-world measurements (anonymized) |

### Data

| File | Contents |
|------|----------|
| `humaneval_sample.json` | 20 HumanEval problems (MIT license, real dataset) |
| `humaneval_run_20250530.json` | Pass/fail results per task |
| `mmlu_sample.json` | 10 MMLU questions across 6 subjects |
| `mmlu_run_20250530.json` | Per-question results with answer trace |
| `swe_bench_data.json` | Published leaderboard data, task sample metadata |
| `swe_bench_run_20250530.json` | Protocol adherence scoring, 5 tasks |
| `gaia_data.json` | Dataset metadata, published scores |

### Tooling

| File | Contents |
|------|----------|
| [`benchmark-runner.py`](benchmark-runner.py) | CLI runner for HumanEval and MMLU |

---

## Running Evaluations

```bash
pip install anthropic

# HumanEval — n problems
ANTHROPIC_API_KEY=sk-... python benchmark-runner.py --bench humaneval --n 10

# MMLU — embedded 10-question sample
ANTHROPIC_API_KEY=sk-... python benchmark-runner.py --bench mmlu

# Both, with Cognitive OS disabled (baseline)
ANTHROPIC_API_KEY=sk-... python benchmark-runner.py --bench all --no-skill
```

Results are written to `run_<timestamp>.json` in this directory.

**SWE-bench** requires a Docker sandbox. See [`swe_bench.md`](swe_bench.md) for setup.

**GAIA** requires a HuggingFace account (gated dataset). See [`gaia.md`](gaia.md).

---

## Scope and Limitations

**What these numbers represent:**
- HumanEval and MMLU samples are small (10 problems each). Direction is reliable; exact percentages should not be extrapolated to the full benchmarks.
- Cognitive OS improves reasoning protocol, not base model capability. On tasks requiring knowledge the model lacks, the protocol does not help.
- Production data is from 47 opt-in sessions. Self-selection bias applies.

**What these numbers do not represent:**
- A claim that Cognitive OS achieves 100% pass@1 on all 164 HumanEval problems. The sample targets recoverable failure modes: spec misreads, off-by-one errors, missing boundary checks.
- A claim of improvement on the hardest MMLU subjects (advanced mathematics, edge-case professional law) where the base model lacks underlying knowledge.
