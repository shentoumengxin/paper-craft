#!/usr/bin/env python3
"""Report text in a figure PDF that collides with other text, is crossed by a line, or is too small.

  check_overlaps.py fig.pdf [--min-size 5.5]

Works on PDFs from TikZ, matplotlib and Chromium. Exit code 1 if anything is reported.
A reported line crossing can be intended (a label on a white patch over a line), so look before changing it.
"""
from __future__ import annotations

import argparse
import sys

import pymupdf


def words(page):
    """Horizontal words with a tight box around the visible letters."""
    out = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            if abs(line["dir"][1]) > 0.01:
                continue
            for s in line["spans"]:
                text = s["text"].strip()
                if text:
                    x0, _, x1, _ = s["bbox"]
                    base, size = s["origin"][1], s["size"]
                    out.append((pymupdf.Rect(x0, base - 0.68 * size, x1, base + 0.05 * size), text, size))
    return out


def segments(page):
    """Axis-parallel strokes, as (x0, y0, x1, y1). Hatching and curves are skipped."""
    for d in page.get_drawings():
        if d.get("color") is None or (d.get("stroke_opacity") or 1) < 0.3 or not d.get("width", 1):
            continue
        r, g, b = d["color"]
        if min(r, g, b) > 0.85:
            continue
        for it in d["items"]:
            if it[0] == "l":
                pairs = [(it[1], it[2])]
            elif it[0] == "re":
                q = it[1]
                pairs = [(q.tl, q.tr), (q.tr, q.br), (q.br, q.bl), (q.bl, q.tl)]
            else:
                continue
            for a, c in pairs:
                if abs(a.x - c.x) < 0.2 or abs(a.y - c.y) < 0.2:
                    yield min(a.x, c.x), min(a.y, c.y), max(a.x, c.x), max(a.y, c.y)


def check(page, min_size: float) -> list[str]:
    ws = words(page)
    found = []
    for i, (a, ta, _) in enumerate(ws):
        for b, tb, _ in ws[i + 1:]:
            ox, oy = min(a.x1, b.x1) - max(a.x0, b.x0), min(a.y1, b.y1) - max(a.y0, b.y0)
            if ox > 0.8 and oy > 0.8:
                found.append(f'text overlaps text: "{ta}" and "{tb}"')
    segs = list(segments(page))
    for r, t, size in ws:
        inner = r + (0.6, 0.6, -0.6, -0.6)
        if any(x0 < inner.x1 and x1 > inner.x0 and y0 < inner.y1 and y1 > inner.y0 for x0, y0, x1, y1 in segs):
            found.append(f'line crosses text: "{t}"')
        if size < min_size and len(t) > 1:
            found.append(f'small text ({size:.1f} pt): "{t}"')
        if r.x0 < -0.5 or r.y0 < -0.5 or r.x1 > page.rect.width + 0.5 or r.y1 > page.rect.height + 0.5:
            found.append(f'text leaves the page: "{t}"')
    return list(dict.fromkeys(found))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", nargs="+")
    ap.add_argument("--min-size", type=float, default=5.5)
    a = ap.parse_args()
    bad = False
    for path in a.pdf:
        found = [f for page in pymupdf.open(path) for f in check(page, a.min_size)]
        print(f"{path}: {'no collisions found' if not found else ''}")
        for f in found:
            print("  " + f)
        bad |= bool(found)
    sys.exit(bad)


if __name__ == "__main__":
    main()
