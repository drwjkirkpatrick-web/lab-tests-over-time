"""Load and save patient data files (JSON).

NOTE (teaching): Every data file is a small JSON document:

    {
      "title": "My labs",
      "sex": "M",                      // optional; picks sex-specific ranges
      "points": [
        {"date": "2024-01-10", "analyte": "ldl", "value": 130},
        {"date": "2024-06-01", "analyte": "glucose", "value": 5.6, "unit": "mmol/L"}
      ]
    }

On load, every point is *canonicalized*: the analyte alias is resolved to a
canonical id and the value is converted to US conventional units. Files are
saved sorted by (date, analyte) so diffs stay readable.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import date as _date
from pathlib import Path
from typing import Optional

from labtests.convert import to_us, unit_side
from labtests.registry import Registry


class LoaderError(Exception):
    """Raised when a data file is malformed or contains conflicts."""


@dataclass
class Point:
    date: str        # ISO YYYY-MM-DD
    analyte: str     # canonical analyte id
    value: float     # in US conventional units
    note: str = ""


@dataclass
class Dataset:
    title: str = "Lab timeline"
    sex: Optional[str] = None
    points: list = field(default_factory=list)

    def by_analyte(self) -> dict:
        """Points grouped by analyte id, sorted by date within each group."""
        out: dict = {}
        for p in sorted(self.points, key=lambda x: (x.date, x.analyte)):
            out.setdefault(p.analyte, []).append(p)
        return out

    def date_range(self) -> tuple:
        """(earliest, latest) ISO date strings across the dataset."""
        if not self.points:
            return ("", "")
        ds = sorted(p.date for p in self.points)
        return (ds[0], ds[-1])


def _normalize_point(raw: dict, registry: Registry, where: str) -> tuple:
    if not isinstance(raw, dict):
        raise LoaderError(f"{where}: point is not an object: {raw!r}")
    missing = [k for k in ("date", "analyte", "value") if k not in raw]
    if missing:
        raise LoaderError(f"{where}: point missing {missing}: {raw!r}")

    # WHY fromisoformat: rejects 2024-1-5 and 2024/01/05 before they reach plots.
    try:
        _date.fromisoformat(str(raw["date"]))
    except ValueError as e:
        raise LoaderError(f"{where}: bad date {raw['date']!r} ({e})")

    try:
        analyte = registry.get(str(raw["analyte"]))
    except KeyError as e:
        raise LoaderError(f"{where}: {e}")

    try:
        value = float(raw["value"])
    except (TypeError, ValueError):
        raise LoaderError(f"{where}: value is not a number: {raw['value']!r}")

    unit = raw.get("unit") or "us"
    try:
        side = unit_side(analyte, str(unit))
    except ValueError as e:
        raise LoaderError(f"{where}: {e}")

    # Canonical storage: everything in US conventional units.
    us_value = value if side == "us" else to_us(analyte, value)
    note = str(raw.get("note") or "")
    return Point(date=str(raw["date"]), analyte=analyte.id, value=us_value, note=note), side


def load(path, registry: Optional[Registry] = None) -> Dataset:
    """Load a JSON data file into a canonicalized Dataset."""
    path = Path(path)
    if not path.exists():
        raise LoaderError(f"no such data file: {path}")
    registry = registry or Registry()
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        raise LoaderError(f"{path}: invalid JSON ({e})")

    if not isinstance(data, dict) or "points" not in data:
        raise LoaderError(f"{path}: expected a JSON object with a 'points' list")

    sex = data.get("sex")
    if sex not in (None, "M", "F"):
        raise LoaderError(f"{path}: 'sex' must be 'M', 'F', or absent (got {sex!r})")

    ds = Dataset(title=str(data.get("title") or "Lab timeline"), sex=sex)
    seen: set = set()
    for i, raw in enumerate(data["points"]):
        point, _side = _normalize_point(raw, registry, f"{path}: point {i}")
        key = (point.date, point.analyte)
        # WHY: (date, analyte) is the editing key; a silent duplicate would make
        # "update" and "delete" ambiguous later.
        if key in seen:
            raise LoaderError(
                f"{path}: duplicate point {point.analyte} on {point.date}; "
                "edit the existing entry instead"
            )
        seen.add(key)
        ds.points.append(point)

    ds.points.sort(key=lambda x: (x.date, x.analyte))
    return ds


def save(path, ds: Dataset) -> None:
    """Write a Dataset back as readable JSON (sorted, indented)."""
    path = Path(path)
    data = {
        "title": ds.title,
        "sex": ds.sex,
        "points": [
            {
                "date": p.date,
                "analyte": p.analyte,
                "value": p.value,
                **({"note": p.note} if p.note else {}),
            }
            for p in sorted(ds.points, key=lambda x: (x.date, x.analyte))
        ],
    }
    path.write_text(json.dumps(data, indent=2) + "\n")
