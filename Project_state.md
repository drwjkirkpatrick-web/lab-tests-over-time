# Project State: lab-tests-over-time

> **Last updated:** 2026-12-12
> **Current phase:** build
> **Overall health:** green

---

## 1. Goal (1–2 sentences)
A non-diagnostic visualization framework for common blood tests over time:
US↔SI unit conversion, point editing, multi-curve timelines, landscape LaTeX
PDF reports. Covers labs commonly ordered by MDs and functional-medicine
practitioners, grounded in web research.

## 2. Current Status
### Done
- [x] Web research: common MD panels + functional-medicine additions + SI
      conversion tables (Quest, AccessMedicine, labpedia, PMC, Mayo, ADLM)
- [x] Core package: model, conversion engine (incl. IFCC HbA1c formula),
      dynamic panel registry, JSON loader/editor, matplotlib plotting
      (grid + normalized overlay), landscape LaTeX report, CLI
- [x] Researched Lipids exemplar panel (11 analytes)
- [x] 26 tests green, incl. full pdflatex compile of a report

### In Progress
- [ ] 6 panel data files researched + written by subagents (one file each):
      cbc, chemistry, endocrine, nutrients, inflammation_coag, iron
      (~119 analytes; total target ~130)

### Not Started
- [ ] Integration: full registry validation, spot-check conversions, demo data
- [ ] Final README (Phosphorus voice, plain language) + commit
- [ ] GitHub remote (Walker creates/pushes)

## 3. Architecture & Key Decisions
| Decision | Rationale | Date |
|---|---|---|
| Python + matplotlib + pdflatex (TeX Live on host) | matches host toolchain; vector PDFs | 2026-12-12 |
| Canonical storage in US units; SI computed on demand | the two systems can never drift | 2026-12-12 |
| Panel files = pure data (ANALYTES tuple), auto-discovered | one agent per file, zero shared-file edits | 2026-12-12 |
| Enzymes: US U/L, SI U/L (factor 1), formal µkat/L ×0.01667 in note | international labs report U/L in practice | 2026-12-12 |
| One-sided reference bands (low or high None) | many cutoffs are single-ended (LDL <100) | 2026-12-12 |
| HbA1c via IFCC Master Equation `special="hba1c"` | % → mmol/mol is not a factor | 2026-12-12 |

## 4. Blockers & Risks
- **Risk:** subagent-sourced factors/ranges could be wrong → every analyte
  requires ≥1 source URL; parent spot-checks; `Registry.validate()` in tests.
- **Risk:** alias collisions across panels → registry raises on collision;
  children run `pytest tests/test_registry.py`.

## 5. Next Step (only ONE)
> **Next:** dispatch the 6 panel subagents, then integrate and validate.

## 6. Environment & Tooling Notes
- Runtime: `.venv` (Python 3.10; matplotlib 3.10.9, numpy 2.2.6, pytest)
- Run tests: `.venv/bin/python -m pytest -q` (unpiped; exit code is real)
- PDF: pdflatex x2 passes (longtable); geometry landscape a4paper
- Data files: `data/*.json`; demo data regenerated via
  `scripts/make_demo_data.py` (synthetic, seeded)

## 7. Recent Session Log
- 2026-12-12: researched labs/units, built core + tests (26 green) + Lipids
  exemplar; committed; dispatched 6 panel subagents.

## 8. References
- Exemplar panel: `labtests/panels/lipids.py`
- Local cross-check: `~/.hermes/skills/blood-chemistry-analysis/data/seed_markers.json`
