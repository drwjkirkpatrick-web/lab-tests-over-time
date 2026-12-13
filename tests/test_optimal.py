"""Optimal-range settings: overlay loading, validation, and display wiring."""

import json
from pathlib import Path

import pytest

from labtests.convert import to_si
from labtests.latex import generate_report
from labtests.loader import Dataset, Point
from labtests.plot import build_figures
from labtests.registry import Registry, RegistryError

SETTINGS = Path(__file__).resolve().parent.parent / "data" / "optimal_ranges.json"


@pytest.fixture()
def reg():
    r = Registry()
    r.load_optimal(SETTINGS)
    return r


def _ds():
    return Dataset(
        title="optimal demo",
        sex="M",
        points=[
            Point("2026-01-01", "glucose", 92.0),
            Point("2026-04-01", "glucose", 96.0),
            Point("2026-01-01", "tsh", 1.8),
            Point("2026-04-01", "tsh", 2.2),
        ],
    )


def test_settings_cover_the_form(reg):
    # 130 researched analytes + t3_uptake added for the form.
    assert reg.count() == 131
    with_optimal = [a.id for a in reg.all() if a.optimal_us]
    assert len(with_optimal) == 52
    # Every overlay entry targets a real analyte and no band is malformed.
    assert reg.validate() == []


def test_practitioner_decisions_stored(reg):
    tc = reg.get("total_cholesterol").optimal_for(None)
    assert (tc.low, tc.high) == (150.0, 200.0)  # tightened from form's 150-220
    tsh = reg.get("tsh").optimal_for(None)
    assert (tsh.low, tsh.high) == (0.5, 2.5)  # chosen over form's 2.0-4.4
    ag = reg.get("ag_ratio").optimal_for(None)
    assert (ag.low, ag.high) == (1.4, 2.1)  # US sheet beats SI sheet
    bcr = reg.get("bun_creatinine_ratio").optimal_for(None)
    assert (bcr.low, bcr.high) == (10.0, 16.0)


def test_fti_t7_excluded(reg):
    # The form's FTI/T-7 row was removed from the project by decision.
    with pytest.raises(KeyError):
        reg.get("fti_t7")


def test_t3_uptake_added_with_form_optimal(reg):
    a = reg.get("t3_uptake")
    assert a.us_unit == "%"
    assert (a.ref_for(None).low, a.ref_for(None).high) == (22.0, 39.0)
    o = a.optimal_for(None)
    assert (o.low, o.high) == (27.0, 37.0)


def test_sex_specific_and_one_sided(reg):
    ua = reg.get("uric_acid")
    assert (ua.optimal_for("M").low, ua.optimal_for("M").high) == (3.5, 5.9)
    assert (ua.optimal_for("F").low, ua.optimal_for("F").high) == (3.0, 5.5)
    ldl = reg.get("ldl_c").optimal_for(None)
    assert ldl.low is None and ldl.high == 120.0  # '<120 optimal'
    hdl = reg.get("hdl_c").optimal_for(None)
    assert hdl.low == 55.0 and hdl.high is None  # '>55 optimal'
    # A generic band must still win for the un-set sex.
    assert reg.get("hemoglobin").optimal_for("M").low == 14.0


def test_si_optimal_computed_not_stored(reg):
    """SI optimal = US optimal x factor (IFCC equation for HbA1c) - no drift."""
    g = reg.get("glucose")
    o = g.optimal_for(None)
    assert to_si(g, o.low) == pytest.approx(4.44, abs=0.005)
    assert to_si(g, o.high) == pytest.approx(5.55, abs=0.005)
    a1c = reg.get("hba1c")
    oa = a1c.optimal_for(None)
    assert to_si(a1c, oa.low) == pytest.approx(4.1 * 10.93 - 23.5, abs=0.01)
    assert to_si(a1c, oa.high) == pytest.approx(5.7 * 10.93 - 23.5, abs=0.01)


def test_unknown_id_rejected(tmp_path):
    r = Registry()
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"optimal": {"no_such_analyte": {"low": 1, "high": 2}}}))
    with pytest.raises(RegistryError, match="unknown analyte"):
        r.load_optimal(bad)


def test_malformed_entries_rejected(tmp_path):
    r = Registry()
    inverted = tmp_path / "inverted.json"
    inverted.write_text(json.dumps({"optimal": {"glucose": {"low": 100, "high": 80}}}))
    with pytest.raises(RegistryError):
        r.load_optimal(inverted)
    empty = tmp_path / "empty.json"
    empty.write_text(json.dumps({"optimal": {"glucose": {}}}))
    with pytest.raises(RegistryError, match="at least one bound"):
        r.load_optimal(empty)
    nonnum = tmp_path / "nonnum.json"
    nonnum.write_text(json.dumps({"optimal": {"glucose": {"low": "abc", "high": 2}}}))
    with pytest.raises(RegistryError, match="not a number"):
        r.load_optimal(nonnum)


def test_grid_figures_render_with_optimal_overlay(reg):
    figs, warnings = build_figures(_ds(), reg, mode="grid")
    assert "Chemistry" in figs and "Endocrine" in figs
    assert warnings == []
    for ax in figs["Chemistry"].axes:
        assert ax.lines, "subplot has no plotted line"


def test_report_has_optimal_column(reg):
    tex = generate_report(_ds(), reg, {}, mode="grid")
    assert "Optimal" in tex
    assert "80-100 mg/dL" in tex  # glucose optimal band
    assert "0.5-2.5" in tex  # tsh optimal band (chosen value)
