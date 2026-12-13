"""Report pipeline tests: figures, LaTeX generation, and PDF compilation."""

import shutil

import pytest

from labtests.latex import compile_pdf, generate_report
from labtests.loader import Dataset, Point
from labtests.plot import build_figures, save_figures
from labtests.registry import Registry


@pytest.fixture()
def reg():
    return Registry()


def _real_dataset(title, sex, points):
    d = Dataset(title=title, sex=sex)
    for p in points:
        d.points.append(
            Point(date=p["date"], analyte=p["analyte"], value=p["value"], note=p.get("note", ""))
        )
    return d


def test_grid_figures_and_pdf(tmp_path, reg):
    ds = _real_dataset("Synthetic test patient", "M", [
        {"date": d, "analyte": a, "value": v}
        for a, series in (("ldl_c", [138, 126, 118, 104]), ("hdl_c", [36, 40, 44, 49]))
        for d, v in zip(["2024-01-15", "2024-06-15", "2025-01-15", "2025-06-15"], series)
    ])
    figures, warnings = build_figures(ds, reg, mode="grid")
    assert "Lipids" in figures
    assert warnings == []
    paths = save_figures(figures, tmp_path)
    assert paths["Lipids"].exists()


def test_overlay_mode_warns_on_one_sided_ranges(tmp_path, reg):
    ds = _real_dataset("Synthetic test patient", "M", [
        {"date": "2024-01-15", "analyte": "ldl_c", "value": 120},
        {"date": "2024-06-15", "analyte": "ldl_c", "value": 110},
    ])
    figures, warnings = build_figures(ds, reg, mode="overlay")
    assert "Lipids" in figures
    assert any("skipped" in w for w in warnings)


def test_tex_contains_disclaimer_and_charts(tmp_path, reg):
    ds = _real_dataset("Synthetic test patient", "M", [
        {"date": "2024-01-15", "analyte": "ldl_c", "value": 130},
    ])
    figures, _ = build_figures(ds, reg, mode="grid")
    paths = save_figures(figures, tmp_path)
    tex = generate_report(ds, reg, paths, mode="grid")
    assert "NOT DIAGNOSTIC" in tex
    assert "includegraphics" in tex
    assert "Synthetic test patient" in tex


@pytest.mark.skipif(shutil.which("pdflatex") is None, reason="pdflatex not installed")
def test_full_pdf_compiles(tmp_path, reg):
    ds = _real_dataset("Synthetic test patient", "M", [
        {"date": d, "analyte": a, "value": v}
        for a, series in (("ldl_c", [138, 126, 118, 104]), ("hdl_c", [36, 40, 44, 49]))
        for d, v in zip(["2024-01-15", "2024-06-15", "2025-01-15", "2025-06-15"], series)
    ])
    figures, _ = build_figures(ds, reg, mode="grid")
    paths = save_figures(figures, tmp_path)
    tex_path = tmp_path / "report.tex"
    tex_path.write_text(generate_report(ds, reg, paths, mode="grid"))
    pdf = compile_pdf(tex_path)
    assert pdf.exists()
    assert pdf.stat().st_size > 10_000
