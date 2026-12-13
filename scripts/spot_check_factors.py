"""Parent-owned factor audit: spot-check registry conversion factors.

NOTE (teaching): The panel files were written by separate researchers, so this
script independently re-verifies every *known-canonical* factor against the
values published in the Quest SI guide / AccessMedicine / Merck tables that
the project research is based on. Any drift prints a FAIL line with the
expected value; a clean run exits 0 and prints a summary.

Run:  .venv/bin/python scripts/spot_check_factors.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from labtests.convert import to_si  # noqa: E402
from labtests.registry import Registry  # noqa: E402

# id -> (expected us_to_si factor) as published in the tables used for research.
CANONICAL_FACTORS = {
    # --- Chemistry (Quest SI guide / AccessMedicine / labpedia) ---
    "glucose": 0.05551, "bun": 0.3571, "creatinine": 88.4,
    "calcium": 0.2495, "phosphate": 0.3229, "magnesium": 0.4114,
    "total_protein": 10.0, "albumin": 10.0, "globulin": 10.0,
    "bilirubin_total": 17.1, "bilirubin_direct": 17.1, "bilirubin_indirect": 17.1,
    "uric_acid": 59.48,
    "na": 1.0, "k": 1.0, "cl": 1.0, "co2": 1.0, "anion_gap": 1.0,
    "alt": 1.0, "ast": 1.0, "alp": 1.0, "ggt": 1.0, "ldh": 1.0,
    "ck": 1.0, "lipase": 1.0, "amylase": 1.0,
    "lactate": 1.0, "troponin_i": 1.0, "nt_probnp": 1.0, "bnp": 1.0,
    "cystatin_c": 1.0, "egfr": 1.0, "bun_creatinine_ratio": 1.0, "ag_ratio": 1.0,
    # --- CBC (numerically-equal count mappings, g/dL -> g/L) ---
    "wbc": 1.0, "rbc": 1.0, "platelets": 1.0, "mpv": 1.0,
    "mcv": 1.0, "mch": 1.0, "rdw": 1.0,
    "hemoglobin": 10.0, "mchc": 10.0, "hematocrit": 0.01,
    "reticulocyte_pct": 0.01,
    "neutrophils_abs": 1.0, "lymphocytes_abs": 1.0, "monocytes_abs": 1.0,
    "eosinophils_abs": 1.0, "basophils_abs": 1.0, "reticulocyte_abs": 1.0,
    "neutrophils_pct": 0.01, "lymphocytes_pct": 0.01, "monocytes_pct": 0.01,
    "eosinophils_pct": 0.01, "basophils_pct": 0.01,
    # --- Endocrine (Quest SI guide / AccessMedicine) ---
    "tsh": 1.0, "free_t4": 12.87, "total_t4": 12.87,
    "free_t3": 0.01536, "total_t3": 0.01536, "reverse_t3": 0.0154,
    "tpo_antibodies": 1.0, "thyroglobulin_antibodies": 1.0,
    "testosterone_total": 0.0347, "testosterone_free": 3.47, "shbg": 1.0,
    "estradiol": 3.671, "progesterone": 3.18, "lh": 1.0, "fsh": 1.0,
    "prolactin": 1.0, "dheas": 0.0271, "cortisol_am": 27.59,
    "igf_1": 0.1307, "c_peptide": 0.331, "amh": 7.14, "fasting_insulin": 6.945,
    # --- Iron (AccessMedicine: iron/TIBC 0.179; ferritin numerically equal) ---
    "iron": 0.1791, "tibc": 0.1791, "uibc": 0.1791,
    "transferrin": 0.01, "transferrin_saturation": 0.01, "ferritin": 1.0,
    # --- Inflammation & coagulation ---
    "crp": 1.0, "hs_crp": 1.0, "esr": 1.0, "homocysteine": 1.0,
    "ana_titer": 1.0, "rheumatoid_factor": 1.0, "anti_ccp": 1.0,
    "fibrinogen": 0.01, "d_dimer": 1000.0, "pt": 1.0, "inr": 1.0, "ptt": 1.0,
    # --- Nutrients & metals ---
    "vit_d_25oh": 2.496, "vit_d_125oh": 2.4, "vitamin_b12": 0.7378,
    "methylmalonic_acid": 1.0, "zinc": 0.153, "copper": 0.1574,
    "ceruloplasmin": 10.0, "magnesium_rbc": 0.5, "vitamin_b6": 4.046,
    "vitamin_e": 2.322, "vitamin_a": 0.0349,
    "omega_3_index": 0.01, "epa_pct": 0.01, "dha_pct": 0.01,
    "arachidonic_acid_pct": 0.01, "omega6_omega3_ratio": 1.0, "aa_epa_ratio": 1.0,
    "lead": 0.0483, "mercury": 4.985,
    # --- Lipids (parent-owned exemplar, already verified) ---
    "total_cholesterol": 0.02586, "ldl_c": 0.02586, "hdl_c": 0.02586,
    "triglycerides": 0.01129, "vldl_c": 0.02586, "non_hdl_c": 0.02586,
    "apo_b": 0.01, "apo_a1": 0.01, "apo_b_apo_a1_ratio": 1.0, "lpa": 1.0,
    "chol_hdl_ratio": 1.0,
}

# Value sanity probes: id -> (us value, expected si value)
PROBES = [
    ("glucose", 100.0, 5.551), ("creatinine", 1.0, 88.4),
    ("total_cholesterol", 220.0, 5.6892), ("triglycerides", 150.0, 1.6935),
    ("hemoglobin", 14.0, 140.0), ("hematocrit", 42.0, 0.42),
    ("testosterone_total", 350.0, 12.145), ("cortisol_am", 15.0, 413.85),
    ("vit_d_25oh", 30.0, 74.88), ("vitamin_b12", 400.0, 295.12),
    ("iron", 100.0, 17.91), ("d_dimer", 0.25, 250.0),
    ("free_t4", 1.2, 15.444), ("reverse_t3", 90.0, 1.386),
]


def main() -> int:
    reg = Registry()
    fails = []

    for aid, expected in CANONICAL_FACTORS.items():
        try:
            a = reg.get(aid)
        except KeyError:
            fails.append(f"MISSING analyte id {aid!r}")
            continue
        if a.special:
            continue  # formula-based; checked via PROBES
        got = a.us_to_si
        if abs(got - expected) > max(abs(expected) * 0.005, 1e-9):
            fails.append(f"[{a.panel}/{aid}] factor {got!r} != expected {expected!r}")

    for aid, us_value, expected_si in PROBES:
        a = reg.get(aid)
        got = to_si(a, us_value)
        if abs(got - expected_si) > max(abs(expected_si) * 0.005, 1e-6):
            fails.append(f"[{a.panel}/{aid}] {us_value:g} -> {got:.4f} != expected {expected_si:g}")

    print(f"checked {len(CANONICAL_FACTORS)} factors + {len(PROBES)} probes")
    if fails:
        print("\nFAILURES:")
        for f in fails:
            print("  FAIL", f)
        return 1
    print("all conversion factors match the published tables")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
