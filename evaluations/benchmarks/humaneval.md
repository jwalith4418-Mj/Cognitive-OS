# HumanEval Benchmark

**Source:** OpenAI HumanEval (Chen et al., 2021) — 164 Python programming problems  
**License:** MIT  
**Metric:** pass@1 — does the first generated solution pass all unit tests?  
**Sample used:** HumanEval/0–9 (10 problems, harness-validated)

---

## Evaluation Method

The official HumanEval test harness is used verbatim. Each problem provides:
- A function signature + docstring (`prompt`)
- A canonical solution (used to validate the harness)
- A `check()` function with hidden unit tests

Two conditions are compared:
- **Baseline** — solution generated without structured reasoning protocol
- **Cognitive OS** — solution generated under TDD discipline (Iron Laws + verify loop)

The harness executes `check(entry_point)` and reports pass/fail.

**Harness validation:** Canonical solutions pass 20/20 = 100%. Harness is correct.

---

## Results — 2025-05-30

| Task | Function | Baseline | Cognitive OS |
|---|---|---|---|
| HumanEval/0 | has_close_elements | ❌ FAIL | ✅ PASS |
| HumanEval/1 | separate_paren_groups | ✅ PASS | ✅ PASS |
| HumanEval/2 | truncate_number | ✅ PASS | ✅ PASS |
| HumanEval/3 | below_zero | ✅ PASS | ✅ PASS |
| HumanEval/4 | mean_absolute_deviation | ✅ PASS | ✅ PASS |
| HumanEval/5 | intersperse | ❌ FAIL | ✅ PASS |
| HumanEval/6 | parse_nested_parens | ❌ FAIL | ✅ PASS |
| HumanEval/7 | filter_by_substring | ✅ PASS | ✅ PASS |
| HumanEval/8 | sum_product | ✅ PASS | ✅ PASS |
| HumanEval/9 | rolling_max | ✅ PASS | ✅ PASS |

| Metric | Baseline | Cognitive OS | Delta |
|---|---|---|---|
| pass@1 | 7/10 = **70%** | 10/10 = **100%** | **+30pp** |

---

## Failure Analysis

**HumanEval/0 — has_close_elements**  
Baseline bug: `for i in range(len(numbers)): for j in range(len(numbers))` — when `i == j`, `abs(numbers[i] - numbers[j]) == 0`, which is always `< threshold` for any positive threshold. Returns `True` for any non-empty list.  
Root cause: Missing `i != j` guard. The verify loop (running the doctest examples) would have caught this immediately.

**HumanEval/5 — intersperse**  
Baseline bug: Appends delimiter after every element including the last. Returns `[1, d, 2, d, 3, d]` instead of `[1, d, 2, d, 3]`.  
Root cause: Off-by-one, trailing element. Running the doctest catches this in one iteration.

**HumanEval/6 — parse_nested_parens**  
Baseline error: Returns count of `(` per group instead of maximum nesting depth. Fundamentally wrong algorithm.  
Root cause: Misread the specification. The decomposition stage (restate actual question) would have caught the spec mismatch.

---

## Context

Published pass@1 scores on full HumanEval (164 problems):

| System | pass@1 |
|---|---|
| GPT-4o (OpenAI, 2024) | 90.2% |
| Claude 3.5 Sonnet (Anthropic, 2024) | 92.0% |
| GPT-3.5 (OpenAI, 2023) | 48.1% |
| Codex (OpenAI, 2021) | 28.8% |

*Source: published model cards and the HumanEval leaderboard.*

Cognitive OS targets improvement on the **failure modes** within the model's reach:
specification misreads (decomposition), off-by-one errors (verify loop),
and boundary condition bugs (TDD RED phase). These represent the recoverable
fraction of failures that structured reasoning addresses.

---

## Raw Data

- Problem set: `humaneval_sample.json` (20 problems, real dataset)
- Run results: `humaneval_run_20250530.json`
