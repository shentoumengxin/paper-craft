---
name: scientific-figure-design
description: >-
  Draws, restyles and reviews figures for academic papers by first studying a
  local gallery of real figures from award-winning and influential security, AI
  and systems papers (2020-2026): motivation figures, mechanism and
  architecture diagrams, and result charts. Use whenever the user wants to
  make, redraw, polish or critique a paper figure, plot, diagram, teaser,
  threat model, workflow or figure caption, asks for reference figures or
  how good papers draw something, or says a figure looks AI-generated, plastic
  or templated. 论文画图, 机制图, 动机图, 结果图, 配色, 参考图库, 去AI味, 塑料感.
---

# Scientific Figure Design

Good figures look like someone made choices for this paper. Generated figures look alike because they come from the same defaults. So the work here starts from real figures: look at several, decide what to borrow, then draw. Rules in the reference files help with details, but the images are the standard.

## Workflow

### 1. State the point

Write one sentence saying what the reader should understand from the figure. If there are two points, make two figures or drop one. Then name the type:

- **motivation**: shows the problem, a surprising observation or a concrete example
- **mechanism**: shows a system, an attack, a method or a threat model
- **result**: shows measured data

### 2. Study the gallery

Skipping this step brings back the defaults, even when the figure seems simple.

If `gallery/images/` or `gallery/sheets/` is missing, run `python scripts/harvest_figures.py fetch --gallery gallery --work <temp-dir>` once. It downloads the listed papers and crops the figures.

1. Open one or two contact sheets for the type: `gallery/sheets/<type>_<n>.png`. Each sheet shows 12 figures with their names.
2. In `gallery/INDEX.md`, search for the forms or topics that fit. Each row gives the paper, the exact colours and what to learn from it. The file is long, so search it instead of reading it whole.
3. Open the full image of 3 to 5 figures, from different papers, in `gallery/images/`.
4. Note what you will borrow from each: the layout from one, the labelling from another, the colours from a third. Do not copy one figure as a whole, and do not copy its content.

`gallery/STATS.md` counts how often the collected papers use each form, legend position and panel label position. Use it when a style question comes up.

### 3. Check your first idea against the known tells

Read [references/ai_tells.md](references/ai_tells.md). It is short and holds observations from human researchers about how current models draw. If your plan matches a row, change the plan now, because colours and form are hard to fix later.

If the paper already has figures, keep their font, colours and meaning of each colour. One consistent paper matters more than one better figure. Any style the user has chosen for the paper comes before everything in this skill.

### 4. Draw

- Result charts: [references/charts.md](references/charts.md) has printed widths, chart choice, colour sets and matplotlib settings.
- Diagrams: [references/schematics.md](references/schematics.md) covers TikZ, matplotlib and SVG, and how plain diagrams are built.

Plot only real data. If numbers are missing, ask for them or mark the figure clearly as using placeholder data.

### 5. Look at it and revise

Render the figure to PNG at 200 to 300 DPI and open it. Run `python scripts/check_overlaps.py fig.pdf`, which lists text that touches other text, is crossed by a line, is too small or leaves the page. It gives hints, so confirm each one in the image. Then compare the figure with the references you chose and ask:

- Is the point from step 1 visible within a few seconds?
- Would it look out of place among the gallery figures? If so, which element gives it away?
- Does each label sit next to the thing it names, so nobody has to guess?
- Can anything be removed without losing the point?

Fix and render again. The first version is rarely the final one. If the paper source is available, also view the figure on its real page.

### 6. Caption and final checks

[references/captions_and_checks.md](references/captions_and_checks.md) covers captions, terms, and checks before submission. `scripts/audit_and_scrub_pdfs.py --scrub --width <pt> fig.pdf` removes metadata and checks fonts, size and leaked names or paths.

When you deliver, tell the user which gallery figures you drew on and what you took from each, so they can open them and redirect you.

## Reviewing an existing figure

Open the figure and 3 gallery figures of the same type. Compare them on the points in step 5 and in `ai_tells.md`, and report the few changes that matter most, each with the gallery figure that shows the better way.

## Growing the gallery

When the user likes a figure in some paper, add it:

1. `python scripts/harvest_figures.py auto <id> <pdf-or-url> --work <temp-dir>` crops every figure in the paper and builds a contact sheet. `page` and `crop` fix a bad crop by hand.
2. Copy the chosen image to `gallery/images/` and add an entry to a file in `gallery/entries/`, with the same fields as the existing ones. Record only what is visible, and record an award only with a source.
3. `python scripts/harvest_figures.py index --gallery gallery` checks the entries and rebuilds the index, sheets and statistics.

The images belong to their authors and are kept for private study. Do not publish the gallery or paste its images into a paper.

## Python

The scripts and charts need `pymupdf`, `pillow` and `matplotlib`. If this folder has `.venv/Scripts/python.exe`, use it, because the system Python may lack these packages. Paths in this file are relative to the skill folder, so use absolute paths when working from a paper folder.
