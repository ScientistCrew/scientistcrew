"""Teaser: (a) how each training set spends camera shots, (b) PSNR against shots at noise level 25."""
import numpy as np
import scientistcrew_diagram as sd
import scientistcrew_fig as sf
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, PathPatch, Polygon, Rectangle
from matplotlib.path import Path
from matplotlib.ticker import LogLocator, NullFormatter

W, H = 3.25, 2.92
WHITE = "#FFFFFF"

d = sd.canvas("column", height=H)
r = sf.recipe

OURS = sf.color("Noise2Noise", ours=True)
PARTNER = sf.color("blind spot", partner=True)
AVG4 = sf.color("4-shot average")
AVG16 = sf.color("16-shot average")
NLM = sf.color("Non-local means", reference=True)
FILL = d.soft["fills"][3]
HAIR = sf.tint(sd.INK, 0.72)


def n(key):
    """A whole number from its recipe, with a thousands separator."""
    return f"{r(key):,.0f}"


# ---------------------------------------------------------------------------------------------- panel (a): count shots
A_Y, A_H = 1.70, 1.20
d.panel(0.02, A_Y, 3.21, A_H, fill=FILL)
head_y = A_Y + A_H - 0.13
d.text(0.09, head_y, "(a)", ha="left", weight="semibold", case=None, bg=FILL)
d.text(0.35, head_y, "Camera shots", ha="left", size=d.sizes["title"], weight="semibold", bg=FILL)
tag = f"Noise level {n('sigma_mid')}"
tag_w = sd.text_width(tag, d.sizes["note"], "medium") + 0.22
d.box(3.18 - tag_w, head_y - 0.095, tag_w, 0.19, tag, edge=HAIR, size=d.sizes["note"])

BY, BH, BW = A_Y + 0.27, 0.68, 1.52
LX, RX = 0.07, 3.18 - BW
d.box(LX, BY, BW, BH, fill=WHITE, edge=OURS)
d.box(RX, BY, BW, BH, fill=WHITE, edge=PARTNER)
mid = BY + BH / 2


def frame(x, y, s, color, z, seed, masked=False):
    """One noisy camera shot: a small picture of a scene with grain; masked=True hides a few of its pixels."""
    rng = np.random.default_rng(seed)
    d.ax.add_patch(Rectangle((x, y), s, s, fc=sf.tint(color, 0.90), ec=color, lw=0.7, zorder=z))
    hill = [(0.06, 0.08), (0.36, 0.56), (0.52, 0.34), (0.70, 0.50), (0.94, 0.08)]
    d.ax.add_patch(Polygon([(x + a * s, y + b * s) for a, b in hill], closed=True, fc=sf.tint(color, 0.58),
                           ec="none", zorder=z + 0.01))
    d.ax.add_patch(Circle((x + 0.74 * s, y + 0.76 * s), 0.09 * s, fc=sf.tint(color, 0.45), ec="none",
                          zorder=z + 0.01))
    g = 0.055 * s
    for a, b in rng.uniform(0.06, 0.90, size=(22, 2)):
        d.ax.add_patch(Rectangle((x + a * s, y + b * s), g, g, fc=sf.tint(sd.INK, 0.35), ec="none",
                                 zorder=z + 0.02))
    if masked:
        m = 0.15 * s
        for a, b in ((0.14, 0.62), (0.52, 0.66), (0.30, 0.22), (0.68, 0.30)):
            d.ax.add_patch(Rectangle((x + a * s, y + b * s), m, m, fc=sd.INK, ec=WHITE, lw=0.6, zorder=z + 0.03))


S = 0.20  # one frame size for both blocks: only the depth of a stack says how many scenes there are
# few scenes, two shots each: a short stack of paired frames, the front pair tied by a bracket
GAP, OFF, DROP = 0.04, 0.03, 0.048
x0, y0 = LX + 0.045, mid - (S + 2 * OFF - DROP) / 2
for k in (2, 1, 0):
    for j in range(2):
        frame(x0 + j * (S + GAP) + k * OFF, y0 + k * OFF, S, OURS, 3.2 + 0.1 * (2 - k), seed=10 * k + j)
tie_l, tie_r = x0 + S / 2, x0 + S + GAP + S / 2
d.ax.add_patch(PathPatch(Path([(tie_l, y0 - 0.014), (tie_l, y0 - DROP), (tie_r, y0 - DROP), (tie_r, y0 - 0.014)]),
                         fc="none", ec=OURS, lw=1.1, zorder=4, capstyle="round", joinstyle="round"))
# many scenes, one shot each: a much deeper stack of single frames
OFF1, DEPTH = 0.027, 10
x1, y1 = RX + 0.07, mid - (S + (DEPTH - 1) * OFF1) / 2
for k in range(DEPTH - 1, -1, -1):
    frame(x1 + k * OFF1, y1 + k * OFF1, S, PARTNER, 3.2 + 0.07 * (DEPTH - 1 - k), seed=100 + k, masked=k == 0)


def block_text(x, name, color, scenes, per, total):
    d.text(x, mid + 0.241, name, ha="left", size=d.sizes["heading"], weight="semibold",
           color=sf.readable(color, WHITE, 4.5), case=None)
    d.text(x, mid + 0.084, scenes, ha="left")
    d.text(x, mid - 0.074, per, ha="left")
    d.text(x, mid - 0.243, total, ha="left", size=10.0, weight="semibold")


TX = 0.605
block_text(LX + TX, "Noise2Noise", OURS, f"{n('scenes_min')} scenes", f"{n('shots_per_scene_n2n')} shots each",
           f"{n('shots_n2n_n100')} shots")
block_text(RX + TX, "Blind spot", PARTNER, f"{n('scenes_n2s_b13600')} scenes", f"{n('shots_per_scene_n2s')} shot each",
           f"{n('budget_high')} shots")

# the one shared network
label = "Same U-Net"
isz = 0.17
inner = isz + 0.06 + sd.text_width(label, d.sizes["heading"], "semibold")
CW, CH, CY = inner + 0.18, 0.22, A_Y + 0.032
cx = W / 2 - CW / 2
card = d.box(cx, CY, CW, CH, fill=WHITE)
d.icon("network", W / 2 - inner / 2 + isz / 2, CY + CH / 2, size=isz)
d.text(W / 2 - inner / 2 + isz + 0.06, CY + CH / 2, label, ha="left", size=d.sizes["heading"], weight="semibold",
       case=None)
xl, xr = LX + BW / 2 + 0.07, RX + BW / 2 - 0.07
d.elbow((xl, BY), (cx - 0.02, CY + CH / 2), via="v", color=OURS, width=1.6)
d.elbow((xr, BY), (cx + CW + 0.02, CY + CH / 2), via="v", color=PARTNER, width=1.6)
# both labels name the training target
d.text(xl - 0.07, CY + CH / 2 + 0.022, "Second shot", ha="right", bg=FILL)
d.text(xr + 0.07, CY + CH / 2 + 0.022, "Masked pixels", ha="left", bg=FILL)

# ---------------------------------------------------------------------------------------------- panel (b): PSNR
d.panel(0.02, 0.02, 3.21, 1.64, fill=FILL)
L, R, B, T = 0.44, 3.17, 0.665, 1.555
d.ax.add_patch(Rectangle((L, B), R - L, 1.65 - B, fc=WHITE, ec="none", zorder=2))
d.text(0.09, 1.565, "(b)", ha="left", weight="semibold", case=None, bg=FILL)

ax = d.fig.add_axes((L / W, B / H, (R - L) / W, (T - B) / H))
ax.patch.set_visible(False)
ax.set_zorder(2)
ax.grid(False)
ax.set_xscale("log")
XLIM, YLIM = (80, 34000), (27.72, 30.90)    # the headroom above the data holds the brace and its label
ax.set_xlim(*XLIM)
ax.set_ylim(*YLIM)
ax.set_xticks([100, 1000, 10000], ["100", "1,000", "10,000"])
ax.xaxis.set_minor_locator(LogLocator(base=10, subs=tuple(range(2, 10))))
ax.xaxis.set_minor_formatter(NullFormatter())
ax.set_yticks([28, 29, 30])
ax.tick_params(length=2.5, pad=1.2)
ax.tick_params(which="minor", length=1.4, width=0.4)
ax.set_xlabel("Training camera shots", labelpad=1.0)
ax.set_ylabel("PSNR (dB)", labelpad=1.5)

SCENES = ("scenes_min", "scenes_second", "scenes_e1", "scenes_max")
BUDGETS = ("budget_low", "budget_mid", "budget_high")


def series(arm, per_scene):
    """(shots, mean, std) of one arm: its scene-count runs and its shot-budget runs, in shot order."""
    pts = []
    for key in SCENES:
        tag_ = f"{arm}_s25_n{r(key):.0f}"
        pts.append((r(key) * r(per_scene), r(f"psnr_{tag_}"), r(f"psnrstd_{tag_}")))
    for key in BUDGETS:
        tag_ = f"{arm}_b{r(key):.0f}"
        pts.append((r(key), r(f"psnr_{tag_}"), r(f"psnrstd_{tag_}")))
    return tuple(map(np.array, zip(*sorted(pts))))


STYLE = {
    "n2n": dict(color=OURS, marker="o", ms=4.2, mfc=OURS, mec=OURS, mew=0.6, ls="-", lw=1.3),
    "n2s": dict(color=PARTNER, marker="s", ms=3.9, mfc=PARTNER, mec=PARTNER, mew=0.6, ls="-", lw=1.3),
    # the averaged targets are drawn hollow and offset sideways from their budget, so that all three stay readable
    "avg4": dict(color=AVG4, marker="^", ms=5.2, mfc=WHITE, mec=AVG4, mew=0.9, ls="none", lw=1.3),
    "avg16": dict(color=AVG16, marker="D", ms=4.4, mfc=WHITE, mec=AVG16, mew=0.9, ls="none", lw=1.3),
}
NAMES = {
    "n2n": f"Noise2Noise ({n('shots_per_scene_n2n')}/scene)",
    "n2s": f"Blind spot ({n('shots_per_scene_n2s')}/scene)",
    "avg4": f"{n('avg_k_small')}-shot avg., sim. ({n('shots_per_scene_avg4')}/scene)",
    "avg16": f"{n('avg_k_large')}-shot avg., sim. ({n('shots_per_scene_avg16')}/scene)",
}
for key, arm, per, z in (("n2n", "n2n", "shots_per_scene_n2n", 4), ("n2s", "n2s", "shots_per_scene_n2s", 4)):
    x, y, s = series(arm, per)
    ax.errorbar(x, y, yerr=s, capsize=0, elinewidth=0.7, zorder=z, label=NAMES[key], **STYLE[key])
for key, shift, z in (("avg4", 0.76, 5), ("avg16", 1.19, 5.5)):
    x = np.array([r(b) for b in BUDGETS])
    y = np.array([r(f"psnr_n2c_{key}_b{v:.0f}") for v in x])
    s = np.array([r(f"psnrstd_n2c_{key}_b{v:.0f}") for v in x])
    ax.errorbar(x * shift, y, yerr=s, fmt="none", capsize=0, elinewidth=0.7, ecolor=STYLE[key]["color"], zorder=3.5)
    ax.plot(x * shift, y, zorder=z, label=NAMES[key], **STYLE[key])

# the training-free reference
y_nlm = r("psnr_nlm_s25")
ax.axhline(y_nlm, color=NLM, lw=0.9, ls=(0, (5, 2)), zorder=1.6, label="_nlm")

# the headline comparison: two ringed points, a guide and the difference bracket
x_few, y_few = r("shots_n2n_n100"), r("psnr_n2n_s25_n100")
x_many, y_many = r("budget_high"), r("psnr_n2s_b13600")
RING = 10.0
for xx, yy, c in ((x_few, y_few, OURS), (x_many, y_many, PARTNER)):
    ax.plot([xx], [yy], ls="none", marker="o", ms=RING, mfc="none", mec=c, mew=1.2, zorder=6, label="_ring")
X_BR = 26000  # just right of the last markers
edge = 10 ** (RING / 2 / 72 / (R - L) * np.log10(XLIM[1] / XLIM[0]))       # the ring's radius as an x factor
# thin, light and below the markers, so that the guide never reads as another series
ax.plot([x_few * edge, X_BR * 1.12], [y_few, y_few], color=sf.tint(OURS, 0.40), lw=0.6, ls=(0, (4, 2.5)), zorder=1.5,
        label="_guide")
ax.plot([x_many * edge, X_BR * 1.12], [y_many, y_many], color=PARTNER, lw=0.9, ls=(0, (2, 1.2)), zorder=3,
        label="_guide2")
ax.annotate("", xy=(X_BR, y_few), xytext=(X_BR, y_many), zorder=5,
            arrowprops=dict(arrowstyle="<|-|>", color=sd.INK, lw=0.9, shrinkA=0, shrinkB=0, mutation_scale=6))

d.fig.canvas.draw()


def at(x, y):
    """Canvas inches of a point given in the plot's data coordinates."""
    return d.ax.transData.inverted().transform(ax.transData.transform((x, y)))


# the size of the difference, next to its bracket
right = at(X_BR, y_few)[0] - 0.055
y_diff = at(x_few, 29.30)[1]
big = f"+{r('diff_n2n100_n2s13600'):.2f} dB"
d.text(right, y_diff + 0.075, big, ha="right", size=13.0, weight="semibold",
       color=sf.readable(OURS, WHITE, 4.5), case=None)
d.text(right, y_diff - 0.11, f"{n('scenes_min')} vs. {n('scenes_n2s_b13600')} scenes", ha="right", weight="medium",
       case=None)

d.text(at(105, y_nlm)[0], at(105, y_nlm)[1] + 0.065, "Non-local means", ha="left", size=d.sizes["note"],
       color=sf.readable(NLM, WHITE, 4.5), case=None)

# brace over the three shot budgets
bx0, bx1 = at(r("budget_low") * 0.76, 30)[0] - 0.06, at(r("budget_high") * 1.19, 30)[0] + 0.06
top = max(r(f"psnr_{a}_b{r(b):.0f}") + r(f"psnrstd_{a}_b{r(b):.0f}")
          for a in ("n2n", "n2c_avg4", "n2c_avg16") for b in BUDGETS)
yb = at(x_many, top)[1] + 0.018
h, q, xm = 0.045, 0.045, (bx0 + bx1) / 2
verts = [(bx0, yb), (bx0, yb + h / 2), (bx0 + q, yb + h / 2), (xm - q, yb + h / 2), (xm, yb + h / 2), (xm, yb + h),
         (xm, yb + h / 2), (xm + q, yb + h / 2), (bx1 - q, yb + h / 2), (bx1, yb + h / 2), (bx1, yb)]
codes = [Path.MOVETO, Path.CURVE3, Path.CURVE3, Path.LINETO, Path.CURVE3, Path.CURVE3, Path.CURVE3, Path.CURVE3,
         Path.LINETO, Path.CURVE3, Path.CURVE3]
d.ax.add_patch(PathPatch(Path(verts, codes), fc="none", ec=sd.INK, lw=0.8, zorder=5, capstyle="round"))
# right-aligned just inside the plot's right edge, and high enough to leave air above the brace tip
d.text(R - 0.05, yb + h + 0.094, f"Multi-shot means span {r('budget_multi_span'):.2f} dB: unranked", ha="right",
       weight="medium", case=None)

# legend below the axes, never over data
handles = [Line2D([], [], label=NAMES[k], **STYLE[k]) for k in ("n2n", "n2s", "avg4", "avg16")]
ax.legend(handles=handles, ncol=2, loc="lower center", bbox_to_anchor=(0.5, 0.05 / H),
          bbox_transform=d.fig.transFigure, fontsize=d.sizes["note"], handlelength=1.1, handletextpad=0.4,
          columnspacing=1.5, labelspacing=0.3, borderaxespad=0.0, borderpad=0.0)
d.save("teaser")
