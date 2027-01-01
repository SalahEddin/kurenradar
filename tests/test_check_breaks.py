"""Every fault must be refused with a message that names the entry."""
import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_breaks import LIST_REPO, check  # noqa: E402

GOOD = {
    "schema": 1,
    "updated": "2026-12-31T20:00:00Z",
    "breaks": [
        {
            "id": "example-2026-11",
            "state": "fixed",
            "since": "2026-11-10",
            "title": {"nl": "{addon} kan je Example-kalender niet lezen", "en": "{addon} can't read your Example calendar"},
            "text": {"nl": "Versie {version} lost het op.", "en": "Version {version} fixes it."},
            "affects": [
                {"domain": "waste_calendar", "repo": "example/waste-calendar", "below": "2026.1024", "collectors": ["example"]}
            ],
            "page": f"https://github.com/{LIST_REPO}/issues/12",
        }
    ],
}


def changed(change):
    data = copy.deepcopy(GOOD)
    change(data, data["breaks"][0])
    return check(data)


def test_good_list_passes():
    assert check(GOOD) == []


def test_empty_list_passes():
    assert check({"schema": 1, "updated": "2026-12-31T20:00:00Z", "breaks": []}) == []


def test_published_list_passes():
    assert check(json.loads((ROOT / "feed/breaks.json").read_text())) == []


@pytest.mark.parametrize(
    ("change", "words"),
    [
        (lambda d, b: d.update(schema=2), "schema"),
        (lambda d, b: d.update(updated="yesterday"), "updated"),
        (lambda d, b: d.pop("breaks"), "breaks"),
        (lambda d, b: b.pop("page"), "page"),
        (lambda d, b: d["breaks"].append(copy.deepcopy(b)), "twice"),
        (lambda d, b: b.update(id="Example 2026"), "id"),
        (lambda d, b: b.update(state="broken"), "state"),
        (lambda d, b: b.update(since="2026-13-01"), "since"),
        (lambda d, b: b["title"].pop("nl"), "title"),
        (lambda d, b: b["text"].update(en=""), "text"),
        (lambda d, b: b["text"].update(en="x" * 301), "300"),
        (lambda d, b: b["text"].update(en="See https://example.com"), "link"),
        (lambda d, b: b["text"].update(en="[here](example.com)"), "link"),
        (lambda d, b: b["text"].update(en="Update {addon} to {versions}"), "{versions}"),
        (lambda d, b: b["affects"][0].pop("below"), "below"),
        (lambda d, b: b.update(state="abandoned"), "below"),
        (lambda d, b: b.update(state="open"), "below"),
        (lambda d, b: b["affects"][0].update(below="soon"), "version"),
        (lambda d, b: b.update(affects=[]), "affects"),
        (lambda d, b: b["affects"][0].update(repo="waste_calendar"), "repo"),
        (lambda d, b: b["affects"][0].update(collectors="example"), "collectors"),
        (lambda d, b: b["affects"][0].update(colectors=["example"]), "colectors"),
        (lambda d, b: b.update(page="https://example.com/12"), "page"),
    ],
)
def test_faults_are_refused(change, words):
    problems = changed(change)
    assert problems, "nothing was refused"
    assert any(words in problem for problem in problems), problems


def test_message_names_the_entry():
    assert "example-2026-11" in changed(lambda d, b: b.update(state="broken"))[0]


def test_version_placeholder_needs_a_version():
    def change(d, b):
        b.update(state="open")
        b["affects"][0].pop("below")

    assert any("{version}" in problem for problem in changed(change))


def test_core_is_allowed():
    def change(d, b):
        b["affects"] = [{"domain": "picnic", "repo": "core", "below": "2026.4.2"}]

    assert changed(change) == []


@pytest.mark.parametrize("data", [None, [], "text", {"schema": 1, "updated": "2026-12-31T20:00:00Z", "breaks": ["x"]}])
def test_nonsense_is_refused_without_a_crash(data):
    assert check(data)
