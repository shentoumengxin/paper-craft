#!/usr/bin/env python3
"""Print the skim view of a LaTeX paper: title, abstract, headings, bold paragraph lead-ins, captions.

This is what a reviewer reads in the first five minutes. The argument should be
recoverable from it alone.

Usage: python3 skim.py main.tex            (follows \\input and \\include)
       python3 skim.py sections/*.tex
"""
import os
import re
import sys


def load(path, seen=None):
    seen = seen or set()
    path = path if os.path.splitext(path)[1] else path + ".tex"
    real = os.path.abspath(path)
    if real in seen or not os.path.exists(real):
        return ""
    seen.add(real)
    src = open(real, encoding="utf-8", errors="ignore").read()
    src = re.sub(r"(?<!\\)%.*", "", src)
    base = os.path.dirname(real)

    def sub(m):
        return load(os.path.join(base, m.group(1).strip()), seen)

    return re.sub(r"\\(?:input|include)\{([^}]+)\}", sub, src)


def braces(src, start):
    """Return the content of the brace group opening at src[start] == '{'."""
    depth, i = 0, start
    while i < len(src):
        if src[i] == "{" and (i == 0 or src[i - 1] != "\\"):
            depth += 1
        elif src[i] == "}" and src[i - 1] != "\\":
            depth -= 1
            if depth == 0:
                return src[start + 1:i]
        i += 1
    return src[start + 1:]


def clean(t):
    t = re.sub(r"~?\\(?:cite\w*)\*?(?:\[[^\]]*\])*\{[^}]*\}", "", t)
    t = re.sub(r"\\(?:label)\{[^}]*\}", "", t)
    t = re.sub(r"\\(?:ref|eqref|autoref|cref|Cref)\{[^}]*\}", "#", t)
    for _ in range(3):
        t = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", "", t)
    return re.sub(r"\s+", " ", t.replace("~", " ").replace("{", "").replace("}", "")).strip()


def main(paths):
    src = "\n".join(load(p) for p in paths)
    events = []
    pat = re.compile(r"\\(title|section|subsection|subsubsection|paragraph|mypara|caption)\*?(?:\[[^\]]*\])?\s*\{")
    for m in pat.finditer(src):
        events.append((m.start(), m.group(1), braces(src, m.end() - 1)))
    # bold run-in lead-ins: a paragraph that starts with \textbf{...}
    for m in re.finditer(r"(?:^|\n\s*\n)\s*(?:\\noindent\s*)?\\textbf\{", src):
        events.append((m.end() - 1, "lead", braces(src, m.end() - 1)))
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", src, flags=re.S)
    if m:
        events.append((m.start(), "abstract", m.group(1)))
    events.sort(key=lambda e: e[0])
    indent = {"title": "", "abstract": "", "section": "", "subsection": "  ", "subsubsection": "    ",
              "paragraph": "      ¶ ", "mypara": "      ¶ ", "lead": "      ¶ ", "caption": "      [caption] "}
    n_lead = n_label = 0
    counters = [0, 0, 0]
    for _, kind, text in events:
        text = clean(text)
        if not text:
            continue
        if kind == "caption":
            first = re.split(r"(?<=[.!?])\s", text, maxsplit=1)[0]
            print(indent[kind] + first)
        elif kind == "section":
            counters = [counters[0] + 1, 0, 0]
            print(f"\n{counters[0]} {text}")
        elif kind == "subsection":
            counters = [counters[0], counters[1] + 1, 0]
            print(f"  {counters[0]}.{counters[1]} {text}")
        elif kind == "subsubsection":
            counters[2] += 1
            print(f"    {counters[0]}.{counters[1]}.{counters[2]} {text}")
        elif kind == "title":
            print("TITLE: " + text)
        elif kind == "abstract":
            print("ABSTRACT: " + text + "\n")
        else:
            n_lead += 1
            if len(text.split()) <= 3:
                n_label += 1
            print(indent[kind] + text)
    if n_lead:
        print(f"\n-- {n_lead} paragraph lead-ins, {n_label} are labels of three words or fewer. "
              "Labels suit setup paragraphs. Paragraphs that report a finding need a claim as their lead-in.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    sys.exit(main(sys.argv[1:]))
