import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "communications-manager-agent" / "scripts"))
import note_lint as L  # noqa: E402

DASH = chr(0x2014)
NUDGE = "The new hiring plan is in the team folder. It changes who you interview with next month, so please read it."


def kinds(flags):
    return sorted({k for k, _ in flags})


def test_clean_nudge():
    flags, _ = L.lint(NUDGE, "nudge")
    assert flags == []


def test_booking_link_and_sales_phrase():
    flags, _ = L.lint(NUDGE + " Book a call at https://example.test/book/me", "nudge")
    assert "booking link" in kinds(flags) and "sales phrase" in kinds(flags)


def test_overclaim_and_punctuation():
    flags, _ = L.lint(NUDGE + " Guaranteed results" + DASH + "really!", "nudge")
    assert kinds(flags) == ["exclamation", "long dash", "overclaim"]


def test_allow_switches_off_house_style():
    flags, _ = L.lint(NUDGE + " Really" + DASH + "yes!", "nudge", allow=["dash", "exclamation"])
    assert flags == []


def test_length_range_per_genre():
    flags, words = L.lint(NUDGE, "founder")
    assert kinds(flags) == ["length"] and words < 120
    flags, _ = L.lint(NUDGE, "founder", lo=10, hi=50)
    assert flags == []


def _in_empty_dir(body):
    import os
    import tempfile
    old = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not os.path.exists(".crew")
            body(tmp)
        finally:
            os.chdir(old)


def test_scripts_run_with_no_crew_folder():
    import os
    import subprocess
    import sys as _sys
    scripts = sorted((pathlib.Path(__file__).resolve().parents[1] / "skills").glob("*/scripts/*.py"))
    assert scripts
    def body(tmp):
        for s in scripts:
            r = subprocess.run([_sys.executable, "-I", str(s), "--help"], capture_output=True, text=True, cwd=tmp,
                               timeout=60)
            assert r.returncode == 0, (s.name, r.stderr)
        assert not os.path.exists(".crew")
    _in_empty_dir(body)


def test_profile_allows_dash():
    import contextlib, io, os
    def body(tmp):
        words = " ".join(["word"] * 20)
        pathlib.Path("n.md").write_text("Shipped " + chr(0x2014) + " " + words + ".\n", encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            assert L.main(["n.md", "--genre", "caption"]) == 1
        os.makedirs(".crew")
        pathlib.Path(".crew/communications-manager-agent.md").write_text("long_dash: allow\n", encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            assert L.main(["n.md", "--genre", "caption"]) == 0
    _in_empty_dir(body)


# Hard messages


def _hard():
    ref = pathlib.Path(L.__file__).resolve().parents[1] / "references" / "hard-messages.md"
    import re
    out = {}
    parts = re.split(r"\n## \d\. ", ref.read_text(encoding="utf-8"))[1:]
    for name, sec in zip(["price", "outage", "missed", "layoff", "leaving", "shutdown"], parts):
        found = re.findall(r"\*\*(Does harm|Ready to change|To everyone who stays, within the hour)\*\*\n\n((?:>.*\n?)+)",
                           sec.split("\n## ")[0])
        assert len(found) == 2, name
        out[name] = [re.sub(r"^> ?", "", b, flags=re.M) for _, b in found]
    return out


def test_every_ready_text_in_the_reference_is_clean_and_every_harmful_one_is_not():
    for about, (bad, good) in _hard().items():
        assert L.lint(good, "hard", about=about)[0] == [], about
        assert len(L.lint(bad, "hard", about=about)[0]) >= 5, about


def test_a_missing_part_is_named():
    good = _hard()["price"][1]
    flags, _ = L.lint(good.replace("$19", "less").replace("$228", "a yearly sum"), "hard", about="price")
    assert ("not in the text", "the old and the new price") in flags
    late = "We have worked hard this year and there is a lot to be thankful for. " * 5 + good
    assert "news comes late" in kinds(L.lint(late, "hard", about="price", hi=900)[0])


def test_money_and_dates_in_other_forms():
    for m in ("USD 1,234.50 and USD 990", chr(0x20B9) + "1,234.50 or " + chr(0x20B9) + "999", "19 EUR to 25 EUR"):
        assert len(L._values(L.MONEY, m)) == 2, m
    for d in ("1 March", "March 1st", "2027-03-01", "01/03/2027"):
        assert L.DATE.search(d), d


def _run(args, tmp):
    import subprocess
    return subprocess.run([sys.executable, "-I", L.__file__] + args, capture_output=True, text=True, cwd=tmp, timeout=60)


def test_bad_input_stops_with_a_message():
    def body(tmp):
        pathlib.Path("empty.md").write_text(" \n", encoding="utf-8")
        pathlib.Path("bin.md").write_bytes(b"\xff\xfe\x00")
        pathlib.Path("n.md").write_text("one line\n", encoding="utf-8")
        for args in (["empty.md", "--genre", "nudge"], ["bin.md", "--genre", "nudge"], ["none.md", "--genre", "nudge"],
                     ["n.md", "--genre", "hard"]):
            r = _run(args, tmp)
            assert r.returncode == 2 and r.stderr and "Traceback" not in r.stderr, (args, r.stderr)
        assert _run(["n.md", "--genre", "hard", "--about", "outage"], tmp).returncode == 1
    _in_empty_dir(body)


def test_press_release_opening_is_flagged():
    assert "press release" in kinds(L.lint("Thrilled to announce a huge milestone. " + NUDGE, "nudge")[0])
