"""Analyte registry: discovers panel modules and indexes every analyte.

NOTE (teaching): Each file in labtests/panels/ exports an ANALYTES tuple.
The registry imports every panel module it finds, so a new panel plugs in by
adding one file -- no edits to this module. Panel files are owned by their
authors; shared code (this file, convert.py) stays parent-owned, per the
one-agent-per-file rule.
"""

from __future__ import annotations

import difflib
import importlib
import pkgutil

import labtests.panels
from labtests.convert import SPECIAL
from labtests.model import Analyte


class RegistryError(Exception):
    """Raised when panel data collides or is malformed."""


class Registry:
    def __init__(self) -> None:
        self._by_id: dict = {}
        self._alias: dict = {}  # lowercased term -> analyte id
        self._panel_modules: dict = {}  # analyte id -> defining module name

        for mod in pkgutil.iter_modules(labtests.panels.__path__):
            name = f"labtests.panels.{mod.name}"
            module = importlib.import_module(name)
            analytes = getattr(module, "ANALYTES", None)
            if analytes is None:
                raise RegistryError(f"{name} defines no ANALYTES tuple")
            for a in analytes:
                self._register(a, module_name=name)

    def _register(self, analyte: Analyte, module_name: str) -> None:
        if not isinstance(analyte, Analyte):
            raise RegistryError(f"{module_name}: non-Analyte entry {analyte!r}")
        key = analyte.id.lower()
        if key in self._by_id:
            raise RegistryError(
                f"duplicate analyte id {analyte.id!r} in {module_name} "
                f"(already defined for {self._by_id[key].name})"
            )
        self._by_id[key] = analyte
        for term in analyte.search_terms():
            if term in self._alias and self._alias[term] != key:
                raise RegistryError(
                    f"alias {term!r} maps to both {self._alias[term]!r} and {key!r}"
                )
            self._alias[term] = key
        self._panel_modules[key] = module_name

    # -- lookup -----------------------------------------------------------

    def get(self, ref: str) -> Analyte:
        """Look up an analyte by canonical id or any alias (case-insensitive)."""
        key = ref.strip().lower()
        if key in self._by_id:
            return self._by_id[key]
        if key in self._alias:
            return self._by_id[self._alias[key]]
        close = difflib.get_close_matches(key, list(self._alias), n=3)
        hint = f" Did you mean: {', '.join(close)}?" if close else ""
        raise KeyError(f"unknown analyte {ref!r}.{hint}")

    def all(self) -> list:
        return sorted(self._by_id.values(), key=lambda a: (a.panel, a.name))

    def panels(self) -> dict:
        """Group analytes by panel name, alphabetical within each panel."""
        out: dict = {}
        for a in self.all():
            out.setdefault(a.panel, []).append(a)
        return out

    def count(self) -> int:
        return len(self._by_id)

    # -- validation (used by tests) ----------------------------------------

    def validate(self) -> list:
        """Return a list of data-quality problems (empty list = clean)."""
        problems: list = []
        for a in self.all():
            where = f"[{a.panel}/{a.id}]"
            if a.us_to_si <= 0:
                problems.append(f"{where} non-positive conversion factor {a.us_to_si}")
            if not a.us_unit or not a.si_unit:
                problems.append(f"{where} missing unit string")
            if not a.sources:
                problems.append(f"{where} no source URL recorded")
            for r in a.ref_us:
                if r.low is not None and r.high is not None and r.low >= r.high:
                    problems.append(f"{where} inverted reference range {r}")
            if a.special and a.special not in SPECIAL:
                problems.append(f"{where} unknown special conversion {a.special!r}")
        return problems
