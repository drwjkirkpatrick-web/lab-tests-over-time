"""Iron studies panel: serum iron, binding capacities, transferrin, ferritin, sTfR.

Units and conversion factors come from the AccessMedicine clinical laboratory
reference values table, the Labpedia SI/conventional conversion list, the
Roche sTfR method sheet, and the CDC NHANES laboratory manuals cited below.
Typical adult ranges come from Medscape iron-studies articles, the CDC NHANES
UIBC manual, and the Quest Nichols Institute test directory. NOT DIAGNOSTIC:
ranges vary by lab, method, age, sex, and fasting status; this module only
supports US/SI unit conversion and timeline plotting, never interpretation.
"""

from labtests.model import Analyte, RefRange

_ACCESS_SI = "https://accessmedicine.mhmedical.com/content.aspx?bookId=1069&sectionId=60775149"
_LABPEDIA_SI = "https://labpedia.net/units-conversion-factors-si-and-conventional-units-part-2/"
_MEDSCAPE_IRON = "https://emedicine.medscape.com/article/2085704-overview"
_MEDSCAPE_LABS = "https://emedicine.medscape.com/article/2172316-overview"
_MEDSCAPE_IRSTUDIES = "https://reference.medscape.com/cc3/p10/interpreting-iron-studies-primary-care-2023a10002ty"
_CDC_UIBC = "https://wwwn.cdc.gov/nchs/data/nhanes/public/2019/labmethods/FETIB-K-MET-UIBC-508.pdf"
_ROCHE_STFR2 = "https://elabdoc-prod.roche.com/eLD/api/downloads/16c5b6f8-ee2e-ef11-2491-005056a772fd?countryIsoCode=be"
_QUEST_STFR = "https://jdos.nicholsinstitute.com/dos/noco/test/636637"
_PMC_ANEMIA = "https://pmc.ncbi.nlm.nih.gov/articles/PMC3934467/"

ANALYTES = (
    Analyte(
        id="iron",
        name="Serum Iron",
        panel="Iron Studies",
        us_unit="µg/dL",
        si_unit="µmol/L",
        us_to_si=0.1791,
        ref_us=(RefRange(low=80.0, high=180.0, sex="M"), RefRange(low=60.0, high=160.0, sex="F")),
        aliases=("fe", "serum iron", "total iron", "iron, serum", "iron level"),
        note="Conversion tables print the factor as 0.179 (3 s.f. of 10/55.845 "
             "= 0.1791 µg/dL→µmol/L). AccessMedicine prints a unisex 60–150 "
             "µg/dL adult range; the sex-specific bands here follow the "
             "Medscape Iron reference-range article.",
        sources=(_MEDSCAPE_IRON, _ACCESS_SI, _LABPEDIA_SI),
    ),
    Analyte(
        id="tibc",
        name="Total Iron-Binding Capacity",
        panel="Iron Studies",
        us_unit="µg/dL",
        si_unit="µmol/L",
        us_to_si=0.1791,
        ref_us=(RefRange(low=250.0, high=400.0),),
        aliases=("tibc", "total iron binding capacity", "total iron-binding capacity",
                 "iron-binding capacity", "iron binding capacity"),
        note="TIBC = UIBC + serum iron; some labs calculate it from transferrin. "
             "AccessMedicine and the CDC NHANES manual both print 250–400 µg/dL; "
             "the Medscape adult lab-values list prints a narrower 250–310 µg/dL. "
             "Conversion tables print the factor as 0.179 (3 s.f. of 0.1791).",
        sources=(_ACCESS_SI, _CDC_UIBC, _MEDSCAPE_LABS),
    ),
    Analyte(
        id="uibc",
        name="Unsaturated Iron-Binding Capacity",
        panel="Iron Studies",
        us_unit="µg/dL",
        si_unit="µmol/L",
        us_to_si=0.1791,
        ref_us=(RefRange(low=112.0, high=347.0),),
        aliases=("uibc", "unsaturated iron binding capacity",
                 "unsaturated iron-binding capacity", "latent iron binding capacity",
                 "latent iron-binding capacity"),
        note="UIBC = TIBC − serum iron; not every iron panel reports it. Adult "
             "range 112–347 µg/dL (20–62 µmol/L) per the CDC NHANES Roche-method "
             "laboratory manual; conversion tables print the factor as 0.179 "
             "(3 s.f. of 0.1791).",
        sources=(_CDC_UIBC, _LABPEDIA_SI),
    ),
    Analyte(
        id="transferrin",
        name="Transferrin",
        panel="Iron Studies",
        us_unit="mg/dL",
        si_unit="g/L",
        us_to_si=0.01,
        ref_us=(RefRange(low=200.0, high=380.0),),
        aliases=("transferrin", "trf", "siderophilin", "serum transferrin",
                 "transferrin, serum"),
        note="mg/dL→g/L is a plain ×0.01 (AccessMedicine, Labpedia). Do not mix "
             "scales with TIBC, which is reported in µg/dL. Published adult "
             "ranges differ: AccessMedicine prints 200–380 mg/dL, the Medscape "
             "lab-values list 215–365 mg/dL, and the Medscape iron-studies guide "
             "200–400 mg/dL (2–4 g/L).",
        sources=(_ACCESS_SI, _MEDSCAPE_LABS, _MEDSCAPE_IRSTUDIES),
    ),
    Analyte(
        id="transferrin_saturation",
        name="Transferrin Saturation",
        panel="Iron Studies",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=15.0, high=50.0, sex="M"), RefRange(low=12.0, high=45.0, sex="F")),
        aliases=("tsat", "transferrin saturation", "iron saturation", "transferrin sat",
                 "fe saturation", "% saturation"),
        note="Calculated by the lab as serum iron / TIBC × 100, not measured "
             "directly; SI form is the decimal fraction (30% = 0.30). "
             "Sex-specific bands follow the Medscape iron-studies guide "
             "(15–50% M, 12–45% F); other sources print 14–50% (CDC NHANES) "
             "or 20–50% (Muñoz et al., PMC3934467).",
        sources=(_MEDSCAPE_IRSTUDIES, _CDC_UIBC, _PMC_ANEMIA),
    ),
    Analyte(
        id="ferritin",
        name="Ferritin",
        panel="Iron Studies",
        us_unit="ng/mL",
        si_unit="µg/L",
        us_to_si=1.0,
        ref_us=(RefRange(low=12.0, high=300.0, sex="M"), RefRange(low=10.0, high=150.0, sex="F")),
        aliases=("serum ferritin", "ferritin, serum", "ferritin level", "plasma ferritin"),
        note="ng/mL and µg/L are numerically identical (factor 1.0, AccessMedicine "
             "prints 15–200 µg/L unisex); the formal SI unit pmol/L = ng/mL × 2.247 "
             "(Labpedia). Ferritin is an acute-phase reactant. Sex-specific bands "
             "follow the Medscape adult lab-values list (12–300 M, 10–150 F ng/mL); "
             "the Medscape iron-studies guide prints 20–300/15–200 µg/L.",
        sources=(_MEDSCAPE_LABS, _ACCESS_SI, _LABPEDIA_SI),
    ),
    Analyte(
        id="soluble_transferrin_receptor",
        name="Soluble Transferrin Receptor",
        panel="Iron Studies",
        us_unit="mg/L",
        si_unit="nmol/L",
        us_to_si=11.8,
        aliases=("stfr", "s-tfr", "soluble transferrin receptor", "soluble tfr",
                 "transferrin receptor", "tfr"),
        note="US reports use mg/L (Quest Nichols STR test: nephelometry, "
             "0.76–1.76 mg/L); SI-style nmol/L uses mg/L × 11.8, Roche's factor "
             "assuming an 85 kDa receptor mass — other assays use different "
             "factors. Expected ranges are assay-specific (Roche Tina-quant "
             "STFR2 1.71–4.13 mg/L vs Quest 0.76–1.76 mg/L), so no consensus "
             "ref_us is recorded; use the reporting lab's own interval.",
        sources=(_ROCHE_STFR2, _QUEST_STFR, _PMC_ANEMIA),
    ),
)
