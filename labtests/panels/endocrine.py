"""Endocrine panel: thyroid, glycemic, and sex-hormone analytes.

Units and conversion factors come from the Quest Diagnostics SI-units guide,
the AccessMedicine clinical laboratory reference-values table, and labpedia
(cited per analyte below). HbA1c is the panel's one formula-based conversion:
the IFCC Master Equation (mmol/mol = % x 10.93 - 23.5) implemented in
labtests.convert as the ``hba1c`` special. Typical adult ranges are drawn
from Mayo Clinic Laboratories, LabCorp, and Medscape reference tables; where
sources disagree the more current lab catalog is followed and the conflict is
noted on the analyte. Sex-hormone ranges are phase- and age-dependent; only
broad adult bands are stored. NOT DIAGNOSTIC: ranges vary by lab, method,
age, sex, and menstrual-cycle phase; this file supports unit conversion and
timeline visualization only.
"""

from labtests.model import Analyte, RefRange

_QUEST_SI = "https://www.questdiagnostics.com/content/dam/corporate/restricted/documents/test-center/si_units/si_units.pdf"
_ACCMED = "https://accessmedicine.mhmedical.com/content.aspx?bookId=1069&sectionId=60775149"
_LABPEDIA = "https://labpedia.net/units-conversion-factors-si-and-conventional-units-part-2/"
_MEDSCAPE_LABS = "https://emedicine.medscape.com/article/2172316-overview"
_MEDSCAPE_CORTISOL = "https://emedicine.medscape.com/article/2088826-overview"
_MAYO_RT3 = "https://www.mayocliniclabs.com/test-catalog/Overview/9405"
_MAYO_TPO = "https://www.mayocliniclabs.com/test-catalog/Overview/800146"
_MAYO_TGAB = "https://www.mayocliniclabs.com/test-catalog/Overview/84382"
_MAYO_FFTFT = "https://www.mayocliniclabs.com/test-catalog/Overview/75751"
_MAYO_IGF1S = "https://www.mayocliniclabs.com/test-catalog/Overview/623571"
_MAYO_AMH = "https://www.mayocliniclabs.com/test-catalog/Overview/608824"
_LABCORP_TSH = "https://www.labcorp.com/tests/004259/thyroid-stimulating-hormone-tsh"
_LABCORP_T3U = "https://www.labcorp.com/tests/001156/t3-uptake"
_MLABS_T3U = "https://mlabs.umich.edu/tests/t3-triiodothyronine-uptake"
_LABCORP_INSULIN = "https://www.labcorp.com/tests/004333/insulin"
_LABCORP_CPEPTIDE = "https://www.labcorp.com/tests/010108/c-peptide"
_IFCC_HBA1C = "http://ifcchba1c.org/GeneralInformation.aspx?I=8"
_CDC_A1C = "https://www.cdc.gov/diabetes/diabetes-testing/prediabetes-a1c-test.html"
_OSU_SHBG = "https://theohiostatelabs.testcatalog.org/show/YSHBG"
_MDL_DHEAS = "https://www.mdlab.com/endocrinology/forms/fact-sheets/631.pdf"
_MARSHFIELD_AMH = "https://qa.marshfieldlabs.org/sites/ltrm/Human/Pages/25136.aspx"
_ROCHE_IGF1 = "https://elabdoc-prod.roche.com/eLD/api/downloads/92703e65-f4f8-ef11-2d91-005056a71a5d?countryIsoCode=us"

ANALYTES = (
    Analyte(
        id="tsh",
        name="Thyroid-Stimulating Hormone (TSH)",
        panel="Endocrine",
        us_unit="µIU/mL",
        si_unit="mIU/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=0.45, high=4.5),),
        aliases=("thyroid stimulating hormone", "thyrotropin", "s-tsh"),
        note="µIU/mL and mIU/L are numerically identical (Quest SI guide lists "
             "factor 1.0). Range is LabCorp's adult (>10 y) interval 0.450-4.500 "
             "µIU/mL; AccessMedicine lists a broader 0.5-5.0 µIU/mL span.",
        sources=(_QUEST_SI, _LABCORP_TSH, _ACCMED),
    ),
    Analyte(
        id="free_t4",
        name="Free T4 (Free Thyroxine)",
        panel="Endocrine",
        us_unit="ng/dL",
        si_unit="pmol/L",
        us_to_si=12.87,
        ref_us=(RefRange(low=0.8, high=1.8),),
        aliases=("free t4", "ft4", "free thyroxine"),
        note="Factor 12.87 per the Quest SI guide and AccessMedicine. Range is "
             "the Medscape/ABIM adult band 0.8-1.8 ng/dL; AccessMedicine's older "
             "table lists 0.9-2.3 ng/dL, so assay-specific ranges differ.",
        sources=(_QUEST_SI, _MEDSCAPE_LABS, _ACCMED),
    ),
    Analyte(
        id="total_t4",
        name="Total T4 (Thyroxine)",
        panel="Endocrine",
        us_unit="µg/dL",
        si_unit="nmol/L",
        us_to_si=12.87,
        ref_us=(RefRange(low=4.0, high=12.0, sex="M"), RefRange(low=5.0, high=12.0, sex="F")),
        aliases=("total t4", "t4", "t4 total", "thyroxine"),
        note="Factor 12.87 (Quest SI guide, AccessMedicine; labpedia rounds to "
             "12.9). Sex-specific ranges per Medscape/Mosby; AccessMedicine lists "
             "5.5-12.5 µg/dL for any adult.",
        sources=(_QUEST_SI, _MEDSCAPE_LABS, _ACCMED),
    ),
    Analyte(
        id="t3_uptake",
        name="T-3 Uptake (Thyroid Hormone-Binding Ratio)",
        panel="Endocrine",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=22.0, high=39.0),),
        aliases=("t3u", "t-3 uptake", "t3 uptake", "t3u%", "thbr",
                 "thyroid hormone-binding ratio", "resin uptake"),
        note="Not a serum T3 level: this estimates unoccupied thyroxine-binding "
             "sites (an indirect TBG measure), reported as % in practice and as "
             "a fraction on the SI side (factor 0.01). Range spans the published "
             "adult intervals: LabCorp 24-39%, MLabs 22-37%, HealthLab 22-35%; "
             "22-39 covers the union and matches the practitioner form. The "
             "derived FTI (T-7) index is intentionally NOT part of this project.",
        sources=(_LABCORP_T3U, _MLABS_T3U),
    ),
    Analyte(
        id="free_t3",
        name="Free T3 (Free Triiodothyronine)",
        panel="Endocrine",
        us_unit="pg/dL",
        si_unit="pmol/L",
        us_to_si=0.01536,
        ref_us=(RefRange(low=230.0, high=420.0),),
        aliases=("free t3", "ft3", "t3", "free triiodothyronine"),
        note="Exact MW-based factor 0.01536 (Mayo's RT3 page documents the same "
             "T3-family factor; Quest's table rounds to 0.0154). Range 230-420 "
             "pg/dL equals the Medscape/ABIM 2.3-4.2 pg/mL band (x100).",
        sources=(_QUEST_SI, _MAYO_RT3, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="total_t3",
        name="Total T3 (Triiodothyronine)",
        panel="Endocrine",
        us_unit="ng/dL",
        si_unit="nmol/L",
        us_to_si=0.01536,
        ref_us=(RefRange(low=80.0, high=180.0),),
        aliases=("total t3", "t3 total", "tt3", "triiodothyronine"),
        note="Exact MW-based factor 0.01536 (Quest's table rounds to 0.0154). "
             "Range 80-180 ng/dL per Medscape/Mosby; AccessMedicine lists "
             "70-200 ng/dL.",
        sources=(_QUEST_SI, _MEDSCAPE_LABS, _ACCMED),
    ),
    Analyte(
        id="reverse_t3",
        name="Reverse T3 (Reverse Triiodothyronine)",
        panel="Endocrine",
        us_unit="ng/dL",
        si_unit="nmol/L",
        us_to_si=0.0154,
        ref_us=(RefRange(low=10.0, high=24.0),),
        aliases=("reverse t3", "rt3", "reverse triiodothyronine"),
        note="Quest's SI guide pairs rT3 ng/dL with nmol/L at x0.0154 (Mayo's "
             "RT3 page publishes the exact 0.01536); the SI unit is nmol/L, not "
             "pmol/L -- ng/dL x0.0154 yields nmol/L (a pmol/L pairing would be "
             "x15.36). Range 10-24 ng/dL is Mayo's adult RT3 interval.",
        sources=(_QUEST_SI, _MAYO_RT3),
    ),
    Analyte(
        id="tpo_antibodies",
        name="Thyroid Peroxidase Antibodies (Anti-TPO)",
        panel="Endocrine",
        us_unit="IU/mL",
        si_unit="kIU/L",
        us_to_si=1.0,
        ref_us=(RefRange(high=9.0),),
        aliases=("anti-tpo", "thyroid peroxidase antibody", "tpo ab",
                 "thyroid microsomal antibody"),
        note="IU/mL and kIU/L are numerically identical (Quest SI guide). The "
             "cutoff is assay-dependent: Mayo's chemiluminometric assay uses "
             "<9.0 IU/mL (all ages); other kits use different cutoffs, so "
             "compare serial results from the same lab only.",
        sources=(_QUEST_SI, _MAYO_TPO),
    ),
    Analyte(
        id="thyroglobulin_antibodies",
        name="Thyroglobulin Antibody (Anti-Tg)",
        panel="Endocrine",
        us_unit="IU/mL",
        si_unit="kIU/L",
        us_to_si=1.0,
        ref_us=(RefRange(high=4.0),),
        aliases=("anti-thyroglobulin", "thyroglobulin antibody", "tg antibody",
                 "tgab"),
        note="IU/mL and kIU/L are numerically identical (Quest SI guide). "
             "Cutoff is method-dependent: Mayo's immunoenzymatic assay uses "
             "<4.0 IU/mL; other assays report <1.8 or <20 IU/mL, so the number "
             "cannot be compared across labs.",
        sources=(_QUEST_SI, _MAYO_TGAB),
    ),
    Analyte(
        id="hba1c",
        name="Hemoglobin A1c (HbA1c)",
        panel="Endocrine",
        us_unit="%",
        si_unit="mmol/mol",
        special="hba1c",
        ref_us=(RefRange(low=4.0, high=5.6),),
        aliases=("a1c", "hemoglobin a1c", "glycated hemoglobin",
                 "glycohemoglobin", "hb a1c"),
        note="Conversion is formula-based, not a factor: the IFCC Master "
             "Equation mmol/mol = %x10.93 - 23.5 (IFCC network for "
             "standardization of HbA1c; implemented as the 'hba1c' special in "
             "convert.py, so the us_to_si factor is unused). Typical "
             "nondiabetic span 4.0-5.6% (AccessMedicine; CDC calls <5.7% "
             "normal).",
        sources=(_IFCC_HBA1C, _ACCMED, _CDC_A1C),
    ),
    Analyte(
        id="fasting_insulin",
        name="Fasting Insulin",
        panel="Endocrine",
        us_unit="µIU/mL",
        si_unit="pmol/L",
        us_to_si=6.945,
        ref_us=(RefRange(low=2.6, high=24.9),),
        aliases=("insulin", "fasting insulin", "serum insulin",
                 "immunoreactive insulin", "insulin fasting"),
        note="The factor is assay-standard dependent: AccessMedicine and "
             "labpedia list the MW-based µIU/mL x6.945 = pmol/L (used here), "
             "Quest's SI guide uses 7.175, and WHO-standard tables give ~6.0. "
             "Range is LabCorp's fasting interval 2.6-24.9 µIU/mL (Roche ECLIA); "
             "AccessMedicine lists 5-20 µU/mL.",
        sources=(_ACCMED, _QUEST_SI, _LABPEDIA, _LABCORP_INSULIN),
    ),
    Analyte(
        id="c_peptide",
        name="C-Peptide (Connecting Peptide)",
        panel="Endocrine",
        us_unit="ng/mL",
        si_unit="nmol/L",
        us_to_si=0.331,
        ref_us=(RefRange(low=1.1, high=4.4),),
        aliases=("c-peptide", "c peptide", "connecting peptide", "cpeptide"),
        note="Factor 0.331 ng/mL = nmol/L is the Endocrine Society convention "
             "(MW 3020 Da); NIDDK 'Diabetes in America' tables round to 0.333. "
             "Range 1.1-4.4 ng/mL applies to fasting patients "
             "(LabCorp 010108; Mayo CPR lists the same fasting interval).",
        sources=(_QUEST_SI, _ACCMED, _LABCORP_CPEPTIDE),
    ),
    Analyte(
        id="testosterone_total",
        name="Testosterone, Total",
        panel="Endocrine",
        us_unit="ng/dL",
        si_unit="nmol/L",
        us_to_si=0.0347,
        ref_us=(RefRange(low=250.0, high=1100.0, sex="M"),
                RefRange(low=2.0, high=45.0, sex="F")),
        aliases=("total testosterone", "testosterone", "testosterone total"),
        note="Factor 0.0347 (Quest SI guide, AccessMedicine). Ranges are the "
             "Mayo/Quest Nichols MS assay (>=18 y): 250-1100 (M) / 2-45 (F) "
             "ng/dL; Medscape/Mosby lists 291-1100 (M) / 18-54 (F), so "
             "method-specific ranges differ.",
        sources=(_QUEST_SI, _MAYO_FFTFT, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="testosterone_free",
        name="Testosterone, Free",
        panel="Endocrine",
        us_unit="pg/mL",
        si_unit="pmol/L",
        us_to_si=3.47,
        ref_us=(RefRange(low=35.0, high=155.0, sex="M"),
                RefRange(low=0.1, high=6.4, sex="F")),
        aliases=("free testosterone", "testosterone free", "free t",
                 "free testosterone direct"),
        note="Factor 3.47 per the Quest SI guide. Ranges are the Mayo/Quest "
             "Nichols equilibrium-dialysis assay (18-69 y): 35-155 (M) / "
             "0.1-6.4 (F) pg/mL; direct-analog assay ranges are higher and not "
             "interchangeable.",
        sources=(_QUEST_SI, _MAYO_FFTFT),
    ),
    Analyte(
        id="shbg",
        name="Sex Hormone-Binding Globulin (SHBG)",
        panel="Endocrine",
        us_unit="nmol/L",
        si_unit="nmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=10.0, high=57.0, sex="M"),
                RefRange(low=18.0, high=144.0, sex="F")),
        aliases=("sex hormone binding globulin", "sex hormone-binding globulin",
                 "tebg"),
        note="Same unit on both sides, factor 1.0 (Quest SI guide). Ranges are "
             "Mayo's adult SHBG1 intervals (10-57 M / 18-144 F nmol/L) as "
             "published in the Mayo-powered test catalog.",
        sources=(_QUEST_SI, _OSU_SHBG),
    ),
    Analyte(
        id="estradiol",
        name="Estradiol (E2)",
        panel="Endocrine",
        us_unit="pg/mL",
        si_unit="pmol/L",
        us_to_si=3.671,
        ref_us=(RefRange(low=10.0, high=50.0, sex="M"),
                RefRange(low=20.0, high=450.0, sex="F")),
        aliases=("e2", "17-beta estradiol", "serum estradiol", "estradiol level"),
        note="Factor 3.671 (labpedia; Quest rounds to 3.67). Female values are "
             "phase-dependent: follicular 20-350, midcycle peak 150-750, luteal "
             "30-450 pg/mL (AccessMedicine/Medscape); the broad 20-450 band "
             "spans follicular and luteal phases, and postmenopausal values run "
             "<=20 pg/mL.",
        sources=(_QUEST_SI, _LABPEDIA, _ACCMED, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="progesterone",
        name="Progesterone",
        panel="Endocrine",
        us_unit="ng/mL",
        si_unit="nmol/L",
        us_to_si=3.18,
        ref_us=(RefRange(low=0.13, high=0.97, sex="M"),
                RefRange(low=2.0, high=25.0, sex="F")),
        aliases=("p4", "serum progesterone", "progesterone level"),
        note="Factor 3.18 (Quest SI guide, AccessMedicine). Female values are "
             "phase-dependent: follicular 0.1-0.7 vs midluteal 2.0-25.0 ng/mL "
             "(AccessMedicine; the female band stored is luteal); postmenopausal "
             "values run <0.4 ng/mL.",
        sources=(_QUEST_SI, _ACCMED, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="lh",
        name="Luteinizing Hormone (LH)",
        panel="Endocrine",
        us_unit="mIU/mL",
        si_unit="IU/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=2.0, high=12.0, sex="M"),
                RefRange(low=2.0, high=15.0, sex="F")),
        aliases=("luteinizing hormone", "lutropin", "luteinising hormone"),
        note="mIU/mL and IU/L are numerically identical (Quest SI guide). "
             "Female values are phase-dependent: follicular 2.0-15.0, ovulatory "
             "peak 22-105, luteal 0.6-19, postmenopausal 16-64 mIU/mL "
             "(AccessMedicine; the female band stored is follicular).",
        sources=(_QUEST_SI, _ACCMED),
    ),
    Analyte(
        id="fsh",
        name="Follicle-Stimulating Hormone (FSH)",
        panel="Endocrine",
        us_unit="mIU/mL",
        si_unit="IU/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=1.42, high=15.4, sex="M"),
                RefRange(low=1.37, high=9.9, sex="F")),
        aliases=("follicle stimulating hormone", "follicle-stimulating hormone",
                 "follitropin"),
        note="mIU/mL and IU/L are numerically identical (Quest SI guide). "
             "Female values are phase-dependent: follicular 1.37-9.9, ovulatory "
             "6.17-17.2, luteal 1.09-9.2, postmenopausal 19.3-100.6 mIU/mL "
             "(AccessMedicine; the female band stored is follicular).",
        sources=(_QUEST_SI, _ACCMED, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="prolactin",
        name="Prolactin",
        panel="Endocrine",
        us_unit="ng/mL",
        si_unit="µg/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=3.0, high=13.0, sex="M"),
                RefRange(low=3.0, high=27.0, sex="F")),
        aliases=("prl", "serum prolactin", "prolactin level"),
        note="Mass conversion ng/mL x1.0 = µg/L (AccessMedicine). Quest also "
             "lists a molar form (ng/mL x0.04348 = nmol/L); mIU/L reporting is "
             "assay-dependent (the µg-to-mIU relation varies by WHO standard), "
             "so mass units are used here. Ranges per Medscape/Mosby "
             "(nonpregnant adults); AccessMedicine lists 1-25 ng/mL.",
        sources=(_ACCMED, _QUEST_SI, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="dheas",
        name="DHEA Sulfate (DHEA-S)",
        panel="Endocrine",
        us_unit="µg/dL",
        si_unit="µmol/L",
        us_to_si=0.0271,
        ref_us=(RefRange(low=80.0, high=560.0, sex="M"),
                RefRange(low=35.0, high=430.0, sex="F")),
        aliases=("dhea sulfate", "dhea-s", "dehydroepiandrosterone sulfate"),
        note="Factor 0.0271 (Quest SI guide; AccessMedicine rounds to 0.027). "
             "Ranges (80-560 M / 35-430 F µg/dL) span healthy adults of all "
             "ages and drift down with age, so age-specific ranges (e.g. "
             "MedlinePlus bands) are preferred when comparing over time.",
        sources=(_QUEST_SI, _MDL_DHEAS, _ACCMED),
    ),
    Analyte(
        id="cortisol_am",
        name="Cortisol (Morning, 8 AM)",
        panel="Endocrine",
        us_unit="µg/dL",
        si_unit="nmol/L",
        us_to_si=27.59,
        ref_us=(RefRange(low=5.0, high=23.0),),
        aliases=("cortisol", "am cortisol", "cortisol am", "8 am cortisol",
                 "serum cortisol"),
        note="Factor 27.59 (labpedia; Quest/AccessMedicine round to 27.6). "
             "Strongly diurnal: the band shown is for 8 AM draws (5-23 µg/dL, "
             "Medscape; 4 PM values run 3-13 µg/dL), so only same-time-of-day "
             "results are comparable on a timeline. Assay-dependent (LC-MS/MS "
             "upper limits are lower).",
        sources=(_QUEST_SI, _LABPEDIA, _MEDSCAPE_CORTISOL),
    ),
    Analyte(
        id="igf_1",
        name="Insulin-Like Growth Factor 1 (IGF-1)",
        panel="Endocrine",
        us_unit="ng/mL",
        si_unit="nmol/L",
        us_to_si=0.1307,
        ref_us=(RefRange(low=130.0, high=450.0),),
        aliases=("igf1", "insulin-like growth factor 1", "somatomedin c",
                 "somatomedin-c"),
        note="MW 7649 Da, so nmol/L = ng/mL x0.1307 (Roche Elecsys lists 0.131; "
             "some tables round to 0.130). Quest and AccessMedicine instead use "
             "a mass conversion (ng/mL x1.0 = µg/L). Ranges are strongly age- "
             "and sex-dependent: Mayo IGF1S runs ~115-355 ng/mL at 21-25 y down "
             "to ~54-194 at 56-60 y; the broad adult band stored is "
             "AccessMedicine's 130-450 ng/mL.",
        sources=(_ROCHE_IGF1, _MAYO_IGF1S, _ACCMED, _QUEST_SI),
    ),
    Analyte(
        id="amh",
        name="Anti-Müllerian Hormone (AMH)",
        panel="Endocrine",
        us_unit="ng/mL",
        si_unit="pmol/L",
        us_to_si=7.14,
        ref_us=(RefRange(low=0.9, high=9.5, sex="F"),
                RefRange(high=13.0, sex="M")),
        aliases=("anti-mullerian hormone", "antimullerian hormone",
                 "mullerian inhibiting substance", "mullerian inhibiting factor"),
        note="Quest's SI guide lists ng/mL x7.1429 = pmol/L (stored rounded to "
             "7.14; consistent with MW ~140 kDa). Strongly age-dependent in "
             "females: Mayo's AMH1 bands run 1.2-12 ng/mL at 20-24 y down to "
             "<0.03 after menopause; the female band stored is the Marshfield/"
             "Mayo reproductive-age interval 0.9-9.5 ng/mL (13-45 y). Mayo lists "
             "<13 ng/mL for males >12 y.",
        sources=(_QUEST_SI, _MAYO_AMH, _MARSHFIELD_AMH),
    ),
)
