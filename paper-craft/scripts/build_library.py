#!/usr/bin/env python3
"""Verify extracted exemplar passages against their source papers and assemble the library.

Input:  a directory of per-paper JSON files produced with library/EXTRACTION_BRIEF.md,
        and a sources file mapping paper id -> plain-text file of the paper (pdftotext output).
Output: library/passages/<MOVE>.md  (verbatim passages grouped by rhetorical move)
        library/papers.md           (per-paper archetype, claim, heading skeleton, style notes)

A passage is kept only when its words are found in the source text. Anything an
extraction agent paraphrased or invented is dropped and listed in the report.

Usage:
  python3 build_library.py --raw RAW_DIR --sources SOURCES.json [--out LIBRARY_DIR] [--min-match 0.8]
"""
import argparse
import glob
import json
import os
import re
import unicodedata

MOVES = [
    ("ABS", "Abstract", "The whole paper in brief: setting, what is wrong or unknown, what the paper finds, the evidence, what follows."),
    ("I-OPEN", "Introduction opening", "Establishes the phenomenon or practice and reaches the tension quickly."),
    ("I-GAP", "Gap or broken assumption", "Shows what current work assumes or leaves unchecked, and why that matters."),
    ("I-INSIGHT", "Core finding or idea", "Delivers the paper's answer to the gap."),
    ("I-CONTRIB", "Contributions", "Tells the reviewer what to check and where."),
    ("SCOPE", "Scope", "Says what the paper covers and what it leaves out."),
    ("DEF", "Naming a concept", "Introduces a term after showing the thing it names."),
    ("SETUP", "Problem formulation, notation, threat model", "Fixes objects, symbols, and assumptions."),
    ("M-MOTIV", "Method motivation", "Derives a design from an obstacle."),
    ("M-EQ", "Equation sandwich", "Purpose before the equation, a reading of it after."),
    ("M-REMARK", "Remark", "Answers an objection before the reader raises it."),
    ("E-SETUP", "Experimental setup", "Compact, labelled, reproducible."),
    ("E-MAIN", "Main result commentary", "Takeaway, the proof of it, the exception, the meaning."),
    ("E-CONTROL", "Control", "Rules out an alternative explanation."),
    ("E-MECH", "Mechanism analysis", "Explains why the result happens."),
    ("E-EXCEPT", "Exception, failure, calibration", "Shows where the claim stops."),
    ("RW", "Related work", "Positions the paper by question and assumption."),
    ("LIMIT", "Limitations", "What cannot be concluded."),
    ("CONCL", "Conclusion", "Claim, evidence, boundary."),
    ("CAP-FIG", "Figure captions", "Takeaway first, then how to read the figure."),
    ("CAP-TAB", "Table captions", "Self-contained."),
    ("TRANS", "Bridges and appendix pointers", "Section openings and closings; pointers that state the result."),
    ("PLAIN", "Plain-language sentences", "A dense point restated in everyday words."),
]


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return re.sub(r"[^a-z0-9]", "", s.lower())


def match_fraction(passage, source_norm, chunk_words=8):
    """Share of the passage's prose found verbatim in the source.

    Math is written as LaTeX in the passage and as loose glyphs in the pdftotext source, so the passage
    is cut at every math span and each prose segment is matched on its own, in overlapping word chunks.
    """
    segments = re.split(r"\$\$.*?\$\$|\$[^$]*\$|\\\[.*?\\\]", passage, flags=re.S)
    hit = total = 0
    for seg in segments:
        words = re.findall(r"\S+", re.sub(r"\\[a-zA-Z]+", " ", seg))
        if len(words) < 4:
            continue
        n = min(chunk_words, len(words))
        chunks = [" ".join(words[i:i + n]) for i in range(0, len(words) - n + 1, max(n // 2, 1))]
        total += len(chunks)
        hit += sum(1 for c in chunks if norm(c) in source_norm)
    return hit / total if total else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", required=True)
    ap.add_argument("--sources", required=True)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "library"))
    ap.add_argument("--min-match", type=float, default=0.8)
    a = ap.parse_args()

    sources = json.load(open(a.sources))
    papers, kept, dropped = [], {}, []
    for f in sorted(glob.glob(os.path.join(a.raw, "*.json"))):
        try:
            d = json.load(open(f))
        except Exception as e:
            print(f"SKIP {f}: not valid JSON ({e})")
            continue
        pid = d.get("id") or os.path.basename(f)[:-5]
        if pid not in sources or not os.path.exists(sources[pid]):
            print(f"SKIP {pid}: no source text listed")
            continue
        src = norm(open(sources[pid], encoding="utf-8", errors="ignore").read())
        papers.append(d)
        ok = 0
        for p in d.get("passages", []):
            text = (p.get("text") or "").strip()
            move = (p.get("move") or "").strip().upper()
            if not text or move not in {m for m, _, _ in MOVES}:
                continue
            frac = match_fraction(text, src)
            need = 0.5 if move == "M-EQ" else a.min_match
            if frac >= need:
                kept.setdefault(move, []).append((d, p))
                ok += 1
            else:
                dropped.append((pid, move, round(frac, 2), text[:70]))
        d["_kept"] = ok
        d["_style_ok"] = [s for s in d.get("style_notes", [])
                          if match_fraction(s.get("example", ""), src, chunk_words=6) >= 0.7]

    pdir = os.path.join(a.out, "passages")
    os.makedirs(pdir, exist_ok=True)
    for old in glob.glob(os.path.join(pdir, "*.md")):
        os.remove(old)
    for code, name, job in MOVES:
        items = kept.get(code, [])
        if not items:
            continue
        lines = [f"# {code}: {name}", "", job, "",
                 f"{len(items)} verbatim passages from {len({d['id'] for d, _ in items})} papers. "
                 "Read two or three from different papers, note what they share, then write your own. "
                 "The wording belongs to its authors: learn the shape and register, never reuse a sentence.", ""]
        lines += ["## Index", "", "Pick two or three rows from different papers, then read only those passages (search for the heading).", "",
                  "| # | Paper | Where | Words | What it shows |", "|---|---|---|---|---|"]
        for n, (d, p) in enumerate(items, 1):
            does = " ".join(p.get("does", "").split())
            first = re.split(r"(?<=[.!?])\s", does)[0][:150].replace("|", "/")
            where = p.get("where", "").replace("|", "/")
            lines.append(f"| {n} | {d['id']} | {where} | {len(p['text'].split())} | {first} |")
        lines.append("")
        for n, (d, p) in enumerate(items, 1):
            lines += [f"## {n}. {d['id']} ({d.get('venue', '')}), {p.get('where', '')}", ""]
            lines += ["> " + ln if ln.strip() else ">" for ln in p["text"].strip().split("\n")]
            lines += ["", f"**What it does.** {p.get('does', '').strip()}", ""]
        open(os.path.join(pdir, code + ".md"), "w", encoding="utf-8").write("\n".join(lines))

    lines = ["# Papers in the library", "",
             "Use this to pick which papers to read for a given argument shape, and to see how each one structures its headings.", ""]
    lines += ["| Paper | Venue | Archetype | Verified passages |", "|---|---|---|---|"]
    for d in papers:
        lines.append(f"| `{d['id']}` {d.get('title', '')} | {d.get('venue', '')} | {d.get('archetype', '')} | {d['_kept']} |")
    for d in papers:
        lines += ["", f"## {d['id']}", "", f"**{d.get('title', '')}** ({d.get('venue', '')})", "",
                  f"Claim: {d.get('claim', '')}", "", "Heading skeleton:", "", "```"]
        lines += [str(h) for h in d.get("skeleton", [])]
        lines += ["```", ""]
        if d["_style_ok"]:
            lines.append("Prose habits (each with a verbatim example):")
            lines.append("")
            for s in d["_style_ok"]:
                lines.append(f"- {s.get('observation', '')} *\"{s.get('example', '').strip()}\"*")
    open(os.path.join(a.out, "papers.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

    total = sum(len(v) for v in kept.values())
    print(f"{len(papers)} papers, {total} passages kept, {len(dropped)} dropped (not found verbatim in the source).")
    for code, _, _ in MOVES:
        if kept.get(code):
            print(f"  {code:10s} {len(kept[code]):3d} passages from {len({d['id'] for d, _ in kept[code]})} papers")
    for pid, move, frac, head in dropped:
        print(f"  DROPPED {pid} {move} match={frac}: {head}...")


if __name__ == "__main__":
    main()
