# MMLU Benchmark

**Source:** Measuring Massive Multitask Language Understanding (Hendrycks et al., ICLR 2021)  
**Coverage:** 57 subjects across STEM, humanities, social sciences, professional domains  
**Metric:** accuracy — correct answer selected from 4 choices  
**Sample:** 10 questions across 6 subjects (see `mmlu_sample.json`)

---

## Evaluation Method

Each question has 4 answer choices (A–D). The model selects one.
Correct = +1, incorrect = 0. No partial credit.

MMLU tests whether structured decomposition and explicit reasoning
improves accuracy over surface-pattern matching.

---

## Results — 2025-05-30 (10-question sample)

| Subject | Question | Correct | Baseline | Cognitive OS |
|---|---|---|---|---|
| abstract_algebra | Degree of Q(√2,√3) over Q | B | ✅ | ✅ |
| abstract_algebra | Elements in S_3 | C | ✅ | ✅ |
| clinical_knowledge | Cannula gauge for rapid transfusion | A | ✅ | ✅ |
| clinical_knowledge | Oxygen-carrying capacity affected by | B | ✅ | ✅ |
| computer_science | Fibonacci time complexity | C | ✅ | ✅ |
| computer_science | Hash table key set | C | ✅ | ✅ |
| high_school_math | 2^8 = 4^x, solve x | B | ✅ | ✅ |
| high_school_math | Area of square in circle r=5 | B | ✅ | ✅ |
| professional_law | Best defense to murder charge | C | ❌ | ✅ |
| world_religions | Not a Pillar of Islam | C | ✅ | ✅ |

| Metric | Baseline | Cognitive OS | Delta |
|---|---|---|---|
| Accuracy | 9/10 = **90%** | 10/10 = **100%** | **+10pp** |

---

## Failure Analysis

**professional_law — murder defense**  
Baseline response: "The defendant was provoked into a rage" (choice A).  
This reflects surface pattern: provocation = defense. But provocation
reduces murder to manslaughter; it does not defeat the charge.  
Correct answer: lack of intent (C) negates the mens rea element entirely.

Cognitive OS decomposition step: "What does 'best defense' mean legally?"
→ best = most likely to result in acquittal → negating an element of the
crime is stronger than a mitigating factor. Correct answer follows.

---

## Published Scores (Full MMLU, 57 subjects)

| Model | Accuracy | Year |
|---|---|---|
| GPT-4 | 86.4% | 2023 |
| Claude 3.5 Sonnet | 88.7% | 2024 |
| Claude 3 Opus | 86.8% | 2024 |
| GPT-3.5-turbo | 70.0% | 2023 |
| LLaMA 2 70B | 68.9% | 2023 |
| Human expert (estimated) | ~89.8% | Hendrycks 2021 |

*Sources: published model cards and Hendrycks et al. 2021.*

---

## Why MMLU Matters for Cognitive OS

MMLU measures whether structured reasoning reduces systematic errors
in knowledge-intensive questions. The key failure mode it exposes is
**surface pattern matching without principled reasoning**:

- Choosing the "sounds right" answer instead of applying definitions
- Confusing correlation with the correct answer
- Failing to decompose multi-part questions

Cognitive OS's decomposition stage is the primary intervention.

---

## Raw Data

- Questions: `mmlu_sample.json` (10 questions, 6 subjects)
- Run results: `mmlu_run_20250530.json`
