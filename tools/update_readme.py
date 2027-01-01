"""Fill the overviews in README.md from the lists. Run after every change: python tools/update_readme.py"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).parents[1]
DAYS = 92
SECTORS = {
    "marketplace": "Marketplaces", "webshop": "Webshops", "parcels": "Parcels", "stock": "Stock and orders", "reviews": "Reviews",
    "payments": "Payments", "banking": "Banks", "accounting": "Accounting", "hr": "Payroll", "crm": "Customers and projects",
    "government": "Government", "address": "Addresses and maps", "transport": "Transport", "energy": "Energy", "weather": "Weather",
    "telecom": "Messages and calls", "hosting": "Hosting", "smarthome": "Smart home",
}


def spoken(when):
    parts = [int(part) for part in when.split("-")]
    if len(parts) == 1:
        return when
    day = date(parts[0], parts[1], parts[2] if len(parts) == 3 else 1)
    return f"{day.day} {day:%B %Y}" if len(parts) == 3 else f"{day:%B %Y}"


def order(change):
    """By date. Something that is only known by month or year comes after the days in it, and no date comes last."""
    return f"{change['effective'] or '9999'}~", change["api"]


def coming_up(data):
    first = data["checked"]
    last = (date.fromisoformat(first) + timedelta(days=DAYS)).isoformat()
    soon = [c for c in data["changes"] if c["effective"] and first[: len(c["effective"])] <= c["effective"] <= last]
    lines = ["| Date | API | What stops | What to do |", "|---|---|---|---|"]
    for change in sorted(soon, key=order):
        cells = [spoken(change["effective"]), change["api"], f"{change['stops']} ([source]({change['source']}))", change["do"]]
        lines.append("| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |")
    return "\n".join(lines)


def covered(apis):
    lines = []
    for sector, title in SECTORS.items():
        names = sorted({api["company"] for api in apis if api["sector"] == sector}, key=str.lower)
        if names:
            lines.append(f"- **{title}:** {', '.join(names)}")
    if unknown := {api["sector"] for api in apis} - set(SECTORS):
        sys.exit(f"Add these sectors to SECTORS: {', '.join(sorted(unknown))}")
    return "\n".join(lines)


def fill(text, name, content):
    start, end = f"<!-- {name} -->", f"<!-- /{name} -->"
    before, rest = text.split(start, 1)
    return f"{before}{start}\n{content}\n{end}{rest.split(end, 1)[1]}"


def readme():
    changes = json.loads((ROOT / "feed/changes.json").read_text())
    apis = json.loads((ROOT / "feed/apis.json").read_text())["apis"]
    numbers = f"**{len(changes['changes'])} changes at {len({c['api_id'] for c in changes['changes']})} of the {len(apis)} official APIs we follow.** Last checked on {spoken(changes['checked'])}."
    text = (ROOT / "README.md").read_text()
    for name, content in (("numbers", numbers), ("coming-up", coming_up(changes)), ("covered", covered(apis))):
        text = fill(text, name, content)
    return text


if __name__ == "__main__":
    new = readme()
    if "--check" in sys.argv:
        same = new == (ROOT / "README.md").read_text()
        print("README.md is up to date." if same else "README.md is out of date. Run python tools/update_readme.py")
        sys.exit(not same)
    (ROOT / "README.md").write_text(new)
