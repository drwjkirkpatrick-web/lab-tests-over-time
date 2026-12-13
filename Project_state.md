# Project State: lab-tests-over-time

> **Last updated:** 2026-12-12
> **Current phase:** PAUSED at user request (PDF UI polish via OpenUI coder unfinished); optimal-range settings feature complete
> **Overall health:** green (37 tests green; nothing half-applied)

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
- [x] Optimal-range settings (2026-12-12, session 3): Walker's form (US +
      international sheets) OCR-verified via full-page + 2.5x band + 3x
      targeted crops; all 53 rows cross-validated US↔SI with the form's own
      conversion factors (which match the researched registry factors);
      incorporated as data/optimal_ranges.json — 52 analytes, FTI/T-7 row
      excluded by decision; archived transcription:
      ~/.hermes/cache/scratch/walker_form_verified.json
- [x] Registry.load_optimal() overlay (frozen-dataclass replace; unknown ids,
      inverted/empty/non-numeric bands rejected at load); Analyte.optimal_us +
      optimal_for(sex); blue dashed optimal bands in grid plots; Optimal
      column + band legend in the PDF; CLI --optimal flag (default
      data/optimal_ranges.json; 'none' disables)
- [x] t3_uptake analyte added to Endocrine (LabCorp 24-39% / MLabs 22-37%
      grounded; form optimal 27-37%) → 131 analytes total
- [x] Discrepancy decisions (Walker, 2026-12-12): cholesterol opt 150-200
      (tightened from form's 150-220); TSH opt 0.5-2.5 (form printed 2.0-4.4);
      FTI/T-7 excluded (form's printed optimal 6.0-11.0 impossible vs its own
      ref 1.2-4.9); US sheet wins for BUN/Cr 10-16 and A/G 1.4-2.1
- [x] 10 new tests (tests/test_optimal.py) → 37 total green; demo report
      regenerated and vision-verified (Optimal column, green typical + blue
      dashed optimal bands, legend footnote, no layout breakage)

### In Progress (paused)
- [ ] PDF visual polish via the OpenUI coder (gemma-4-E4B + Serena on :8091):
      two driver runs completed with ZERO on-disk changes. Round 1: model used
      wrong replace_content argument names and the driver masked Serena's
      {"error": ...}-in-200 responses as success (9 fake successes). Round 2:
      driver surfaces errors (5 real tool errors), model still never landed an
      edit before turn budget. Root cause of both: tool-argument precision.
      RESUME OPTION A: round 3 driver with create_text_file full-file rewrite
      (max_tokens 6000, file is ~330 lines) instead of regex replace_content.
      RESUME OPTION B: Walker-side/Hermes direct edit of labtests/latex.py
      (design brief is fully specified in
      ~/.hermes/cache/scratch/openui_polish_driver.py SYSTEM prompt).
      Driver + logs: ~/.hermes/cache/scratch/openui_polish_driver.py,
      openui_polish_log.jsonl. Launch recipe: serena-openui-coder run_coder.sh
      (CTX=8192 q4_0 KV, systemd-run --user --scope; SKIP its GDM stop), MCP
      config sed'd from serena-openui-coder/config/serena.mcp.json.

### Not Started
- [ ] GitHub push (gh token invalid 2026-12-12; device-flow code expired
      twice; re-issue when Walker is ready) — the optimal-settings commit
      waits in the push queue with everything else

## 3. Architecture & Key Decisions
| Decision | Rationale | Date |
|---|---|---|
| Python + matplotlib + pdflatex (TeX Live on host) | matches host toolchain; vector PDFs | 2026-12-12 |
| Canonical storage in US units; SI computed on demand | the two systems can never drift | 2026-12-12 |
| Panel files = pure data (ANALYTES tuple), auto-discovered | one agent per file, zero shared-file edits | 2026-12-12 |
| Enzymes: US U/L, SI U/L (factor 1), formal µkat/L ×0.01667 in note | international labs report U/L in practice | 2026-12-12 |
| One-sided reference bands (low or high None) | many cutoffs are single-ended (LDL <100) | 2026-12-12 |
| HbA1c via IFCC Master Equation `special="hba1c"` | % → mmol/mol is not a factor | 2026-12-12 |
| Optimal ranges = JSON settings overlay (data/optimal_ranges.json), US canonical, SI computed | researched typical data and practitioner preference stay separable; same drift-proof pattern | 2026-12-12 |
| Form's REF column not imported; only OPTIMAL values | standard-lab refs vary by lab; registry keeps researched typicals | 2026-12-12 |

## 4. Blockers & Risks
- (none current)

## 5. Next Step (only ONE)
> **Next:** resume the PDF polish — option A (OpenUI coder round 3 with
> create_text_file rewrite) or option B (direct edit), per the paused note above.

## 6. Environment & Tooling Notes
- Runtime: `.venv` (Python 3.10; matplotlib 3.10.9, numpy 2.2.6, pytest)
- Run tests: `env -u PYTHONPATH .venv/bin/python -m pytest -q` (unpiped; exit
  code is real; the Hermes session PYTHONPATH leaks a 3.14 numpy into this
  3.10 venv — always unset it)
- Factor audit: `env -u PYTHONPATH .venv/bin/python scripts/spot_check_factors.py`
- PDF: pdflatex ×2 passes (longtable); geometry landscape a4paper
- Data files: `data/*.json`; demo data regenerated via
  `scripts/make_demo_data.py` (synthetic, seeded)
- Report: `env -u PYTHONPATH .venv/bin/python -m labtests.cli report
  data/demo_patient.json --out out/report` (auto-loads
  data/optimal_ranges.json; `--optimal none` disables)
- Settings: edit `data/optimal_ranges.json` (flat = any adult, M/F nested =
  sex-specific, missing bound = open end); loader validates ids and bands

## 7. Recent Session Log
- 2026-12-12 (session 1): researched labs/units, built core + tests + Lipids
  exemplar, committed; dispatched 6 panel subagents.
- 2026-12-12 (session 2): integrated 6 subagent panels (130 analytes), factor
  audit + c_peptide fix, Unicode/figure-height PDF fixes, vision-verified the
  report, README + demo data, final commit.
- 2026-12-12 (session 3): incorporated Walker's optimal ranges from form
  photos (OCR-verified, factor cross-validated), resolved 5 discrepancies
  with Walker (FTI/T-7 excluded, cholesterol 150-200, TSH 0.5-2.5, US sheet
  wins ratios), built settings overlay + plot/report/CLI wiring, added
  t3_uptake (131 analytes), 37 tests green, demo report vision-verified,
  README + state updated.

## 8. References
- Exemplar panel: `labtests/panels/lipids.py`
- Optimal settings: `data/optimal_ranges.json` (every decision documented in
  its `_meta` block)
- Verified form transcription (scratch): `~/.hermes/cache/scratch/walker_form_verified.json`
- Local cross-check: `~/.hermes/skills/blood-chemistry-analysis/data/seed_markers.json`
