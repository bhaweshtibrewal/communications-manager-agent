#!/usr/bin/env python3
"""Lint a milestone note, announcement, internal nudge or repost caption.

Usage: note_lint.py draft.md --genre founder|announce|nudge|caption [--allow dash] [--allow exclamation]
                    [--min N] [--max N]
Exit 0 when clean, 1 when something is flagged.
"""
import argparse
import pathlib
import re
import sys

RANGES = {"founder": (120, 600), "announce": (30, 120), "nudge": (10, 60), "caption": (15, 80)}
SALES = ["book a call", "book a demo", "schedule a demo", "schedule a call", "limited offer", "sign up today",
         "free trial", "act now", "grab your", "claim your", "discount"]
OVERCLAIM = ["guaranteed", "guarantee", "revolutionary", "game changer", "game-changing", "world's first",
             "best in the world", "unbeatable", "100% success"]
BOOKING_LINK = re.compile(r"https?://\S*(calendly|book|schedule|meeting|demo)\S*", re.I)


def lint(text, genre, allow=(), lo=None, hi=None):
    flags = []
    low = text.lower()
    for m in BOOKING_LINK.finditer(text):
        flags.append(("booking link", m.group(0)))
    flags += [("sales phrase", p) for p in SALES if p in low]
    flags += [("overclaim", p) for p in OVERCLAIM if re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", low)]
    if "dash" not in allow and re.search("[" + chr(0x2014) + chr(0x2013) + "]", text):
        flags.append(("long dash", "use a full stop or a comma"))
    if "exclamation" not in allow and "!" in text:
        flags.append(("exclamation", "remove it"))
    words = len(re.findall(r"[A-Za-z0-9']+", text))
    dlo, dhi = RANGES[genre]
    lo, hi = lo or dlo, hi or dhi
    if words < lo or words > hi:
        flags.append(("length", f"{words} words, expected {lo} to {hi}"))
    return flags, words


MEMBER = "communications-manager-agent"


def load_profile(path, member=MEMBER):
    """Key: value facts from the crew profile and this member's file beside it (.crew/<member>.md).

    A missing folder or file gives an empty dict, so the script runs the same with no .crew/ at all.
    Only plain keys are read; secrets never belong in these files.
    """
    import os
    import re
    facts = {}
    if not path:
        return facts
    folder = os.path.dirname(os.path.abspath(path))
    for p in (path, os.path.join(folder, member + ".md")):
        try:
            with open(p, encoding="utf-8") as fh:
                for line in fh:
                    m = re.match(r"^([a-z][a-z0-9_]*):[ \t]*(.*?)\s*$", line)
                    if m and m.group(2):
                        facts[m.group(1)] = m.group(2)
        except (OSError, UnicodeDecodeError):
            continue
    return facts


def _choice(*allowed):
    """A cast that accepts one of the allowed words (the first word of the value, any case)."""
    def cast(value):
        word = str(value).split()[0].lower() if str(value).split() else ""
        if word not in allowed:
            raise ValueError(value)
        return word
    return cast


def _pick(cli, facts, key, cast, default):
    """Command-line value first, then the profile key, then the built-in default."""
    if cli is not None:
        return cli
    try:
        return cast(facts[key])
    except (KeyError, ValueError, TypeError):
        return default


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--genre", choices=sorted(RANGES), required=True)
    ap.add_argument("--allow", action="append", default=[])
    ap.add_argument("--min", type=int)
    ap.add_argument("--max", type=int)
    ap.add_argument("--profile", default=".crew/profile.md", help="crew profile with project facts (default .crew/profile.md; a missing file is fine)")
    a = ap.parse_args(argv)
    facts = load_profile(a.profile)
    for key, word in (("long_dash", "dash"), ("exclamation", "exclamation")):
        if _pick(None, facts, key, _choice("flag", "allow"), "flag") == "allow" and word not in a.allow:
            a.allow.append(word)
    flags, words = lint(pathlib.Path(a.draft).read_text(encoding="utf-8"), a.genre, a.allow, a.min, a.max)
    for kind, detail in flags:
        print(f"{kind:<13} {detail}")
    print(f"{words} words, {len(flags)} flag(s)")
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
