#!/usr/bin/env python3
"""SessionStart hook: when the working directory is a paper project, remind the session of its state.

Prints nothing outside paper projects. A paper project is a directory (or a parent, up to
three levels) that contains PAPER_STATE.md, or a directory that contains .tex files.
"""
import glob
import json
import os
import re
import sys


def find_state(cwd):
    d = cwd
    for _ in range(4):
        p = os.path.join(d, "PAPER_STATE.md")
        if os.path.isfile(p):
            return p
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return None


def section(text, name):
    m = re.search(r"^##\s*" + re.escape(name) + r".*?$(.*?)(?=^##\s|\Z)", text, flags=re.S | re.M)
    return m.group(1).strip() if m else ""


def main():
    try:
        ev = json.load(sys.stdin)
    except Exception:
        ev = {}
    cwd = ev.get("cwd") or os.getcwd()
    state = find_state(cwd)
    if state:
        text = open(state, encoding="utf-8", errors="ignore").read()
        story = "\n".join(l for l in section(text, "Story").splitlines()
                          if l.strip() and re.sub(r"<!--.*?-->", "", l.split(":**")[-1]).strip())
        terms = [r for r in re.findall(r"^\|(.+)\|\s*$", section(text, "Terms"), flags=re.M)
                 if r.split("|")[0].strip() and r.split("|")[0].strip().lower() != "term" and not set(r.strip()) <= set("-|: ")]
        todo = len(re.findall(r"TODO\(author\)", text))
        out = [f"[paper-craft] Paper project. State file: {state}",
               "Read it before writing or plotting, and update it when the author decides something. "
               "Use the paper-craft skill for any work on the paper's prose, structure, or figures."]
        if story:
            out.append("Story:\n" + story[:900])
        if terms:
            out.append("Locked terms: " + "; ".join(t.split("|")[0].strip() for t in terms[:12]))
        if todo:
            out.append(f"{todo} open TODO(author) item(s) in the state file.")
        print("\n".join(out))
    elif glob.glob(os.path.join(cwd, "*.tex")) or glob.glob(os.path.join(cwd, "*", "*.tex")):
        print("[paper-craft] This directory contains LaTeX sources and no PAPER_STATE.md. "
              "For work on a paper's prose, structure, or figures, use the paper-craft skill; "
              "it creates the state file on first substantive use.")


if __name__ == "__main__":
    main()
