"""Registry tests: discovery, aliasing, and data-quality validation."""

import pytest

from labtests.registry import Registry, RegistryError
from labtests.model import Analyte


@pytest.fixture()
def reg():
    return Registry()


def test_registry_loads_lipids(reg):
    assert reg.count() >= 11
    assert "Lipids" in reg.panels()
    assert reg.get("ldl_c").panel == "Lipids"


def test_every_analyte_clean(reg):
    problems = reg.validate()
    assert problems == [], "\n".join(problems)


def test_every_analyte_has_sources_and_units(reg):
    for a in reg.all():
        assert a.sources, f"{a.id}: no source URL"
        assert a.us_unit and a.si_unit, f"{a.id}: missing unit"
        assert a.us_to_si > 0, f"{a.id}: bad factor"


def test_alias_resolution(reg):
    assert reg.get("ldl").id == "ldl_c"
    assert reg.get("LDL").id == "ldl_c"
    assert reg.get("ldl-c").id == "ldl_c"
    assert reg.get("LP(A)").id == "lpa"


def test_unknown_analyte_suggests(reg):
    with pytest.raises(KeyError, match="Did you mean"):
        reg.get("hdlc3")


def test_alias_map_points_at_real_ids(reg):
    for term, aid in reg._alias.items():
        assert aid in reg._by_id, f"alias {term!r} -> missing id {aid!r}"


def test_duplicate_id_rejected():
    dup = Analyte(id="ldl_c", name="Again", panel="Lipids", us_unit="mg/dL", si_unit="mmol/L")

    class FakeModule:
        ANALYTES = (dup,)

    r = Registry()
    with pytest.raises(RegistryError, match="duplicate analyte id"):
        r._register(dup, module_name="labtests.panels.fake")
