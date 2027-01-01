"""Check feed/changes.json and feed/apis.json before they are published.

Run: python tools/check_changes.py
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

REQUIRED = {"id", "api_id", "api", "announced", "effective", "look_for", "stops", "do", "source"}
ALLOWED = REQUIRED | {"more", "source_note"}
API_REQUIRED = {"id", "company", "api", "sector", "country", "what_for", "docs"}
API_ALLOWED = API_REQUIRED | {"version"}
ID = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
DAY = r"20\d\d-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])"
WHEN = re.compile(rf"20\d\d(-(0[1-9]|1[0-2]))?|{DAY}")


def is_when(value):
    """A day that exists, a month or a year."""
    if not isinstance(value, str) or not WHEN.fullmatch(value):
        return False
    try:
        return len(value) < 10 or bool(date.fromisoformat(value))
    except ValueError:
        return False


def check_change(entry, apis):
    if missing := sorted(REQUIRED - set(entry)):
        yield f"misses {', '.join(missing)}"
        return
    for extra in sorted(set(entry) - ALLOWED):
        yield f"has an unknown field: {extra}"
    if not ID.fullmatch(str(entry["id"])):
        yield "id may only have small letters, digits and dashes"
    if apis is not None and entry["api_id"] not in apis:
        yield f"api_id is not in apis.json: {entry['api_id']}"
    if entry["announced"] is not None and not (is_when(entry["announced"]) and len(entry["announced"]) == 10):
        yield f"announced is not a day that exists: {entry['announced']}"
    if entry["effective"] is not None and not is_when(entry["effective"]):
        yield f"effective is not a day that exists, a month or a year: {entry['effective']}"
    if not isinstance(entry["look_for"], list) or not all(isinstance(x, str) and x for x in entry["look_for"]):
        yield "look_for must be a list of texts"
    for name in ("api", "stops", "do"):
        if not isinstance(entry[name], str) or not entry[name].strip():
            yield f"{name} is empty"
        elif len(entry[name]) > 700:
            yield f"{name} is longer than 700 characters"
    for name in ("source", "more"):
        if name in entry and not re.fullmatch(r"https://\S+", str(entry[name])):
            yield f"{name} is not a web address"


def check_api(entry):
    if missing := sorted(API_REQUIRED - set(entry)):
        yield f"misses {', '.join(missing)}"
        return
    for extra in sorted(set(entry) - API_ALLOWED):
        yield f"has an unknown field: {extra}"
    if not ID.fullmatch(str(entry["id"])):
        yield "id may only have small letters, digits and dashes"
    if not re.fullmatch(r"https?://\S+", str(entry["docs"])):
        yield "docs is not a web address"


def _all(entries, problems_of):
    seen = set()
    for number, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            yield f"entry {number} is not an entry"
            continue
        name = entry.get("id", f"entry {number}")
        yield from (f"{name}: {problem}" for problem in problems_of(entry))
        if name in seen:
            yield f"{name}: this id is used twice"
        seen.add(name)


def check(changes, apis):
    """Return every problem found. An empty list means that both files are good."""
    known = {api.get("id") for api in apis["apis"]}
    return [
        *(f"apis.json: {p}" for p in _all(apis["apis"], check_api)),
        *(f"changes.json: {p}" for p in _all(changes["changes"], lambda e: check_change(e, known))),
    ]


if __name__ == "__main__":
    feed = Path(__file__).parents[1] / "feed"
    found = check(json.loads((feed / "changes.json").read_text()), json.loads((feed / "apis.json").read_text()))
    print("\n".join(found) or "Both files are good.")
    sys.exit(bool(found))
