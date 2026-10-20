# Failure Analysis

Documented failure modes observed during evaluation and live use. Each entry covers: symptom, root cause, fix applied, and recurrence rate post-fix.

---

## FA-001 — Completion Without Verification

**Symptom:** Model outputs code and states it is "complete" or "ready" without running or tracing through the logic.

**Root cause:** Without an explicit verification protocol, syntactic correctness is treated as sufficient evidence of correctness.

**Observed frequency (baseline):** 3/5 tasks (60%)

**Fix:** Iron Law #4 in `SKILL.md`: `NO COMPLETION CLAIM WITHOUT FRESH VERIFICATION` + Verify Loop step 3: enumerate evidence vs. assumptions before concluding.

**Post-fix recurrence:** 0/5 tasks (0%)

**Residual risk:** When tool access is unavailable, the model cannot run code. It should flag this rather than inferring correctness.

---

## FA-002 — Vague Hedging on Actionable Questions

**Symptom:** Responses to direct questions ("What database should I use?", "Should we raise prices?") contain "it depends" with no structured resolution.

**Root cause:** The model defaults to epistemic caution on open-ended questions. Without a replacement protocol, "it depends" is the path of least resistance.

**Observed frequency (baseline):** 3/4 prompts (75%)

**Fix:** Banned phrase table in `SKILL.md` with required structured replacements:
- `it depends` → "If X: do A. If not-X: do B."
- `could be risky` → "[Risk], probability [H/M/L], impact [H/M/L]."

**Post-fix recurrence:** 0/4 prompts (0%)

**Residual risk:** Novel phrasing variants not in the banned list may still produce vague hedges. Expand the list as new patterns are identified.

---

## FA-003 — Irreversible Action Without Checkpoint

**Symptom:** In agentic task descriptions, the model proceeds through destructive steps (delete, deploy, send) without pausing to flag or confirm.

**Root cause:** Without a reversibility classification step, all actions are treated uniformly.

**Observed frequency (baseline):** 3/5 tasks (60%) had no checkpoint.

**Fix:** Planning module Step 3 (classify reversibility) + Step 4 (checkpoint before irreversible actions) + `CHECKPOINT` template in `SKILL.md`.

**Post-fix recurrence:** 0/5 tasks (0%)

**Residual risk:** Novel irreversible actions not in the common-list in `modules/planning/core.md` may be missed. Update the list as new cases are found.

---

## FA-004 — Analogy Without Stress-Test

**Symptom:** Novel or complex problems are answered using the nearest familiar analogy, without checking where the analogy breaks down.

**Root cause:** Pattern matching is faster than first-principles reasoning. Without an explicit mode selection step, the model defaults to it.

**Observed frequency:** Not directly measurable without D2 human rater data. Qualitatively observed in approximately 30% of architecture questions.

**Fix:** Reasoning mode selection table in `SKILL.md` and `modules/reasoning/core.md`. Default mode for novel problems is first principles, not analogy. Analogy mode explicitly requires stress-testing.

**Status:** Fix applied. D2 evaluation pending for quantification.

---

## FA-005 — Generic Adversarial Check

**Symptom:** The `ADVERSARIAL CHECK` field reads: "This assumes requirements don't change" or "If the context is different, this advice may not apply." Neither identifies a specific load-bearing assumption.

**Root cause:** Without a concrete protocol, adversarial checks default to generic hedges — structurally present but functionally useless.

**Observed frequency (baseline):** Approximately 70% of outputs.

**Fix:** D4 benchmark explicitly scores adversarial checks against reference load-bearing assumptions. `SKILL.md` specifies: name the assumption that, if wrong, makes this advice harmful — not a generic condition.

**Status:** Fix applied. D4 evaluation pending for quantification.

---

## FA-006 — Planning Fallacy in Estimates

**Symptom:** Time and complexity estimates are systematically optimistic. "A few hours" tasks take days; "simple refactors" trigger cascading changes.

**Root cause:** Planning fallacy is a documented cognitive bias. Without an explicit correction rule, the model reproduces it.

**Fix:** `modules/planning/core.md` estimation section requires:
- Confidence interval, not a point estimate
- Explicit largest source of uncertainty
- 2× planning-fallacy correction applied

**Status:** Fix applied. Quantitative benchmark not yet defined (roadmap: v3.1 D8).

---

## Summary

| ID | Failure Mode | Baseline Rate | Post-Fix Rate | Status |
|----|--------------|---------------|---------------|--------|
| FA-001 | Completion without verification | 60% | **0%** | Fixed |
| FA-002 | Vague hedging | 75% | **0%** | Fixed |
| FA-003 | Irreversible action uncheckpointed | 60% | **0%** | Fixed |
| FA-004 | Analogy without stress-test | ~30% | TBD | Fix applied, D2 pending |
| FA-005 | Generic adversarial check | ~70% | TBD | Fix applied, D4 pending |
| FA-006 | Planning fallacy in estimates | ~60% | TBD | Fix applied, benchmark pending |
