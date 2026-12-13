"""Timeline plotting: multi-curve charts per panel (matplotlib).

NOTE (teaching): Two layout modes:
  * "grid"   -- one subplot per analyte, stacked on a shared time axis, each
                with its typical-range band and a secondary SI-unit axis when
                the conversion factor differs from 1. This is the default.
  * "overlay" -- every analyte of the panel on ONE chart, normalized to its
                own typical range (0% = range low, 100% = range high). Good for
                spotting which curves drift out of band together.
"""

from __future__ import annotations

import os

os.environ.setdefault("MPLBACKEND", "Agg")  # WHY: headless host (no display)

import matplotlib  # noqa: E402

matplotlib.use("Agg")

import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from datetime import date as _date
from datetime import timedelta as _timedelta
from pathlib import Path  # noqa: E402

from labtests.convert import to_si  # noqa: E402
from labtests.loader import Dataset  # noqa: E402
from labtests.registry import Registry  # noqa: E402

FIG_WIDE_IN = 9.6  # fits a landscape A4/letter page with 1.5 cm margins


def _grouped(ds: Dataset, registry: Registry) -> dict:
    """panel -> ordered {analyte_id: [(date, value)]} for panels that have data."""
    out: dict = {}
    for aid, points in ds.by_analyte().items():
        analyte = registry.get(aid)
        series = [(_date.fromisoformat(p.date), p.value) for p in points]
        out.setdefault(analyte.panel, {})[aid] = series
    return out


def _global_x(ds: Dataset):
    lo, hi = ds.date_range()
    if not lo or not hi:
        return None
    d0, d1 = _date.fromisoformat(lo), _date.fromisoformat(hi)
    pad = max((d1 - d0).days * 0.03, 1)  # keep single-day data from collapsing
    return (d0, d1, pad)


def _style_axis(ax, xlim):
    pad = _timedelta(days=xlim[2] * 2)  # WHY: date - float is invalid; use timedelta
    ax.set_xlim(xlim[0] - pad, xlim[1] + pad)
    ax.xaxis.set_major_locator(mdates.AutoDateLocator(minticks=3, maxticks=8))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    ax.grid(True, alpha=0.25)


def _ref_band(ax, analyte, sex, series_values):
    """Draw the typical-range band; extend one-sided bands to the data."""
    r = analyte.ref_for(sex)
    if r is None:
        return
    lo = r.low
    hi = r.high
    vmin = min(series_values) if series_values else 0.0
    vmax = max(series_values) if series_values else 1.0
    if lo is None:
        lo = min(0.0, vmin)
    if hi is None:
        hi = vmax * 1.15 if vmax > 0 else 1.0
    ax.axhspan(lo, hi, color="#7fbf7f", alpha=0.15, zorder=0)


def _optimal_band(ax, analyte, sex, series_values):
    """Draw the practitioner optimal band (blue, dashed edges) if loaded.

    One-sided optimal bands extend to the data exactly like ``_ref_band`` so a
    cutoff such as 'LDL < 120 optimal' still reads as a ceiling line.
    """
    o = analyte.optimal_for(sex)
    if o is None or (o.low is None and o.high is None):
        return
    vmin = min(series_values) if series_values else 0.0
    vmax = max(series_values) if series_values else 1.0
    lo = o.low if o.low is not None else min(0.0, vmin)
    hi = o.high if o.high is not None else (vmax * 1.15 if vmax > 0 else 1.0)
    ax.axhspan(lo, hi, color="#2c7bb6", alpha=0.18, zorder=0)
    ax.axhline(lo, color="#2c7bb6", linewidth=0.7, linestyle="--", alpha=0.7, zorder=1)
    ax.axhline(hi, color="#2c7bb6", linewidth=0.7, linestyle="--", alpha=0.7, zorder=1)


def _grid_figure(ds: Dataset, registry: Registry, panel: str, series_map: dict):
    n = len(series_map)
    # WHY capped: a landscape A4 page has only ~18 cm of text height; a taller
    # figure cannot be placed and pdflatex leaves blank pages. LaTeX scales to
    # fit on top of this (width+height+keepaspectratio), so keep the cap close
    # to page height to avoid tiny fonts.
    height = min(max(0.95 * n + 0.9, 2.8), 7.2)
    fig, axes = plt.subplots(
        n, 1, sharex=True, figsize=(FIG_WIDE_IN, height), squeeze=False
    )
    fig.suptitle(
        f"{panel} over time - {ds.title}",
        fontsize=13,
        fontweight="bold",
    )
    # WHY axes.flat: subplots(n, 1, squeeze=False) has shape (n, 1), so
    # axes[0] is a one-element ROW -- iterating it would render only the first
    # subplot. axes.flat yields all n axes in order.
    for ax, (aid, series) in zip(axes.flat, series_map.items()):
        analyte = registry.get(aid)
        dates = [d for d, _ in series]
        values = [v for _, v in series]
        _ref_band(ax, analyte, ds.sex, values)
        _optimal_band(ax, analyte, ds.sex, values)
        if len(series) > 1:
            ax.plot(dates, values, marker="o", markersize=4, linewidth=1.4, zorder=3)
        else:
            ax.plot(dates, values, marker="o", markersize=4, zorder=3)
        # WHY title + unit-only label: a long y-label (name + unit) collides
        # with the y tick numbers at this figure size.
        ax.set_title(analyte.name, fontsize=9, loc="left")
        ax.set_ylabel(analyte.us_unit, fontsize=8)
        # Secondary SI axis when the two unit systems actually differ.
        if analyte.us_unit.lower() != analyte.si_unit.lower() and analyte.us_to_si != 1.0:
            f = analyte.us_to_si
            sec = ax.secondary_yaxis(
                "right", functions=(lambda v, f=f: v * f, lambda v, f=f: v / f)
            )
            sec.set_ylabel(analyte.si_unit, fontsize=8)
            sec.tick_params(labelsize=7)
        ax.tick_params(labelsize=7)
    xlim = _global_x(ds)
    if xlim:
        _style_axis(axes.flat[-1], xlim)
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    return fig


def _overlay_figure(ds: Dataset, registry: Registry, panel: str, series_map: dict, warnings: list):
    fig, ax = plt.subplots(figsize=(FIG_WIDE_IN, 5.2))
    fig.suptitle(
        f"{panel} over time (normalized to typical range) - {ds.title}",
        fontsize=13,
        fontweight="bold",
    )
    ax.axhspan(0, 100, color="#7fbf7f", alpha=0.15, zorder=0)
    ax.axhline(100, color="#7fbf7f", linewidth=0.8, alpha=0.6)
    plotted = 0
    for aid, series in series_map.items():
        analyte = registry.get(aid)
        r = analyte.ref_for(ds.sex)
        if r is None or r.low is None or r.high is None:
            warnings.append(
                f"overlay: {analyte.name} skipped (no two-sided typical range)"
            )
            continue
        dates = [d for d, _ in series]
        norm = [(v - r.low) / (r.high - r.low) * 100.0 for _, v in series]
        ax.plot(dates, norm, marker="o", markersize=4, linewidth=1.4, label=analyte.name)
        plotted += 1
    if plotted:
        ax.set_ylabel("% of typical range (0=low, 100=high)")
        ax.legend(fontsize=8, ncol=3, loc="upper left")
    else:
        ax.text(0.5, 0.5, "no analytes with two-sided ranges", ha="center")
    xlim = _global_x(ds)
    if xlim:
        _style_axis(ax, xlim)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    return fig


def build_figures(ds: Dataset, registry: Registry, mode: str = "grid") -> tuple:
    """Build one figure per panel that has data.

    Returns (figures: dict panel -> Figure, warnings: list[str]).
    """
    if mode not in ("grid", "overlay"):
        raise ValueError(f"mode must be 'grid' or 'overlay' (got {mode!r})")
    grouped = _grouped(ds, registry)
    figures: dict = {}
    warnings: list = []
    for panel, series_map in sorted(grouped.items()):
        if mode == "grid":
            figures[panel] = _grid_figure(ds, registry, panel, series_map)
        else:
            figures[panel] = _overlay_figure(ds, registry, panel, series_map, warnings)
    return figures, warnings


def save_figures(figures: dict, outdir, fmt: str = "pdf") -> dict:
    """Save figures as vector PDFs; returns panel -> file path."""
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    paths: dict = {}
    for panel, fig in figures.items():
        slug = panel.lower().replace(" ", "_").replace("&", "and")
        path = outdir / f"panel_{slug}.{fmt}"
        fig.savefig(path, format=fmt)
        plt.close(fig)
        paths[panel] = path
    return paths
