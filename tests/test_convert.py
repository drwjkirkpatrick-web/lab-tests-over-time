"""Conversion engine tests: factors, IFCC HbA1c formula, unit-side checks."""

import pytest

from labtests.convert import SPECIAL, to_si, to_us, unit_side
from labtests.model import Analyte
from labtests.registry import Registry


@pytest.fixture()
def reg():
    return Registry()


def test_simple_factor_glucose_style(reg):
    # Cholesterol family: 220 mg/dL x 0.02586 = 5.6892 mmol/L (Quest SI table).
    tc = reg.get("total_cholesterol")
    assert to_si(tc, 220.0) == pytest.approx(5.6892, abs=1e-4)
    assert to_us(tc, 5.6892) == pytest.approx(220.0, abs=1e-2)


def test_roundtrip_all_lipids(reg):
    for a in reg.all():
        v = 123.4
        assert to_us(a, to_si(a, v)) == pytest.approx(v, rel=1e-9), a.id


def test_hba1c_ifcc_formula():
    # IFCC Master Equation both ways (no factor applies).
    hba1c = Analyte(
        id="hba1c", name="Hemoglobin A1c", panel="Endocrine",
        us_unit="%", si_unit="mmol/mol", special="hba1c",
    )
    assert to_si(hba1c, 5.4) == pytest.approx(35.522, abs=1e-6)
    assert to_us(hba1c, 35.522) == pytest.approx(5.4, abs=1e-6)


def test_unknown_special_raises():
    bogus = Analyte(
        id="bogus", name="Bogus", panel="X",
        us_unit="x", si_unit="y", special="nope",
    )
    with pytest.raises(ValueError, match="unknown special conversion"):
        to_si(bogus, 1.0)


def test_unit_side_keywords_and_strings(reg):
    ldl = reg.get("ldl_c")
    assert unit_side(ldl, "") == "us"          # default
    assert unit_side(ldl, "us") == "us"
    assert unit_side(ldl, "SI") == "si"
    assert unit_side(ldl, "mg/dL") == "us"     # case-insensitive
    assert unit_side(ldl, "mmol/l") == "si"
    with pytest.raises(ValueError, match="not valid for"):
        unit_side(ldl, "mmol")


def test_special_registry_hba1c_present():
    assert "hba1c" in SPECIAL
    assert to_si(reg_get_hba1c(), 5.0) == pytest.approx(31.15, abs=1e-6)


def reg_get_hba1c():
    from labtests.model import Analyte

    return Analyte(
        id="hba1c", name="Hemoglobin A1c", panel="Endocrine",
        us_unit="%", si_unit="mmol/mol", special="hba1c",
    )
