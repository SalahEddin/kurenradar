import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
import update_readme as u  # noqa: E402


def change(effective, api="A"):
    return {"id": "x", "api_id": "a", "api": api, "effective": effective, "stops": "x | y", "do": "z", "source": "https://a.nl"}


def test_coming_up_shows_the_next_three_months():
    data = {"checked": "2027-01-10", "changes": [change(e, e or "none") for e in ("2027-04-20", "2027-02", "2027-01", "2027", "2027-01-09", "2027-01-10", "2026-12", None)]}
    names = [line.split("[")[1].split("]")[0] for line in u.coming_up(data).split("\n")[2:]]
    assert names == ["2027-01-10", "2027-01", "2027-02", "2027"]
    assert "x \\| y" in u.coming_up(data)


def test_dates():
    assert [u.spoken(d) for d in ("2027", "2027-02", "2027-02-03")] == ["2027", "February 2027", "3 February 2027"]


def test_readme_is_up_to_date():
    assert u.readme() == (u.ROOT / "README.md").read_text(), "Run: uv run python tools/update_readme.py"


def test_a_long_table_ends_with_a_link():
    data = {"checked": "2027-01-10", "changes": [change(f"2027-02-{day:02}") for day in range(1, 13)]}
    lines = u.coming_up(data).split("\n")
    assert len([line for line in lines if line.startswith("| 1&nbsp;") or "&nbsp;February" in line]) == u.SHOWN
    assert "See all 12 changes" in lines[-1]


def test_the_table_shows_the_first_sentence():
    assert u.first_sentence("TLS 1.0 and 1.1 fail. Use 1.2.") == "TLS 1.0 and 1.1 fail."
    assert u.first_sentence("Version 1 stops") == "Version 1 stops"
