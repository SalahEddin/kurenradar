"""Check feed/breaks.json before it is published.

Run: uv run --with awesomeversion python tools/check_breaks.py
"""
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

from awesomeversion import AwesomeVersion

LIST_REPO = "SalahEddin/kurenradar"
STATES = {"fixed", "open", "abandoned", "announced"}
FIELDS = {"id", "state", "since", "title", "text", "affects", "page"}
AFFECTS_REQUIRED = {"domain", "repo"}
AFFECTS_ALLOWED = AFFECTS_REQUIRED | {"below", "collectors"}
MAX_TEXT = 300
LINK = re.compile(r"https?:|www\.|\]\(|<a\b", re.I)


def is_version(value):
    try:
        return isinstance(value, str) and AwesomeVersion(value).valid
    except Exception:  # the library raises several kinds of error
        return False


def is_date(value, read=date.fromisoformat):
    try:
        read(value)
    except (TypeError, ValueError):
        return False
    return True


def check_words(entry, name):
    words = entry[name]
    if not isinstance(words, dict) or set(words) != {"nl", "en"}:
        yield f"{name} needs exactly 'nl' and 'en'"
        return
    for language, text in words.items():
        if not isinstance(text, str) or not text.strip():
            yield f"{name} ({language}) is empty"
            continue
        if len(text) > MAX_TEXT:
            yield f"{name} ({language}) is longer than {MAX_TEXT} characters"
        if LINK.search(text):
            yield f"{name} ({language}) contains a link"
        for found in re.findall(r"\{[^}]*\}?", text):
            if found not in ("{addon}", "{version}"):
                yield f"{name} ({language}) has an unknown placeholder: {found}"
        if "{version}" in text and entry["state"] in ("open", "abandoned"):
            yield f"{name} ({language}) uses {{version}}, but there is no fixed version"


def check_affects(entry):
    if not isinstance(entry["affects"], list) or not entry["affects"]:
        yield "affects is empty"
        return
    for item in entry["affects"]:
        if not isinstance(item, dict) or not AFFECTS_REQUIRED <= set(item):
            yield "affects needs a domain and a repo"
            continue
        for extra in sorted(set(item) - AFFECTS_ALLOWED):
            yield f"affects has an unknown field: {extra}"
        if not re.fullmatch(r"[a-z0-9_]+", str(item["domain"])):
            yield f"domain is not a valid name: {item['domain']}"
        if item["repo"] != "core" and not re.fullmatch(r"[\w.-]+/[\w.-]+", str(item["repo"])):
            yield f"repo must be 'owner/name' or 'core': {item['repo']}"
        if "below" in item and not is_version(item["below"]):
            yield f"below is not a version: {item['below']}"
        if entry["state"] == "fixed" and "below" not in item:
            yield "a fixed break needs 'below'"
        if entry["state"] in ("open", "abandoned") and "below" in item:
            yield f"a break that is {entry['state']} can't have 'below'"
        names = item.get("collectors", ["x"])
        if not isinstance(names, list) or not names or not all(isinstance(n, str) and n == n.lower().strip() and n for n in names):
            yield "collectors must be a list of names in lower case"


def check_entry(entry):
    if not isinstance(entry, dict):
        yield "is not an entry"
        return
    if missing := sorted(FIELDS - set(entry)):
        yield f"misses {', '.join(missing)}"
        return
    for extra in sorted(set(entry) - FIELDS):
        yield f"has an unknown field: {extra}"
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(entry["id"])):
        yield "id may only have small letters, digits and dashes"
    if entry["state"] not in STATES:
        yield f"state is unknown: {entry['state']}"
    if not is_date(entry["since"]):
        yield f"since is not a date: {entry['since']}"
    yield from check_words(entry, "title")
    yield from check_words(entry, "text")
    yield from check_affects(entry)
    if not re.fullmatch(rf"https://github\.com/{re.escape(LIST_REPO)}/issues/\d+", str(entry["page"])):
        yield f"page must be an issue in {LIST_REPO}"


def check(data):
    """Return every problem found. An empty list means that the file is good."""
    if not isinstance(data, dict):
        return ["the file is not a list of breaks"]
    problems = []
    if type(data.get("schema")) is not int or data["schema"] != 1:
        problems.append("schema must be 1")
    if not is_date(data.get("updated"), datetime.fromisoformat):
        problems.append("updated is not a date and time")
    if not isinstance(data.get("breaks"), list):
        return [*problems, "breaks is missing"]
    seen = set()
    for number, entry in enumerate(data["breaks"], 1):
        name = entry.get("id", f"entry {number}") if isinstance(entry, dict) else f"entry {number}"
        problems += [f"{name}: {problem}" for problem in check_entry(entry)]
        if str(name) in seen:
            problems.append(f"{name}: this id is used twice")
        seen.add(str(name))
    return problems


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1] / "feed/breaks.json"
    found = check(json.loads(path.read_text()))
    print("\n".join(found) or "The list is good.")
    sys.exit(bool(found))
