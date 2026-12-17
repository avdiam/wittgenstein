#!/usr/bin/env python3
"""Check that the Greek and English essays are aligned line by line.

    python tools/check_alignment.py      # exit 1 if the two editions drift apart

Line N of Language_Logic_Machines.md is the translation of line N of
Logiki_Glossa_Michanes.md (CLAUDE.md, "Editing conventions"). The words are
not compared, only the shape of each line: blank, heading (with its level and
section number), table row (with its number of cells), list item, quotation,
figure or paragraph. The glossary entries are in a different order in English,
but every one of them is a list item, so the check holds there too.
Run by tools/build_all.py, with or without --check.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GREEK = ROOT / "Logiki_Glossa_Michanes.md"
ENGLISH = ROOT / "Language_Logic_Machines.md"
MAX_REPORTED = 10


def shape(line):
    """What kind of line this is, without its words."""
    s = line.strip()
    if not s:
        return "blank"
    m = re.match(r"(#{1,6})\s+(\d+\.)?", s)
    if m:
        return f"heading {len(m.group(1))}" + (f" {m.group(2)}" if m.group(2) else "")
    if s.startswith("|"):
        return f"table row, {s.strip('|').count('|') + 1} cells"
    if s.startswith("!["):
        return "figure"
    if s.startswith(">"):
        return "quotation"
    if re.match(r"[-*+]\s", s):
        return "list item"
    if re.match(r"\d+\.\s", s):
        return "numbered item"
    return "paragraph"


def main():
    for path in (GREEK, ENGLISH):
        if not path.exists():
            print(f"check_alignment: missing {path.name}")
            sys.exit(1)
    greek = GREEK.read_text(encoding="utf-8").split("\n")
    english = ENGLISH.read_text(encoding="utf-8").split("\n")
    faults = []
    if len(greek) != len(english):
        faults.append(f"{GREEK.name} has {len(greek)} lines, {ENGLISH.name} has {len(english)}")
    for n, (g, e) in enumerate(zip(greek, english), start=1):
        sg, se = shape(g), shape(e)
        if sg != se:
            faults.append(f"line {n}: Greek {sg}, English {se}")
    if faults:
        print(f"NOT ALIGNED: {GREEK.name} and {ENGLISH.name} ({len(faults)} fault(s); "
              "the first one usually shows where a line was added or removed)")
        for f in faults[:MAX_REPORTED]:
            print("  " + f)
        sys.exit(1)
    print(f"aligned: {GREEK.name} and {ENGLISH.name} ({len(greek)} lines)")


if __name__ == "__main__":
    main()
