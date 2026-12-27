# Drawing Diagrams

For motivation examples, system architecture, attack flows, threat models and pipelines. Look at the `mechanism` and `motivation` sheets in the gallery first. This file only covers how to draw what you decided on.

## Size

Draw at the printed width: the table at the top of `charts.md` lists one-column and full-width sizes for each template. Text in the figure should print at 7 to 9 pt. A diagram with three or four parts usually fits one column.

## Choose a tool

- **TikZ** is the usual choice for boxes, arrows, trees, sequence diagrams and timelines. Text uses the paper's own font and size, and the author can edit it in the paper source. Compile it alone with `\documentclass[tikz,border=2pt]{standalone}` and the paper's font package.
- **Matplotlib** suits diagrams built from data or coordinates, such as grids, token strips and matrices.
- **SVG** suits free shapes and small illustrations. Render it with `scripts/render_svg_to_pdf.cjs`, which also reports text that leaves the canvas or overlaps other text.

  ```bash
  node scripts/render_svg_to_pdf.cjs --strict --svg fig.svg --pdf fig.pdf
  ```

  Run `npm install` once in `scripts/` if it cannot load `playwright-core`. Set the width and height of the `<svg>` in `pt` to the printed size.

## What plain diagrams share

- Rectangles with square or barely rounded corners, one line width for boxes and one for arrows, one arrowhead style.
- Most boxes white. Colour marks one meaning, such as the attacker, the trusted part or the new component, and keeps that meaning in every figure of the paper.
- When boxes need fills, the plain draw.io pairs are what many authors use: blue `#DAE8FC` with outline `#6C8EBF`, green `#D5E8D4` with `#82B366`, yellow `#FFF2CC` with `#D6B656`, red `#F8CECC` with `#B85450`. A black outline also works.
- One short name in each box, spelled exactly as in the text. Explanations belong in the caption.
- Arrows that run straight or turn once. Reading order goes left to right or top to bottom.
- A real example where it helps: an actual prompt, packet, log line or code fragment, shortened. Concrete content is hard to fake and readers remember it.
- Spacing that follows the content. Humans group related parts closely and leave uneven gaps between groups. A perfectly even grid of equal cards looks generated.

## Things to avoid

- Drop shadows, gradients, glossy effects, thick pill-shaped boxes, coloured header strips on every card.
- An icon in every box. Use an icon only when it replaces words, such as a person for the user or a cylinder for a database.
- Numbered badges when arrows already show the order.
- Filler such as grey bars standing in for text, or boxes with nothing specific in them.
- The same component name on both sides of a trust boundary.

## Trust boundaries

Draw the boundary as one dashed line or dashed box with its name beside it. Place each component clearly inside or outside. If a component sits on the boundary, such as a proxy, stop the dashed line on each side of it. When several components reach the same target, branch from one point. A chain would claim that traffic passes through each of them in turn.

## Icons

`scripts/petite_editorial_icons.py --list` shows a small set of line icons (agent, firewall, proxy, camera, document, folder and others). They are optional, and their pastel fills look decorative, so use few of them. To check how they print:

```bash
python scripts/petite_editorial_icons.py --specimen icons.svg --render-pdf icons.pdf --png icons.png
```
