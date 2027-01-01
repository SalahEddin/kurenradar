"""Build the website from the lists. Run: python tools/build_site.py [folder], by default _site

The design is in site/template.html. This fills in the numbers, the changes, the APIs and the request from the README.
"""
import json
import re
import shutil
import sys
from datetime import date, timedelta
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).parent))
from update_readme import DAYS, ROOT, SECTORS, order, spoken  # noqa: E402

SISTER = "https://salaheddin.github.io/kurenradar-home-assistant/"
SISTER_ONLINE = False  # set to True once that site works


def period(when, first):
    """Same rule as in the script of site/template.html."""
    if not when:
        return "later"
    if when < first[: len(when)]:
        return "past"
    last = (date.fromisoformat(first) + timedelta(days=DAYS)).isoformat()
    return "next" if when <= last else "later"


def in_order(changes, first):
    """What comes first, soonest on top. Then what has passed, latest on top."""
    ahead, passed = [], []
    for change in sorted(changes, key=order):
        (passed if period(change["effective"], first) == "past" else ahead).append(change)
    return ahead + passed[::-1]


def short(company):
    return company.split(" (")[0]


def link(label, address):
    host = urlsplit(address).netloc.removeprefix("www.")
    return f'<a href="{escape(address)}">{label}: {escape(host)}</a>'


def label(change, api):
    """A name that fits in the calendar: 'Digipoort' says more than 'Logius', but 'bol Retailer API' is too long."""
    name = change["api"].split(":")[0]
    return name if len(name) <= 12 else short(api["company"])


def note(text):
    """Visitors see the labels on the page, not the names of the fields in changes.json."""
    text = re.sub(r"(^|\. )look_for", r"\1The search text", text).replace("look_for", "the search text")
    return escape(text.replace("under more", "under More"))


def linked(text, ids):
    """Make links of web addresses and of the ids of other changes."""

    def replace(match):
        found = match[0]
        if found.startswith("https://"):
            return f'<a href="{found}">{found}</a>'
        return f'<a href="#{found}">{found}</a>' if found in ids else found

    return re.sub(r"https://[^\s)]*[^\s).,:]|[a-z0-9]+(?:-[a-z0-9]+)+", replace, escape(text))


def entry(change, api, ids=()):
    when = change["effective"]
    kind = SECTORS[api["sector"]]
    words = " ".join(f"<code>{escape(word)}</code>" for word in change["look_for"])
    links = link("Source", change["source"]) + (link("More", change["more"]) if change.get("more") else "")
    date = f'<a href="#{change["id"]}"><time datetime="{when}">{spoken(when)}</time></a><span></span>' if when else f'<a href="#{change["id"]}">No date</a>'
    return "\n".join(
        line
        for line in (
            f'          <article class="row" id="{change["id"]}" data-date="{when or ""}" data-kind="{escape(kind)}" data-company="{escape(api["company"])}" data-label="{escape(label(change, api))}">',
            f'            <p class="when">{date}</p>',
            f'            <div><h3>{escape(change["api"])}</h3><p class="meta">{escape(kind)}</p><p class="sources">{links}</p></div>',
            f'            <p><span class="label">What stops</span>{linked(change["stops"], ids)}</p>',
            f'            <div><p><span class="label">What to do</span>{linked(change["do"], ids)}</p>',
            f'              <p class="find"><span class="label">Search your code for</span>{words}</p>' if words else "",
            f'              <p class="note">{note(change["source_note"])}</p>' if change.get("source_note") else "",
            "            </div>",
            "          </article>",
        )
        if line
    )


def options(kinds):
    return "\n".join(f'              <option>{escape(kind)}</option>' for kind in SECTORS.values() if kind in kinds)


def covered(apis, changed):
    """Every company by kind. Those with changes on the list link to them."""
    rows = []
    for sector, title in SECTORS.items():
        names = sorted({api["company"] for api in apis if api["sector"] == sector}, key=str.lower)
        if names:
            items = ", ".join(
                f'<a href="#changes" data-search="{escape(name)}">{escape(name)}</a>' if name in changed else escape(name) for name in names
            )
            rows.append(f"          <div><dt>{escape(title)}</dt><dd>{items}</dd></div>")
    return "\n".join(rows)


def request():
    return (ROOT / "README.md").read_text().split("```text\n", 1)[1].split("\n```", 1)[0]


def sister():
    """The text about the Home Assistant integration, and its link at the bottom of the page."""
    does = "shows an alert when a connection you use breaks, and says which version works again."
    if not SISTER_ONLINE:
        return f"A free integration {does} It isn't available yet.", ""
    return f'<a href="{SISTER}">A free integration</a> {does}', f'        <li><a href="{SISTER}">For Home Assistant</a></li>\n'


def page():
    data = json.loads((ROOT / "feed/changes.json").read_text())
    apis = {api["id"]: api for api in json.loads((ROOT / "feed/apis.json").read_text())["apis"]}
    changes = data["changes"]
    ids = {c["id"] for c in changes}
    touched = [apis[c["api_id"]] for c in changes]
    sister_text, sister_link = sister()
    return Template((ROOT / "site/template.html").read_text()).substitute(
        total=len(changes),
        changed=len({api["id"] for api in touched}),
        followed=len(apis),
        checked=spoken(data["checked"]).replace(" ", "&nbsp;"),
        kinds=options({SECTORS[api["sector"]] for api in touched}),
        entries="\n".join(entry(c, apis[c["api_id"]], ids) for c in in_order(changes, data["checked"])),
        covered=covered(apis.values(), {api["company"] for api in touched}),
        request=escape(request(), quote=False),
        sister_text=sister_text,
        sister_link=sister_link,
    )


def build(folder):
    """The lists go along: the Home Assistant integration reads feed/breaks.json from this site."""
    if folder.exists():
        shutil.rmtree(folder)
    shutil.copytree(ROOT / "site", folder, ignore=shutil.ignore_patterns("template.html"))
    shutil.copytree(ROOT / "feed", folder / "feed")
    (folder / "index.html").write_text(page())


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "_site"
    if target.exists() and not (target / "feed/breaks.json").exists():
        sys.exit(f"{target} exists and isn't an earlier build, so I leave it alone.")
    build(target)
    print(f"The website is in {target}")
