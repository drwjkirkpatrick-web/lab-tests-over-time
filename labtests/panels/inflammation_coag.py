"""Inflammation & Coagulation panel: acute-phase markers, autoantibody
serologies, and coagulation timing tests.

Units and conversion factors follow the AccessMedicine clinical-laboratory
conversion table and the Medscape, Mayo Clinic Labs, Quest, and ARUP pages
cited per analyte below. Where sources conflict (e.g. CRP <10 mg/L per
Medscape vs <5.0 mg/L at Mayo, PTT intervals spanning 25-40 s), both values
are recorded in the analyte's note. Titer (ANA) and ratio (INR) results carry
no US-to-SI conversion, and analytes with no consensus adult interval ship
without a reference range (explained in their note).

NOT DIAGNOSTIC: this panel is a unit-conversion and timeline visualization
aid. All values are typical adult ranges that vary by lab, method, age, and
sex -- they are not health judgments about any individual. Interpret any
result with a clinician.
"""

from labtests.model import Analyte, RefRange

# -- shared sources ------------------------------------------------------
_ACCESSMED = "https://accessmedicine.mhmedical.com/content.aspx?bookId=1069&sectionId=60775149"
_JAMA_SI = "https://pmc.ncbi.nlm.nih.gov/articles/pmid/22453563/table/T1/"

# -- CRP / hs-CRP --------------------------------------------------------
_MEDSCAPE_CRP = "https://emedicine.medscape.com/article/2086909-overview"
_MEDSCAPE_HSCRP = "https://emedicine.medscape.com/article/2094831-overview"
_MAYO_CRP = "https://www.mayocliniclabs.com/test-catalog/Overview/800164"
_MAYO_HSCRP = "https://www.mayocliniclabs.com/test-catalog/Overview/606909"
_AHA_CDC = "https://www.ahajournals.org/doi/10.1161/01.cir.0000148980.87579.5e"

# -- ESR / homocysteine --------------------------------------------------
_MEDSCAPE_ESR = "https://emedicine.medscape.com/article/2085201-overview"
_STATPEARLS_ESR = "https://www.ncbi.nlm.nih.gov/books/NBK557485/"
_STATPEARLS_HCY = "https://www.ncbi.nlm.nih.gov/books/NBK554408/"
_HEALTHLINK_HCY = "https://www.healthlinkbc.ca/healthwise/homocysteine-0"

# -- autoantibodies ------------------------------------------------------
_QUEST_ANA = "https://www.questdiagnostics.com/content/dam/corporate/unrestricted/documents/ANAlyzeR-ANA-Test-Summary.pdf"
_ARUP_ANA = "https://www.aruplab.com/files/resources/testing/ANA_Test%20Highlight_%2010-2017_v2.pdf"
_MAYO_RF = "https://www.mayocliniclabs.com/test-catalog/Overview/800069"
_MEDSCAPE_RF = "https://emedicine.medscape.com/article/2087091-overview"
_MEDSCAPE_CCPU = "https://emedicine.medscape.com/article/2094136-overview"
_QUEST_CCPU = "https://testdirectory.questdiagnostics.com/test/test-detail/11173/cyclic-citrullinated-peptide-ccp-antibody-igg?cc=MASTER"

# -- Lp-PLA2 -------------------------------------------------------------
_CCF_PLAA2 = "https://clevelandcliniclabs.com/march-2025-test-changes-to-oxidized-low-density-lipoprotein-lipoprotein-associated-phospholipase-a2-activity/"
_ARUP_PLA2 = "https://ltd.aruplab.com/Tests/Pub/3002266"
_EFSA_PLA2 = "https://efsa.onlinelibrary.wiley.com/doi/10.1155/2022/3328574"

# -- coagulation ---------------------------------------------------------
_MEDSCAPE_FIB = "https://emedicine.medscape.com/article/2085501-overview"
_STATPEARLS_FIB = "https://www.ncbi.nlm.nih.gov/books/NBK537184/"
_MEDSCAPE_DDIM = "https://emedicine.medscape.com/article/2085111-overview"
_QUEST_DDIM = "https://www.questdiagnostics.com/healthcare-professionals/clinical-education-center/faq/faq149"
_JALM_DDIM = "https://academic.oup.com/jalm/article/3/5/756/5603126"
_MEDSCAPE_PT = "https://emedicine.medscape.com/article/2086058-overview"
_STATPEARLS_INR = "https://www.ncbi.nlm.nih.gov/books/NBK507707/"
_MEDSCAPE_PTT = "https://emedicine.medscape.com/article/2085837-overview"
_STATPEARLS_PTT = "https://www.ncbi.nlm.nih.gov/books/NBK507772/"

ANALYTES = (
    Analyte(
        id="crp",
        name="C-Reactive Protein",
        panel="Inflammation & Coagulation",
        us_unit="mg/L",
        si_unit="mg/L",
        us_to_si=1.0,
        ref_us=(RefRange(high=10.0),),
        aliases=("c-reactive protein", "c reactive protein", "crp level", "crp serum"),
        note="Reported worldwide in mg/L; the formal SI unit is nmol/L "
             "(mg/L x 9.524), which virtually no lab reports. Medscape lists "
             "a typical adult cutoff of <10 mg/L (equivalent to <1.0 mg/dL); "
             "Mayo Clinic Labs lists <5.0 mg/L -- cutoffs are lab-specific.",
        sources=(_MEDSCAPE_CRP, _MAYO_CRP, _JAMA_SI),
    ),
    Analyte(
        id="hs_crp",
        name="High-Sensitivity C-Reactive Protein",
        panel="Inflammation & Coagulation",
        us_unit="mg/L",
        si_unit="mg/L",
        us_to_si=1.0,
        ref_us=(RefRange(high=2.0),),
        aliases=("hs-crp", "hscrp", "hs crp", "high-sensitivity c-reactive protein",
                 "high sensitivity crp", "cardio crp", "ultra-sensitive crp"),
        note="Same molecule and units as CRP (formal SI nmol/L = mg/L x "
             "9.524); hs assays differ only in sensitivity at low "
             "concentrations. Mayo adult (>=18 y) reference value is <2.0 "
             "mg/L. AHA/CDC published population tertiles (<1 low, 1-3 "
             "intermediate, >3 mg/L high) as risk strata, not a health "
             "reference interval. Two readings ~2 weeks apart (use the "
             "lower) are recommended to establish a baseline value.",
        sources=(_MAYO_HSCRP, _MEDSCAPE_HSCRP, _AHA_CDC),
    ),
    Analyte(
        id="esr",
        name="Erythrocyte Sedimentation Rate",
        panel="Inflammation & Coagulation",
        us_unit="mm/h",
        si_unit="mm/h",
        us_to_si=1.0,
        ref_us=(RefRange(high=15.0, sex="M"), RefRange(high=20.0, sex="F")),
        aliases=("sed rate", "sedimentation rate", "esr westergren", "westergren"),
        note="Westergren method; mm/h is used in both US and SI reporting. "
             "Medscape typical adults: M <=15, F <=20 mm/h; limits rise with "
             "age (e.g. F >50 y <=30), and AccessMedicine lists a unisex "
             "0-20 mm/h. Method matters: Wintrobe ranges differ.",
        sources=(_MEDSCAPE_ESR, _STATPEARLS_ESR, _ACCESSMED),
    ),
    Analyte(
        id="homocysteine",
        name="Homocysteine",
        panel="Inflammation & Coagulation",
        us_unit="µmol/L",
        si_unit="µmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=5.0, high=15.0),),
        aliases=("total homocysteine", "plasma homocysteine", "thcy", "homocysteine level"),
        note="US and SI reports both use µmol/L (factor 1.0). Typical "
             "intervals differ by source: StatPearls 5-15 µmol/L, "
             "AccessMedicine 4-12 µmol/L, HealthLink BC 4-17 µmol/L -- the "
             "interval depends on fasting state, age, and renal function, so "
             "the performing lab's range governs. A few US labs report "
             "mg/L (mg/L = µmol/L x 0.135).",
        sources=(_STATPEARLS_HCY, _ACCESSMED, _HEALTHLINK_HCY),
    ),
    Analyte(
        id="ana_titer",
        name="Antinuclear Antibody Titer",
        panel="Inflammation & Coagulation",
        us_unit="titer",
        si_unit="titer",
        us_to_si=1.0,
        aliases=("ana", "antinuclear antibody", "ana ifa", "fana",
                 "antinuclear antibody titer", "ana screen"),
        note="Reported as a titer (e.g. 1:80); positivity thresholds are "
             "lab/method dependent: Quest flags >=1:40 with low-positive "
             "1:40-1:80, while ARUP and Mayo use a 1:80 HEp-2 IFA screening "
             "dilution, and ELISA/bead assays report indexes (AI/AU) rather "
             "than titers. No US-to-SI conversion applies and no consensus "
             "adult interval exists, so no reference range is recorded.",
        sources=(_QUEST_ANA, _ARUP_ANA),
    ),
    Analyte(
        id="rheumatoid_factor",
        name="Rheumatoid Factor",
        panel="Inflammation & Coagulation",
        us_unit="IU/mL",
        si_unit="IU/mL",
        us_to_si=1.0,
        ref_us=(RefRange(high=15.0),),
        aliases=("rf", "rf igm", "rheumatoid factor igm", "rf titer",
                 "rheumatoid factor level"),
        note="IU/mL (WHO-standardized) is used in both US and SI reports; "
             "some labs report kIU/L (numerically equal to IU/mL) or U/mL. "
             "Typical adult cutoffs span <14 IU/mL (Quest panels) to <15 "
             "IU/mL (Mayo); Medscape cites <60 U/mL for older nephelometric "
             "methods -- cutoffs are assay-specific.",
        sources=(_MAYO_RF, _MEDSCAPE_RF),
    ),
    Analyte(
        id="anti_ccp",
        name="Anti-Cyclic Citrullinated Peptide Antibody",
        panel="Inflammation & Coagulation",
        us_unit="U/mL",
        si_unit="U/mL",
        us_to_si=1.0,
        ref_us=(RefRange(high=20.0),),
        aliases=("anti-ccp", "ccp", "ccp antibody", "ccp igg",
                 "anti-citrullinated peptide antibody", "acpa"),
        note="Reported as U/mL, EU/mL, or IU/mL depending on the lab -- "
             "labels vary for the same assay family and carry no US-to-SI "
             "conversion. Quest/Medscape negative cutoff is <20 U with "
             "lab-defined positive bands (20-39 weak, 40-59 moderate, >59 "
             "strong); cutoffs are assay-specific.",
        sources=(_MEDSCAPE_CCPU, _QUEST_CCPU),
    ),
    Analyte(
        id="lp_pla2",
        name="Lipoprotein-Associated Phospholipase A2",
        panel="Inflammation & Coagulation",
        us_unit="ng/mL",
        si_unit="µg/L",
        us_to_si=1.0,
        aliases=("lp-pla2", "lppla2", "lippa2", "plac",
                 "lipoprotein-associated phospholipase a2", "paf-acetylhydrolase"),
        note="Two non-interconvertible assay families: mass (ng/mL ELISA; "
             "ng/mL = µg/L SI, factor 1.0) and activity (nmol/min/mL; ARUP "
             "labels it U/mL where 1 U/mL = 1 nmol/min/mL). Intervals are "
             "assay-, sex-, and age-specific (mass <200 ng/mL per the PLAC "
             "ELISA literature; activity <=123 to <225 nmol/min/mL "
             "depending on lab), so no consensus adult range is recorded "
             "here. Confirm the assay and unit before comparing across labs.",
        sources=(_ARUP_PLA2, _CCF_PLAA2, _EFSA_PLA2),
    ),
    Analyte(
        id="fibrinogen",
        name="Fibrinogen",
        panel="Inflammation & Coagulation",
        us_unit="mg/dL",
        si_unit="g/L",
        us_to_si=0.01,
        ref_us=(RefRange(low=200.0, high=400.0),),
        aliases=("factor i", "plasma fibrinogen", "fibrinogen activity", "clauss fibrinogen"),
        note="mg/dL x 0.01 = g/L (AccessMedicine conversion table). "
             "Medscape and StatPearls list typical adults 200-400 mg/dL "
             "(2-4 g/L); AccessMedicine lists 150-400 mg/dL (1.5-4.0 g/L). "
             "Clauss activity and immunologic antigen assays give slightly "
             "different results -- check which method your lab reports.",
        sources=(_MEDSCAPE_FIB, _STATPEARLS_FIB, _ACCESSMED),
    ),
    Analyte(
        id="d_dimer",
        name="D-Dimer",
        panel="Inflammation & Coagulation",
        us_unit="µg/mL",
        si_unit="µg/L",
        us_to_si=1000.0,
        ref_us=(RefRange(high=0.5),),
        aliases=("d dimer", "ddimer", "ddim", "d-dimer quantitative", "d-dimer feu"),
        note="STRONG CAVEAT: FEU (fibrinogen-equivalent units) vs DDU "
             "(D-dimer units) assays are NOT interchangeable -- confirm "
             "your lab's reporting basis before comparing values or cutoffs "
             "(FEU results are ~2x DDU for the same sample, and lab-medicine "
             "guidance discourages converting between them). Typical "
             "exclusion threshold 0.50 µg/mL FEU (=500 µg/L FEU) in adults; "
             "µg/mL and mg/L are numerically identical. This is a per-assay "
             "clinical decision value, not a health reference interval; "
             "age-adjusted cutoffs (age x 10 µg/L FEU) are also published.",
        sources=(_MEDSCAPE_DDIM, _QUEST_DDIM, _JALM_DDIM),
    ),
    Analyte(
        id="pt",
        name="Prothrombin Time",
        panel="Inflammation & Coagulation",
        us_unit="sec",
        si_unit="sec",
        us_to_si=1.0,
        ref_us=(RefRange(low=10.0, high=13.0),),
        aliases=("protime", "pro-time", "prothrombin", "pt seconds"),
        note="Seconds in both US and SI reporting. Highly dependent on the "
             "lab's thromboplastin reagent (ISI): AccessMedicine lists "
             "10-13 s, Medscape 11.0-12.5 s. Each lab establishes its own "
             "interval. PT is the raw clotting time; INR is the "
             "reagent-standardized ratio used for anticoagulation "
             "monitoring.",
        sources=(_MEDSCAPE_PT, _ACCESSMED, _STATPEARLS_INR),
    ),
    Analyte(
        id="inr",
        name="International Normalized Ratio",
        panel="Inflammation & Coagulation",
        us_unit="ratio",
        si_unit="ratio",
        us_to_si=1.0,
        aliases=("international normalized ratio", "international normalised ratio",
                 "inr ratio"),
        note="Dimensionless ratio computed from PT (INR = (patient PT / mean "
             "normal PT)^ISI), so no US-to-SI conversion applies. ~0.8-1.1 "
             "is cited for adults not on anticoagulants (Medscape) but no "
             "universal interval exists, so none is recorded. Therapeutic "
             "targets are clinical decisions made with a clinician.",
        sources=(_MEDSCAPE_PT, _STATPEARLS_INR),
    ),
    Analyte(
        id="ptt",
        name="Partial Thromboplastin Time",
        panel="Inflammation & Coagulation",
        us_unit="sec",
        si_unit="sec",
        us_to_si=1.0,
        ref_us=(RefRange(low=25.0, high=35.0),),
        aliases=("aptt", "activated ptt", "activated partial thromboplastin time",
                 "partial thromboplastin time", "a ptt"),
        note="Seconds in both US and SI reporting. The interval is reagent- "
             "and instrument-dependent: StatPearls lists 25-35 s, Medscape "
             "30-40 s for aPTT, AccessMedicine 25-40 s -- use the "
             "performing lab's own range. Most modern reports are "
             "activated (aPTT), which has the narrower interval.",
        sources=(_STATPEARLS_PTT, _MEDSCAPE_PTT, _ACCESSMED),
    ),
)
