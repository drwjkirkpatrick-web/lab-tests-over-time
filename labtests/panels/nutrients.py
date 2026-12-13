"""Nutrients & Trace Metals panel: vitamins, trace metals, omega-3 fatty
acid markers, and heavy metals.

Conversion factors were verified against published tables: the Quest
Diagnostics SI-units guide (vitamin D factors), the AccessMedicine
laboratory conversion table (ceruloplasmin, copper, zinc, vitamins A, B6,
B12, E), the IOM DRI appendix-C table (pyridoxal-5-phosphate, folic acid,
cyanocobalamin), the PMC conventional-to-SI conversion table (PMC10832704:
copper, folate, vitamin B12, magnesium mEq/L), the Perinatology
consolidated conversion calculator, NHANES analytic documentation (lead,
mercury), and a NZ pathology test guide (lead, mercury). Typical adult
ranges come from Mayo Clinic Laboratories pages (via testcatalog.org),
ARUP, Quest Diagnostics, and Labcorp test pages, CDC's blood lead
reference value (MMWR 2021), and the Harris / OmegaQuant omega-3 index
literature. Where sources conflict (1,25-dihydroxyvitamin D factor 2.400
vs 2.6; adult zinc and copper intervals; folate 2.265/2.266 rounding), the
more laboratory-authoritative value is used and the discrepancy is
recorded in the analyte note.

NOT DIAGNOSTIC: typical ranges vary by lab, method, age, sex, fasting
state, and season. This module only encodes units, conversion factors,
and typical adult reference data for timeline visualization and
US<->SI unit conversion.
"""

from labtests.model import Analyte, RefRange

_QUEST_SI = "https://www.questdiagnostics.com/content/dam/corporate/restricted/documents/test-center/si_units/si_units.pdf"
_ACCESSMED = "https://accessmedicine.mhmedical.com/content.aspx?bookId=1069&sectionId=60775149"
_PMC_CONV = "https://pmc.ncbi.nlm.nih.gov/articles/PMC10832704/"
_DRI_TABLE = "https://www.ncbi.nlm.nih.gov/sites/books/NBK114330/table/appc.t1/"
_PERINATOLOGY = "https://perinatology.com/calculators/Consolidated%20%20Conversion%20Calculator.htm"
_MAYO_25HDN = "https://endocrinology.testcatalog.org/show/25HDN"
_MAYO_DHVD = "https://mml.testcatalog.org/show/DHVD"
_MAYO_FB12 = "https://hematology.testcatalog.org/show/FB12"
_MAYO_MMAS = "https://mml.testcatalog.org/show/MMAS"
_MAYO_ZNS = "https://mml.testcatalog.org/show/ZN_S"
_MAYO_CUS1 = "https://mml.testcatalog.org/show/CUS1"
_MAYO_CERS = "https://mml.testcatalog.org/show/CERS"
_MAYO_PLP = "https://www.testcatalog.org/show/PLP"
_MAYO_VITAE = "https://www.testcatalog.org/show/VITAE"
_MAYO_HG = "https://mml.testcatalog.org/show/HG"
_MAYO_PBDV = "https://mml.testcatalog.org/show/PBDV"
_ARUP_RBCMG = "https://ltd.aruplab.com/Tests/Pub/0092079"
_QUEST_RBCMG = "https://testdirectory.questdiagnostics.com/test/test-detail/623/magnesium-rbc?p=r&q=*&cc=DAL"
_LABCORP_RBCMG = "https://www.labcorp.com/tests/080283/magnesium-rbc"
_CDC_BLRV = "https://pmc.ncbi.nlm.nih.gov/articles/PMC8553025/"
_NHANES_PBCD = "https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/PBCD_L.htm"
_NZ_LEAD = "https://northernlabstestguide.health.nz/test/lead-blood-3/"
_NZ_MERCURY = "https://northernlabstestguide.health.nz/test/mercury-blood-3/"
_HARRIS_O3I = "https://pmc.ncbi.nlm.nih.gov/articles/PMC11809719/"
_OMEGAQUANT = "https://omegaquant.com/wp-content/uploads/2025/06/103.004v3_Omega-3-Index-Complete-Report_03Jun2025.pdf"
_SIMOPOULOS = "https://pubmed.ncbi.nlm.nih.gov/18408140/"

ANALYTES = (
    Analyte(
        id="vit_d_25oh",
        name="25-Hydroxyvitamin D",
        panel="Nutrients & Trace Metals",
        us_unit="ng/mL",
        si_unit="nmol/L",
        us_to_si=2.496,
        ref_us=(RefRange(low=20.0),),
        aliases=("25-hydroxy vitamin d", "25-oh vitamin d", "25-hydroxyvitamin d",
                 "25(oh)d", "vitamin d, 25-hydroxy", "vitamin d", "calcidiol", "d3"),
        note="One-sided sufficiency band: Mayo lists 20-50 ng/mL as 'optimum' "
             "levels (2011 IOM report); AccessMedicine's older table lists "
             "14-60 ng/mL. ng/mL x2.496 = nmol/L (Quest SI guide and "
             "AccessMedicine agree).",
        sources=(_QUEST_SI, _ACCESSMED, _MAYO_25HDN),
    ),
    Analyte(
        id="vit_d_125oh",
        name="1,25-Dihydroxyvitamin D",
        panel="Nutrients & Trace Metals",
        us_unit="pg/mL",
        si_unit="pmol/L",
        us_to_si=2.4,
        ref_us=(RefRange(low=18.0, high=64.0, sex="M"),
                RefRange(low=18.0, high=78.0, sex="F")),
        aliases=("1,25-dihydroxy vitamin d", "1,25-dihydroxyvitamin d",
                 "1,25-oh2 vitamin d", "1,25(oh)2d", "calcitriol",
                 "vitamin d 1,25"),
        note="pg/mL x2.400 = pmol/L per the Quest SI guide; AccessMedicine's "
             "table instead lists x2.6, which assumes a different molecular "
             "form -- the Quest/laboratory value is used here. Sex-specific "
             "Mayo adult ranges shown; other labs report 15-60 pg/mL.",
        sources=(_QUEST_SI, _ACCESSMED, _MAYO_DHVD),
    ),
    Analyte(
        id="vitamin_b12",
        name="Vitamin B12 (Cobalamin)",
        panel="Nutrients & Trace Metals",
        us_unit="pg/mL",
        si_unit="pmol/L",
        us_to_si=0.7378,
        ref_us=(RefRange(low=180.0, high=914.0),),
        aliases=("b12", "b-12", "cobalamin", "cyanocobalamin",
                 "vitamin b-12", "vit b12"),
        note="pg/mL x0.7378 = pmol/L (AccessMedicine and the IOM DRI table "
             "agree; the PMC table rounds to 0.738). Mayo reports 180-914 "
             "ng/L, numerically identical to pg/mL; AccessMedicine lists "
             "160-950 pg/mL.",
        sources=(_ACCESSMED, _DRI_TABLE, _PMC_CONV, _MAYO_FB12),
    ),
    Analyte(
        id="folate_serum",
        name="Folate, Serum",
        panel="Nutrients & Trace Metals",
        us_unit="ng/mL",
        si_unit="nmol/L",
        us_to_si=2.266,
        ref_us=(RefRange(low=4.0),),
        aliases=("folate", "folic acid", "serum folate", "folate serum",
                 "folacin"),
        note="One-sided band: Mayo's normal is >=4.0 ng/mL; AccessMedicine "
             "lists a two-sided 5-25 ng/mL. ng/mL x2.266 = nmol/L (PMC, "
             "AccessMedicine, and Perinatology tables agree; the DRI table's "
             "MW-derived value is 2.2655, sometimes printed as 2.265). "
             "Serum folate is a different measurement from RBC folate.",
        sources=(_PMC_CONV, _ACCESSMED, _DRI_TABLE, _MAYO_FB12),
    ),
    Analyte(
        id="methylmalonic_acid",
        name="Methylmalonic Acid",
        panel="Nutrients & Trace Metals",
        us_unit="µmol/L",
        si_unit="µmol/L",
        us_to_si=1.0,
        ref_us=(RefRange(high=0.40),),
        aliases=("mma", "methylmalonate", "methylmalonic acid serum"),
        note="Same unit on both sides, so no conversion applies. Mayo "
             "reports nmol/mL, which is numerically identical to µmol/L; "
             "one-sided adult cutoff <=0.40.",
        sources=(_MAYO_MMAS,),
    ),
    Analyte(
        id="zinc",
        name="Zinc, Serum",
        panel="Nutrients & Trace Metals",
        us_unit="µg/dL",
        si_unit="µmol/L",
        us_to_si=0.153,
        ref_us=(RefRange(low=60.0, high=106.0),),
        aliases=("zn", "serum zinc", "plasma zinc", "zinc serum", "zinc blood"),
        note="µg/dL x0.153 = µmol/L (AccessMedicine and Perinatology "
             "calculator agree). Mayo's adult interval 60-106 µg/dL is not "
             "sex-specific; AccessMedicine's older table lists 50-150 µg/dL. "
             "Serum zinc falls with fasting and varies by time of day.",
        sources=(_ACCESSMED, _PERINATOLOGY, _MAYO_ZNS),
    ),
    Analyte(
        id="copper",
        name="Copper, Serum",
        panel="Nutrients & Trace Metals",
        us_unit="µg/dL",
        si_unit="µmol/L",
        us_to_si=0.1574,
        ref_us=(RefRange(low=73.0, high=129.0, sex="M"),
                RefRange(low=77.0, high=206.0, sex="F")),
        aliases=("cu", "serum copper", "plasma copper", "copper serum",
                 "copper blood"),
        note="µg/dL x0.1574 = µmol/L (AccessMedicine and Perinatology "
             "calculator; PMC table rounds to 0.157). Sex-specific Mayo "
             "intervals shown; AccessMedicine lists a unisex 70-140 µg/dL.",
        sources=(_ACCESSMED, _PERINATOLOGY, _PMC_CONV, _MAYO_CUS1),
    ),
    Analyte(
        id="ceruloplasmin",
        name="Ceruloplasmin",
        panel="Nutrients & Trace Metals",
        us_unit="mg/dL",
        si_unit="mg/L",
        us_to_si=10.0,
        ref_us=(RefRange(low=19.0, high=31.0, sex="M"),
                RefRange(low=20.0, high=51.0, sex="F")),
        aliases=("cp", "caeruloplasmin", "ceruloplasmin serum",
                 "ceruloplasmin level"),
        note="mg/dL x10 = mg/L (AccessMedicine and Perinatology calculator "
             "agree). Sex-specific Mayo intervals shown; AccessMedicine "
             "lists a unisex 20-40 mg/dL.",
        sources=(_ACCESSMED, _PERINATOLOGY, _MAYO_CERS),
    ),
    Analyte(
        id="magnesium_rbc",
        name="Magnesium, Red Blood Cell",
        panel="Nutrients & Trace Metals",
        us_unit="mEq/L",
        si_unit="mmol/L",
        us_to_si=0.5,
        ref_us=(),
        aliases=("rbc magnesium", "magnesium rbc", "mg rbc", "rbc mg",
                 "magnesium red blood cell", "red cell magnesium"),
        note="mEq/L x0.5 = mmol/L (PMC conversion table; Mg is divalent). "
             "No consensus interval exists in mEq/L: major US labs report "
             "packed-cell RBC magnesium in mg/dL -- ARUP 3.6-7.5, Quest "
             "4.0-6.4, Labcorp 3.7-7.0 mg/dL (mg/dL x0.4114 = mmol/L per "
             "ARUP's divide-by-2.43 note) -- and these method-dependent "
             "intervals are not interchangeable. RBC magnesium is a "
             "different quantity from serum magnesium and the two must not "
             "be interconverted.",
        sources=(_PMC_CONV, _ARUP_RBCMG, _QUEST_RBCMG, _LABCORP_RBCMG),
    ),
    Analyte(
        id="vitamin_b6",
        name="Vitamin B6 (Pyridoxal 5-Phosphate)",
        panel="Nutrients & Trace Metals",
        us_unit="ng/mL",
        si_unit="nmol/L",
        us_to_si=4.046,
        ref_us=(RefRange(low=5.0, high=50.0),),
        aliases=("b6", "b-6", "vitamin b-6", "plp", "pyridoxal 5-phosphate",
                 "pyridoxal-5-phosphate", "pyridoxine"),
        note="Measured as plasma pyridoxal-5-phosphate (PLP), the active B6 "
             "vitamer. ng/mL x4.046 = nmol/L (IOM DRI table: 4.0469; "
             "AccessMedicine agrees). Mayo reports 5-50 mcg/L, numerically "
             "identical to ng/mL; AccessMedicine lists an older 5-30 ng/mL.",
        sources=(_DRI_TABLE, _ACCESSMED, _MAYO_PLP),
    ),
    Analyte(
        id="vitamin_e",
        name="Vitamin E (Alpha-Tocopherol)",
        panel="Nutrients & Trace Metals",
        us_unit="µg/mL",
        si_unit="µmol/L",
        us_to_si=2.322,
        ref_us=(RefRange(low=5.5, high=17.0),),
        aliases=("vitamin e", "vit e", "alpha-tocopherol", "tocopherol",
                 "vitamin e serum"),
        note="Measured as serum alpha-tocopherol. µg/mL x2.322 = µmol/L "
             "(Perinatology calculator; AccessMedicine uses mg/dL x23.22, "
             "the same relation). Mayo reports 5.5-17.0 mg/L for adults; "
             "mg/L is numerically identical to µg/mL.",
        sources=(_PERINATOLOGY, _ACCESSMED, _MAYO_VITAE),
    ),
    Analyte(
        id="vitamin_a",
        name="Vitamin A (Retinol)",
        panel="Nutrients & Trace Metals",
        us_unit="µg/dL",
        si_unit="µmol/L",
        us_to_si=0.0349,
        ref_us=(RefRange(low=32.5, high=78.0),),
        aliases=("vitamin a", "vit a", "retinol", "vitamin a serum",
                 "vitamin a level"),
        note="Measured as serum retinol, the circulating vitamin A "
             "vitamer. µg/dL x0.0349 = µmol/L (AccessMedicine and "
             "Perinatology calculator agree). Mayo adult range 32.5-78.0 "
             "µg/dL; AccessMedicine lists 30-80 µg/dL.",
        sources=(_ACCESSMED, _PERINATOLOGY, _MAYO_VITAE),
    ),
    Analyte(
        id="omega_3_index",
        name="Omega-3 Index",
        panel="Nutrients & Trace Metals",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=8.0),),
        aliases=("omega-3 index", "omega 3 index", "omega3 index", "o3i",
                 "epa+dha index", "hsi omega-3 index"),
        note="EPA+DHA as a percent of total red-cell (RBC) fatty acids "
             "(Harris-von Schacky definition). One-sided desirable band: "
             "target >8% (Harris: low <4%, intermediate 4-8%); OmegaQuant's "
             "desirable range is 8-12% and its US-adult population reference "
             "is 2.8-15.4%. % -> fraction x0.01.",
        sources=(_HARRIS_O3I, _OMEGAQUANT),
    ),
    Analyte(
        id="epa_pct",
        name="EPA (% of Total Fatty Acids)",
        panel="Nutrients & Trace Metals",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=0.14, high=6.92),),
        aliases=("epa", "eicosapentaenoic acid", "epa percent", "epa %"),
        note="Percent of total fatty acids. Range shown is OmegaQuant's "
             "whole-blood population reference (99% of US adults), not a "
             "desirable band; the Omega-3 Index itself is red-cell based, "
             "so these percentages need not sum to it. % -> fraction x0.01. "
             "No universal desirable range is published.",
        sources=(_OMEGAQUANT,),
    ),
    Analyte(
        id="dha_pct",
        name="DHA (% of Total Fatty Acids)",
        panel="Nutrients & Trace Metals",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=1.0, high=6.5),),
        aliases=("dha", "docosahexaenoic acid", "dha percent", "dha %"),
        note="Percent of total fatty acids. Range shown is OmegaQuant's "
             "whole-blood population reference (99% of US adults), not a "
             "desirable band; the Omega-3 Index itself is red-cell based, "
             "so these percentages need not sum to it. % -> fraction x0.01. "
             "No universal desirable range is published.",
        sources=(_OMEGAQUANT,),
    ),
    Analyte(
        id="arachidonic_acid_pct",
        name="Arachidonic Acid (% of Total Fatty Acids)",
        panel="Nutrients & Trace Metals",
        us_unit="%",
        si_unit="fraction",
        us_to_si=0.01,
        ref_us=(RefRange(low=5.0, high=14.8),),
        aliases=("arachidonic acid", "aa", "arachidonate", "aa percent",
                 "20:4n6"),
        note="Arachidonic acid (AA, 20:4n6) as percent of total fatty acids. "
             "Range shown is OmegaQuant's whole-blood population reference "
             "(99% of US adults), not a desirable band. % -> fraction x0.01.",
        sources=(_OMEGAQUANT,),
    ),
    Analyte(
        id="omega6_omega3_ratio",
        name="Omega-6 / Omega-3 Ratio",
        panel="Nutrients & Trace Metals",
        us_unit="ratio",
        si_unit="ratio",
        ref_us=(),
        aliases=("omega-6:omega-3 ratio", "omega 6 omega 3 ratio",
                 "n-6:n-3 ratio", "omega6/omega3 ratio", "n6:n3 ratio"),
        note="Unitless ratio; no consensus range. Desirable values vary by "
             "author: OmegaQuant publishes 3:1-5:1, while Simopoulos argues "
             "lower ratios (~2-4:1) are preferable; Western diets average "
             "~15:1-16.7:1. Whole-blood ratios (sum of 7 omega-6 over 4 "
             "omega-3 fatty acids) are not directly comparable to "
             "plasma-based ratios.",
        sources=(_OMEGAQUANT, _SIMOPOULOS),
    ),
    Analyte(
        id="aa_epa_ratio",
        name="Arachidonic Acid / EPA Ratio",
        panel="Nutrients & Trace Metals",
        us_unit="ratio",
        si_unit="ratio",
        ref_us=(),
        aliases=("aa:epa ratio", "aa/epa ratio", "aa-epa ratio",
                 "arachidonic acid epa ratio"),
        note="Unitless ratio; desirable range varies by author. OmegaQuant's "
             "desirable range is 2.5:1-11:1 (derived to match a desirable "
             "Omega-3 Index); its US-adult population reference is "
             "1.1:1-69.2:1. Not comparable to omega-6/omega-3 ratios built "
             "from different fatty-acid sums.",
        sources=(_OMEGAQUANT,),
    ),
    Analyte(
        id="lead",
        name="Lead (Whole Blood)",
        panel="Nutrients & Trace Metals",
        us_unit="µg/dL",
        si_unit="µmol/L",
        us_to_si=0.0483,
        ref_us=(RefRange(high=3.5),),
        aliases=("pb", "blood lead", "lead level", "whole blood lead",
                 "lead blood"),
        note="µg/dL x0.0483 = µmol/L (NHANES documentation and NZ pathology "
             "guide agree). One-sided band per CDC's blood lead reference "
             "value, lowered from 5.0 to 3.5 µg/dL in 2021 (a population "
             "screening statistic, not a health-based threshold); Mayo's "
             "reference value is <3.5 µg/dL.",
        sources=(_NHANES_PBCD, _CDC_BLRV, _MAYO_PBDV, _NZ_LEAD),
    ),
    Analyte(
        id="mercury",
        name="Mercury (Whole Blood)",
        panel="Nutrients & Trace Metals",
        us_unit="µg/L",
        si_unit="nmol/L",
        us_to_si=4.985,
        ref_us=(RefRange(high=10.0),),
        aliases=("hg", "blood mercury", "mercury blood", "mercury whole blood",
                 "hg blood"),
        note="µg/L x4.985 = nmol/L (MW-based, Hg = 200.59; NHANES "
             "documentation publishes the rounded x4.99 and NZ guides use "
             "~5). One-sided band: Mayo reference <10 ng/mL, numerically "
             "identical to µg/L. Background levels vary widely with fish "
             "intake and no consensus upper normal exists; units must not "
             "be confused with urine mercury.",
        sources=(_NHANES_PBCD, _NZ_MERCURY, _MAYO_HG),
    ),
)
