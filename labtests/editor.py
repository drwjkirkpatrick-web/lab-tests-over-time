"""Point editing: add, update, delete, and list results in a Dataset.

NOTE (teaching): These functions mutate the in-memory Dataset; the CLI layer
owns load/save. All values entered are canonicalized to US conventional units
on the way in, so a file never mixes units for the same analyte.
"""

from __future__ import annotations

from typing import Optional

from labtests.convert import to_si, to_us, unit_side
from labtests.loader import Dataset, LoaderError, Point
from labtests.registry import Registry


def _resolve(registry: Registry, analyte_ref: str):
    try:
        return registry.get(analyte_ref)
    except KeyError as e:
        raise ValueError(str(e))


def _check_date(date_str: str) -> str:
    from datetime import date as _date

    try:
        _date.fromisoformat(date_str)
    except ValueError as e:
        raise ValueError(f"bad date {date_str!r} ({e})")
    return date_str


def _find(ds: Dataset, date_str: str, analyte_ref: str, registry: Registry) -> Point:
    analyte = _resolve(registry, analyte_ref)
    for p in ds.points:
        if p.date == date_str and p.analyte == analyte.id:
            return p
    raise ValueError(f"no point for {analyte.name} on {date_str}")


def add_point(
    ds: Dataset,
    registry: Registry,
    date: str,
    analyte_ref: str,
    value: float,
    unit: Optional[str] = None,
    note: str = "",
) -> str:
    """Add a result. Returns a human-readable confirmation."""
    _check_date(date)
    analyte = _resolve(registry, analyte_ref)
    side = unit_side(analyte, unit or "us")
    us_value = float(value) if side == "us" else to_us(analyte, float(value))
    if any(p.date == date and p.analyte == analyte.id for p in ds.points):
        raise ValueError(
            f"{analyte.name} already has a result on {date}; use 'update' instead"
        )
    ds.points.append(Point(date=date, analyte=analyte.id, value=us_value, note=note))
    ds.points.sort(key=lambda x: (x.date, x.analyte))
    si_value = to_si(analyte, us_value)
    origin = "" if side == "us" else f" (entered as {value:g} {analyte.si_unit})"
    return (
        f"added {analyte.name} {date}: {us_value:g} {analyte.us_unit} "
        f"= {si_value:g} {analyte.si_unit}{origin}"
    )


def update_point(
    ds: Dataset,
    registry: Registry,
    date: str,
    analyte_ref: str,
    value: Optional[float] = None,
    unit: Optional[str] = None,
    new_date: Optional[str] = None,
    note: Optional[str] = None,
) -> str:
    """Edit an existing result's value, date, or note (only what is provided)."""
    point = _find(ds, date, analyte_ref, registry)
    analyte = registry.get(point.analyte)
    changed = []
    if value is not None:
        side = unit_side(analyte, unit or "us")
        us_value = float(value) if side == "us" else to_us(analyte, float(value))
        point.value = us_value
        si_value = to_si(analyte, us_value)
        changed.append(f"value -> {us_value:g} {analyte.us_unit} = {si_value:g} {analyte.si_unit}")
    if new_date is not None:
        _check_date(new_date)
        if any(p.date == new_date and p.analyte == point.analyte for p in ds.points):
            raise ValueError(f"{analyte.name} already has a result on {new_date}")
        old = point.date
        point.date = new_date
        changed.append(f"date {old} -> {new_date}")
    if note is not None:
        point.note = note
        changed.append("note updated")
    if not changed:
        raise ValueError("nothing to update (give --value, --new-date, or --note)")
    ds.points.sort(key=lambda x: (x.date, x.analyte))
    return f"updated {analyte.name} {point.date}: " + "; ".join(changed)


def delete_point(ds: Dataset, registry: Registry, date: str, analyte_ref: str) -> str:
    """Remove a result. Returns a confirmation."""
    point = _find(ds, date, analyte_ref, registry)
    analyte = registry.get(point.analyte)
    ds.points.remove(point)
    return f"deleted {analyte.name} {date}"


def list_points(
    ds: Dataset,
    registry: Registry,
    panel: Optional[str] = None,
) -> list:
    """Rows for display: date, analyte, US value, SI value, panel, note."""
    rows = []
    for p in sorted(ds.points, key=lambda x: (x.date, x.analyte)):
        analyte = registry.get(p.analyte)
        if panel and analyte.panel.lower() != panel.strip().lower():
            continue
        rows.append(
            {
                "date": p.date,
                "analyte": analyte.name,
                "panel": analyte.panel,
                "us": f"{p.value:g} {analyte.us_unit}",
                "si": f"{to_si(analyte, p.value):g} {analyte.si_unit}",
                "note": p.note,
            }
        )
    return rows
