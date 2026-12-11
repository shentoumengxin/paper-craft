#!/usr/bin/env python3
"""Find term drift: alternatives that the paper's term table says not to use.

Reads the '## Terms' table of PAPER_STATE.md:
    | Term | Meaning | Do not use |
    | noise concentration | ... | noise accumulation, label-noise pile-up |

Usage: python3 term_check.py PAPER_STATE.md main.tex sections/*.tex
"""
import re
import sys


def terms(state_path):
    text = open(state_path, encoding="utf-8").read()
    m = re.search(r"^##\s*Terms.*?$(.*?)(?=^##\s|\Z)", text, flags=re.S | re.M)
    out = []
    for row in re.findall(r"^\|(.+)\|\s*$", m.group(1) if m else "", flags=re.M):
        cells = [c.strip() for c in row.split("|")]
        if len(cells) < 3 or not cells[0] or cells[0].lower() == "term" or set(cells[0]) <= set("-: "):
            continue
        banned = [b.strip() for b in re.split(r"[,;]", cells[2]) if b.strip()]
        out.append((cells[0], banned))
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    table = terms(argv[0])
    if not table:
        print("No terms found in the '## Terms' table of", argv[0])
        return 0
    hits = 0
    for path in argv[1:]:
        for ln, line in enumerate(open(path, encoding="utf-8", errors="ignore"), 1):
            if line.lstrip().startswith("%"):
                continue
            for term, banned in table:
                for b in banned:
                    if re.search(r"(?<![A-Za-z])" + re.escape(b) + r"(?![A-Za-z])", line, flags=re.I):
                        hits += 1
                        print(f"{path}:{ln}: '{b}' -> use '{term}'   | {line.strip()[:100]}")
    print(f"{hits} drifted term(s) across {len(argv) - 1} file(s); {len(table)} locked term(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
