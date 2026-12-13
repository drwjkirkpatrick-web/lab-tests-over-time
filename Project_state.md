# Project State: lab-tests-over-time

> **Last updated:** 2026-12-12
> **Current phase:** polish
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
- [x] 6 panel data files by subagents (one file each): CBC 22, Chemistry 34,
      Endocrine 23, Nutrients & Trace Metals 20, Inflammation & Coagulation 13,
      Iron Studies 7 → 130 analytes total, every one with source URLs
- [x] Integration: full registry validation clean; independent factor audit
      (scripts/spot_check_factors.py: 126 factors + 14 probes all match
      published tables); c_peptide standardized to Endocrine Society 0.331
- [x] PDF pipeline fixes: Unicode-safe LaTeX escaping (µ, ×, ×10⁹ superscripts),
      figure-height cap + width/height/keepaspectratio so charts always fit
      landscape pages; grid bug fixed (axes.flat, not axes[0] row)
- [x] 27 tests green; demo report (22 analytes, 132 points, 13 pages) verified
      visually page-by-page
- [x] README (Phosphorus voice, plain language) + demo data + LICENSE

### Not Started
- [ ] GitHub remote (Walker creates repo and pushes `main`)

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
- (none current)

## 5. Next Step (only ONE)
> **Next:** create the GitHub repo and push `main` (Walker's step), then try it
> on real (de-identified) data.

## 6. Environment & Tooling Notes
- Runtime: `.venv` (Python 3.10; matplotlib 3.10.9, numpy 2.2.6, pytest)
- Run tests: `.venv/bin/python -m pytest -q` (unpiped; exit code is real)
- Factor audit: `.venv/bin/python scripts/spot_check_factors.py`
- PDF: pdflatex ×2 passes (longtable); geometry landscape a4paper
- Data files: `data/*.json`; demo data regenerated via
  `scripts/make_demo_data.py` (synthetic, seeded)
- Report: `.venv/bin/python -m labtests.cli report data/demo_patient.json --out out/report`

## 7. Recent Session Log
- 2026-12-12 (session 1): researched labs/units, built core + tests + Lipids
  exemplar, committed; dispatched 6 panel subagents.
- 2026-12-12 (session 2): integrated 6 subagent panels (130 analytes), factor
  audit + c_peptide fix, Unicode/figure-height PDF fixes, vision-verified the
  report, README + demo data, final commit.

## 8. References
- Exemplar panel: `labtests/panels/lipids.py`
- Local cross-check: `~/.hermes/skills/blood-chemistry-analysis/data/seed_markers.json`
