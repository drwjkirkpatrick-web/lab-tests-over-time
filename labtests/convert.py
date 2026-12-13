"""US <-> international (SI) unit conversion engine.

NOTE: Two kinds of conversion exist:
  1. Simple multiplicative factors (mg/dL * 0.05551 = mmol/L) -- the vast majority.
  2. Special formulas where no single factor works, registered in SPECIAL by
     name (e.g. HbA1c % -> mmol/mol uses the IFCC Master Equation, not a factor).
"""

from __future__ import annotations

from typing import Callable, Tuple

from labtests.model import Analyte


def _hba1c_to_si(v: float) -> float:
    """IFCC Master Equation: mmol/mol = (% * 10.93) - 23.5."""
    return v * 10.93 - 23.5


def _hba1c_to_us(v: float) -> float:
    """Inverse IFCC equation: % = (mmol/mol + 23.5) / 10.93."""
    return (v + 23.5) / 10.93


# Named formula conversions for analytes whose ``special`` field is set.
SPECIAL: dict = {
    "hba1c": (_hba1c_to_si, _hba1c_to_us),
}


def to_si(analyte: Analyte, value: float) -> float:
    """Convert a US-conventional value to SI (international) units."""
    if analyte.special:
        if analyte.special not in SPECIAL:
            raise ValueError(f"unknown special conversion {analyte.special!r} for {analyte.id}")
        return SPECIAL[analyte.special][0](float(value))
    return float(value) * analyte.us_to_si


def to_us(analyte: Analyte, value: float) -> float:
    """Convert an SI (international) value to US conventional units."""
    if analyte.special:
        if analyte.special not in SPECIAL:
            raise ValueError(f"unknown special conversion {analyte.special!r} for {analyte.id}")
        return SPECIAL[analyte.special][1](float(value))
    return float(value) * analyte.si_to_us


def normalize_unit(unit: str) -> str:
    """Lowercase/strip a unit string for comparison (not for display)."""
    return unit.strip().lower()


# Keyword shortcuts users may type instead of full unit strings.
_US_KEYWORDS = {"us", "usa", "conventional", "us units", "us unit"}
_SI_KEYWORDS = {"si", "int", "intl", "international", "metric", "si units", "si unit"}


def unit_side(analyte: Analyte, unit: str) -> str:
    """Decide whether a user-typed unit string means the US or SI side.

    Returns "us" or "si". Raises ValueError listing the accepted choices
    otherwise. WHY: silent unit misinterpretation is the classic lab-data
    bug; fail loudly instead.
    """
    u = normalize_unit(unit)
    if not u:
        return "us"  # default: US conventional
    if u in _US_KEYWORDS:
        return "us"
    if u in _SI_KEYWORDS:
        return "si"
    if u == normalize_unit(analyte.us_unit):
        return "us"
    if u == normalize_unit(analyte.si_unit):
        return "si"
    raise ValueError(
        f"unit {unit!r} is not valid for {analyte.id} "
        f"(use {analyte.us_unit!r} / 'us', or {analyte.si_unit!r} / 'si')"
    )
