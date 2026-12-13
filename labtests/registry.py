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
import json
import pkgutil
from dataclasses import replace
from pathlib import Path

import labtests.panels
from labtests.convert import SPECIAL
from labtests.model import Analyte, RefRange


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

    # -- optimal-range settings overlay -------------------------------------

    def load_optimal(self, path) -> int:
        """Overlay practitioner optimal ranges from a JSON settings file.

        WHY an overlay file: researched typical ranges and practitioner-chosen
        optimal targets are different kinds of truth. Panel modules stay pure
        research data; this file is user settings in US units only. SI values
        are computed on demand from the same factors, so the two systems can
        never drift apart.

        Shape (a missing bound is open-ended; M/F make it sex-specific)::

            {"optimal": {"glucose": {"low": 80, "high": 100},
                         "uric_acid": {"M": {"low": 3.5, "high": 5.9},
                                       "F": {"low": 3.0, "high": 5.5}},
                         "ldl_c": {"high": 120}}}

        Returns how many analytes received an optimal band.
        """
        path = Path(path)
        try:
            data = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError) as e:
            raise RegistryError(f"{path}: cannot read optimal settings ({e})")
        entries = data.get("optimal")
        if not isinstance(entries, dict):
            raise RegistryError(f"{path}: expected an 'optimal' object")
        applied = 0
        for key, spec in entries.items():
            try:
                analyte = self.get(key)
            except KeyError as e:
                raise RegistryError(f"{path}: {e}")
            ranges = []
            for sex, bounds in self._optimal_bounds(str(key), spec):
                for side in ("low", "high"):
                    v = bounds.get(side)
                    if v is None:
                        continue
                    try:
                        float(v)
                    except (TypeError, ValueError):
                        raise RegistryError(
                            f"{path}: optimal/{key}: {side}={v!r} is not a number"
                        )
                if bounds.get("low") is None and bounds.get("high") is None:
                    raise RegistryError(f"{path}: optimal/{key}: at least one bound required")
                lo_v, hi_v = bounds.get("low"), bounds.get("high")
                if lo_v is not None and hi_v is not None and float(lo_v) >= float(hi_v):
                    raise RegistryError(
                        f"{path}: optimal/{key}: inverted range {lo_v}-{hi_v}"
                    )
                ranges.append(
                    RefRange(low=bounds.get("low"), high=bounds.get("high"), sex=sex)
                )
            self._by_id[analyte.id] = replace(analyte, optimal_us=tuple(ranges))
            applied += 1
        return applied

    @staticmethod
    def _optimal_bounds(key: str, spec) -> list:
        """Normalize a settings entry to [(sex_or_None, bounds_dict), ...]."""
        if not isinstance(spec, dict):
            raise RegistryError(f"optimal/{key}: expected an object, got {spec!r}")
        if "M" in spec or "F" in spec:
            out = []
            for sex in ("M", "F"):
                bounds = spec.get(sex)
                if bounds is None:
                    continue
                if not isinstance(bounds, dict):
                    raise RegistryError(f"optimal/{key}/{sex}: expected an object")
                out.append((sex, bounds))
            if not out:
                raise RegistryError(f"optimal/{key}: sex-specific entry with no M/F bounds")
            return out
        return [(None, spec)]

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
            for r in a.optimal_us:
                if r.low is not None and r.high is not None and r.low >= r.high:
                    problems.append(f"{where} inverted optimal range {r}")
                if r.low is None and r.high is None:
                    problems.append(f"{where} optimal range with no bounds {r}")
            if a.special and a.special not in SPECIAL:
                problems.append(f"{where} unknown special conversion {a.special!r}")
        return problems
