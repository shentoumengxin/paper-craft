"""paperfig: one figure style for a whole paper.

Import it from every plotting script of the paper so that sizes, fonts, and
the entity-to-color mapping stay identical across figures.

    import sys; sys.path.insert(0, "<skill dir>/scripts")
    import paperfig as pf

    pf.use(venue="icml")                               # rcParams at final print size
    pf.lock({"Ours": "ours", "Random": "reference"})   # or pf.lock_from_state("PAPER_STATE.md")
    fig, ax = pf.figure(width="col", aspect=0.72)
    ax.plot(x, y, **pf.style("Ours"))
    pf.label_lines(ax)                                 # direct labels at line ends
    pf.save(fig, "figs/keep_rate")                     # .pdf + .png, then prints a size and font audit

Design the figure at the size it will be printed. Never scale it in LaTeX.
"""
import re

import matplotlib as mpl
import matplotlib.pyplot as plt

# Usable widths in inches.
WIDTHS = {
    "icml": {"col": 3.25, "text": 6.75},
    "neurips": {"col": 5.5, "text": 5.5},
    "iclr": {"col": 5.5, "text": 5.5},
    "acl": {"col": 3.03, "text": 6.3},
    "usenix": {"col": 3.33, "text": 7.0},
}

# Semantic roles. Assign a role to each entity once per paper and never change it.
ROLES = {
    "ours":       {"color": "#E67E22", "marker": "D", "linestyle": "-",  "linewidth": 1.8, "zorder": 5},
    "baseline":   {"color": "#3B6FA0", "marker": "s", "linestyle": "-",  "linewidth": 1.2, "zorder": 3},
    "baseline2":  {"color": "#2A9D8F", "marker": "^", "linestyle": "-",  "linewidth": 1.2, "zorder": 3},
    "baseline3":  {"color": "#8E7CC3", "marker": "v", "linestyle": "-",  "linewidth": 1.2, "zorder": 3},
    "baseline4":  {"color": "#7A8FA6", "marker": "P", "linestyle": "-",  "linewidth": 1.2, "zorder": 3},
    "reference":  {"color": "#6B6B6B", "marker": "o", "linestyle": "--", "linewidth": 1.2, "zorder": 2},
    "failure":    {"color": "#D9534F", "marker": "X", "linestyle": "-",  "linewidth": 1.2, "zorder": 4},
    "muted":      {"color": "#B0BEC5", "marker": "o", "linestyle": "-",  "linewidth": 1.0, "zorder": 1},
}
TEXT = "#222222"
GRID = "#D9D9D9"

_LOCK = {}
_VENUE = "icml"


def use(venue="icml", font="sans", base=8.0):
    """Set rcParams for final print size. font: 'sans' or 'serif' (pick one per paper)."""
    global _VENUE
    _VENUE = venue
    family = ["Helvetica", "Arial", "Nimbus Sans", "DejaVu Sans"] if font == "sans" else \
             ["Times New Roman", "Times", "Nimbus Roman", "STIXGeneral", "DejaVu Serif"]
    mpl.rcParams.update({
        "font.family": "sans-serif" if font == "sans" else "serif",
        "font.sans-serif": family, "font.serif": family,
        "mathtext.fontset": "stixsans" if font == "sans" else "stix",
        "font.size": base, "axes.labelsize": base, "axes.titlesize": base,
        "xtick.labelsize": base - 1, "ytick.labelsize": base - 1, "legend.fontsize": base - 1,
        "text.color": TEXT, "axes.labelcolor": TEXT, "xtick.color": TEXT, "ytick.color": TEXT,
        "axes.edgecolor": "#444444", "axes.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.5,
        "axes.axisbelow": True,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5, "ytick.major.size": 2.5,
        "lines.markersize": 4, "lines.markeredgewidth": 0.6, "lines.markeredgecolor": "white",
        "legend.frameon": False, "legend.handlelength": 1.6,
        "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
        "pdf.fonttype": 42, "ps.fonttype": 42,
        "figure.constrained_layout.use": True,
    })


def lock(mapping):
    """mapping: entity name -> role name (or a dict of plot kwargs). Call once per paper."""
    for name, role in mapping.items():
        _LOCK[name] = dict(ROLES[role]) if isinstance(role, str) else dict(role)


def find_state(path="PAPER_STATE.md"):
    """Locate the state file: the path as given, else the same file name in the working directory,
    the running script's directory, or any parent of either."""
    import os
    import sys
    if os.path.isfile(path):
        return path
    name = os.path.basename(path)
    starts = [os.getcwd()]
    if sys.argv and sys.argv[0]:
        starts.append(os.path.dirname(os.path.abspath(sys.argv[0])))
    for d in starts:
        while True:
            cand = os.path.join(d, name)
            if os.path.isfile(cand):
                return cand
            parent = os.path.dirname(d)
            if parent == d:
                break
            d = parent
    raise FileNotFoundError(f"{name} not found from {starts}. Create it from the skill's templates/PAPER_STATE.md, "
                            "or lock the palette in the script with pf.lock({...}).")


def lock_from_state(path="PAPER_STATE.md"):
    """Read the '## Figure palette' table of PAPER_STATE.md: | Entity | Role | ... |

    The file is searched for in the working directory, the script's directory, and their parents.
    """
    path = find_state(path)
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^##\s*Figure palette.*?$(.*?)(?=^##\s|\Z)", text, flags=re.S | re.M)
    found = {}
    for row in re.findall(r"^\|(.+)\|\s*$", m.group(1) if m else "", flags=re.M):
        cells = [c.strip() for c in row.split("|")]
        if len(cells) >= 2 and cells[1] in ROLES:
            found[cells[0]] = cells[1]
    if not found:
        raise ValueError(f"The '## Figure palette' table of {path} has no row with a known role. Roles: {list(ROLES)}")
    lock(found)
    return found


def style(name):
    """Plot kwargs for an entity. Unknown entities raise, so a figure cannot invent a color."""
    if name not in _LOCK:
        raise KeyError(f"'{name}' has no locked style. Add it with pf.lock() or to PAPER_STATE.md. Locked: {list(_LOCK)}")
    return dict(_LOCK[name], label=name)


def color(name):
    return _LOCK[name]["color"]


def figure(width="col", aspect=0.72, nrows=1, ncols=1, **kw):
    """Figure at print size. width: 'col', 'text', or inches. aspect = height / width."""
    w = WIDTHS[_VENUE][width] if isinstance(width, str) else float(width)
    return plt.subplots(nrows, ncols, figsize=(w, w * aspect), **kw)


def label_lines(ax, pad=None, min_gap=None, bold=("ours",), pad_pt=5):
    """Replace the legend with labels at the right end of each line, nudged apart.

    Labels sit pad_pt points to the right of the last data point, which works on linear, log,
    and symlog axes alike. (pad, a fraction of the x-range, is the older linear-axis option.)

    Falls back to a compact legend when the lines converge at the right end, because
    stacked labels there would no longer sit next to their own line.
    """
    lines = [ln for ln in ax.get_lines() if ln.get_label() and not ln.get_label().startswith("_")]
    if not lines:
        return "none"
    y0, y1 = ax.get_ylim()
    gap = min_gap if min_gap is not None else 0.065 * (y1 - y0)
    items = sorted(((ln.get_ydata()[-1], ln) for ln in lines), key=lambda t: t[0])
    ys = [y for y, _ in items]
    crowded = sum(1 for i in range(1, len(ys)) if ys[i] - ys[i - 1] < 0.35 * gap)
    if crowded >= 2 or (crowded and len(ys) <= 2):
        ax.legend(loc="best")
        print("  label_lines: lines converge at the right end, kept a legend instead")
        return "legend"
    for i in range(1, len(ys)):
        if ys[i] - ys[i - 1] < gap:
            ys[i] = ys[i - 1] + gap
    x1 = max(ln.get_xdata()[-1] for ln in lines)
    xr = ax.get_xlim()[1] - ax.get_xlim()[0]
    ours_colors = {ROLES[r]["color"] for r in bold if r in ROLES}
    for y, (_, ln) in zip(ys, items):
        weight = "bold" if ln.get_color() in ours_colors else "normal"
        if pad is not None:
            ax.text(x1 + pad * xr, y, ln.get_label(), color=ln.get_color(), va="center", ha="left",
                    fontweight=weight, clip_on=False)
        else:
            ax.annotate(ln.get_label(), xy=(x1, y), xytext=(pad_pt, 0), textcoords="offset points",
                        color=ln.get_color(), va="center", ha="left", fontweight=weight, annotation_clip=False)
    leg = ax.get_legend()
    if leg:
        leg.remove()
    return "direct"


def panel(ax, tag, title=""):
    """Panel tag and short title, left-aligned above the axes: '(a) Title'."""
    ax.set_title(f"{tag} {title}".strip(), loc="left", fontweight="bold", pad=4)


def annotate_bars(ax, fmt="{:.1f}", **kw):
    for c in ax.containers:
        ax.bar_label(c, fmt=fmt, padding=2, fontsize=mpl.rcParams["font.size"] - 1, **kw)


def audit(fig, min_pt=6.5):
    """Return warnings about things that fail at print size."""
    warn = []
    w, h = fig.get_size_inches()
    small = sorted({round(t.get_fontsize(), 1) for t in fig.findobj(mpl.text.Text)
                    if t.get_text().strip() and t.get_visible() and t.get_fontsize() < min_pt})
    if small:
        warn.append(f"text below {min_pt} pt: {small}")
    colors = set()
    for ax in fig.axes:
        for ln in ax.get_lines():
            colors.add(mpl.colors.to_hex(ln.get_color()))
        for p in ax.patches:
            colors.add(mpl.colors.to_hex(p.get_facecolor()))
    known = {mpl.colors.to_hex(v["color"]) for v in _LOCK.values()} | {mpl.colors.to_hex(v["color"]) for v in ROLES.values()}
    neutral = lambda c: len({c[1:3], c[3:5], c[5:7]}) == 1          # grays are annotation ink, always allowed
    stray = [c for c in colors if c not in known and not neutral(c)]
    if stray:
        warn.append(f"colors outside the locked palette: {sorted(stray)[:6]}")
    if len(colors) > 6:
        warn.append(f"{len(colors)} distinct colors: group or facet")
    return w, h, warn


def save(fig, stem):
    """Write stem.pdf and stem.png, then print the audit. Look at the PNG before using the figure."""
    w, h, warn = audit(fig)
    fig.savefig(stem + ".pdf")
    fig.savefig(stem + ".png")
    print(f"saved {stem}.pdf / .png at {w:.2f} x {h:.2f} in")
    for x in warn:
        print("  audit:", x)
    if not warn:
        print("  audit: sizes and palette OK. Now open the PNG and check it by eye.")
    return warn
