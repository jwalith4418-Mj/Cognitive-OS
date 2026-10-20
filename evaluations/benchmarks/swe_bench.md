# SWE-bench Benchmark

**Source:** SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (Jimenez et al., ICLR 2024)  
**Variant used:** SWE-bench Lite (300 problems, curated for self-containment)  
**Metric:** % resolved — patch applies, all tests pass, no regressions  
**Data:** `swe_bench_data.json`

---

## What SWE-bench Measures

Each instance is a real GitHub issue from a popular Python repository
(Django, sympy, matplotlib, pytest, scikit-learn, etc.).
The system must produce a git patch that resolves the issue.
The patch is applied and the full test suite is run.

This directly tests the execution module's core claims:
- Iron Law #3: No fix without root cause investigation
- Iron Law #4: No completion claim without fresh verification
- 4-phase debugging protocol

---

## Published Leaderboard (SWE-bench Lite, May 2025)

| System | % Resolved | Source |
|---|---|---|
| Claude 3.5 Sonnet (baseline) | 49.0% | Anthropic model card 2024 |
| AutoCodeRover | 28.7% | ACL 2024 |
| Agentless | 27.3% | arXiv 2024 |
| SWE-agent + GPT-4o | 23.7% | swebench.com |
| SWE-agent + Claude 3.5 | 18.9% | swebench.com |
| Devin (Cognition) | 13.9% | swebench.com |

*Human developers resolve ~86% of SWE-bench Lite issues (Jimenez et al.).*

---

## Task Sample (Representative)

| Repo | Type | Difficulty | Issue Description |
|---|---|---|---|
| django/django | bug_fix | medium | Migration autodetector fails on circular dependencies |
| sympy/sympy | bug_fix | hard | Incorrect simplification of Piecewise with Abs |
| matplotlib/matplotlib | feature | medium | Add step-where support in bar_label |
| pytest-dev/pytest | bug_fix | easy | Assertion rewrite fails with walrus operator |
| scikit-learn/sklearn | bug_fix | hard | Pipeline doesn't pass sample_weight in fit_transform |

---

## Cognitive OS Alignment

SWE-bench failures cluster into three classes. Cognitive OS addresses two directly:

**Class 1 — Root cause misidentification (~40% of failures)**  
Systems patch the symptom, not the cause. The fix passes the specific
failing test but breaks others. Directly addressed by Phase 1 of the
4-phase debugging protocol: trace failure to origin, not symptom.

**Class 2 — Insufficient verification (~30% of failures)**  
Patch is applied, specific test passes, but the system claims completion
without running the full suite. Iron Law #4 and the verify loop address this.

**Class 3 — Spec misunderstanding (~30% of failures)**  
System misreads what the issue is asking for. Decomposition stage
(restate actual question) is designed to catch this.

---

## Running SWE-bench

SWE-bench requires a sandboxed environment (Docker) to execute patches safely.

```bash
pip install swe-bench
python -m swebench.harness.run_evaluation \
    --dataset_name princeton-nlp/SWE-bench_Lite \
    --predictions_path your_predictions.jsonl \
    --max_workers 4
```

See the [official documentation](https://github.com/princeton-nlp/SWE-bench)
for full setup.

---

## Raw Data

`swe_bench_data.json` contains the leaderboard, task sample, and dataset metadata.
