# 📈 lab-tests-over-time

**Your blood work, over time, in both unit systems.** A small command-line
framework that turns rows of lab results into readable timelines — with a
landscape PDF report at the end.

Think of it as a photo album for your blood tests. Every blood draw is a
snapshot. This tool lays the snapshots out on a timeline so you can see the
story: what climbed, what drifted down, what snapped back after a change.

> **This is a visualization aide, not a doctor.** It draws pictures of numbers.
> The green "typical range" bands are adult reference values collected from
> public lab sources — they vary by laboratory, method, age, and sex, and they
> are never a diagnosis. The blue "optimal" bands are your own settings, not
> medical guidance either. Interpretation belongs to a licensed practitioner.

## What it does

- **Both unit systems, always.** US units (mg/dL) and international units
  (mmol/L) shown side by side everywhere — in the terminal, in the charts,
  and in the PDF. Type a number in either system; the file stores it
  consistently and converts on the fly. HbA1c even gets the proper IFCC
  formula (% → mmol/mol), because that one is math, not a multiplier.
- **Point editing.** Add a result, fix a typo, move a draw date, remove a
  duplicate — one command each. Your data lives in a local JSON file (a simple,
  human-readable text format) you fully own.
- **Many curves on one timeline.** Each panel (Lipids, Thyroid, Iron...) gets a
  chart with every measured analyte stacked on a shared time axis, each with
  its typical-range band and a second axis showing international units.
  Prefer one big chart? Overlay mode normalizes every curve to its own range so
  you can watch them move together.
- **Landscape PDF report.** The `report` command typesets everything with
  LaTeX (a print-quality document system): a summary table of the latest
  value of every analyte in both unit systems plus the change since the
  previous draw, one chart page per panel, and an appendix with every data
  point. Every page repeats the non-diagnostic notice.
- **Optimal ranges, your call.** On top of the researched typical bands, a
  plain settings file (`data/optimal_ranges.json`) can draw a second, narrower
  blue dashed band: the range *you* prefer each number to sit in. Edit the
  file; the charts and PDF pick it up. See
  [Optimal ranges (practitioner settings)](#optimal-ranges-practitioner-settings).
- **Research-backed data.** Every analyte — units, conversion factor, typical
  range — carries source URLs (Mayo Clinic Labs, Medscape, Quest, ADLM, and
  others). Nothing in the registry is unverified folklore.

## Quick start

```bash
cd lab-tests-over-time
python3.10 -m venv .venv
.venv/bin/python -m pip install -e .   # also installs matplotlib

# Create a data file (yours; keep real patient data out of git)
.venv/bin/labtests init data/me.json --title "My labs" --sex M

# Log results — type US or international units, whichever you have
.venv/bin/labtests add data/me.json --date 2024-01-10 --analyte ldl --value 130
.venv/bin/labtests add data/me.json --date 2024-01-10 --analyte glucose --value 5.6 --unit si

# See everything both ways
.venv/bin/labtests list data/me.json --panel Lipids
.venv/bin/labtests convert --analyte hba1c --value 5.4

# One-shot PDF
.venv/bin/labtests report data/demo_patient.json --out out/report
```

Try the synthetic demo first: `data/demo_patient.json` is a fake patient with
two years of results across every panel (regenerate it with
`scripts/make_demo_data.py`).

## The panels

Seven panels, 131 analytes total (run `labtests panels` for the live list):

- **Lipids** — cholesterol, HDL, LDL, triglycerides, ApoB, ApoA-1, Lp(a)
- **Chemistry** — electrolytes, kidney and liver markers, cardiac enzymes
- **CBC & Differential** — blood counts, red-cell indices, differential
- **Endocrine** — thyroid (incl. T-3 uptake), HbA1c, insulin, sex hormones, cortisol, IGF-1
- **Iron Studies** — iron, TIBC, transferrin, ferritin, saturation
- **Inflammation & Coagulation** — CRP, hs-CRP, ESR, homocysteine, PT/INR/PTT
- **Nutrients & Trace Metals** — vitamin D, B12, folate, zinc, copper, omega-3 index, lead/mercury

The registry mixes what primary-care MDs order every day (CBC, CMP, lipids,
thyroid, coagulation) with what functional-medicine workups add (hs-CRP,
homocysteine, ferritin, B12/folate/MMA, omega-3 index, ApoB, Lp(a), fasting
insulin, sex hormones, trace metals).

## What "typical range" means here

The green band on each chart is a typical adult reference interval from public
lab sources, sex-specific where labs standardly split (hemoglobin, ferritin,
uric acid...). Many are one-sided on purpose: national guidance says "LDL
under 100 is optimal," not "LDL lives between 45 and 100." When a test has no
consensus range (titers, assay-specific troponin cutoffs), the band is simply
absent and the note says why.

## Optimal ranges (practitioner settings)

The green band answers "is this inside the usual lab range?" A second,
narrower blue dashed band can answer a different question: "where does *my*
practitioner prefer this number to sit?" Those targets live in
`data/optimal_ranges.json` — a plain, hand-editable settings file keyed by
analyte, in US units. International-unit values are never stored: they are
computed from the same conversion factors as everything else, so the two
systems can't disagree.

- Flat entries are any-adult bands: `"glucose": {"low": 80, "high": 100}`.
- `"M"`/`"F"` sub-objects are sex-specific: hemoglobin, ferritin, uric acid, RBC, hematocrit.
- A missing bound means open-ended: `"ldl_c": {"high": 120}` reads "under 120."
- The `_meta` block records where each chosen value came from and every
  judgment call made where the source form and the research disagreed.

The `plot`, `report`, and `convert` commands load the file automatically.
Pass `--optimal none` to turn the blue bands off, or a path to use a different
file. The settings shipped with the repo hold one practitioner's verified
optimal-range form — 52 of the registry's analytes. Like everything else here:
**not diagnostic** — just the bands you asked to see.

## Privacy

Your data never leaves the machine. Everything is a local JSON file. The demo
patient is synthetic. If you track real people's labs, keep those files out of
git (the included `.gitignore` helps).

## For technical readers

Python 3.10+, matplotlib, pdflatex (TeX Live). The layout is deliberately
boring and inspectable:

- `labtests/model.py` — `Analyte`/`RefRange` dataclasses; ranges stored in US
  units only, SI computed on demand so the two can never drift. `optimal_us`
  holds the overlaid settings band (empty until loaded).
- `labtests/convert.py` — multiplicative factors plus named formula
  conversions (IFCC HbA1c master equation).
- `labtests/panels/` — one file per panel, pure data (`ANALYTES` tuple),
  auto-discovered by the registry. Adding a panel means adding one file and
  touching nothing else.
- `labtests/registry.py` — panel discovery, alias index, and
  `load_optimal()`: overlays the settings file via frozen-dataclass
  replacement, rejecting unknown ids and inverted/empty/non-numeric bands
  at load time.
- `labtests/loader.py` / `editor.py` — JSON round-trips, alias resolution,
  unit canonicalization, add/update/delete.
- `labtests/plot.py` — grid (small multiples) and overlay (range-normalized)
  layouts, vector PDF output, typical + optimal bands.
- `labtests/latex.py` — landscape A4 report, two pdflatex passes, Optimal
  column in the summary table.

Tests: `.venv/bin/python -m pytest -q` (unit + conversion + settings overlay +
report pipeline, including a real PDF compile when pdflatex is present).

## License

MIT — see [LICENSE](LICENSE).
