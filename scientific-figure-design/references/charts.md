# Drawing Result Charts

Look at the `result` sheets in the gallery first. This file covers sizes, fonts, colours and the settings that matplotlib gets wrong for papers.

## Printed width

Draw at the printed size, `figsize=(width_pt / 72, height_pt / 72)`, and include the figure without scaling. Shrinking a large figure in LaTeX makes the text too small and the lines too thin.

| Template | One column (pt) | Full width (pt) |
|---|---:|---:|
| ICML | 234.8 | 487.8 |
| NeurIPS, ICLR | 397.5 | 397.5 |
| IEEE `IEEEtran` | 252.0 | 516.0 |
| ACM `sigconf` | 241.1 | 506.2 |
| ACM `acmsmall` | 394.0 | 394.0 |
| USENIX | 240.0 | 504.0 |

Templates change. To check, put `\message{WIDTH=\the\columnwidth}` in the paper and read the log. A one-column chart is usually 110 to 150 pt high.

## Choosing the chart

Pick the ordinary chart for the question. Use an unusual one only when the ordinary one hides the point.

| The reader should see | Chart |
|---|---|
| Which of a few methods or groups is higher | Bar chart, grouped bar chart |
| How something changes with a parameter or over time | Line chart |
| The spread of many values | CDF, box plot, histogram |
| Whether two quantities move together | Scatter plot |
| Values over two sets of categories | Heatmap with numbers, or a table |
| How parts make up a whole across groups | Stacked bar chart with two to four parts |

If a chart would hold four numbers or fewer, a sentence or a table row is often better.

## Colours

Use plain colours that already exist as standard sets, and keep one colour for one meaning in the whole paper. `gallery/INDEX.md` lists the exact hex values measured from each reference figure, so a palette can also be taken from one figure you like.

| Set | Values |
|---|---|
| Matplotlib default | `#1F77B4` blue, `#FF7F0E` orange, `#2CA02C` green, `#D62728` red |
| Okabe-Ito, safe for colour-blind readers | `#0072B2` blue, `#D55E00` vermilion, `#009E73` green, `#E69F00` orange, `#CC79A7` pink |
| Primary | `#0000FF` blue, `#FF0000` red, `#008000` green, black |
| One accent | black, greys, and one colour for the method being discussed |

Take whole sets and use them in order. Do not soften, blend or shift the values, because that produces the in-between hues described in `ai_tells.md`. Two to four colours are enough for most charts. Add line style, marker shape or hatching so the chart still reads in greyscale.

## Settings

Match the paper's text font when the paper uses Times, as ICML, NeurIPS, IEEE and USENIX papers do. A sans-serif such as Helvetica or Liberation Sans (in `scripts/fonts/`) is also common. Use one choice for all figures.

```python
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "pdf.fonttype": 42, "ps.fonttype": 42,      # embed real fonts; some venues reject Type 3
    "font.family": "serif",
    "font.serif": ["Times New Roman", "TeX Gyre Termes", "Liberation Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
    "axes.linewidth": 0.6, "lines.linewidth": 1.2, "lines.markersize": 3.5,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "legend.frameon": False,
})
W = 234.8
fig, ax = plt.subplots(figsize=(W / 72, 120 / 72), layout="constrained")
...
fig.savefig("fig.pdf")    # no bbox_inches="tight": it changes the printed width
```

To use a font file from `scripts/fonts/`, call `matplotlib.font_manager.fontManager.addfont(path)` first.

## Details that make a chart read well

- Keep all four sides of the axes frame unless the reference figures you chose leave some out.
- Write axis labels with units, as words: "Success rate (%)", not `success_rate`.
- Start bars at zero. For lines and points, choose a range that shows the difference and let the ticks make it clear.
- Text inside the chart is black and regular weight. Colour belongs to the data.
- Put several panels on the same y range when the reader compares them, and label the axis once.
- Place (a), (b) below the panels, or let LaTeX `subfigure` do it.
- Do not put a title above a single chart. The caption does that job.
- Do not put a coloured box with a conclusion inside the axes.
- Show uncertainty when the claim depends on it, and say in the caption what the bars or bands are.
- Use Sankey diagrams only when the same items really flow from one stage to the next.
