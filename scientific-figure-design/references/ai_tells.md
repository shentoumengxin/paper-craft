# What Makes a Figure Look Machine-Drawn

Reviewers now see many figures drawn by the same few models, and they recognise the defaults at a glance. That impression alone can turn a reviewer against a paper. The aim is therefore to stay away from the current model defaults, not to follow a fixed "good" style.

The first table was distilled by human researchers from comparing model-drawn figures with their own. Treat it as the strongest guidance in this skill. Where another reference file disagrees, this table wins.

## Tells reported by human researchers (2026-12)

| Tell | What models do by default | What to do |
|---|---|---|
| In-between colours | Transitional, greyed, blended hues that nobody would pick by hand. They are hard to keep consistent across figures. | Use plain, pure colours: a clear blue, red, orange, green, black. Choose a few once and reuse the same hex values for the same meaning in the whole paper. |
| Grey-green or grey-blue overall cast | The default palette of recent GPT models (reported for GPT-6.3 Astra). | Pick another palette. |
| No bar charts | Recent models avoid bars and turn everything into dot-and-interval plots, slope plots or other unusual forms. Older models overused bars. | Use the ordinary chart for the data. A plain bar chart or line chart is fine and often best. |
| The same unusual form in every figure | One "clever" chart type repeated through the paper. | Vary the form with the data, and keep most figures conventional. |
| Added legends | A legend is added by reflex, often as a neat row above the axes. | Leave it out when the axis or a direct label already names the series. Otherwise use a plain legend in an empty corner of the axes. |
| Panel labels on top | Small (a), (b) titles placed above the panels. | Put (a), (b) below the panels, as LaTeX `subfigure` does. |

## What the gallery shows

These checks use the 212 figures collected in 2026-12. The collection asked for ordinary charts on purpose, so the counts of chart forms are not a fair sample. The other counts are.

- **Colours.** The most frequent exact colours are the matplotlib defaults `#1F77B4`, `#FF7F0E`, `#2CA02C`, `#D62728`, then pure `#FF0000` and the Okabe-Ito set. In diagrams, the pale default fills of draw.io (blue `#DAE8FC`, yellow `#FFF2CC`, red `#F8CECC`) with dark outlines are common. This supports the first two rows of the table.
- **Panel labels.** Below the panels in 36 figures, above in 12, inside in 3. This supports the last row.
- **Legends.** 58 of 86 result charts have a legend, usually inside the axes. A legend alone does not look machine-drawn. A needless one does.
- **Dot-and-interval plots.** 2 of 212 figures. Bar charts of all kinds appear 33 times.

## How to use this

1. Before drawing, name the form and colours you would produce by reflex. If they appear in the table, choose again from the gallery.
2. After drawing, look at the rendered image and check each row.
3. Model defaults change with each release. When a researcher reports a new tell, add a row with the date. When a tell no longer holds, remove it.
