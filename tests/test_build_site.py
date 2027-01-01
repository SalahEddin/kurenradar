import json
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
import build_site as b  # noqa: E402

CHANGE = {
    "id": "a-v1", "api_id": "a", "api": "A <b>", "announced": None, "effective": "2027-02-01", "look_for": ["/v1/<x>"],
    "stops": "See b-v2, not c-v3 (https://z.nl/b-v2).", "do": "Use \"v2\".", "source": "https://www.a.nl/x?a=1&b=2",
}
API = {"company": "A & Co (Group)", "sector": "webshop"}


def test_periods():
    got = [b.period(when, "2027-01-10") for when in ("2027-01-09", "2027-01-10", "2027-01", "2027", "2026-12", "2027-04-12", "2027-04-13", None)]
    assert got == ["past", "next", "next", "next", "past", "next", "later", "later"]


def test_order_is_soonest_first_and_passed_changes_last():
    dates = ["2026-11-01", None, "2027-01", "2027-06-01", "2026-12-01", "2027-01-20"]
    got = [c["effective"] for c in b.in_order([{"effective": d, "api": "A"} for d in dates], "2027-01-10")]
    assert got == ["2027-01-20", "2027-01", "2027-06-01", None, "2026-12-01", "2026-11-01"]


def test_entry_escapes_text_and_links_other_changes():
    html = b.entry(CHANGE, API, {"b-v2"})
    assert "A &lt;b&gt;" in html and "<code>/v1/&lt;x&gt;</code>" in html
    assert html.count('href="#b-v2"') == 1 and 'href="#c-v3"' not in html
    assert '(<a href="https://z.nl/b-v2">https://z.nl/b-v2</a>).' in html
    assert 'href="https://www.a.nl/x?a=1&amp;b=2"' in html and "Source: a.nl" in html


def test_labels_fit_in_the_calendar():
    assert b.label({"api": "Digipoort: FTP"}, {"company": "Logius"}) == "Digipoort"
    assert b.label({"api": "bol Retailer API: offers"}, {"company": "bol"}) == "bol"
    assert 'data-label="A &amp; Co"' in b.entry({**CHANGE, "api": "A very long name: x"}, API)


def test_companies_with_changes_link_to_them():
    apis = [{"company": name, "sector": "payments"} for name in ("B (Group)", "a")]
    assert b.covered(apis, {"B (Group)"}) == '          <div><dt>Payments</dt><dd>a, <a href="#changes" data-search="B (Group)">B (Group)</a></dd></div>'


def test_notes_use_the_words_on_the_page():
    assert b.note("look_for is common. It is under more, in look_for.") == "The search text is common. It is under More, in the search text."


class Tags(HTMLParser):
    VOID = {"meta", "link", "input", "img", "br"}

    def __init__(self):
        super().__init__()
        self.open, self.ids, self.targets, self.files = [], [], [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag not in self.VOID:
            self.open.append(tag)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for address in (attrs.get("href"), attrs.get("src")):
            if address and address.startswith("#"):
                self.targets.append(address[1:])
            elif address and "://" not in address and address != "./":
                self.files.append(address)

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        assert self.open.pop() == tag


def test_the_real_page(tmp_path):
    b.build(tmp_path / "site")
    html = (tmp_path / "site/index.html").read_text()
    tags = Tags()
    tags.feed(html)
    changes = json.loads((b.ROOT / "feed/changes.json").read_text())["changes"]
    assert not tags.open
    assert len(tags.ids) == len(set(tags.ids))
    assert {c["id"] for c in changes} <= set(tags.ids)
    assert set(tags.targets) <= set(tags.ids)
    assert all((tmp_path / "site" / name).is_file() for name in tags.files)
    assert "look_for" not in html
    assert (tmp_path / "site/share.jpg").is_file()
    assert json.loads((tmp_path / "site/feed/breaks.json").read_text())["schema"] == 1  # the integration reads this file


def test_the_sister_site_is_linked_only_when_online(monkeypatch):
    monkeypatch.setattr(b, "SISTER_ONLINE", False)
    assert b.SISTER not in b.page()
    monkeypatch.setattr(b, "SISTER_ONLINE", True)
    assert b.page().count(f'href="{b.SISTER}"') == 2
