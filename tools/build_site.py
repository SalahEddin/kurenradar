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

SHOWN = ("Webshops", "Parcels", "Payments", "Accounting", "Government")  # the other kinds are behind a button
SISTER = "https://salaheddin.github.io/kurenradar-home-assistant/"
SISTER_ONLINE = False  # set to True once that site works
ICON = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" '
    'stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/>'
    '<polyline points="14 3 14 8 19 8"/></svg>'
)


def period(when, first):
    """Same rule as in the script of site/template.html."""
    if not when:
        return "later"
    if when < first[: len(when)]:
        return "past"
    last = (date.fromisoformat(first) + timedelta(days=DAYS)).isoformat()
    return "next" if when <= last else "later"


def in_order(changes, first):
    groups = {"next": [], "past": [], "later": []}
    for change in sorted(changes, key=order):
        groups[period(change["effective"], first)].append(change)
    return groups["next"] + groups["past"][::-1] + groups["later"]


def link(label, address):
    host = urlsplit(address).netloc.removeprefix("www.")
    return (
        f'<a class="entry-source" href="{escape(address)}" target="_blank" rel="noopener noreferrer">{ICON}'
        f'<span class="entry-source-text">{label}: {escape(host)}</span></a>'
    )


def note(text):
    """Visitors see the labels on the page, not the names of the fields in changes.json."""
    text = re.sub(r"(^|\. )look_for", r"\1The search text", text).replace("look_for", "the search text")
    return escape(text.replace("under more", "under More"))


def linked(text, ids):
    """Make links of web addresses and of the ids of other changes."""

    def replace(match):
        found = match[0]
        if found.startswith("https://"):
            return f'<a class="entry-link" href="{found}" target="_blank" rel="noopener noreferrer">{found}</a>'
        return f'<a class="entry-link" href="#{found}">{found}</a>' if found in ids else found

    return re.sub(r"https://[^\s)]*[^\s).,:]|[a-z0-9]+(?:-[a-z0-9]+)+", replace, escape(text))


def entry(change, kind, first, ids=()):
    when = change["effective"]
    words = ", ".join(f"<code>{escape(word)}</code>" for word in change["look_for"])
    links = link("Source", change["source"]) + (link("More", change["more"]) if change.get("more") else "")
    return "\n".join(
        line
        for line in (
            f'        <article class="entry" id="{change["id"]}" data-kind="{escape(kind)}" data-period="{period(when, first)}" data-date="{when or ""}">',
            '          <div class="entry-rule" aria-hidden="true"></div>',
            '          <div class="entry-head">',
            f'            <time class="entry-date" datetime="{when}">{spoken(when)}</time>' if when else '            <span class="entry-date">No date</span>',
            f'            <span class="entry-tag">{escape(kind)}</span>',
            "          </div>",
            f'          <h3 class="entry-api">{escape(change["api"])}</h3>',
            '          <div class="entry-body">',
            f"            <p>Stops: {linked(change['stops'], ids)}</p>",
            f"            <p>Do: {linked(change['do'], ids)}</p>",
            "          </div>",
            f'          <div class="entry-search">Search for: {words}</div>' if words else "",
            f'          <div class="entry-search">Note: {note(change["source_note"])}</div>' if change.get("source_note") else "",
            f'          <div class="entry-source-row">{links}</div>',
            "        </article>",
        )
        if line
    )


def chips(kinds):
    used = [kind for kind in SECTORS.values() if kind in kinds]
    first, rest = [k for k in SHOWN if k in used], [k for k in used if k not in SHOWN]
    chip = '            <button type="button" class="chip{}" aria-pressed="{}" data-kind="{}">{}</button>'
    lines = [chip.format(" is-active", "true", "all", "All")]
    lines += [chip.format(extra, "false", escape(kind), escape(kind)) for names, extra in ((first, ""), (rest, " chip-extra")) for kind in names]
    if rest:
        label = f"and {len(rest)} more"
        lines.append(f'            <button type="button" class="chip" id="toggle-more-kinds" aria-expanded="false" data-label="{label}">{label}</button>')
    return "\n".join(lines)


def covered(apis):
    """Three columns, filled so that they end up about equally long."""
    columns = [[0, []] for _ in range(3)]
    for sector, title in SECTORS.items():
        names = sorted({api["company"] for api in apis if api["sector"] == sector}, key=str.lower)
        if not names:
            continue
        items = "\n".join(f"              <li>{escape(name)}</li>" for name in names)
        shortest = min(columns, key=lambda column: column[0])
        shortest[0] += len(names) + 2
        shortest[1].append(
            f'          <div>\n            <h3 class="api-kind-title">{escape(title)}</h3>\n'
            f'            <ul class="api-kind-list">\n{items}\n            </ul>\n          </div>'
        )
    return "\n\n".join(f'        <div class="api-col">\n{chr(10).join(blocks)}\n        </div>' for _, blocks in columns)


def request():
    return (ROOT / "README.md").read_text().split("```text\n", 1)[1].split("\n```", 1)[0]


def sister():
    """The text about the Home Assistant integration, and its link at the bottom of the page."""
    does = "that shows an alert in Home Assistant when a connection you use breaks."
    if not SISTER_ONLINE:
        return f"A free integration {does} It isn't available yet.", ""
    return f'<a class="entry-link" href="{SISTER}">A free integration</a> {does}', f'            <a href="{SISTER}">For Home Assistant</a>\n'


def page():
    data = json.loads((ROOT / "feed/changes.json").read_text())
    apis = json.loads((ROOT / "feed/apis.json").read_text())["apis"]
    kinds = {api["id"]: SECTORS[api["sector"]] for api in apis}
    changes, first = data["changes"], data["checked"]
    ids = {c["id"] for c in changes}
    sister_text, sister_link = sister()
    return Template((ROOT / "site/template.html").read_text()).substitute(
        total=len(changes),
        changed=len({c["api_id"] for c in changes}),
        followed=len(apis),
        checked=spoken(first),
        kinds=chips({kinds[c["api_id"]] for c in changes}),
        entries="\n\n".join(entry(c, kinds[c["api_id"]], first, ids) for c in in_order(changes, first)),
        covered=covered(apis),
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
