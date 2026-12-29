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
