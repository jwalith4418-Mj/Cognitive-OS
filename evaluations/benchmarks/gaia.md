# GAIA Benchmark

**Source:** GAIA: a benchmark for General AI Assistants (Mialon et al., 2023)
**Coverage:** 450 questions across 3 difficulty levels
**Metric:** exact match accuracy per level and overall
**Data:** `gaia_data.json`

---

## What GAIA Measures

GAIA tests real-world task completion requiring combinations of:
- Web search and information retrieval
- Multi-step reasoning and planning
- Tool use (calculator, code execution, file reading)
- Visual understanding (Level 3)

This directly tests the Cognitive OS planning and execution modules:
multi-step task decomposition, dependency declaration, verification.

---

## Difficulty Levels

| Level | Description | Questions | Human Accuracy |
|---|---|---|---|
| L1 | Reasoning only, no tools needed | 165 | 92% |
| L2 | Requires tool use | 182 | 82% |
| L3 | Complex multi-step, planning-heavy | 103 | 72% |

---

## Published Scores

| System | L1 | L2 | L3 | Overall |
|---|---|---|---|---|
| Human baseline | 92.0% | 82.0% | 72.0% | **83.0%** |
| GPT-4o + tools (2024) | 53.9% | 31.9% | 9.7% | **35.0%** |
| Claude 3.5 Sonnet + tools (2024) | 52.1% | 28.0% | 6.0% | **32.0%** |
| GPT-4 + plugins (2023) | 36.4% | 11.0% | 0.0% | **15.0%** |
| AutoGPT (2023) | 23.6% | 1.0% | 0.0% | **8.0%** |

*Source: Mialon et al. 2023 + 2024 leaderboard updates.*

---

## Sample Questions

**L1 — Factual + counting**
> How many studio albums did Mercedes Sosa release between 2000 and 2009?
Requires: recall + enumeration. No tools needed.

**L2 — Lookup + arithmetic**
> What is the maximum length in meters of the Huey P. Long Bridge, divided by 2?
Requires: web lookup → extract number → compute.

**L3 — Multi-modal + analogy**
> If I were to combine two objects from these chess positions [image], what
> common household item would they represent?
Requires: visual parsing → object identification → cross-domain analogy.

---

## Cognitive OS Alignment

GAIA L3 failures are dominated by two classes:

**Planning collapse** — systems attempt all steps in one pass without
declaring dependencies. When step 2 fails, there is no recovery path.
Cognitive OS planning module (full sequence before execution, checkpoint
on failure) addresses this directly.

**Verification gap** — systems claim completion after retrieving an answer
without checking whether the answer satisfies the question's exact
constraints. The verify loop forces: restate the question → confirm
the answer satisfies it exactly.

The gap between current SOTA (~35%) and human performance (83%) on GAIA
is primarily a planning and verification gap, not a knowledge gap.
L1 accuracy (52%) vs L3 (9.7%) shows models have the knowledge; they
fail at orchestrating it across steps.

---

## Running GAIA

GAIA questions require a HuggingFace account (dataset is gated).

```python
from datasets import load_dataset
ds = load_dataset("gaia-benchmark/GAIA", "2023_all", trust_remote_code=True)
```

Evaluation requires matching the exact expected answer string.
See the [official repository](https://github.com/gaia-benchmark/GAIA).

---

## Raw Data

`gaia_data.json` — dataset metadata, published scores, sample questions.
