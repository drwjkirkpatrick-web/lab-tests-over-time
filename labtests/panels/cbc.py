"""CBC & Differential panel: complete blood count plus 5-part differential.

Units, conversion factors, and typical adult ranges were compiled from the
Mayo Clinic Laboratories CBC catalog (adult >=18-year intervals), Medscape
adult lab-value references, StatPearls, and Mayo-powered hospital catalogs,
each cited per analyte below. Where sources conflict, the Mayo/Medscape
value is preferred and the spread is flagged in the analyte's note.
Conventions used throughout: K/µL and ×10⁹/L are numerically equal (factor
1.0); M/µL equals ×10¹²/L; differential percentages convert to fractions
(×0.01); hemoglobin and MCHC convert g/dL -> g/L (×10); hematocrit converts
% -> volume fraction (×0.01). NOT DIAGNOSTIC: typical ranges vary by lab,
method, analyzer, age, and sex; this data supports unit conversion and
timeline visualization only, never interpretation of health.
"""

from labtests.model import Analyte, RefRange

_MEDSCAPE_LABS = "https://emedicine.medscape.com/article/2172316-overview"
_MAYO_CBC = "https://mml.testcatalog.org/show/CBC"
_MEDSCAPE_DIFF = "https://emedicine.medscape.com/article/2085133-overview"
_MEDSCAPE_MCHMCHC = "https://emedicine.medscape.com/article/2054497-overview"
_MEDSCAPE_WBC = "https://emedicine.medscape.com/article/2054452-overview"
_MAYO_RETIC = "https://www.mayocliniclabs.com/test-catalog/Overview/9108"
_MU_CBCREF = "https://muhealth.testcatalog.org/show/CBCREF"
_SEATTLE_CBC = "https://seattlechildrenslab.testcatalog.org/show/LAB294-1"
_MHCC_CBC = "https://mhcclab.testcatalog.org/show/CBC"
_NCBC_CBC = "https://www.ncbi.nlm.nih.gov/books/NBK604207/"
_MEDLINEPLUS_DIFF = "https://medlineplus.gov/ency/article/003657.htm"

ANALYTES = (
    Analyte(
        id="wbc",
        name="White Blood Cell Count",
        panel="CBC & Differential",
        us_unit="K/µL",
        si_unit="×10⁹/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=4.5, high=11.0),),
        aliases=("wbc", "wbc count", "white blood cell count", "white cell count",
                 "leukocyte count", "leukocytes"),
        note="K/µL and ×10⁹/L are numerically equal (factor 1.0). Published "
             "adult bands vary by lab and method: Mayo-family catalogs list "
             "3.5-10.5 and Medscape 5-10 ×10⁹/L; typical range varies by "
             "lab, age, sex.",
        sources=(_MEDSCAPE_LABS, _MEDSCAPE_WBC, _NCBC_CBC),
    ),
    Analyte(
        id="rbc",
        name="Red Blood Cell Count",
        panel="CBC & Differential",
        us_unit="M/µL",
        si_unit="×10¹²/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=4.5, high=5.9, sex="M"),
                RefRange(low=4.0, high=5.2, sex="F")),
        aliases=("rbc", "rbc count", "red blood cell count", "red cell count",
                 "erythrocyte count", "erythrocytes"),
        note="M/µL and ×10¹²/L are numerically equal. Sex-specific intervals "
             "are standard; published bands vary by lab (Mayo CBC: M 4.35-5.65, "
             "F 3.92-5.13 ×10¹²/L); typical range varies by lab, age, sex.",
        sources=(_SEATTLE_CBC, _MAYO_CBC, _NCBC_CBC),
    ),
    Analyte(
        id="hemoglobin",
        name="Hemoglobin",
        panel="CBC & Differential",
        us_unit="g/dL",
        si_unit="g/L",
        us_to_si=10.0,
        ref_us=(RefRange(low=13.5, high=17.5, sex="M"),
                RefRange(low=12.0, high=15.5, sex="F")),
        aliases=("hb", "hgb", "haemoglobin", "hemoglobin concentration"),
        note="Converted to g/L here (×10); the formal SI unit is mmol/L "
             "(g/dL ×0.6206), used by some European labs. Sex-specific "
             "intervals are standard; bands vary by lab (Mayo CBC: M 13.2-16.6, "
             "F 11.6-15.0 g/dL); typical range varies by lab, age, sex.",
        sources=(_MU_CBCREF, _MEDSCAPE_LABS, _MAYO_CBC),
    ),
    Analyte(
        id="hematocrit",
        name="Hematocrit",
        panel="CBC & Differential",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=38.8, high=50.0, sex="M"),
                RefRange(low=34.9, high=44.5, sex="F")),
        aliases=("hct", "pcv", "packed cell volume", "haematocrit",
                 "volume of packed red cells"),
        note="SI form is the volume fraction (×0.01), sometimes written L/L; "
             "US reports use %. Sex-specific intervals are standard; published "
             "bands vary (Medscape lists M 42-50%, F 37-47%); typical range "
             "varies by lab, age, sex.",
        sources=(_MU_CBCREF, _MEDSCAPE_LABS, _MAYO_CBC),
    ),
    Analyte(
        id="mcv",
        name="Mean Corpuscular Volume",
        panel="CBC & Differential",
        us_unit="fL",
        si_unit="fL",
        us_to_si=1.0,
        ref_us=(RefRange(low=80.0, high=95.0),),
        aliases=("mean corpuscular volume", "mean cell volume", "m.c.v."),
        note="Same unit (fL) on both sides; no conversion. Published bands "
             "vary by lab and analyzer (Medscape 80-95 fL, Mayo CBC 78.2-97.9 "
             "fL, many textbooks 80-100 fL); typical range varies by lab, "
             "age, sex.",
        sources=(_MEDSCAPE_LABS, _MAYO_CBC),
    ),
    Analyte(
        id="mch",
        name="Mean Corpuscular Hemoglobin",
        panel="CBC & Differential",
        us_unit="pg",
        si_unit="pg",
        us_to_si=1.0,
        ref_us=(RefRange(low=27.0, high=31.0),),
        aliases=("mean corpuscular hemoglobin", "mean cell hemoglobin", "m.c.h."),
        note="Same unit (pg per cell) on both sides; no conversion. Bands "
             "vary by lab and analyzer (Medscape lists 27-31 pg; some catalogs "
             "use 26-33 pg); typical range varies by lab, age, sex.",
        sources=(_MEDSCAPE_MCHMCHC, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="mchc",
        name="Mean Corpuscular Hemoglobin Concentration",
        panel="CBC & Differential",
        us_unit="g/dL",
        si_unit="g/L",
        us_to_si=10.0,
        ref_us=(RefRange(low=32.0, high=36.0),),
        aliases=("mean corpuscular hemoglobin concentration",
                 "mean cell hemoglobin concentration", "m.c.h.c."),
        note="Converted to g/L (×10). Some reports instead express MCHC as a "
             "percent (32-36%), which coincides numerically with g/dL; typical "
             "range varies by lab, age, sex.",
        sources=(_MEDSCAPE_MCHMCHC, _MU_CBCREF),
    ),
    Analyte(
        id="rdw",
        name="Red Cell Distribution Width",
        panel="CBC & Differential",
        us_unit="%",
        si_unit="%",
        us_to_si=1.0,
        ref_us=(RefRange(low=11.0, high=14.5),),
        aliases=("red cell distribution width", "red blood cell distribution width",
                 "rdw-cv", "rdw sd", "rbc distribution width"),
        note="RDW-CV is reported in % on both sides; RDW-SD is a different "
             "quantity reported in fL, so check the report form. Published "
             "bands vary (Medscape 11-14.5%, Mayo CBC M 11.8-14.5%/F 12.2-16.1%, "
             "common lab band 11.5-14.5%); typical range varies by lab, age, sex.",
        sources=(_MEDSCAPE_LABS, _MAYO_CBC, _MHCC_CBC),
    ),
    Analyte(
        id="platelets",
        name="Platelet Count",
        panel="CBC & Differential",
        us_unit="K/µL",
        si_unit="×10⁹/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=150.0, high=400.0),),
        aliases=("plt", "platelet count", "plt count", "thrombocytes",
                 "thrombocyte count"),
        note="K/µL and ×10⁹/L are numerically equal. Published bands vary "
             "(Medscape 150-400; many Mayo-family catalogs 150-450; Mayo CBC "
             "sex-specific M 135-317/F 157-371 ×10⁹/L); typical range varies "
             "by lab, age, sex.",
        sources=(_MEDSCAPE_LABS, _MAYO_CBC, _NCBC_CBC),
    ),
    Analyte(
        id="mpv",
        name="Mean Platelet Volume",
        panel="CBC & Differential",
        us_unit="fL",
        si_unit="fL",
        us_to_si=1.0,
        ref_us=(RefRange(low=8.0, high=12.0),),
        aliases=("mean platelet volume", "mean platelet vol", "platelet mpv"),
        note="Same unit (fL) on both sides; no conversion. Highly instrument- "
             "and specimen-dependent (EDTA storage time shifts MPV); published "
             "bands vary widely (Mayo-family 8-12 fL, others 7.4-12.2 fL); "
             "typical range varies by lab, age, sex.",
        sources=(_MU_CBCREF, _SEATTLE_CBC, _MHCC_CBC),
    ),
    Analyte(
        id="neutrophils_pct",
        name="Neutrophils",
        panel="CBC & Differential",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=55.0, high=70.0),),
        aliases=("neutrophils", "neut", "neutrophil percentage", "neutrophils %",
                 "polymorphonuclear leukocytes", "segs"),
        note="Relative share of the WBC differential; SI form is a fraction "
             "(×0.01). Manual smear counts may fold band forms into 'segs'; "
             "published bands vary by lab and method (MedlinePlus lists "
             "40-60%); typical range varies by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MEDSCAPE_LABS, _MEDLINEPLUS_DIFF),
    ),
    Analyte(
        id="lymphocytes_pct",
        name="Lymphocytes",
        panel="CBC & Differential",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=20.0, high=40.0),),
        aliases=("lymphocytes", "lymph", "lymphocyte percentage",
                 "lymphocytes %", "lymphs"),
        note="Relative share of the WBC differential; SI form is a fraction "
             "(×0.01). Published bands vary by lab and method; typical range "
             "varies by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MEDSCAPE_LABS, _MEDLINEPLUS_DIFF),
    ),
    Analyte(
        id="monocytes_pct",
        name="Monocytes",
        panel="CBC & Differential",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=2.0, high=8.0),),
        aliases=("monocytes", "mono", "monocyte percentage", "monocytes %",
                 "monos"),
        note="Relative share of the WBC differential; SI form is a fraction "
             "(×0.01). Published bands vary by lab and method; typical range "
             "varies by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MEDLINEPLUS_DIFF),
    ),
    Analyte(
        id="eosinophils_pct",
        name="Eosinophils",
        panel="CBC & Differential",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=1.0, high=4.0),),
        aliases=("eosinophils", "eos", "eosinophil percentage",
                 "eosinophils %", "eosin"),
        note="Relative share of the WBC differential; SI form is a fraction "
             "(×0.01). Published bands vary by lab and method (some catalogs "
             "list 0-8%); typical range varies by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MEDLINEPLUS_DIFF),
    ),
    Analyte(
        id="basophils_pct",
        name="Basophils",
        panel="CBC & Differential",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=0.5, high=1.0),),
        aliases=("basophils", "baso", "basophil percentage", "basophils %",
                 "basos"),
        note="Relative share of the WBC differential; SI form is a fraction "
             "(×0.01). Often reported as 0-1% because automated counts at "
             "low values are method-imprecise; typical range varies by lab, "
             "age, sex.",
        sources=(_MEDSCAPE_DIFF, _MEDLINEPLUS_DIFF, _NCBC_CBC),
    ),
    Analyte(
        id="neutrophils_abs",
        name="Absolute Neutrophil Count",
        panel="CBC & Differential",
        us_unit="K/µL",
        si_unit="×10⁹/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=2.5, high=8.0),),
        aliases=("absolute neutrophil count", "anc", "neutrophils absolute",
                 "absolute neutrophils", "neutrophil count", "neut abs"),
        note="Absolute differential = cell percentage × total WBC; K/µL and "
             "×10⁹/L are numerically equal. Published bands vary (Mayo CBC "
             "1.56-6.45, MU Health 1.70-7.00 ×10⁹/L); typical range varies "
             "by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MAYO_CBC, _MU_CBCREF),
    ),
    Analyte(
        id="lymphocytes_abs",
        name="Absolute Lymphocyte Count",
        panel="CBC & Differential",
        us_unit="K/µL",
        si_unit="×10⁹/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=1.0, high=4.0),),
        aliases=("absolute lymphocyte count", "alc", "lymphocytes absolute",
                 "absolute lymphocytes", "lymphocyte count"),
        note="Absolute differential = cell percentage × total WBC; K/µL and "
             "×10⁹/L are numerically equal. Published bands vary (Mayo CBC "
             "0.95-3.07 ×10⁹/L); typical range varies by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MAYO_CBC),
    ),
    Analyte(
        id="monocytes_abs",
        name="Absolute Monocyte Count",
        panel="CBC & Differential",
        us_unit="K/µL",
        si_unit="×10⁹/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=0.1, high=0.7),),
        aliases=("absolute monocyte count", "monocytes absolute",
                 "absolute monocytes", "monocyte count", "mono abs"),
        note="Absolute differential = cell percentage × total WBC; K/µL and "
             "×10⁹/L are numerically equal. Published bands vary (Mayo CBC "
             "0.26-0.81 ×10⁹/L); typical range varies by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MAYO_CBC),
    ),
    Analyte(
        id="eosinophils_abs",
        name="Absolute Eosinophil Count",
        panel="CBC & Differential",
        us_unit="K/µL",
        si_unit="×10⁹/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=0.05, high=0.5),),
        aliases=("absolute eosinophil count", "aec", "eosinophils absolute",
                 "absolute eosinophils", "eosinophil count"),
        note="Absolute differential = cell percentage × total WBC; K/µL and "
             "×10⁹/L are numerically equal. Published bands vary (Mayo CBC "
             "0.03-0.48 ×10⁹/L); typical range varies by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MAYO_CBC),
    ),
    Analyte(
        id="basophils_abs",
        name="Absolute Basophil Count",
        panel="CBC & Differential",
        us_unit="K/µL",
        si_unit="×10⁹/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=0.025, high=0.1),),
        aliases=("absolute basophil count", "basophils absolute",
                 "absolute basophils", "basophil count", "baso abs"),
        note="Absolute differential = cell percentage × total WBC; K/µL and "
             "×10⁹/L are numerically equal. Often reported as 0.00-0.10 or "
             "0.00-0.30 ×10⁹/L because automated low counts are method-"
             "imprecise; typical range varies by lab, age, sex.",
        sources=(_MEDSCAPE_DIFF, _MAYO_CBC, _MU_CBCREF),
    ),
    Analyte(
        id="reticulocyte_pct",
        name="Reticulocyte Count",
        panel="CBC & Differential",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=0.60, high=2.71),),
        aliases=("reticulocyte count", "retic", "retic percentage",
                 "reticulocytes", "retic %"),
        note="Percent of red cells; SI form is a fraction (×0.01). Some labs "
             "additionally report a corrected reticulocyte index; published "
             "bands vary (Mayo adults 0.60-2.71%, Medscape 0.5-2%); typical "
             "range varies by lab, age, sex.",
        sources=(_MAYO_RETIC, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="reticulocyte_abs",
        name="Absolute Reticulocyte Count",
        panel="CBC & Differential",
        us_unit="K/µL",
        si_unit="×10⁹/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=30.4, high=110.9),),
        aliases=("absolute reticulocyte count", "arc", "retic abs",
                 "reticulocytes absolute", "absolute reticulocytes"),
        note="Absolute reticulocyte count; K/µL and ×10⁹/L are numerically "
             "equal (Mayo adults: 30.4-110.9 ×10⁹/L). Reports may print "
             "×10⁹/L or cells/µL, so check units; typical range varies by "
             "lab, age, sex.",
        sources=(_MAYO_RETIC,),
    ),
)
