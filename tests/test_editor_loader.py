"""Editor + loader tests: point editing, canonicalization, error handling."""

import json

import pytest

from labtests import editor
from labtests.loader import Dataset, LoaderError, load, save
from labtests.registry import Registry


@pytest.fixture()
def reg():
    return Registry()


@pytest.fixture()
def ds():
    return Dataset(title="Test patient", sex="M")


def test_add_us_and_si_entries(ds, reg):
    msg1 = editor.add_point(ds, reg, "2024-01-10", "ldl", 130.0, "us")
    assert "130 mg/dL" in msg1
    # Entering an SI value canonicalizes to US storage (2.586 mmol/L = exactly 100 mg/dL).
    msg2 = editor.add_point(ds, reg, "2024-02-10", "ldl", 2.586, "mmol/L")
    assert "100 mg/dL" in msg2
    pts = ds.by_analyte()["ldl_c"]
    assert pts[-1].value == pytest.approx(100.0, abs=0.01)
    assert pts[-1].date == "2024-02-10"


def test_add_duplicate_rejected(ds, reg):
    editor.add_point(ds, reg, "2024-01-10", "ldl", 130.0)
    with pytest.raises(ValueError, match="use 'update'"):
        editor.add_point(ds, reg, "2024-01-10", "ldl", 120.0)


def test_update_and_delete(ds, reg):
    editor.add_point(ds, reg, "2024-01-10", "hdl", 38.0, note="fasting")
    editor.add_point(ds, reg, "2024-06-10", "hdl", 45.0)
    msg = editor.update_point(ds, reg, "2024-01-10", "hdl", value=1.16, unit="mmol/L")
    assert "44.8" in msg  # 1.16 mmol/L / 0.02586 = 44.89 mg/dL
    msg = editor.update_point(ds, reg, "2024-01-10", "hdl", new_date="2024-01-11")
    assert "2024-01-11" in msg
    assert editor.delete_point(ds, reg, "2024-01-11", "hdl").startswith("deleted")
    assert ds.by_analyte()["hdl_c"][0].date == "2024-06-10"


def test_update_missing_point(ds, reg):
    with pytest.raises(ValueError, match="no point for"):
        editor.update_point(ds, reg, "2024-01-10", "ldl", value=1.0)


def test_list_shows_both_unit_systems(ds, reg):
    editor.add_point(ds, reg, "2024-01-10", "tc", 220.0)
    rows = editor.list_points(ds, reg)
    assert rows[0]["us"].startswith("220 mg/dL")
    assert rows[0]["si"].startswith("5.6892 mmol/L")  # 220 x 0.02586
    assert rows[0]["panel"] == "Lipids"


def _write(tmp_path, payload):
    p = tmp_path / "labs.json"
    p.write_text(json.dumps(payload))
    return p


def test_load_rejects_duplicate_points(tmp_path, reg):
    p = _write(tmp_path, {"points": [
        {"date": "2024-01-10", "analyte": "ldl", "value": 130},
        {"date": "2024-01-10", "analyte": "LDL", "value": 120},
    ]})
    with pytest.raises(LoaderError, match="duplicate point"):
        load(p, reg)


def test_load_rejects_bad_date_and_unknown_analyte(tmp_path, reg):
    p = _write(tmp_path, {"points": [{"date": "2024-1-5", "analyte": "ldl", "value": 1}]})
    with pytest.raises(LoaderError, match="bad date"):
        load(p, reg)
    p = _write(tmp_path, {"points": [{"date": "2024-01-05", "analyte": "ldl_x", "value": 1}]})
    with pytest.raises(LoaderError, match="unknown analyte"):
        load(p, reg)


def test_save_load_roundtrip_sorted(tmp_path, ds, reg):
    editor.add_point(ds, reg, "2025-01-01", "tg", 150.0)
    editor.add_point(ds, reg, "2024-01-01", "tc", 200.0)
    editor.add_point(ds, reg, "2024-01-01", "tg", 130.0, note="fasting")
    p = tmp_path / "labs.json"
    save(p, ds)
    back = load(p, reg)
    # Aliases 'tg'/'tc' canonicalize to 'triglycerides'/'total_cholesterol'.
    assert [(x.date, x.analyte) for x in back.points] == [
        ("2024-01-01", "total_cholesterol"),
        ("2024-01-01", "triglycerides"),
        ("2025-01-01", "triglycerides"),
    ]
    assert back.points[1].note == "fasting"
    assert back.title == "Test patient"


def test_cli_add_update_list(tmp_path, capsys):
    from labtests.cli import main

    f = tmp_path / "labs.json"
    assert main(["init", str(f), "--title", "CLI test", "--sex", "M"]) == 0
    assert main(["add", str(f), "--date", "2024-01-10", "--analyte", "ldl", "--value", "130"]) == 0
    assert main(["add", str(f), "--date", "2024-06-10", "--analyte", "ldl", "--value", "3.1", "--unit", "si"]) == 0
    assert main(["update", str(f), "--date", "2024-01-10", "--analyte", "ldl", "--value", "126"]) == 0
    assert main(["list", str(f), "--panel", "Lipids"]) == 0
    out = capsys.readouterr().out
    assert "126 mg/dL" in out
    # bad analyte -> clean error, exit 1
    assert main(["add", str(f), "--date", "2024-01-10", "--analyte", "nope", "--value", "1"]) == 1
    assert "error:" in capsys.readouterr().err
