#!/usr/bin/env python3
"""Collect reference figures from paper PDFs for the gallery.

  harvest_figures.py auto  <id> <pdf-or-url> --work DIR     crop every captioned figure, build contact sheets
  harvest_figures.py crop  <id> <page> x0 y0 x1 y1 --work DIR --name figN   crop one region by hand (PDF points)
  harvest_figures.py page  <id> <page> --work DIR           render one page to find crop coordinates
  harvest_figures.py index --gallery DIR                    validate entries and rebuild INDEX.md and sheets
  harvest_figures.py fetch --gallery DIR --work DIR         download the listed papers and crop missing images

Requires pymupdf and pillow.
"""
from __future__ import annotations

import argparse
import colorsys
import json
import re
import sys
import urllib.request
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pymupdf
from PIL import Image, ImageDraw, ImageFont

CAPTION = re.compile(r"^\s*(?:Figure|FIGURE|Fig\.|FIG\.)\s*(\d+)\s*[:.|]?\s*(.*)", re.S)
OTHER_CAPTION = re.compile(r"^\s*(?:Table|TABLE|Algorithm|Listing)\s*\w+\s*[:.|]")
DPI = 220
CATEGORIES = ("motivation", "mechanism", "result")
REQUIRED = ("file", "paper", "venue", "year", "status", "source", "pdf", "figure", "category", "form",
            "palette", "legend", "panel_labels", "lesson")
LEGEND = ("none", "direct", "inside", "outside")
PANEL_LABELS = ("none", "below", "above", "inside")


def fetch(pid: str, src: str, work: Path) -> Path:
    out = work / "pdfs" / f"{pid}.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.read_bytes()[:5] == b"%PDF-":
        return out
    if re.match(r"https?://", src):
        req = urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0 (figure reference collector)"})
        data = urllib.request.urlopen(req, timeout=120).read()
    else:
        data = Path(src).read_bytes()
    if data[:5] != b"%PDF-":
        sys.exit(f"{pid}: {src} did not return a PDF")
    out.write_bytes(data)
    return out


def text_blocks(page):
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        text = "\n".join("".join(s["text"] for s in ln["spans"]) for ln in b["lines"]).strip()
        if text:
            sizes = [s["size"] for ln in b["lines"] for s in ln["spans"]]
            yield pymupdf.Rect(b["bbox"]), text, len(b["lines"]), sum(sizes) / len(sizes)


def figure_regions(page, body_size: float):
    pw, ph = page.rect.width, page.rect.height
    blocks = list(text_blocks(page))
    graphics = [pymupdf.Rect(d["rect"]) for d in page.get_drawings()]
    graphics += [pymupdf.Rect(i["bbox"]) for i in page.get_image_info()]
    graphics = [g for g in graphics if g.width < pw * 0.98 and g.height < ph * 0.9 and g.y1 > 0 and g.x1 > 0]
    captions = [(r, m) for r, t, _, _ in blocks if (m := CAPTION.match(t))]
    for rect, m in captions:
        centre = (rect.x0 + rect.x1) / 2
        if rect.width > pw * 0.55 or abs(centre - pw / 2) < pw * 0.07:
            x0, x1 = pw * 0.05, pw * 0.95
        elif centre < pw / 2:
            x0, x1 = pw * 0.05, pw * 0.505
        else:
            x0, x1 = pw * 0.495, pw * 0.95
        col = x1 - x0
        top = ph * 0.04
        for r, t, lines, size in blocks:
            if r.y1 > rect.y0 + 2 or r.x1 < x0 + 5 or r.x0 > x1 - 5:
                continue
            is_body = lines >= 2 and r.width > col * 0.7 and abs(size - body_size) < 0.7
            if is_body or CAPTION.match(t) or OTHER_CAPTION.match(t):
                top = max(top, r.y1)
        inside = [g for g in graphics
                  if g.y0 >= top - 2 and g.y1 <= rect.y0 + 4 and g.x0 >= x0 - 8 and g.x1 <= x1 + 8
                  and (g.width > 2 or g.height > 2)]
        if not inside:
            continue
        box = pymupdf.Rect(inside[0])
        for g in inside[1:]:
            box |= g
        for r, _, _, _ in blocks:
            if r.y0 >= top - 1 and r.y1 <= rect.y0 + 1 and r.x0 >= x0 - 8 and r.x1 <= x1 + 8 and r.y1 > box.y0 - 14:
                box |= r
        if box.width < 40 or box.height < 25:
            continue
        yield int(m.group(1)), " ".join(m.group(2).split())[:300], (box + (-3, -3, 3, 3)) & page.rect


def save_crop(page, rect, path: Path, dpi: int = DPI):
    path.parent.mkdir(parents=True, exist_ok=True)
    pix = page.get_pixmap(clip=rect, dpi=dpi, alpha=False)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    if im.width > 1600:
        im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
    im.save(path, optimize=True)


def font(size):
    for f in (Path(__file__).parent / "fonts" / "LiberationSans-Regular.ttf",):
        if f.exists():
            return ImageFont.truetype(str(f), size)
    return ImageFont.load_default()


def sheet(items: list[tuple[Path, str]], out: Path, cols=3, cell=(500, 360)):
    rows = -(-len(items) // cols)
    canvas = Image.new("RGB", (cols * cell[0], rows * cell[1]), "white")
    draw = ImageDraw.Draw(canvas)
    f = font(17)
    for i, (path, label) in enumerate(items):
        x, y = (i % cols) * cell[0], (i // cols) * cell[1]
        im = Image.open(path).convert("RGB")
        im.thumbnail((cell[0] - 20, cell[1] - 40), Image.LANCZOS)
        canvas.paste(im, (x + (cell[0] - im.width) // 2, y + 28 + (cell[1] - 40 - im.height) // 2))
        draw.rectangle((x, y, x + cell[0] - 1, y + cell[1] - 1), outline="#bbbbbb")
        draw.text((x + 6, y + 5), label[:56], fill="black", font=f)
    out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out, optimize=True)


def body_size(doc) -> float:
    sizes = Counter()
    for p in doc.pages(0, min(6, len(doc))):
        for _, t, _, s in text_blocks(p):
            sizes[round(s, 1)] += len(t)
    return sizes.most_common(1)[0][0]


def cmd_auto(a):
    work = Path(a.work)
    pdf = fetch(a.id, a.src, work)
    doc = pymupdf.open(pdf)
    body = body_size(doc)
    outdir = work / "crops" / a.id
    found = {}
    for pno in range(min(len(doc), a.max_pages)):
        for num, cap, rect in figure_regions(doc[pno], body):
            if num in found:
                continue
            save_crop(doc[pno], rect, outdir / f"fig{num}.png")
            found[num] = {"figure": num, "page": pno + 1, "rect": [round(v, 1) for v in rect], "caption": cap}
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "captions.json").write_text(json.dumps(list(found.values()), indent=1, ensure_ascii=False), "utf-8")
    first = " ".join(doc[0].get_text().split())[:160]
    print(f"{a.id}: {len(doc)} pages, first text: {first}")
    items = [(outdir / f"fig{n}.png", f"{a.id} fig{n} p{found[n]['page']}") for n in sorted(found)]
    for i in range(0, len(items), 9):
        s = outdir / f"sheet{i // 9 + 1}.png"
        sheet(items[i:i + 9], s)
        print("sheet:", s)
    for n in sorted(found):
        print(f"  fig{n} p{found[n]['page']}: {found[n]['caption'][:110]}")


def cmd_crop(a):
    work = Path(a.work)
    page = pymupdf.open(work / "pdfs" / f"{a.id}.pdf")[a.page - 1]
    out = work / "crops" / a.id / f"{a.name}.png"
    save_crop(page, pymupdf.Rect(a.x0, a.y0, a.x1, a.y1), out)
    print(out)


def cmd_page(a):
    work = Path(a.work)
    page = pymupdf.open(work / "pdfs" / f"{a.id}.pdf")[a.page - 1]
    out = work / "crops" / a.id / f"page{a.page}.png"
    save_crop(page, page.rect, out, dpi=100)
    print(out, "page size in points:", page.rect.width, page.rect.height)


def colour_stats(path: Path) -> dict:
    """Share of coloured pixels, and mean saturation of them (0 grey, 1 pure)."""
    im = Image.open(path).convert("RGB")
    im.thumbnail((400, 400))
    px = list(im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata())
    sats, hues = [], Counter()
    for r, g, b in px:
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if s > 0.12 and v > 0.15:
            sats.append(s)
            hues[int(h * 12)] += 1
    return {"colour_share": round(len(sats) / len(px), 3),
            "saturation": round(sum(sats) / len(sats), 2) if sats else 0.0,
            "hues": sum(1 for c in hues.values() if c > 0.04 * max(1, len(sats)))}


def flat_colours(path: Path, k: int = 6) -> list[str]:
    """Most used exact non-grey colours. Flat fills and lines keep one exact value, so these are the author's hex codes."""
    im = Image.open(path).convert("RGB")
    im.thumbnail((900, 900), Image.NEAREST)
    total = im.width * im.height
    counts = Counter({c: n for n, c in im.getcolors(maxcolors=1 << 24)})
    picked = []
    for c, n in counts.most_common(400):
        if n < total * 0.0008 or len(picked) == k:
            break
        if max(c) - min(c) < 25:
            continue
        if all(sum(abs(x - y) for x, y in zip(c, q)) > 40 for q in picked):
            picked.append(c)
    return ["#%02X%02X%02X" % c for c in picked]


def measure(path: Path) -> dict:
    return {**colour_stats(path), "hex": flat_colours(path)}


def fetch_paper(job) -> list[str]:
    """Crop the missing figures of one paper. Returns a message for each figure that needs attention."""
    pid, url, wanted, gallery, work, max_pages = job
    pymupdf.TOOLS.mupdf_display_errors(False)
    try:
        doc = pymupdf.open(fetch(pid, url, Path(work)))
    except (Exception, SystemExit) as err:
        return [f"{pid}: {err}"]
    body = body_size(doc)
    left = {}
    for num, e in wanted.items():
        if "crop" in e:   # [page, x0, y0, x1, y1] in PDF points, for figures that were cropped by hand
            save_crop(doc[e["crop"][0] - 1], pymupdf.Rect(e["crop"][1:]), Path(gallery) / e["file"])
        else:
            left[num] = e
    for page in doc.pages(0, min(len(doc), max_pages)):
        for num, _, rect in figure_regions(page, body):
            if num in left:
                save_crop(page, rect, Path(gallery) / left.pop(num)["file"])
    return [f"{e['file']}: not found automatically, crop figure {n} by hand" for n, e in left.items()]


def cmd_fetch(a):
    g = Path(a.gallery)
    papers = {}
    for jf in sorted((g / "entries").glob("*.json")):
        for e in json.loads(jf.read_text("utf-8")):
            if not (g / e["file"]).is_file():
                pid = Path(e["file"]).stem.rsplit("-fig", 1)[0]
                papers.setdefault((pid, e["pdf"]), {})[e["figure"]] = e
    jobs = [(pid, url, wanted, str(g), a.work, a.max_pages) for (pid, url), wanted in papers.items()]
    print(f"{sum(len(j[2]) for j in jobs)} images missing from {len(jobs)} papers")
    with ProcessPoolExecutor(max_workers=4) as pool:
        for notes in pool.map(fetch_paper, jobs):
            for note in notes:
                print(" ", note)
    a.allow_missing = True
    cmd_index(a)


def cmd_index(a):
    g = Path(a.gallery)
    entries, errors = [], []
    for jf in sorted((g / "entries").glob("*.json")):
        for e in json.loads(jf.read_text("utf-8")):
            where = f"{jf.name}:{e.get('file', '?')}"
            missing = [k for k in REQUIRED if e.get(k) in (None, "")]
            if missing:
                errors.append(f"{where} missing {missing}")
                continue
            if e["category"] not in CATEGORIES:
                errors.append(f"{where} bad category {e['category']}")
            if e["legend"] not in LEGEND:
                errors.append(f"{where} bad legend {e['legend']}")
            if e["panel_labels"] not in PANEL_LABELS:
                errors.append(f"{where} bad panel_labels {e['panel_labels']}")
            if not (g / e["file"]).is_file():
                if a.allow_missing:
                    continue
                errors.append(f"{where} image not found")
                continue
            entries.append(e)
    names = Counter(e["file"] for e in entries)
    errors += [f"duplicate file {n}" for n, c in names.items() if c > 1]
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    with ProcessPoolExecutor(max_workers=6) as pool:
        measured = pool.map(measure, [g / e["file"] for e in entries], chunksize=8)
        entries = [{**e, **m} for e, m in zip(entries, measured)]

    for old in (g / "sheets").glob("*.png"):
        old.unlink()
    papers = {(e["paper"], e["venue"], e["year"]) for e in entries}
    lines = ["# Figure gallery index", "",
             f"{len(entries)} figures from {len(papers)} papers. Rebuilt by `scripts/harvest_figures.py index`; edit "
             "`entries/*.json`, not this file.", "",
             "Open a sheet to browse, then open the full image of each figure you plan to learn from.", ""]
    for cat in CATEGORIES:
        rows = sorted((e for e in entries if e["category"] == cat), key=lambda e: (e["form"], -int(e["year"])))
        lines += [f"## {cat.capitalize()} ({len(rows)})", ""]
        n_sheets = -(-len(rows) // 12)
        for i in range(n_sheets):
            chunk = rows[i * 12:i * 12 + 12]
            sheet([(g / e["file"], f"{Path(e['file']).stem}") for e in chunk], g / "sheets" / f"{cat}_{i + 1}.png")
        lines += ["Sheets: " + ", ".join(f"[{cat}_{i + 1}](sheets/{cat}_{i + 1}.png)" for i in range(n_sheets)), "",
                  "| Form | Image | Paper | Palette | What to learn |", "|---|---|---|---|---|"]
        for e in rows:
            cell = lambda s: str(s).replace("|", "/").replace("\n", " ")
            lines.append(f"| {cell(e['form'])} | [{Path(e['file']).stem}]({e['file']}) | {cell(e['paper'])} "
                         f"({cell(e['venue'])} {e['year']}, {cell(e['status'])}), Fig. {e['figure']} "
                         f"| {cell(e['palette'])} {' '.join(e['hex'])} | {cell(e['lesson'])} |")
        lines.append("")
    (g / "INDEX.md").write_text("\n".join(lines), "utf-8")

    stats = ["# Measured habits of the gallery", "",
             "Computed from the entries and image pixels. Counts describe this collection only.", ""]
    for cat in CATEGORIES:
        rows = [e for e in entries if e["category"] == cat]
        if not rows:
            continue
        n = len(rows)
        med = lambda k: sorted(e[k] for e in rows)[n // 2]
        stats += [f"## {cat.capitalize()} (n = {n})", "",
                  "- Forms: " + ", ".join(f"{k} {v}" for k, v in Counter(e["form"] for e in rows).most_common()),
                  "- Legend: " + ", ".join(f"{k} {v}" for k, v in Counter(e["legend"] for e in rows).most_common()),
                  "- Panel labels: " + ", ".join(f"{k} {v}" for k, v in
                                                 Counter(e["panel_labels"] for e in rows).most_common()),
                  f"- Median share of coloured pixels: {med('colour_share'):.0%}",
                  f"- Median saturation of coloured pixels: {med('saturation')}",
                  f"- Median number of hues: {med('hues')}", ""]
    (g / "STATS.md").write_text("\n".join(stats), "utf-8")
    print(f"{len(entries)} figures, {len(papers)} papers;",
          dict(Counter(e["category"] for e in entries)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("auto")
    p.add_argument("id"), p.add_argument("src"), p.add_argument("--work", required=True)
    p.add_argument("--max-pages", type=int, default=16)
    p.set_defaults(fn=cmd_auto)
    p = sub.add_parser("crop")
    p.add_argument("id"), p.add_argument("page", type=int)
    for k in ("x0", "y0", "x1", "y1"):
        p.add_argument(k, type=float)
    p.add_argument("--work", required=True), p.add_argument("--name", required=True)
    p.set_defaults(fn=cmd_crop)
    p = sub.add_parser("page")
    p.add_argument("id"), p.add_argument("page", type=int), p.add_argument("--work", required=True)
    p.set_defaults(fn=cmd_page)
    p = sub.add_parser("index")
    p.add_argument("--gallery", required=True)
    p.set_defaults(fn=cmd_index, allow_missing=False)
    p = sub.add_parser("fetch")
    p.add_argument("--gallery", required=True), p.add_argument("--work", required=True)
    p.add_argument("--max-pages", type=int, default=16)
    p.set_defaults(fn=cmd_fetch)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
