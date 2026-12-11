"""Example: a two-panel figure where panel (a) shows the effect and panel (b) shows its cause.

Run:  python3 example_figure.py   (writes example_figure.pdf / .png next to this file)
The data is synthetic. Copy the structure, replace the data.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import paperfig as pf  # noqa: E402

keep = [10, 20, 30, 50, 70, 100]
acc = {
    "Random":     [52.1, 61.0, 66.2, 71.5, 74.0, 76.1],
    "Forgetting": [44.0, 54.8, 59.9, 68.9, 73.5, 76.1],
    "EL2N":       [41.5, 52.2, 58.1, 68.0, 73.2, 76.1],
    "Ours":       [55.9, 64.8, 69.5, 73.4, 75.2, 76.1],
}
noise_kept = {"Random": 30, "Forgetting": 71, "EL2N": 76, "Ours": 9}   # % of mislabeled examples kept at 30% keep rate

pf.use(venue="icml")
pf.lock({"Ours": "ours", "Random": "reference", "Forgetting": "baseline", "EL2N": "baseline2"})

fig, (ax, bx) = pf.figure(width="text", aspect=0.34, ncols=2, gridspec_kw={"width_ratios": [1.55, 1]})

for name, ys in acc.items():
    ax.plot(keep, ys, **pf.style(name))
ax.set_xlabel("Training data kept (%)")
ax.set_ylabel("Top-1 accuracy (%)")
ax.set_xticks(keep)
ax.set_xlim(8, 100)
pf.label_lines(ax)
ax.annotate("difficulty-based pruning\nfalls below random", xy=(30, 59.0), xytext=(36, 47.5),
            fontsize=7, color=pf.TEXT, arrowprops=dict(arrowstyle="-", color="#888888", lw=0.6))
pf.panel(ax, "(a)", "Accuracy after pruning, 10% label noise")

order = ["EL2N", "Forgetting", "Random", "Ours"]
bars = bx.barh(order, [noise_kept[n] for n in order], color=[pf.color(n) for n in order], height=0.62)
bx.bar_label(bars, fmt="%d%%", padding=2, fontsize=7)
bx.axvline(30, color="#888888", lw=0.6, ls=":")
bx.text(31.5, 3.0, "base rate", fontsize=6.5, color="#666666", ha="left", va="center")
bx.set_xlim(0, 90)
bx.set_xlabel("Mislabeled examples kept at 30% (%)")
bx.grid(False)
bx.tick_params(axis="y", length=0)
for lab in bx.get_yticklabels():
    lab.set_color(pf.color(lab.get_text()))
    lab.set_fontweight("bold" if lab.get_text() == "Ours" else "normal")
pf.panel(bx, "(b)", "Why: the kept subset is mostly noise")

pf.save(fig, os.path.join(os.path.dirname(os.path.abspath(__file__)), "example_figure"))
