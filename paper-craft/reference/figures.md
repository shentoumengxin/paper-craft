# Figures and tables

A figure is an argument. Decide what it argues before choosing how it looks. The reference figures in `library/figures/` come from award papers, and most of them are visually plain. They work because each one makes a single claim that the eye can check.

## 1. Before plotting: three sentences

Write these down. If the first one will not come, the figure is not ready to be drawn.

1. **Claim.** The sentence the reader should be able to say after two seconds. It becomes the bold first sentence of the caption.
2. **Comparison.** What is compared against what, along which axis.
3. **Role.** Which row of the claim-evidence matrix this figure serves (`PAPER_STATE.md`).

## 2. Choose the form from the claim

| The claim is about | Use | Reference in `library/figures/` |
|---|---|---|
| a trend as a resource or parameter grows | line plot with a confidence band, shared axes | `exp_08`, `exp_05` |
| the same trend holding everywhere | small multiples: one panel per model or dataset, identical axes and styles | `exp_05` |
| a local effect that a global average hides | bars for the local quantity with the global mean as a dashed reference line | `exp_06` |
| a quantity located at specific positions (token, layer, step) | per-position curves on a shared x-axis, one panel per quantity | `exp_01` |
| before and after an intervention on an internal quantity | paired heatmaps or paired distributions, same color scale, key number printed on the figure | `exp_02` |
| many systems against many tasks | heatmap with cell values printed, rows and columns grouped with white gaps | `exp_07` |
| a trade-off or a regime boundary | scatter or phase diagram, color and marker both encoding the class, threshold lines drawn | `exp_09` |
| a gap between two settings | two aligned panels with the same y-axis, or sorted CDFs | `exp_10` |
| a new metric the reader has not seen | panel (a) is a tiny schematic that teaches how to read it, then the data | `exp_04` |
| what the embedding or cluster structure means | scatter with callouts that quote real samples | `exp_03` |
| how the system or pipeline works | numbered closed-loop diagram, or a staged left-to-right pipeline | `wf_01`, `wf_08` |
| why the old paradigm fails and the new one does not | side-by-side contrast with identical layout on both sides | `wf_02`, `wf_05`, `wf_07` |
| one mechanism, intuitively | a minimal schematic with three or four kinds of shapes | `wf_06` |
| where the trust boundary or attack surface lies | nested boxes for boundaries, layered cards for the taxonomy | `wf_09` |
| which outcomes are possible | one input branching into labelled outcomes, each with a concrete sample | `wf_10` |
| mechanism plus proof, on page one | schematic on the left, the headline result on the right | `wf_03`, `wf_04` |

Open the reference image with the Read tool before drawing a figure of that kind. Look at what it leaves out.

Figure 1 belongs on page one or two and should let a reader state the paper's claim without reading the introduction. Its usual forms are mechanism plus headline result, a numbered loop whose numbers reappear in the caption, or a failing-versus-working contrast. When you have data and no description of the mechanism, draw the result figure and raise the mechanism panel as a question for the author.

Choices that the claim table does not settle:

| Situation | Do |
|---|---|
| Single column or full text width | Use `col` for one panel. Use `text` (a `figure*` in two-column venues) for two or more panels side by side, or when end-of-line labels will not fit at 8 pt. |
| A resource axis that spans orders of magnitude | Log scale. When the axis includes zero, use `symlog` or evenly spaced budget ticks, and say so in the caption. |
| Values that differ by a few points far from zero (79 to 84) | Plot the difference from the reference condition and print the reference value in the axis label, or use dots on a labelled axis. Bars always start at zero. |
| A quantity you derive from the data (a difference, a ratio) | Allowed, as arithmetic on the author's numbers. Name the derivation in the axis label or caption and recheck it. |
| Bars whose numbers the reader needs | Print the values on the bars and drop the y grid. |

## 3. One style for the whole paper

Use `scripts/paperfig.py` from every plotting script.

Copy `scripts/paperfig.py` into the paper repository's figure folder once, next to the plotting scripts. The scripts then run for co-authors and artifact reviewers who do not have this skill. If a copy is already there, use it.

```python
import paperfig as pf                # the copy beside this script

pf.use(venue="icml")                 # print-size rcParams: 8 pt text, no top/right spines, embedded fonts
pf.lock_from_state()                 # entity -> role from PAPER_STATE.md, found in this folder or any parent
fig, ax = pf.figure(width="col", aspect=0.72)
ax.plot(x, y, **pf.style("Ours"))
pf.label_lines(ax)                   # labels at line ends, on linear and log axes
pf.save(fig, "budget")               # writes .pdf and .png and prints a size and font audit
```

A complete two-panel script is in `examples/example_figure.py`.

Lock each entity under the exact string that appears in figures (for example `ProvX (ours)`), and note in the term table how that label maps to the name used in prose.

Rules the module enforces or supports:

- **Semantic color lock.** Each method, model, or condition gets one role (`ours`, `baseline`, `baseline2`, `reference`, `failure`, ...) for the whole paper. The mapping lives in the palette table of `PAPER_STATE.md`. `pf.style()` raises on an unknown entity, so a figure cannot invent a color. Add new entities to the table first.
- **One accent.** The saturated warm color is reserved for the paper's own method or for the failure the paper is about. Everything else is muted.
- **Color and shape together.** Every series differs in marker or line style as well as color, so the figure survives grayscale printing and color-blind readers.
- **Print size.** Create the figure at the width it will occupy (`col` or `text`) and never rescale in LaTeX. Text stays at or above 6.5 pt after placement.
- **Direct labels.** Label lines at their ends when they stay apart, and fall back to a legend when they converge. `pf.label_lines` does both.
- **Less ink.** No top or right spine, light horizontal grid only, no box around the legend, no title that repeats the caption.

Font: one family for all figures in the paper, recorded in `PAPER_STATE.md`. Sans-serif labels are the default. Use `pf.use(font="serif")` when the author wants figure text to match a Times body.

## 4. The render loop

Plotting code that runs is not a finished figure. Every time:

1. Run the script. Read the audit that `pf.save` prints.
2. **Open the PNG with the Read tool and look at it.**
3. Check, in this order: Can the claim be read in two seconds? Does any text overlap, clip, or run off the canvas? Is anything too small? Are the colors the locked ones? Is there an element that carries no information?
4. Fix and render again. Stop when a pass finds nothing.

Overlapping labels, clipped annotations, and legends that cover data are the common defects, and none of them is visible in the code.

## 5. Diagrams

For workflow, architecture, and concept figures:

- Put **real content** in the boxes: two to four lines of actual code, an actual prompt, an actual log line. "Action Executor" teaches nothing, and `pytest tests/ -> FAILED` does.
- Use at most four kinds of visual elements, and give each kind one meaning.
- Number the steps in the diagram and use the same numbers in the caption. Stage names in the diagram reappear word for word as the paragraph lead-ins that describe them.
- Cool or neutral colors for the existing approach, the accent for the paper's own. The same roles as in the plots.
- Build it in a tool that renders from text (TikZ in the paper repository, Graphviz, or matplotlib patches) so that it can be diffed and restyled, and apply the render loop.

## 6. Captions and tables

Captions follow the CAP recipe in `moves.md`: a bold takeaway, which may carry the one headline number, then how to read the figure. Result values that the reader can see in the figure are not listed again.

Tables:

- `booktabs` rules only (`\toprule`, `\midrule`, `\bottomrule`), no vertical lines.
- State the direction of each metric in the header (↑ or ↓) and the unit once.
- Bold the best value per column, and say so in the caption. Report spread (standard deviation or a confidence interval) in the main results table. An ablation or secondary table shows the effect alone, and its spread goes to an appendix table that the text points to.
- Group rows by meaning with a `\midrule`, put the paper's method last in its group, and order columns in the order the text discusses them.
- A table that the text discusses only through one comparison should probably be a figure. A figure whose exact values matter should probably be a table.

## 7. Review a finished figure

Ask of every figure before it goes into the paper: Which claim does it support? Could a reader state that claim from the figure and its caption alone? Is it referenced in the text at the point where the claim is made? Does it share colors, fonts, and names with every other figure?
