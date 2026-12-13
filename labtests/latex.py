"""Landscape LaTeX report generation + pdflatex compilation.

NOTE (teaching): The report is a single self-contained .tex (landscape A4)
with three parts:
  1. A summary longtable -- latest value per analyte in BOTH unit systems,
     the change versus the previous draw, and the typical adult range.
  2. One chart page per panel (vector PDFs made by plot.py).
  3. An appendix longtable with every data point.
Every page footer repeats the non-diagnostic disclaimer.
"""

from __future__ import annotations

import shutil
import subprocess
from datetime import date as _date
from pathlib import Path

from labtests.convert import to_si
from labtests.loader import Dataset
from labtests.registry import Registry

_SPECIALS = {
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
    "\\": r"\textbackslash{}",
}

# WHY: panel data carries real Unicode (µ, ×, ×10⁹/L superscripts, –, →),
# and pdfTeX is NOT a Unicode engine -- unescaped characters abort the build.
_UNICODE_MAP = {
    "⁰": r"\textsuperscript{0}",
    "¹": r"\textsuperscript{1}",
    "²": r"\textsuperscript{2}",
    "³": r"\textsuperscript{3}",
    "⁴": r"\textsuperscript{4}",
    "⁵": r"\textsuperscript{5}",
    "⁶": r"\textsuperscript{6}",
    "⁷": r"\textsuperscript{7}",
    "⁸": r"\textsuperscript{8}",
    "⁹": r"\textsuperscript{9}",
    "µ": r"\textmu{}",
    "×": r"$\times$",
    "→": r"$\rightarrow$",
    "−": "-",
    "–": "--",
    "—": "---",
    "≥": r"$\geq$",
    "≤": r"$\leq$",
    "≠": r"$\neq$",
    "≈": r"$\approx$",
    "°": r"\textdegree{}",
}
_SPECIALS.update(_UNICODE_MAP)


def _esc(text) -> str:
    out = []
    for ch in str(text):
        out.append(_SPECIALS.get(ch, ch))
    return "".join(out)


def _fmt(v: float) -> str:
    return f"{v:g}"


def _latest_per_analyte(ds: Dataset, registry: Registry) -> list:
    """(analyte, latest point, previous point or None) for the summary table."""
    rows = []
    for aid, points in ds.by_analyte().items():
        rows.append((registry.get(aid), points[-1], points[-2] if len(points) > 1 else None))
    return sorted(rows, key=lambda r: (r[0].panel, r[0].name))


def generate_report(ds: Dataset, registry: Registry, fig_paths: dict, mode: str = "grid") -> str:
    """Render the full LaTeX document as a string."""
    today = _date.today().isoformat()
    lo, hi = ds.date_range()
    span = f"{lo} to {hi}" if lo else "no data"
    sex_line = f", sex {ds.sex} (ranges shown for {ds.sex})" if ds.sex else ", sex not set (any-adult ranges)"

    lines: list = []
    a = lines.append

    a(r"\documentclass[10pt]{article}")
    a(r"\usepackage[landscape,margin=1.5cm,a4paper]{geometry}")
    a(r"\usepackage[T1]{fontenc}")
    a(r"\usepackage{textcomp}")  # \textmu and friends for Unicode units
    a(r"\usepackage{graphicx}")
    a(r"\usepackage{booktabs}")
    a(r"\usepackage{longtable}")
    a(r"\usepackage{fancyhdr}")
    a(r"\usepackage{xcolor}")
    a(r"\pagestyle{fancy}")
    a(r"\fancyhf{}")
    a(
        r"\fancyfoot[C]{\footnotesize lab-tests-over-time -- NOT DIAGNOSTIC: "
        r"visualization aide only. Typical ranges vary by laboratory, method, age, and sex. Page \thepage}"
    )
    a(r"\renewcommand{\headrulewidth}{0pt}")
    a(r"\setlength{\parskip}{4pt}")
    a(r"\begin{document}")

    # -- header ------------------------------------------------------------
    a(r"\begin{center}")
    a(rf"{{\LARGE\bfseries {_esc(ds.title)}}}\\[3pt]")
    a(
        rf"\small Generated {today} \textbar\ {len(ds.points)} results "
        rf"\textbar\ span {span}\textbar\ {len(fig_paths)} panels charted{sex_line} "
        rf"\textbar\ layout: {mode}"
    )
    a(r"\end{center}")

    a(
        r"\noindent\colorbox{gray!15}{\parbox{\dimexpr\textwidth-2\fboxsep}{"
        r"\textbf{Not a diagnostic report.} This document only visualizes laboratory "
        r"results over time. Reference bands are typical adult values that vary by "
        r"laboratory, method, age, and sex. Interpretation requires a licensed "
        r"practitioner.}}"
    )

    # -- summary table -------------------------------------------------------
    a(r"\section*{Summary: latest result per analyte (both unit systems)}")
    a(r"{\small")
    a(r"\begin{longtable}{lllllllr}")
    a(r"\toprule")
    a(r"Panel & Analyte & Latest & US value & SI value & Typical range & Optimal & Points \\")
    a(r"\midrule\endhead")
    for analyte, latest, prev in _latest_per_analyte(ds, registry):
        r = analyte.ref_for(ds.sex)
        rng = _esc(r.label(analyte.us_unit)) if r else "--"
        o = analyte.optimal_for(ds.sex)
        opt = _esc(o.label(analyte.us_unit)) if o else "--"
        change = ""
        if prev is not None:
            change = f"{latest.value - prev.value:+g}"
        a(
            rf"{_esc(analyte.panel)} & {_esc(analyte.name)} & {latest.date} & "
            rf"{_fmt(latest.value)} {_esc(analyte.us_unit)} & "
            rf"{_fmt(to_si(analyte, latest.value))} {_esc(analyte.si_unit)} & "
            rf"{rng} & {opt} & {len(ds.by_analyte()[analyte.id])} \\"
        )
        if change:
            a(rf"\multicolumn{{4}}{{r}}{{\footnotesize\itshape change vs previous draw: {change} {_esc(analyte.us_unit)}}} \\")
    a(r"\bottomrule")
    a(r"\end{longtable}}")

    # -- charts ---------------------------------------------------------------
    a(r"\section*{Timelines}")
    a(
        r"\noindent\footnotesize Green band: typical adult range. "
        r"Blue dashed band: practitioner optimal range (loaded from settings, "
        r"when available). Not diagnostic."
    )
    for panel, fig_path in sorted(fig_paths.items()):
        a(rf"\subsection*{{{_esc(panel)}}}")
        rel = Path(fig_path).name
        # WHY both constraints + keepaspectratio: scales the image to the
        # smaller of the two limits so any figure fits the landscape page.
        a(r"\includegraphics[width=\textwidth,height=\textheight,keepaspectratio]{" + rel + "}")
        a(r"\clearpage")

    # -- appendix: all points --------------------------------------------------
    a(r"\section*{Appendix: all data points}")
    a(r"{\small")
    a(r"\begin{longtable}{llllll}")
    a(r"\toprule")
    a(r"Date & Analyte & Panel & Value (US) & Value (SI) & Note \\")
    a(r"\midrule\endhead")
    for p in sorted(ds.points, key=lambda x: (x.date, x.analyte)):
        analyte = registry.get(p.analyte)
        a(
            rf"{p.date} & {_esc(analyte.name)} & {_esc(analyte.panel)} & "
            rf"{_fmt(p.value)} {_esc(analyte.us_unit)} & "
            rf"{_fmt(to_si(analyte, p.value))} {_esc(analyte.si_unit)} & "
            rf"{_esc(p.note)} \\"
        )
    a(r"\bottomrule")
    a(r"\end{longtable}}")

    a(r"\end{document}")
    return "\n".join(lines) + "\n"


def compile_pdf(tex_path, passes: int = 2) -> Path:
    """Compile report.tex with pdflatex (two passes for longtable widths)."""
    tex_path = Path(tex_path)
    if shutil.which("pdflatex") is None:
        raise RuntimeError("pdflatex not found on PATH (install TeX Live)")
    pdf = tex_path.with_suffix(".pdf")
    for _ in range(passes):
        proc = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex_path.name],
            cwd=tex_path.parent,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            log = tex_path.with_suffix(".log")
            tail = ""
            if log.exists():
                tail = "\n".join(log.read_text(errors="replace").splitlines()[-25:])
            raise RuntimeError(f"pdflatex failed (exit {proc.returncode}):\n{tail}")
    if not pdf.exists():
        raise RuntimeError("pdflatex reported success but no PDF was produced")
    return pdf
