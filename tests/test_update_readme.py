import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
import update_readme as u  # noqa: E402


def change(effective, api="A"):
    return {"id": "x", "api_id": "a", "api": api, "effective": effective, "stops": "x | y", "do": "z", "source": "https://a.nl"}


def test_coming_up_shows_the_next_three_months():
    data = {"checked": "2027-01-10", "changes": [change(e, e or "none") for e in ("2027-04-20", "2027-02", "2027-01", "2027", "2027-01-09", "2027-01-10", "2026-12", None)]}
    names = [line.split(" | ")[1] for line in u.coming_up(data).split("\n")[2:]]
    assert names == ["2027", "2027-01", "2027-01-10", "2027-02"]
    assert "x \\| y" in u.coming_up(data)


def test_dates():
    assert [u.spoken(d) for d in ("2027", "2027-02", "2027-02-03")] == ["2027", "February 2027", "3 February 2027"]


def test_readme_is_up_to_date():
    assert u.readme() == (u.ROOT / "README.md").read_text()
