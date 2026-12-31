"""tools/hat_interface.py: the HAT interface v2 data, its schemas and the spec tables generated from it."""
import json
import pathlib
import shutil
import subprocess
import sys
import tomllib

import jsonschema
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import hat_interface as hi  # noqa: E402

IFACE = ROOT / "interfaces" / "hat-v2"
GOLDEN = ROOT / "tests" / "golden"
FIX = ROOT / "tests" / "fixtures"
TOOL = ROOT / "tools" / "hat_interface.py"
BLOCKS = ["contact-list", "power-ratings", "power-margins", "power-roles", "pogo-field"]


def validator(name):
    schema = json.loads((IFACE / f"{name}.schema.json").read_text())
    jsonschema.Draft202012Validator.check_schema(schema)
    return jsonschema.Draft202012Validator(schema)


def data(name):
    return tomllib.loads((IFACE / f"{name}.toml").read_text())


@pytest.mark.parametrize("name", ["contacts", "power"])
def test_data_is_valid(name):
    assert list(validator(name).iter_errors(data(name))) == []


@pytest.mark.parametrize("path", sorted((FIX / "identity" / "good").glob("*.json")), ids=lambda p: p.stem)
def test_identity_good(path):
    assert list(validator("identity").iter_errors(json.loads(path.read_text()))) == []


@pytest.mark.parametrize("path", sorted((FIX / "identity" / "bad").glob("*.json")), ids=lambda p: p.stem)
def test_identity_bad(path):
    assert list(validator("identity").iter_errors(json.loads(path.read_text())))


@pytest.mark.parametrize("block", BLOCKS)
def test_render_matches_golden(block):
    assert hi.render_blocks(hi.load(IFACE))[block] == (GOLDEN / f"{block}.golden").read_text().rstrip("\n")


def test_field_holds_every_function_pin():
    contacts = data("contacts")
    field = [c for row in contacts["field"]["row"] for c in row["contacts"]]
    assert all(len(row["contacts"]) == contacts["field"]["columns"] for row in contacts["field"]["row"])
    names = [p for f in contacts["function"] for p in f["pins"]]
    assert sorted(set(field)) == sorted(names)
    assert len(field) == 20


def test_power_rails_match_the_field():
    field = [c for row in data("contacts")["field"]["row"] for c in row["contacts"]]
    rails = {r["name"]: r for r in data("power")["rail"]}
    assert rails["VBUS"]["pogo_contacts"] == field.count("VBUS")
    assert rails["GND"]["pogo_contacts"] + 5 == field.count("GND")


def test_consistency_errors_name_the_problem():
    model = hi.load(IFACE)
    model["contacts"]["field"]["row"][1]["contacts"][0] = "GND"
    assert any(e["code"] == "hat-interface.pin-count" for e in hi.consistency(model))


def run(*args):
    return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True)


@pytest.fixture
def repo(tmp_path):
    for sub in ("interfaces", "docs/specs"):
        shutil.copytree(ROOT / sub, tmp_path / sub)
    return tmp_path


def test_spec_is_current():
    r = run("render", "--check", "--json", "--root", str(ROOT))
    assert r.returncode == 0, r.stdout + r.stderr
    doc = json.loads(r.stdout)
    assert doc["schema"] == "opendap.check-result/v1"
    assert {x["verdict"] for x in doc["results"]} == {"pass"}


def test_check_fails_on_a_stale_spec(repo):
    spec = repo / "docs/specs/interface-v2.md"
    spec.write_text(spec.read_text().replace("| **Row B** | VBUS |", "| **Row B** | GND |"))
    r = run("render", "--check", "--json", "--root", str(repo))
    assert r.returncode == 1
    failed = [x for x in json.loads(r.stdout)["results"] if x["verdict"] == "fail"]
    assert [x["id"] for x in failed] == ["pogo-field"]


def test_render_repairs_and_dry_run_does_not(repo):
    spec = repo / "docs/specs/interface-v2.md"
    stale = spec.read_text().replace("| 4 (2 pairs) |", "| 5 (2 pairs) |")
    spec.write_text(stale)
    assert run("render", "--dry-run", "--root", str(repo)).returncode == 0
    assert spec.read_text() == stale
    assert run("render", "--root", str(repo)).returncode == 0
    assert run("render", "--check", "--root", str(repo)).returncode == 0


def test_invalid_data_is_a_failure_with_a_code(repo):
    p = repo / "interfaces/hat-v2/power.toml"
    p.write_text(p.read_text().replace('id = "sink"', 'id = "charger"'))
    r = run("render", "--check", "--root", str(repo))
    assert r.returncode == 1
    assert "hat-interface.schema" in r.stderr


def test_missing_markers_are_reported(repo):
    spec = repo / "docs/specs/interface-v2.md"
    spec.write_text(spec.read_text().replace("<!-- generated:pogo-field:end -->", ""))
    r = run("render", "--check", "--root", str(repo))
    assert r.returncode == 1
    assert "hat-interface.markers" in r.stderr


def test_usage():
    assert run("--help").returncode == 0
    assert run("render", "--bogus").returncode == 2
    assert run("explode").returncode == 2


# ---- the rules other tools import (count rule, layout rules: interface v2 §5, §9.1) -------------------------------

FIELD = [["GND", "SSTX+", "SSTX−", "GND", "SSRX+", "SSRX−", "GND", "D+", "D−", "GND"],
         ["VBUS", "GND", "VBUS", "GND", "VBUS", "GND", "VBUS", "GND", "GND", "CC"]]
PAIRS = [("SSTX+", "SSTX−"), ("SSRX+", "SSRX−"), ("D+", "D−")]


@pytest.mark.parametrize("current, rating, n", [(3.0, 2.0, 4), (2.0, 2.0, 3), (1.0, 2.0, 2), (1.4, 2.0, 2),
                                                (3.0, 0.3, 16)])
def test_count_rule(current, rating, n):  # the fewest contacts at <= 70 % plus one (§5)
    assert hi.contacts_needed(current, rating) == n


def test_field_pairs_come_from_the_functions():
    assert hi.field_pairs(hi.load(ROOT / hi.IFACE)["contacts"]) == PAIRS


def test_the_published_field_meets_the_layout_rules():
    assert hi.layout_errors(FIELD, PAIRS) == []
    contacts = hi.load(ROOT / hi.IFACE)["contacts"]
    assert hi.layout_errors([r["contacts"] for r in contacts["field"]["row"]], hi.field_pairs(contacts)) == []


@pytest.mark.parametrize("cells, needle", [
    ({(0, 0): "VBUS", (1, 0): "GND"}, "SSTX+/SSTX− is not fenced by GND"),     # a pair loses its ground
    ({(0, 2): "GND", (0, 3): "SSTX−"}, "SSTX+/SSTX− are not in adjacent columns"),
    ({(1, 7): "CC", (1, 9): "GND"}, "CC next to D+"),                          # only GND and VBUS beside a pair contact
    ({(1, 1): "VBUS", (1, 3): "VBUS"}, "VBUS at row 2, column 3 has no GND neighbour"),
])
def test_layout_rules_refuse(cells, needle):
    grid = [row[:] for row in FIELD]
    for (r, c), name in cells.items():
        grid[r][c] = name
    assert any(needle in e for e in hi.layout_errors(grid, PAIRS)), hi.layout_errors(grid, PAIRS)


def test_a_pair_in_an_inner_row_is_refused():
    grid = [["GND"] * 4, ["GND", "D+", "D−", "GND"], ["GND"] * 4]
    assert any("D+ in an inner row" in e for e in hi.layout_errors(grid, [("D+", "D−")]))


def test_consistency_reports_a_layout_error():
    model = hi.load(ROOT / hi.IFACE)
    row = model["contacts"]["field"]["row"][1]["contacts"]
    row[8], row[9] = row[9], row[8]
    assert any(e["code"] == "hat-interface.layout" for e in hi.consistency(model))
