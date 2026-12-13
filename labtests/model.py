"""Core data model: analyte definitions and reference ranges.

NOTE (teaching): An ``Analyte`` is one measurable blood test (e.g. LDL
cholesterol). Each analyte knows its US conventional unit, its international
(SI) unit, and the multiplication factor between them. Reference ranges are
stored in US units only; SI ranges are computed on demand so the two
representations can never drift apart.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass(frozen=True)
class RefRange:
    """A typical adult reference interval in US units.

    NOTE: ``low``/``high`` are optional because many labs publish one-sided
    guidance ("LDL < 100 optimal"). A missing bound means "no published bound
    on that side" -- never zero.
    """

    low: Optional[float] = None
    high: Optional[float] = None
    sex: Optional[str] = None  # "M", "F", or None (any adult)

    def label(self, unit: str = "") -> str:
        lo = "-" if self.low is None else f"{self.low:g}"
        hi = "-" if self.high is None else f"{self.high:g}"
        txt = f"{lo}-{hi}"
        if unit:
            txt += f" {unit}"
        if self.sex:
            txt += f" ({self.sex})"
        return txt

    def matches(self, sex: Optional[str]) -> bool:
        """True when this range applies to the given sex (None = any)."""
        return self.sex is None or sex is None or self.sex == sex


@dataclass(frozen=True)
class Analyte:
    """One blood test with US/SI units and typical adult ranges.

    WHY frozen: analyte definitions are static data; freezing prevents
    accidental mutation after registry load, keeping every consumer (plot,
    LaTeX, CLI) consistent.
    """

    id: str                              # canonical slug, e.g. "ldl_c"
    name: str                            # human name, e.g. "LDL Cholesterol"
    panel: str                           # group heading, e.g. "Lipids"
    us_unit: str                         # US conventional unit, e.g. "mg/dL"
    si_unit: str                         # international (SI) unit, e.g. "mmol/L"
    us_to_si: float = 1.0                # multiply US value by this to get SI
    ref_us: Tuple[RefRange, ...] = ()    # typical adult ranges (US units)
    aliases: Tuple[str, ...] = ()        # alternate lab-report spellings
    note: str = ""                       # unit/conversion caveats (never diagnostic)
    sources: Tuple[str, ...] = ()        # URLs consulted for units/ranges
    special: Optional[str] = None        # named formula conversion (convert.py)
    optimal_us: Tuple[RefRange, ...] = ()  # practitioner-chosen optimal band (US units)

    @property
    def si_to_us(self) -> float:
        return 1.0 / self.us_to_si if self.us_to_si else 1.0

    def ref_for(self, sex: Optional[str]) -> Optional[RefRange]:
        """Best typical range for this sex: exact match beats generic."""
        candidates = [r for r in self.ref_us if r.matches(sex)]
        if not candidates:
            return None
        for r in candidates:
            if r.sex == sex:
                return r
        return candidates[0]

    def optimal_for(self, sex: Optional[str]) -> Optional[RefRange]:
        """Best optimal range for this sex; None when no settings are loaded.

        Same precedence as ``ref_for``: an exact sex match beats a generic
        band. Optimal ranges are *not* diagnostic targets -- they are the
        practitioner's preferred settings (see data/optimal_ranges.json).
        """
        candidates = [r for r in self.optimal_us if r.matches(sex)]
        if not candidates:
            return None
        for r in candidates:
            if r.sex == sex:
                return r
        return candidates[0]

    def search_terms(self) -> Tuple[str, ...]:
        return tuple(sorted({self.id.lower(), *(a.lower() for a in self.aliases)}))
