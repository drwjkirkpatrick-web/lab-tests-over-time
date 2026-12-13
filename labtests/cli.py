"""Command-line interface for lab-tests-over-time.

Examples:
    labtests init data/me.json --title "My labs" --sex M
    labtests add data/me.json --date 2024-01-10 --analyte ldl --value 130
    labtests add data/me.json --date 2024-01-10 --analyte glucose --value 5.6 --unit si
    labtests update data/me.json --date 2024-01-10 --analyte ldl --value 126
    labtests delete data/me.json --date 2024-01-10 --analyte ldl
    labtests list data/me.json --panel Lipids
    labtests convert --analyte ldl --value 130
    labtests panels
    labtests plot data/me.json --out out/figs --mode grid
    labtests report data/me.json --out out/report
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from labtests import __version__
from labtests import editor
from labtests.convert import to_si, to_us, unit_side
from labtests.latex import compile_pdf, generate_report
from labtests.loader import Dataset, LoaderError, load, save
from labtests.plot import build_figures, save_figures
from labtests.registry import Registry, RegistryError

DEFAULT_OPTIMAL = "data/optimal_ranges.json"


def _registry(args) -> Registry:
    """Registry with practitioner optimal ranges overlaid, when available.

    Pass ``--optimal none`` to build figures/reports with typical ranges only;
    pass a path to use a different settings file.
    """
    reg = Registry()
    path = getattr(args, "optimal", DEFAULT_OPTIMAL)
    if path == "none":
        return reg
    p = Path(path)
    if not p.exists():
        print(f"note: no optimal settings at {p} (typical ranges only)", file=sys.stderr)
        return reg
    n = reg.load_optimal(p)
    print(f"note: optimal ranges loaded for {n} analytes from {p}", file=sys.stderr)
    return reg


def _cmd_init(args) -> int:
    path = Path(args.file)
    if path.exists():
        print(f"error: {path} already exists")
        return 1
    path.parent.mkdir(parents=True, exist_ok=True)
    ds = Dataset(title=args.title, sex=args.sex, points=[])
    save(path, ds)
    print(f"created {path}")
    return 0


def _cmd_add(args) -> int:
    ds = load(args.file)
    msg = editor.add_point(ds, Registry(), args.date, args.analyte, args.value, args.unit, args.note or "")
    save(args.file, ds)
    print(msg)
    return 0


def _cmd_update(args) -> int:
    ds = load(args.file)
    msg = editor.update_point(
        ds, Registry(), args.date, args.analyte,
        value=args.value, unit=args.unit, new_date=args.new_date, note=args.note,
    )
    save(args.file, ds)
    print(msg)
    return 0


def _cmd_delete(args) -> int:
    ds = load(args.file)
    msg = editor.delete_point(ds, Registry(), args.date, args.analyte)
    save(args.file, ds)
    print(msg)
    return 0


def _cmd_list(args) -> int:
    ds = load(args.file)
    rows = editor.list_points(ds, Registry(), panel=args.panel)
    if not rows:
        print("no points" + (f" in panel {args.panel}" if args.panel else ""))
        return 0
    name_w = max(len(r["analyte"]) for r in rows)
    for r in rows:
        note = f"  [{r['note']}]" if r["note"] else ""
        print(f"{r['date']}  {r['analyte']:<{name_w}}  {r['us']:<16}  {r['si']:<16}  ({r['panel']}){note}")
    print(f"\n{len(rows)} point(s)")
    return 0


def _cmd_convert(args) -> int:
    reg = _registry(args)
    analyte = reg.get(args.analyte)
    side = unit_side(analyte, args.unit or "us")
    if side == "us":
        us = float(args.value)
        si = to_si(analyte, us)
    else:
        si = float(args.value)
        us = to_us(analyte, si)
    print(f"{analyte.name} ({analyte.panel})")
    print(f"  US: {us:g} {analyte.us_unit}")
    print(f"  SI: {si:g} {analyte.si_unit}")
    r = analyte.ref_for(None)
    if r:
        print(f"  typical adult range: {r.label(analyte.us_unit)}")
    o = analyte.optimal_for(None)
    if o:
        print(f"  optimal range (settings): {o.label(analyte.us_unit)}")
    if analyte.note:
        print(f"  note: {analyte.note}")
    return 0


def _cmd_panels(args) -> int:
    reg = Registry()
    for panel, analytes in reg.panels().items():
        ids = ", ".join(a.id for a in analytes[:5])
        more = f" (+{len(analytes) - 5} more)" if len(analytes) > 5 else ""
        print(f"{panel:<28} {len(analytes):>3} analytes: {ids}{more}")
    print(f"\n{reg.count()} analytes total")
    return 0


def _cmd_plot(args) -> int:
    ds = load(args.file)
    figures, warnings = build_figures(ds, _registry(args), mode=args.mode)
    if not figures:
        print("no data to plot")
        return 0
    paths = save_figures(figures, args.out, fmt=args.format)
    for panel, path in sorted(paths.items()):
        print(f"{panel}: {path}")
    for w in warnings:
        print(f"warning: {w}")
    return 0


def _cmd_report(args) -> int:
    ds = load(args.file)
    registry = _registry(args)
    figures, warnings = build_figures(ds, registry, mode=args.mode)
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    # Figures sit next to report.tex so \includegraphics resolves by name.
    fig_paths = save_figures(figures, outdir) if figures else {}
    tex = generate_report(ds, registry, fig_paths, mode=args.mode)
    tex_path = outdir / "report.tex"
    tex_path.write_text(tex)
    pdf = compile_pdf(tex_path)
    for w in warnings:
        print(f"warning: {w}")
    print(f"report: {pdf}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="labtests",
        description="Blood-test timelines: US/SI conversion, point editing, LaTeX PDF reports. NOT DIAGNOSTIC.",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    p.add_argument(
        "--optimal",
        default=DEFAULT_OPTIMAL,
        help="optimal-range settings file ('none' disables; default: %(default)s)",
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("init", help="create a new data file")
    sp.add_argument("file")
    sp.add_argument("--title", default="Lab timeline")
    sp.add_argument("--sex", choices=["M", "F"], default=None)
    sp.set_defaults(func=_cmd_init)

    sp = sub.add_parser("add", help="add a result")
    sp.add_argument("file")
    sp.add_argument("--date", required=True, help="draw date, YYYY-MM-DD")
    sp.add_argument("--analyte", required=True, help="analyte id or alias (e.g. ldl, hdl, glucose)")
    sp.add_argument("--value", required=True, type=float)
    sp.add_argument("--unit", default=None, help="as entered: 'us'/'si' or the exact unit string")
    sp.add_argument("--note", default=None, help="free-text note (e.g. 'fasting')")
    sp.set_defaults(func=_cmd_add)

    sp = sub.add_parser("update", help="edit an existing result")
    sp.add_argument("file")
    sp.add_argument("--date", required=True)
    sp.add_argument("--analyte", required=True)
    sp.add_argument("--value", type=float, default=None, help="new value (interpreted with --unit)")
    sp.add_argument("--unit", default=None, help="unit for --value (as entered)")
    sp.add_argument("--new-date", default=None, help="move the draw date")
    sp.add_argument("--note", default=None, help="replace the note (empty string clears it)")
    sp.set_defaults(func=_cmd_update)

    sp = sub.add_parser("delete", help="remove a result")
    sp.add_argument("file")
    sp.add_argument("--date", required=True)
    sp.add_argument("--analyte", required=True)
    sp.set_defaults(func=_cmd_delete)

    sp = sub.add_parser("list", help="list results (shows US and SI side by side)")
    sp.add_argument("file")
    sp.add_argument("--panel", default=None)
    sp.set_defaults(func=_cmd_list)

    sp = sub.add_parser("convert", help="one-shot unit conversion")
    sp.add_argument("--analyte", required=True)
    sp.add_argument("--value", required=True, type=float)
    sp.add_argument("--unit", default=None)
    sp.set_defaults(func=_cmd_convert)

    sub.add_parser("panels", help="list all panels and analyte counts").set_defaults(func=_cmd_panels)

    sp = sub.add_parser("plot", help="render per-panel timeline charts")
    sp.add_argument("file")
    sp.add_argument("--out", default="out/figs")
    sp.add_argument("--mode", choices=["grid", "overlay"], default="grid")
    sp.add_argument("--format", choices=["pdf", "png"], default="pdf")
    sp.set_defaults(func=_cmd_plot)

    sp = sub.add_parser("report", help="full landscape LaTeX PDF report")
    sp.add_argument("file")
    sp.add_argument("--out", default="out/report")
    sp.add_argument("--mode", choices=["grid", "overlay"], default="grid")
    sp.set_defaults(func=_cmd_report)

    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except (LoaderError, RegistryError, ValueError, KeyError, RuntimeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
