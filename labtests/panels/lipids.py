"""Lipids panel: classic lipid panel plus advanced cardiovascular markers.

Units and conversion factors come from the Quest Diagnostics SI-units guide and
the NCBI/ADLM advanced-lipoprotein references cited below. Typical ranges are
one-sided where national guidance publishes a single cutoff (e.g. LDL < 100
optimal). NOT DIAGNOSTIC: ranges vary by lab, method, age, and sex.
"""

from labtests.model import Analyte, RefRange

_QUEST_SI = "https://www.questdiagnostics.com/content/dam/corporate/restricted/documents/test-center/si_units/si_units.pdf"
_NCB_LIPO = "https://www.ncbi.nlm.nih.gov/sites/books/NBK355893/"
_MAYO_APOAB = "https://www.mayocliniclabs.com/test-catalog/Overview/607593"
_QUEST_CARDIOIQ = "https://www.questdiagnostics.com/content/dam/legacy/magnolia/documents/cardio/md03-cardioiq-report-annotation/MD03-CardioIQ-Report-Annotation.pdf"
_ADLM = "https://academic.oup.com/jalm/article/9/5/1040/7717178"

ANALYTES = (
    Analyte(
        id="total_cholesterol",
        name="Total Cholesterol",
        panel="Lipids",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.02586,
        ref_us=(RefRange(high=200.0),),
        aliases=("tc", "cholesterol", "chol", "total chol", "total-cholesterol"),
        note="One-sided band: 'desirable' cutoff is <200 mg/dL.",
        sources=(_QUEST_SI, _NCB_LIPO),
    ),
    Analyte(
        id="ldl_c",
        name="LDL Cholesterol",
        panel="Lipids",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.02586,
        ref_us=(RefRange(high=100.0),),
        aliases=("ldl", "ldl cholesterol", "ldl-c", "ldlc"),
        note="One-sided band: 'optimal' cutoff is <100 mg/dL.",
        sources=(_QUEST_SI, _NCB_LIPO),
    ),
    Analyte(
        id="hdl_c",
        name="HDL Cholesterol",
        panel="Lipids",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.02586,
        ref_us=(RefRange(low=40.0, sex="M"), RefRange(low=50.0, sex="F")),
        aliases=("hdl", "hdl cholesterol", "hdl-c", "hdlc"),
        note="Sex-specific one-sided bands: low is <40 (M) / <50 (F) mg/dL.",
        sources=(_QUEST_SI, _NCB_LIPO),
    ),
    Analyte(
        id="triglycerides",
        name="Triglycerides",
        panel="Lipids",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.01129,
        ref_us=(RefRange(high=150.0),),
        aliases=("tg", "trig", "trigs", "triglyceride"),
        note="One-sided band: 'normal' cutoff is <150 mg/dL.",
        sources=(_QUEST_SI, _NCB_LIPO),
    ),
    Analyte(
        id="vldl_c",
        name="VLDL Cholesterol",
        panel="Lipids",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.02586,
        aliases=("vldl", "vldl cholesterol", "vldl-c"),
        note="Often estimated by the lab as triglycerides/5; no universal range.",
        sources=(_QUEST_SI,),
    ),
    Analyte(
        id="non_hdl_c",
        name="Non-HDL Cholesterol",
        panel="Lipids",
        us_unit="mg/dL",
        si_unit="mmol/L",
        us_to_si=0.02586,
        ref_us=(RefRange(high=130.0),),
        aliases=("non-hdl", "nonhdl", "non hdl", "non-hdl-c"),
        note="Calculated as total cholesterol minus HDL; goal <130 mg/dL.",
        sources=(_NCB_LIPO,),
    ),
    Analyte(
        id="chol_hdl_ratio",
        name="Total Cholesterol / HDL Ratio",
        panel="Lipids",
        us_unit="ratio",
        si_unit="ratio",
        aliases=("tc/hdl", "chol/hdl", "cholesterol hdl ratio", "c/h ratio"),
        note="Unitless ratio; commonly cited desirable <5.0.",
        sources=(_NCB_LIPO,),
    ),
    Analyte(
        id="apo_b",
        name="Apolipoprotein B",
        panel="Lipids",
        us_unit="mg/dL",
        si_unit="g/L",
        us_to_si=0.01,
        ref_us=(RefRange(high=90.0),),
        aliases=("apob", "apo b", "apolipoprotein b"),
        note="Mayo adult 'desirable' <90 mg/dL; Quest flags >=120 mg/dL high.",
        sources=(_MAYO_APOAB, _QUEST_CARDIOIQ, _QUEST_SI),
    ),
    Analyte(
        id="apo_a1",
        name="Apolipoprotein A-1",
        panel="Lipids",
        us_unit="mg/dL",
        si_unit="g/L",
        us_to_si=0.01,
        ref_us=(RefRange(low=120.0, sex="M"), RefRange(low=140.0, sex="F")),
        aliases=("apoa1", "apo a1", "apolipoprotein a1", "apolipoprotein a-1"),
        note="Mayo adult acceptable: >120 mg/dL (M) / >140 mg/dL (F).",
        sources=(_MAYO_APOAB, _QUEST_CARDIOIQ),
    ),
    Analyte(
        id="apo_b_apo_a1_ratio",
        name="Apo B / Apo A-1 Ratio",
        panel="Lipids",
        us_unit="ratio",
        si_unit="ratio",
        ref_us=(RefRange(high=0.9, sex="M"), RefRange(high=0.8, sex="F")),
        aliases=("apob/apoa1", "apo b/a1", "b/a1 ratio", "apob ratio"),
        note="Mayo 'higher risk' above 0.9 (M) / 0.8 (F).",
        sources=(_MAYO_APOAB,),
    ),
    Analyte(
        id="lpa",
        name="Lipoprotein (a)",
        panel="Lipids",
        us_unit="nmol/L",
        si_unit="nmol/L",
        ref_us=(RefRange(high=75.0),),
        aliases=("lp(a)", "lpa", "lipoprotein a", "lipoprotein(a)", "lpa mass"),
        note="Prefer isoform-independent molar assays (nmol/L). Mass assays "
        "(mg/dL) cannot be converted reliably; ~30 mg/dL approximates "
        "75 nmol/L but is assay-dependent.",
        sources=(_ADLM, _NCB_LIPO, _QUEST_CARDIOIQ),
    ),
)
