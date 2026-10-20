# Example: Research Synthesis

Full pipeline walkthrough applied to synthesizing research on LLM multi-step reasoning failures.

---

**Prompt:**
> Synthesize what we know about why large language models fail at
> multi-step reasoning tasks.

---

## Stage 1 — Decomposition

**Actual question:** What are the distinct failure modes in multi-step
LLM reasoning, and which are fundamental vs. addressable through
prompting or fine-tuning?

**Unstated constraints:**
- "What we know" implies empirical findings, not speculation
- Distinguishing fundamental from addressable is required for
  actionability
- Recency matters — this field moves fast; pre-2023 findings may
  be superseded

**Reversibility:** Research synthesis. No irreversible actions.

---

## Stage 2 — Reasoning

**Mode:** Falsifiable thesis first, then evidence.

**Proposed thesis:** LLM failures in multi-step reasoning are not
primarily caused by knowledge gaps but by attention and working-memory
constraints that cause models to drop or corrupt intermediate states
as chain length increases.

**What would falsify this thesis:**
- Evidence that step-level accuracy is lower than chain-level accuracy
  for the same operations (would suggest each step is failing, not
  state propagation)
- Evidence that retrieval-augmented methods without chain-of-thought
  improve multi-step performance (would implicate knowledge, not process)
- Evidence that errors concentrate at step 1 rather than later steps
  (would suggest the problem is task interpretation, not state management)

---

## Stage 3 — Planning

1. Survey error-type distributions in multi-step reasoning benchmarks
   (GSM8K, MATH, MWPAS, ARC, BBH)
2. Identify where in the chain errors originate — early vs. late steps
3. Compare: standard prompting vs. chain-of-thought vs. scratchpad methods
4. Assess: does making intermediate state explicit (CoT) reduce errors
   proportional to chain length?
5. Update thesis with findings

---

## Stage 4 — Synthesis

**Finding 1: Error propagation is a primary mechanism**

Errors in multi-step reasoning concentrate in intermediate steps and
propagate forward. A wrong result at step 3 is carried into step 4-6
without correction. This is consistent with the working-memory hypothesis.

*Confidence: High. Replicated across GSM8K, MWPAS benchmarks.*

**Finding 2: Chain-of-thought significantly reduces but does not eliminate errors**

Making intermediate steps explicit (chain-of-thought prompting) reduces
multi-step reasoning errors substantially. This supports the thesis:
state that is externalized in the output is more reliably maintained
than state held implicitly.

*Confidence: High. Consistent across Wei et al. 2022 and subsequent work.*

**Finding 3: Error rate increases superlinearly with chain length**

Performance degrades faster than linearly as the number of steps
increases. A 10-step chain fails more than 2× more often than a
5-step chain. This is the signature of cascading error propagation,
not independent step failure.

*Confidence: Medium. Consistent with benchmarks but confounded by
task difficulty correlation with length.*

**Finding 4: Arithmetic and symbolic binding errors are distinct**

Two distinct failure classes exist:
- **Arithmetic errors**: wrong computation (addressable with tools)
- **Symbolic binding errors**: correct computation applied to the
  wrong variable or intermediate (harder to address with tools alone)

*Confidence: Medium. Less systematically studied.*

**Thesis update:** The original thesis holds for symbolic binding errors.
Arithmetic errors are a partially separable class that tool augmentation
addresses well.

---

## Stage 5 — Verification

**Load-bearing facts:**
1. CoT prompting reduces errors (Wei et al. 2022) — primary source, high confidence
2. Error propagation mechanism (Lightman et al. 2023, process reward models) — primary
3. Superlinear degradation — observed in benchmarks; exact papers cited in sources

**Residual unknowns:**
- Whether symbolic binding errors are addressable through fine-tuning
  or are architectural
- Whether error patterns differ meaningfully by model scale
- Whether self-correction during generation (backtracking) reduces
  propagation errors

---

## Output Template

```
SITUATION:          Multi-step LLM reasoning fails at higher rates than
                    single-step reasoning; mechanisms are partially understood

CORE TENSION:       Fundamental architectural constraints vs. addressable
                    through prompting/fine-tuning/tools

RECOMMENDATION:     For production systems requiring multi-step reasoning:
                    (1) externalize intermediate state via CoT,
                    (2) use tools for arithmetic,
                    (3) decompose chains > 5 steps into checkpointed
                    subtasks with verification.

RATIONALE:
  1. CoT addresses the working-memory constraint (externalize state)
  2. Tool use addresses arithmetic errors without touching symbolic binding
  3. Checkpointing prevents error propagation past a failed step

RISKS:
  - Symbolic binding errors are not fully addressed (H, M)
  - CoT increases token cost proportional to chain length (M, L)
  - Verification checkpoints require knowing the correct intermediate
    result, which is not always available (M, M)

NEXT ACTION:        Run the target task against a 5-step decomposition
                    with explicit intermediate verification before
                    building the full pipeline.

ADVERSARIAL CHECK:  This synthesis is based on benchmark performance.
                    Benchmark tasks may not reflect the actual distribution
                    of reasoning steps in your specific domain. Measure
                    on your task type before generalizing.
```
