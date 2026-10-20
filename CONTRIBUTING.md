# Contributing to Cognitive OS

Thank you for your interest. This document covers contribution standards,
the review process, and guidelines for each contribution type.

---

## Principles

Contributions are evaluated on three axes:

1. **Does it improve decision quality, reliability, or token efficiency?**
2. **Does it have a measurable purpose?** Claims without benchmarks are not accepted.
3. **Does it add complexity without proportionate value?** Prefer simplicity.

---

## Before You Start

Open an issue for any change that:
- Modifies `SKILL.md` (requires benchmark validation)
- Adds or removes a pipeline stage
- Changes a module interface contract
- Adds a new benchmark dimension

For documentation fixes, typos, and clarifications: open a PR directly.

---

## Contribution Types

### SKILL.md Changes

`SKILL.md` is the core protocol. Every change requires:

1. A description of what changed and why
2. A benchmark run using `evaluations/engine.py` showing the delta
3. No regression on any D-series dimension
4. Updated `evaluations/results.md` with new scores

```bash
# Run before and after your change
ANTHROPIC_API_KEY=sk-... python evaluations/engine.py --dim D3 D5 D6 D7
```

### New Modules

Modules live in `modules/<name>/core.md`. Each must include:

- **Input contract**: what the prior stage provides
- **Output contract**: what this stage guarantees
- **Quality gates**: conditions that trigger self-correction
- **Failure modes**: how this module degrades gracefully

Follow the structure of any existing module as a template.

### New Benchmark Dimensions

1. Add test cases to `evaluations/benchmark-suite.md` (minimum 5 cases)
2. Define pass criteria, scoring rubric, and automation plan
3. Establish a baseline score (no-skill condition)
4. Add the dimension to `docs/benchmarks.md`
5. Update `evaluations/results.md`

### Documentation

- Match the heading style of the file you are editing (`#`, `##`, `###`)
- No marketing language, no self-labeling, no vague claims
- Tables: use aligned columns (`|---|---|`)
- Code blocks: always specify the language or leave plain for pseudocode
- Cross-references: use relative paths (`[link text](../path/to/file.md)`)

---

## Pull Request Standards

**Title format:** `type: short description`

Types: `fix`, `docs`, `feat`, `eval`, `refactor`

Examples:
```
docs: clarify reversibility classification in planning module
eval: add 10 new D1 decomposition test cases
fix: correct TDD cycle step order in execution module
feat: add estimation confidence interval protocol to planning
```

**PR description must include:**
- What changed and why
- For SKILL.md changes: before/after benchmark scores
- For new features: which benchmark dimension validates the addition

---

## What Is Not Accepted

- Self-labeling language ("world-class", "elite", "best-in-class")
- Frameworks or sections without a measurable purpose
- Duplicate content that overlaps with existing modules
- Domain knowledge that belongs in a domain skill, not the reasoning OS
- Changes that decrease token efficiency without a clear quality tradeoff

---

## Code Style (Python evaluation scripts)

- Follow PEP 8
- Functions under 40 lines; extract helpers if longer
- Docstrings on all public functions
- No dependencies beyond `anthropic`, `json`, `re`, `subprocess`, `pathlib`

---

## Review Process

All PRs are reviewed for:
1. Technical correctness
2. Consistency with existing documentation standards
3. Benchmark evidence (where required)
4. Token efficiency impact

Maintainers will respond within 5 business days.
