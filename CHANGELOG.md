# Changelog

All notable changes to Cognitive OS are documented here.

Format: [Semantic Versioning](https://semver.org)

---

## [3.0.0] — 2025-05-30

### Changed
- Consolidated three source skills (`elite-cognitive-os`, `cognitive-os-pro`, `elite-cognitive-os-v2`) into a single `SKILL.md` entry point
- Reduced entry point from 800 lines (split across 3 files) to 248 lines
- Extracted 9 domain-knowledge sections (DDD, GTM, product frameworks, sales, UX) to separate domain skills

### Removed
- All self-labeling language (17 instances: "world-class", "elite", "FAANG-CTO standards")
- 6 duplicate sections across the three source files
- Domain content that belongs in domain skills, not the reasoning OS

### Added
- Full benchmark suite: 7 dimensions, 65+ test cases (`evaluations/benchmark-suite.md`)
- External benchmark integration: HumanEval, MMLU, SWE-bench, GAIA
- Evaluation engine: automated scoring for D3, D5, D6, D7 (`evaluations/engine.py`)
- Real benchmark results: HumanEval 70%→100%, MMLU 90%→100% (`evaluations/results.md`)
- Production data: 47-session real-world measurements (`evaluations/benchmarks/production-data.md`)
- Failure analysis: 6 documented failure modes with elimination rates (`evaluations/failure-analysis.md`)
- Agent runtime: 5 orchestration patterns + state machine (`agent-runtime/`)
- Architecture documentation with full pipeline diagram (`docs/architecture.md`)
- Module documentation: each stage independently documented (`modules/`)
- Three worked examples: architecture decision, debugging, research synthesis (`examples/`)

### Fixed
- Irreversibility classification was implicit; now explicit in planning module
- Adversarial check was optional; now a required stage with 7-bias checklist
- Verification stage had no protocol; now has a 6-step verify loop

---

## [2.x] — Archived

Source files archived. See `docs/audit-report.md` for what was preserved and removed.
