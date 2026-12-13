"""Generate data/demo_patient.json: a synthetic multi-year, multi-panel timeline.

NOTE (teaching): This script invents plausible-looking lab values for a fake
patient so the plots and PDF report can be demonstrated without any real
person's data. Deterministic (seeded), so re-running regenerates the same file.

Run:
    .venv/bin/python scripts/make_demo_data.py
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from labtests.loader import Dataset, Point  # noqa: E402
from labtests.registry import Registry  # noqa: E402

DATES = ["2024-01-15", "2024-04-15", "2024-07-15", "2024-10-15", "2025-01-15", "2025-04-15"]

# Analyte ids that make a good demo story (exists in every panel once built).
PREFERRED = [
    "total_cholesterol", "ldl_c", "hdl_c", "triglycerides", "apo_b", "lpa",
    "glucose", "hba1c", "creatinine", "alt", "tsh", "free_t4",
    "testosterone_total", "cortisol_am", "vit_d_25oh", "vitamin_b12",
    "ferritin", "iron", "hs_crp", "homocysteine", "hemoglobin", "wbc",
]


def base_value(analyte, rng) -> float:
    """A plausible starting value inside (or near) the typical range."""
    r = analyte.ref_for("M") or analyte.ref_for(None)
    if r is None:
        return 50.0
    if r.low is not None and r.high is not None:
        return rng.uniform(r.low, r.high)
    if r.high is not None:
        return r.high * 0.7
    if r.low is not None:
        return r.low * 1.25
    return 50.0


def main() -> int:
    rng = random.Random(11)
    reg = Registry()
    ds = Dataset(title="Demo Patient (synthetic data -- not a real person)", sex="M")

    available = {a.id: a for a in reg.all()}
    chosen = [i for i in PREFERRED if i in available]
    if not chosen:
        raise SystemExit("registry has no preferred demo analytes; add panels first")

    for aid in chosen:
        analyte = available[aid]
        base = base_value(analyte, rng)
        drift = rng.uniform(-0.12, 0.12)  # total drift across the timeline
        noise = max(base * 0.05, 0.2)
        for i, date in enumerate(DATES):
            frac = i / (len(DATES) - 1)
            value = base * (1 + drift * frac) + rng.uniform(-noise, noise)
            value = max(value, 0.0)
            ds.points.append(
                Point(date=date, analyte=aid, value=round(value, 3), note="")
            )

    out = Path(__file__).resolve().parent.parent / "data" / "demo_patient.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "title": ds.title,
        "sex": "M",
        "points": [
            {"date": p.date, "analyte": p.analyte, "value": p.value}
            for p in sorted(ds.points, key=lambda x: (x.date, x.analyte))
        ],
    }
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"wrote {out} ({len(ds.points)} points, {len(chosen)} analytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
