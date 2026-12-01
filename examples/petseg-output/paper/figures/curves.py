"""Figure `curves`: test scores against the label budget, one panel and one vertical range per score."""
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedFormatter, FixedLocator, MaxNLocator, NullLocator

import scientistcrew_fig as sf

sf.use()

BUDGETS = [25, 100, 400, 3680]  # parts of the recipe keys; the printed counts come from the recipes

# method id, label, colour arguments, marker (as in Figure 1), marker size, sideways shift in decades.
# U-Net (scratch) scores far lower and is left out, as the caption says.
METHODS = [
    ("unet_r34", "U-Net (ResNet-34)", {}, "D", 3.2, -0.040),
    ("fpn_mitb2", "FPN (MiT-B2)", {}, "*", 6.0, -0.080),
    ("dino_linear", "Linear head", {}, "^", 4.0, 0.040),
    ("dino_head", "Convolutional head", {"partner": True}, "s", 3.4, 0.080),
    ("stemfuse", "StemFuse (ours)", {"ours": True}, "o", 3.8, 0.0),  # our points sit exactly on the ticks
]
# colours are looked up by the canonical names of the notation notes (lower case for the two heads)
CANONICAL = {"Linear head": "linear head", "Convolutional head": "convolutional head", "StemFuse (ours)": "StemFuse"}
COLOR = {m: sf.color(CANONICAL.get(label, label), **kw) for m, label, kw, *_ in METHODS}
PANELS = (("iou", "Region IoU"), ("biou", "Boundary IoU,\n13 px"), ("bthin", "Thin boundary\nIoU, 5 px"))

fig, first = sf.figure("column", aspect=0.62)
first.remove()
axes = fig.subplots(1, 3)

x = [sf.recipe(f"n_labels_b{n}") for n in BUDGETS]
for ax, (metric, title) in zip(axes, PANELS):
    for m, _, _, marker, size, shift in METHODS:
        y = [sf.recipe(f"{metric}_{m}_b{n}") for n in BUDGETS]
        sd = [sf.recipe(f"{metric}_std_{m}_b{n}") for n in BUDGETS]
        ours = m == "stemfuse"
        ax.errorbar([v * 10 ** shift for v in x], y, yerr=sd, color=COLOR[m], marker=marker, markersize=size,
                    markeredgewidth=0, linewidth=1.3 if ours else 0.9, elinewidth=0.7, capsize=1.2, capthick=0.7,
                    zorder=4 if ours else 3)
    ax.set_xscale("log")
    ax.set_xlim(x[0] * 10 ** -0.22, x[-1] * 10 ** 0.22)
    ax.xaxis.set_major_locator(FixedLocator(x))
    ax.xaxis.set_major_formatter(FixedFormatter([f"{int(v):,}" for v in x]))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.tick_params(axis="x", labelrotation=90, labelsize=7.5, pad=1.5, length=2)
    ax.tick_params(axis="y", labelsize=7.5, pad=1.0, length=2)
    ax.yaxis.set_major_locator(MaxNLocator(5, integer=True))
    ax.set_title(title, fontsize=8, linespacing=1.1)

axes[0].set_ylabel("Test score (%)", labelpad=1.0)
axes[1].set_xlabel("Labeled images", labelpad=1.5)

# ---------------------------------------------------------------- one legend for the three panels, above them
handles = {m: Line2D([], [], color=COLOR[m], marker=marker, markersize=size, markeredgewidth=0,
                     linewidth=1.3 if m == "stemfuse" else 0.9, label=label)
           for m, label, _, marker, size, _ in METHODS}
# the legend fills column by column; the two long names share the first column, which leaves room between columns
ORDER = ("unet_r34", "dino_head", "fpn_mitb2", "dino_linear", "stemfuse")
fig.legend(handles=[handles[m] for m in ORDER], loc="outside upper center", ncol=3, frameon=False, fontsize=7.5,
           handlelength=1.1, handletextpad=0.35, columnspacing=1.1, labelspacing=0.2, borderaxespad=0.1,
           borderpad=0.1)

sf.save(fig, "curves")
