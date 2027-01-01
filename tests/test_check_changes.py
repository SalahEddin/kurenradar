import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_changes import check  # noqa: E402

APIS = {"apis": [{"id": "a", "company": "A", "api": "A API", "sector": "x", "country": "NL", "what_for": "x", "docs": "https://a.nl"}]}
CHANGES = {"changes": [{"id": "a-v1", "api_id": "a", "api": "A", "announced": None, "effective": "2027-02-01", "look_for": ["/v1"], "stops": "x", "do": "y", "source": "https://a.nl/1"}]}


def test_good():
    assert check(CHANGES, APIS) == []


def test_published_files_are_good():
    feed = ROOT / "feed"
    assert check(json.loads((feed / "changes.json").read_text()), json.loads((feed / "apis.json").read_text())) == []


@pytest.mark.parametrize("when", ["2027", "2027-02", "2027-02-28", None])
def test_dates(when):
    changes = copy.deepcopy(CHANGES)
    changes["changes"][0]["effective"] = when
    assert check(changes, APIS) == []


@pytest.mark.parametrize(
    ("field", "value"),
    [("id", "A v1"), ("api_id", "b"), ("announced", "2027"), ("effective", "1 Feb 2027"), ("effective", "2027-13"), ("effective", "2027-02-30"), ("effective", 2027), ("announced", "2026-02-31"), ("look_for", "x"),
     ("stops", ""), ("do", None), ("source", "a.nl"), ("more", "http"), ("extra", "x")],
)
def test_faults(field, value):
    changes = copy.deepcopy(CHANGES)
    changes["changes"][0][field] = value
    [problem] = check(changes, APIS)
    assert field.split("_")[0] in problem or "extra" in problem


def test_missing_and_double():
    changes = copy.deepcopy(CHANGES)
    changes["changes"].append(copy.deepcopy(changes["changes"][0]))
    assert "twice" in check(changes, APIS)[0]
    del changes["changes"][0]["do"]
    assert any("misses do" in p for p in check(changes, APIS))
