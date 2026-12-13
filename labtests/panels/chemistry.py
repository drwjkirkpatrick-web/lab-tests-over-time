"""Chemistry panel: electrolytes, renal, hepatic, enzymes, and cardiac markers.

Units and conversion factors follow the Quest Diagnostics SI-units guide, the
AccessMedicine clinical laboratory reference-values table, and the labpedia
SI/conventional conversion tables (all cited below). Typical ranges are adult
intervals from Medscape's normal-adult lab values and specialty articles,
MedlinePlus, Mayo Clinic Laboratories catalogs, and NCBI/StatPearls
references. Where publishers disagree (phosphate, LDH, amylase, bilirubin
total), the more authoritative interval is stored and the disagreement is
disclosed in the analyte note.

NOT DIAGNOSTIC: ranges vary by laboratory, method, age, and sex. This file
powers unit conversion and timeline visualization only; it is not medical
advice and cannot diagnose any condition.
"""

from labtests.model import Analyte, RefRange

_QUEST_SI = "https://www.questdiagnostics.com/content/dam/corporate/restricted/documents/test-center/si_units/si_units.pdf"
_ACCESS_LAB = "https://accessmedicine.mhmedical.com/content.aspx?bookId=1069&sectionId=60775149"
_LABPEDIA = "https://labpedia.net/units-conversion-factors-si-and-conventional-units-part-2/"
_MEDSCAPE_LABS = "https://emedicine.medscape.com/article/2172316-overview"
_MEDSCAPE_SPEP = "https://emedicine.medscape.com/article/2087113-overview"
_MEDSCAPE_BILI = "https://emedicine.medscape.com/article/2074068-overview"
_MEDLINEPLUS_CMP = "https://medlineplus.gov/ency/article/003468.htm"
_MEDLINEPLUS_MG = "https://medlineplus.gov/ency/article/003487.htm"
_MEDLINEPLUS_PHOS = "https://medlineplus.gov/ency/article/003478.htm"
_MAYO_CK = "https://www.mayocliniclabs.com/test-catalog/Overview/8336"
_MAYO_GGT = "https://www.mayocliniclabs.com/test-catalog/Overview/8677"
_NCBI_BUNCR = "https://www.ncbi.nlm.nih.gov/books/NBK305/"
_STATPEARLS_LDH = "https://www.ncbi.nlm.nih.gov/books/NBK557536/"
_NIDDK_EGFR = "https://www.niddk.nih.gov/health-information/kidney-disease/chronic-kidney-disease-ckd/tests-diagnosis"
_PMC_CYS = "https://www.ncbi.nlm.nih.gov/pmc/articles/2533150"
_JALM_NTPROBNP = "https://academic.oup.com/jalm/article/8/4/700/7190248"
_AHA_NTPROBNP = "https://www.ahajournals.org/doi/10.1161/CIRCHEARTFAILURE.121.009427"
_BNP_REVIEW = "https://d-nb.info/1370698003/34"
_CUREUS_BUNCR = "https://pmc.ncbi.nlm.nih.gov/articles/PMC12509782/"
_SPRINGER_SI = "https://connect.springerpub.com/highwire_display/entity_view/node/154588/content_details"

ANALYTES = (
    # -- electrolytes ------------------------------------------------------
    Analyte(
        id="na",
        name="Sodium",
        panel="Chemistry",
        us_unit="mEq/L",
        si_unit="mmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=135.0, high=145.0),),
        aliases=("sodium", "na+", "serum sodium", "sod", "sodium level"),
        note="1 mEq = 1 mmol for sodium (factor 1.0); AccessMedicine lists a "
             "narrower plasma interval (136-142 mEq/L) than the common serum "
             "interval shown.",
        sources=(_MEDLINEPLUS_CMP, _ACCESS_LAB),
    ),
    Analyte(
        id="k",
        name="Potassium",
        panel="Chemistry",
        us_unit="mEq/L",
        si_unit="mmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=3.5, high=5.0),),
        aliases=("potassium", "k+", "serum potassium", "potassium level"),
        note="1 mEq = 1 mmol for potassium; serum and plasma intervals can "
             "differ slightly (platelets release potassium during clotting).",
        sources=(_ACCESS_LAB, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="cl",
        name="Chloride",
        panel="Chemistry",
        us_unit="mEq/L",
        si_unit="mmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=96.0, high=106.0),),
        aliases=("chloride", "cl-", "serum chloride", "chloride level"),
        note="1 mEq = 1 mmol for chloride; Medscape lists a slightly shifted "
             "band (98-106 mEq/L).",
        sources=(_ACCESS_LAB, _MEDLINEPLUS_CMP),
    ),
    Analyte(
        id="co2",
        name="CO2 (Bicarbonate)",
        panel="Chemistry",
        us_unit="mEq/L",
        si_unit="mmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=22.0, high=28.0),),
        aliases=("bicarbonate", "hco3", "total co2", "carbon dioxide", "co2 content"),
        note="CMP reports total CO2 (mostly bicarbonate); 1 mEq = 1 mmol. "
             "MedlinePlus lists 23-29 mEq/L vs AccessMedicine 22-28.",
        sources=(_ACCESS_LAB, _MEDLINEPLUS_CMP),
    ),
    Analyte(
        id="anion_gap",
        name="Anion Gap",
        panel="Chemistry",
        us_unit="mEq/L",
        si_unit="mmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=8.0, high=16.0),),
        aliases=("anion gap", "agap", "anion-gap", "serum anion gap"),
        note="Gap is a calculated difference of molar quantities, so US and SI "
             "values are identical; the band depends on the lab formula "
             "(formulas that include K report roughly 3-11).",
        sources=(_ACCESS_LAB,),
    ),
    # -- renal / glucose --------------------------------------------------
    Analyte(
        id="glucose",
        name="Glucose",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.05551,
        ref_us=(RefRange(low=70.0, high=110.0),),
        aliases=("glucose", "glu", "blood glucose", "blood sugar", "serum glucose"),
        note="Factor 0.05551 (molar mass 180.16); the Quest SI guide rounds to "
             "0.0555. AccessMedicine lists 70-110 mg/dL; MedlinePlus lists "
             "70-100 mg/dL for fasting specimens.",
        sources=(_ACCESS_LAB, _QUEST_SI, _MEDLINEPLUS_CMP),
    ),
    Analyte(
        id="bun",
        name="BUN (Urea Nitrogen)",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.3571,
        ref_us=(RefRange(low=6.0, high=20.0),),
        aliases=("urea nitrogen", "blood urea nitrogen", "sun", "urea"),
        note="BUN is nitrogen mass; the SI value is urea concentration -- this "
             "factor converts BUN mg/dL to urea mmol/L (NCBI lists 5-20 mg/dL "
             "= 1.8-7.1 mmol/L urea).",
        sources=(_MEDLINEPLUS_CMP, _NCBI_BUNCR, _LABPEDIA),
    ),
    Analyte(
        id="creatinine",
        name="Creatinine",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="µmol/L",
        us_to_si=88.4,
        ref_us=(
            RefRange(low=0.6, high=1.2, sex="M"),
            RefRange(low=0.5, high=1.1, sex="F"),
        ),
        aliases=("creat", "scr", "serum creatinine", "creatinine level"),
        note="Factor 88.4 (molar mass 113.12); many US labs publish a single "
             "unisex interval (e.g. 0.6-1.3 mg/dL) instead of sex-specific ones.",
        sources=(_MEDSCAPE_LABS, _NCBI_BUNCR, _QUEST_SI),
    ),
    Analyte(
        id="egfr",
        name="eGFR (Estimated GFR)",
        panel="Chemistry",
        us_unit="mL/min/1.73m²",
        si_unit="mL/min/1.73m²",
        ref_us=(RefRange(low=60.0),),
        aliases=("gfr", "estimated gfr", "egfr", "glomerular filtration rate",
                 "estimated glomerular filtration rate"),
        note="lab-calculated (CKD-EPI 2021 race-free equations), not a direct "
             "measurement; the one-sided cutoff reflects NIDDK's guidance that "
             "60 or higher is reported as the normal band.",
        sources=(_NIDDK_EGFR, _ACCESS_LAB),
    ),
    Analyte(
        id="bun_creatinine_ratio",
        name="BUN / Creatinine Ratio",
        panel="Chemistry",
        us_unit="ratio",
        si_unit="ratio",
        ref_us=(RefRange(low=10.0, high=20.0),),
        aliases=("bun/creatinine", "bun/cr", "bun creatinine ratio",
                 "b/c ratio", "bun:creatinine"),
        note="Unitless ratio of BUN (mg/dL) to creatinine (mg/dL); a ratio of "
             "urea (mmol/L) to creatinine (µmol/L) carries a different factor, "
             "so US-style and SI-style ratios are not interchangeable.",
        sources=(_NCBI_BUNCR, _CUREUS_BUNCR),
    ),
    # -- minerals ---------------------------------------------------------
    Analyte(
        id="calcium",
        name="Calcium (Total)",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.2495,
        ref_us=(RefRange(low=8.5, high=10.2),),
        aliases=("ca", "total calcium", "serum calcium", "calcium total"),
        note="Factor 0.2495 (molar mass 40.08) per the Springer SI conversion "
             "table; Quest and AccessMedicine round to 0.25. Ionized calcium "
             "uses a different factor (0.25 from mg/dL or 0.50 from mEq/L).",
        sources=(_SPRINGER_SI, _MEDLINEPLUS_CMP, _ACCESS_LAB),
    ),
    Analyte(
        id="phosphate",
        name="Phosphate (Inorganic)",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.3229,
        ref_us=(RefRange(low=2.5, high=4.5),),
        aliases=("phosphorus", "phos", "inorganic phosphorus",
                 "serum phosphate", "po4"),
        note="Factor 0.3229 (molar mass 30.97); published adult bounds differ "
             "(AccessMedicine 2.3-4.7, MedlinePlus 2.8-4.5, Medscape 3-4.5 "
             "mg/dL) -- a consensus 2.5-4.5 mg/dL band is stored.",
        sources=(_ACCESS_LAB, _MEDLINEPLUS_PHOS, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="magnesium",
        name="Magnesium",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.4114,
        ref_us=(RefRange(low=1.7, high=2.2),),
        aliases=("mg", "mg 2+", "serum magnesium", "magnesium level"),
        note="Factor 0.4114 (molar mass 24.31); AccessMedicine lists a wider "
             "1.5-2.5 mg/dL band. From mEq/L the factor is 0.50.",
        sources=(_MEDLINEPLUS_MG, _ACCESS_LAB, _QUEST_SI),
    ),
    # -- proteins ---------------------------------------------------------
    Analyte(
        id="total_protein",
        name="Total Protein",
        panel="Chemistry",
        us_unit="g/dL",
        si_unit="g/L",
        us_to_si=10.0,
        ref_us=(RefRange(low=6.4, high=8.3),),
        aliases=("total protein", "tp", "protein total",
                 "serum total protein", "serum protein"),
        note="g/dL to g/L is exactly x10; Medscape's SPEP interval (6.4-8.3 "
             "g/dL) shown; AccessMedicine lists 6.0-8.0 g/dL.",
        sources=(_MEDSCAPE_SPEP, _MEDSCAPE_LABS, _ACCESS_LAB),
    ),
    Analyte(
        id="albumin",
        name="Albumin",
        panel="Chemistry",
        us_unit="g/dL",
        si_unit="g/L",
        us_to_si=10.0,
        ref_us=(RefRange(low=3.5, high=5.0),),
        aliases=("alb", "serum albumin", "albumin level", "albumin total"),
        note="g/dL to g/L is exactly x10; MedlinePlus lists 3.4-5.4 g/dL "
             "(34-54 g/L) for the CMP.",
        sources=(_ACCESS_LAB, _MEDSCAPE_SPEP, _MEDLINEPLUS_CMP),
    ),
    Analyte(
        id="globulin",
        name="Globulin (Total)",
        panel="Chemistry",
        us_unit="g/dL",
        si_unit="g/L",
        us_to_si=10.0,
        ref_us=(RefRange(low=2.3, high=3.4),),
        aliases=("total globulin", "serum globulin", "globulin total",
                 "globulin level"),
        note="Usually calculated as total protein minus albumin; g/dL to g/L "
             "is exactly x10.",
        sources=(_MEDSCAPE_SPEP,),
    ),
    Analyte(
        id="ag_ratio",
        name="Albumin / Globulin Ratio",
        panel="Chemistry",
        us_unit="ratio",
        si_unit="ratio",
        ref_us=(RefRange(low=1.1, high=2.2),),
        aliases=("a/g ratio", "albumin/globulin ratio", "albumin/globulin",
                 "ag ratio", "albumin globulin ratio"),
        note="Unitless ratio of albumin to globulin; identical in SI units "
             "(g/L / g/L) because both scales convert by x10.",
        sources=(_MEDSCAPE_SPEP,),
    ),
    # -- hepatic / enzymes ------------------------------------------------
    Analyte(
        id="alt",
        name="Alanine Aminotransferase (ALT)",
        panel="Chemistry",
        us_unit="U/L",
        si_unit="U/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=4.0, high=36.0),),
        aliases=("alanine aminotransferase", "sgpt", "alt (sgpt)",
                 "glutamic pyruvic transaminase"),
        note="Reported worldwide in U/L; formal SI µkat/L = U/L x0.01667.",
        sources=(_MEDLINEPLUS_CMP, _MEDSCAPE_LABS, _ACCESS_LAB),
    ),
    Analyte(
        id="ast",
        name="Aspartate Aminotransferase (AST)",
        panel="Chemistry",
        us_unit="U/L",
        si_unit="U/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=8.0, high=33.0),),
        aliases=("aspartate aminotransferase", "sgot", "ast (sgot)",
                 "glutamic oxaloacetic transaminase"),
        note="Reported worldwide in U/L; formal SI µkat/L = U/L x0.01667.",
        sources=(_MEDLINEPLUS_CMP, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="alp",
        name="Alkaline Phosphatase (ALP)",
        panel="Chemistry",
        us_unit="U/L",
        si_unit="U/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=30.0, high=120.0),),
        aliases=("alkaline phosphatase", "alk phos", "alp test",
                 "serum alkaline phosphatase"),
        note="Reported worldwide in U/L; formal SI µkat/L = U/L x0.01667; "
             "published adult bands differ (MedlinePlus 20-130, AccessMedicine "
             "50-120 U/L) -- Medscape's 30-120 U/L stored.",
        sources=(_MEDSCAPE_LABS, _MEDLINEPLUS_CMP, _ACCESS_LAB),
    ),
    Analyte(
        id="ggt",
        name="Gamma-Glutamyl Transferase (GGT)",
        panel="Chemistry",
        us_unit="U/L",
        si_unit="U/L",
        us_to_si=1.0,
        ref_us=(
            RefRange(low=8.0, high=61.0, sex="M"),
            RefRange(low=5.0, high=36.0, sex="F"),
        ),
        aliases=("gamma-glutamyl transferase", "gamma gt",
                 "gamma-glutamyltranspeptidase", "ggt level", "ggtp"),
        note="Reported worldwide in U/L; formal SI µkat/L = U/L x0.01667. "
             "Sex-specific Mayo intervals shown; AccessMedicine lists <50 (M) "
             "and <30 (F) U/L.",
        sources=(_MAYO_GGT, _ACCESS_LAB),
    ),
    Analyte(
        id="bilirubin_total",
        name="Total Bilirubin",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="µmol/L",
        us_to_si=17.1,
        ref_us=(RefRange(low=0.3, high=1.0),),
        aliases=("total bilirubin", "tbil", "tbili", "t. bili",
                 "bilirubin total"),
        note="Factor 17.1 (molar mass 584.66); Medscape's 0.3-1.0 mg/dL shown; "
             "AccessMedicine lists 0.3-1.2 mg/dL (2-18 µmol/L).",
        sources=(_MEDSCAPE_BILI, _MEDSCAPE_LABS, _ACCESS_LAB),
    ),
    Analyte(
        id="bilirubin_direct",
        name="Direct (Conjugated) Bilirubin",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="µmol/L",
        us_to_si=17.1,
        ref_us=(RefRange(low=0.1, high=0.3),),
        aliases=("direct bilirubin", "dbil", "dbili", "conjugated bilirubin",
                 "d. bili"),
        note="Factor 17.1; 'direct' slightly overestimates conjugated "
             "bilirubin because it includes delta bilirubin bound to albumin.",
        sources=(_MEDSCAPE_BILI, _ACCESS_LAB),
    ),
    Analyte(
        id="bilirubin_indirect",
        name="Indirect (Unconjugated) Bilirubin",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="µmol/L",
        us_to_si=17.1,
        ref_us=(RefRange(low=0.2, high=0.8),),
        aliases=("indirect bilirubin", "ibil", "ibili",
                 "unconjugated bilirubin", "i. bili"),
        note="Factor 17.1; usually calculated as total minus direct bilirubin "
             "rather than measured directly.",
        sources=(_MEDSCAPE_BILI, _LABPEDIA),
    ),
    Analyte(
        id="ldh",
        name="Lactate Dehydrogenase (LDH)",
        panel="Chemistry",
        us_unit="U/L",
        si_unit="U/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=140.0, high=280.0),),
        aliases=("lactate dehydrogenase", "lactic dehydrogenase", "ldh level"),
        note="Reported worldwide in U/L; formal SI µkat/L = U/L x0.01667. "
             "Strongly method-dependent: StatPearls lists 140-280 U/L, "
             "Medscape 100-190 U/L (lactate-to-pyruvate direction).",
        sources=(_STATPEARLS_LDH, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="uric_acid",
        name="Uric Acid",
        panel="Chemistry",
        us_unit="mg/dL",
        si_unit="µmol/L",
        us_to_si=59.48,
        ref_us=(
            RefRange(low=4.0, high=8.5, sex="M"),
            RefRange(low=2.7, high=7.3, sex="F"),
        ),
        aliases=("uric acid", "urate", "ua", "serum uric acid"),
        note="Factor 59.48 (molar mass 168.11); AccessMedicine reports the SI "
             "unit as mmol/L (x0.0595) -- the customary µmol/L scale is stored. "
             "Sex-specific Medscape intervals shown.",
        sources=(_MEDSCAPE_LABS, _LABPEDIA, _ACCESS_LAB),
    ),
    Analyte(
        id="ck",
        name="Creatine Kinase (CK)",
        panel="Chemistry",
        us_unit="U/L",
        si_unit="U/L",
        us_to_si=1.0,
        ref_us=(
            RefRange(low=39.0, high=308.0, sex="M"),
            RefRange(low=26.0, high=192.0, sex="F"),
        ),
        aliases=("creatine kinase", "cpk", "ck total", "total ck"),
        note="Reported worldwide in U/L; formal SI µkat/L = U/L x0.01667. "
             "Sex-specific Mayo intervals shown (muscle mass drives the "
             "difference); Medscape lists a unisex 20-200 U/L band.",
        sources=(_MAYO_CK, _MEDSCAPE_LABS),
    ),
    # -- acute / metabolic ------------------------------------------------
    Analyte(
        id="lactate",
        name="Lactate",
        panel="Chemistry",
        us_unit="mmol/L",
        si_unit="mmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=0.5, high=2.2),),
        aliases=("lactic acid", "serum lactate", "lactate level"),
        note="US also reports mmol/L; from mg/dL x0.111. Venous band shown "
             "(AccessMedicine: arterial 0.3-1.3 mmol/L, venous 0.5-2.2).",
        sources=(_ACCESS_LAB, _LABPEDIA),
    ),
    Analyte(
        id="lipase",
        name="Lipase",
        panel="Chemistry",
        us_unit="U/L",
        si_unit="U/L",
        us_to_si=1.0,
        ref_us=(RefRange(high=160.0),),
        aliases=("serum lipase", "lipase level", "pancreatic lipase"),
        note="Reported worldwide in U/L; formal SI µkat/L = U/L x0.01667; "
             "Medscape and AccessMedicine both publish a one-sided <160 U/L "
             "cutoff (method-dependent).",
        sources=(_MEDSCAPE_LABS, _ACCESS_LAB),
    ),
    Analyte(
        id="amylase",
        name="Amylase",
        panel="Chemistry",
        us_unit="U/L",
        si_unit="U/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=27.0, high=130.0),),
        aliases=("serum amylase", "total amylase", "pancreatic amylase",
                 "amylase level"),
        note="Reported worldwide in U/L; formal SI µkat/L = U/L x0.01667. "
             "Method-dependent: AccessMedicine 27-130 U/L, Medscape 30-220 U/L.",
        sources=(_ACCESS_LAB, _MEDSCAPE_LABS),
    ),
    # -- cardiac biomarkers ------------------------------------------------
    Analyte(
        id="troponin_i",
        name="Troponin I (High-Sensitivity)",
        panel="Chemistry",
        us_unit="ng/L",
        si_unit="ng/L",
        us_to_si=1.0,
        aliases=("troponin i", "tni", "troponin-i", "hs-troponin i",
                 "hs tni", "high-sensitivity troponin i"),
        note="high-sensitivity assays report ng/L; legacy ng/mL; "
             "99th-percentile reference is assay-specific, so no single adult "
             "interval is stored (Medscape lists legacy cutoffs of <0.03 ng/mL "
             "for cTnI and sex-specific ng/L limits for hsTnT).",
        sources=(_MEDSCAPE_LABS, _LABPEDIA),
    ),
    Analyte(
        id="nt_probnp",
        name="NT-proBNP",
        panel="Chemistry",
        us_unit="pg/mL",
        si_unit="pg/mL",
        us_to_si=1.0,
        aliases=("nt-probnp", "ntprobnp", "n-terminal pro-bnp", "nt pro bnp",
                 "n-terminal probrain natriuretic peptide"),
        note="pg/mL = ng/L; interpretation is age/sex-dependent, no single "
             "adult range -- healthy-population studies show the 97.5th "
             "percentile rising several-fold with age and higher in women.",
        sources=(_JALM_NTPROBNP, _AHA_NTPROBNP),
    ),
    Analyte(
        id="bnp",
        name="BNP (B-Type Natriuretic Peptide)",
        panel="Chemistry",
        us_unit="pg/mL",
        si_unit="pg/mL",
        us_to_si=1.0,
        aliases=("b-type natriuretic peptide", "brain natriuretic peptide",
                 "bnp level"),
        note="pg/mL = ng/L; interpretation is age/sex-dependent, no single "
             "adult range -- both BNP and NT-proBNP reference limits rise with "
             "age and run higher in women, and intervals are assay-specific.",
        sources=(_QUEST_SI, _BNP_REVIEW),
    ),
    # -- renal (alternative filtration marker) ----------------------------
    Analyte(
        id="cystatin_c",
        name="Cystatin C",
        panel="Chemistry",
        us_unit="mg/L",
        si_unit="mg/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=0.55, high=1.15),),
        aliases=("cys c", "cystatin-c", "cysc", "cystatin c level"),
        note="Factor 1.0 (mg/L on both sides); published adult intervals are "
             "assay- and age-partitioned (DAKO PETIA 0.55-1.15 mg/L shown; "
             "Mayo partitions by age, e.g. 0.63-1.03 for younger adults).",
        sources=(_PMC_CYS, _QUEST_SI),
    ),
)
