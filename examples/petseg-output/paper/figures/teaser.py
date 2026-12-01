"""Teaser: (a) gaps to the fine-tuned FPN in region IoU against both boundary scores, (b) crops of the median case."""
import json

import contourpy
import matplotlib.image as mpimg
import matplotlib.patheffects as pe
import numpy as np
from matplotlib.colors import to_hex, to_rgb
from matplotlib.legend_handler import HandlerPatch
from matplotlib.lines import Line2D
from matplotlib.patches import Ellipse, FancyArrowPatch, Rectangle
from matplotlib.ticker import MultipleLocator

import scientistcrew_fig as sf

sf.use()

BUDGETS = [25, 100, 400, 3680]  # parts of the recipe keys; the printed counts come from the recipes
SEEDS = [0, 1, 2]
ALPHA = 0.05
INK = "0.15"
HEAD = "-|>,head_length=0.6,head_width=0.3"

FPN, LINEAR, CONV, OURS = "FPN (MiT-B2)", "linear head", "convolutional head", "StemFuse"
STYLE = {  # recipe name, colour, marker, marker size
    LINEAR: ("dino_linear", sf.color(LINEAR), "^", 5.4),
    CONV: ("dino_head", sf.color(CONV, partner=True), "s", 4.6),
    OURS: ("stemfuse", sf.color(OURS, ours=True), "o", 5.2),
}
FPN_MARK = dict(marker="*", ms=8.0, color=sf.color(FPN), mec="white", mew=0.4)
RING_RADIUS = 4.9    # points
RING_WIDTH = 1.0     # thin, because a ring is drawn over a neighbouring marker where the two means are close
SOLID, DASHED = "-", (0, (2.2, 1.3))
ARROW_OFFSET = 7.0   # points from the right-most of the two means to the gain arrow
DOT_CLEAR = 4.0      # points kept free between a gain arrow and any seed dot
LABEL_OFFSET = 2.8   # points from a gain arrow to its number
LEADER = 4.0         # length in points of the leader to a gain that has no arrow


def diff(metric, key, budget):
    return sf.recipe(f"diff_{metric}_{key}_vs_fpn_mitb2_b{budget}")


def seeds(metric, key, budget):
    return [sf.recipe(f"seeddiff_{metric}_{key}_vs_fpn_mitb2_b{budget}_s{s}") for s in SEEDS]


def reversal(key, budget, band):
    """None, "corrected" or "uncorrected": higher mean region IoU and lower mean boundary score than the FPN, with
    both paired t-tests below ALPHA after Holm correction over the budgets, or only without it."""
    if not (diff("iou", key, budget) > 0 and diff(band, key, budget) < 0):
        return None
    tail = f"{key}_vs_fpn_mitb2_b{budget}"
    if sf.recipe(f"p_holm_iou_{tail}") < ALPHA and sf.recipe(f"p_holm_{band}_{tail}") < ALPHA:
        return "corrected"
    if sf.recipe(f"p_iou_{tail}") < ALPHA and sf.recipe(f"p_{band}_{tail}") < ALPHA:
        return "uncorrected"
    return None


def text_shade(colour):
    """The theme colour, darkened only as far as small text on white needs (as in the qualitative grid)."""
    rgb = np.array(to_rgb(colour))
    while True:
        linear = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
        if 1.05 / (linear @ [0.2126, 0.7152, 0.0722] + 0.05) >= 4.6:
            return to_hex(rgb)
        rgb = 0.98 * rgb


# ---------------------------------------------------------------- layout, in inches
fig, first = sf.figure("full", aspect=0.41)
first.remove()
fig.set_layout_engine("none")
W = fig.get_size_inches()[0]
H = 2.80
fig.set_size_inches(W, H)

TOP = H - 0.35          # top edge of the upper planes and of the upper tiles
BOTTOM = 0.05           # baseline of the last key row
TILE_BOTTOM = 0.07      # lower edge of the lower tiles
ROW_GAP = 0.215         # room for the titles and colour bars of the lower tiles
TILE = (TOP - ROW_GAP - TILE_BOTTOM) / 2
TILE_GAP = 0.05
B_LEFT = W - 2 * TILE - TILE_GAP - 0.02
LEFT, GAP = 0.50, 0.060
PANEL_GAP = 0.15        # between the planes and the tiles: clearly wider than the gap between planes
PLANE_W = (B_LEFT - PANEL_GAP - LEFT - 3 * GAP) / 4
PLANE_BOTTOM = 0.66
ROW_SEP = 0.08
PLANE_H = (TOP - PLANE_BOTTOM - ROW_SEP) / 2
TITLE_BASE = TOP + 0.045  # baseline of the plane titles and of the upper tile titles


def add_axes(x, y, w, h):
    return fig.add_axes([x / W, y / H, w / W, h / H])


def panel_title(x, text):
    """A panel heading, set as the title of an empty strip so that it takes the theme's heading face."""
    strip = add_axes(x, H - 0.175, 1.0, 0.001)
    strip.axis("off")
    strip.set_title(text, loc="left", pad=0)


def column_title(x_centre, text, size):
    fig.text(x_centre / W, TITLE_BASE / H, text, ha="center", va="baseline", fontsize=size)


def text_width(artist):
    """Width of a drawn text in inches."""
    return artist.get_window_extent(fig.canvas.get_renderer()).width / fig.dpi


# ---------------------------------------------------------------- (a) difference planes: one column per label budget
BANDS = ["biou", "bthin"]  # upper and lower row
all_x = [v for key, *_ in STYLE.values() for b in BUDGETS for v in seeds("iou", key, b)]
all_y = [v for key, *_ in STYLE.values() for b in BUDGETS for band in BANDS for v in seeds(band, key, b)]
xlim = (min(all_x + [0]) - 0.30, max(all_x + [0]) + 0.95)  # room for the gain numbers
ylim = (min(all_y + [0]) - 0.60, max(all_y + [0]) + 2.30)  # headroom for the numbers without an arrow
PT_X = PLANE_W * 72 / (xlim[1] - xlim[0])                  # points per data unit
PT_Y = PLANE_H * 72 / (ylim[1] - ylim[0])


def arrow_position(start, end, dots):
    """Right of both means by ARROW_OFFSET, moved further right while a seed dot would lie under the arrow."""
    x = max(start[0], end[0]) + ARROW_OFFSET / PT_X
    low, high = sorted([start[1], end[1]])
    margin = DOT_CLEAR / PT_Y
    while any(abs(u - x) * PT_X < DOT_CLEAR and low - margin < v < high + margin for u, v in dots):
        x += 0.25 / PT_X
    return x


def ring(ax, x, y, style):
    """An unfilled ring above every mean marker, so that it stays a complete circle around the method it marks."""
    ax.add_patch(Ellipse((x, y), 2 * RING_RADIUS / PT_X, 2 * RING_RADIUS / PT_Y, fill=False, edgecolor=INK,
                         lw=RING_WIDTH, ls=style, zorder=5.5))


GAIN_TEXT = dict(fontsize=7.2, fontweight="semibold", color=text_shade(STYLE[OURS][1]), zorder=8)  # reads as ours
planes = {}
for row, band in enumerate(BANDS):
    bottom = PLANE_BOTTOM + (1 - row) * (PLANE_H + ROW_SEP)
    for i, b in enumerate(BUDGETS):
        left = LEFT + i * (PLANE_W + GAP)
        ax = add_axes(left, bottom, PLANE_W, PLANE_H)
        planes[row, i] = ax
        ax.grid(False)
        ax.set_xlim(*xlim)
        ax.set_ylim(*ylim)
        ax.add_patch(Rectangle((0, ylim[0]), xlim[1], -ylim[0], facecolor="0.92", edgecolor="none", zorder=0))
        ax.axhline(0, color="0.62", lw=0.6, zorder=1)
        ax.axvline(0, color="0.62", lw=0.6, zorder=1)
        ax.plot([0], [0], ls="none", zorder=3.6, **FPN_MARK)
        dots = []
        for name, (key, color, marker, size) in STYLE.items():
            xs, ys = seeds("iou", key, b), seeds(band, key, b)
            dots += list(zip(xs, ys))
            ax.plot(xs, ys, ls="none", marker="o", ms=2.4, color=color, alpha=0.65, mew=0, zorder=2)
            mx, my = diff("iou", key, b), diff(band, key, b)
            ax.plot([mx], [my], ls="none", marker=marker, ms=size, color=color, mec="white", mew=0.5,
                    zorder=5 if name == OURS else 4)
            kind = reversal(key, b, band)
            if kind:
                ring(ax, mx, my, SOLID if kind == "corrected" else DASHED)

        # StemFuse gain over the convolutional head: a vertical arrow whose length is the gain, with its number
        start = (diff("iou", "dino_head", b), diff(band, "dino_head", b))
        end = (diff("iou", "stemfuse", b), diff(band, "stemfuse", b))
        gain = sf.recipe(f"diff_{band}_stemfuse_vs_dino_head_b{b}")
        significant = sf.recipe(f"p_{band}_stemfuse_vs_dino_head_b{b}") < ALPHA
        label = f"{gain:+.1f}".replace("-", "\N{MINUS SIGN}") + ("" if significant else " n.s.")
        if significant:
            x = arrow_position(start, end, dots)
            head_radius = RING_RADIUS + 0.7 if reversal("dino_head", b, band) else STYLE[CONV][3] / 2
            for (mx, my), radius in ((start, head_radius), (end, STYLE[OURS][3] / 2)):  # ticks back to both markers
                ax.plot([mx + radius / PT_X, x], [my, my], color="0.5", lw=0.6, solid_capstyle="butt", zorder=1.8)
            ax.add_patch(FancyArrowPatch((x, start[1]), (x, end[1]), arrowstyle=HEAD, mutation_scale=5.5, shrinkA=0,
                                         shrinkB=0, color=INK, lw=0.8, zorder=3.8))
            # right of the arrow at mid-height; lifted just above the zero line where that line would strike it
            y = (start[1] + end[1]) / 2
            half_height = 4.0 / PT_Y
            if abs(y) < half_height:
                y = half_height
            ax.text(x + LABEL_OFFSET / PT_X, y, label, ha="left", va="center", **GAIN_TEXT)
        else:  # no arrow: the number just above the two means, joined to them by a short leader
            x = (start[0] + end[0]) / 2
            low = max(start[1], end[1], 0) + (STYLE[OURS][3] / 2 + 0.6) / PT_Y
            high = low + LEADER / PT_Y
            ax.plot([x, x], [low, high], color="0.5", lw=0.6, solid_capstyle="butt", zorder=1.8)
            text = ax.text(x, high + 1.0 / PT_Y, label, ha="center", va="bottom", **GAIN_TEXT)
            half = text_width(text) * 72 / 2 / PT_X
            centre = x
            clear = half + 1.5 / PT_X          # nearest the centre may come to the zero line of region IoU
            if abs(centre) < clear:            # the line would strike the number: move it to the right of the line
                centre = clear
            text.set_x(min(centre, xlim[1] - half - 1.2 / PT_X))  # keep it inside its own plane

        ax.xaxis.set_major_locator(MultipleLocator(1))
        ax.yaxis.set_major_locator(MultipleLocator(2))
        ax.tick_params(length=2, pad=1.2, labelsize=7.5)
        if i:
            ax.tick_params(labelleft=False)
        if row == 0:
            ax.tick_params(labelbottom=False)
            column_title(left + PLANE_W / 2, f"{sf.recipe(f'n_labels_b{b}'):,.0f} labels", 8)

planes[0, 0].annotate("FPN", xy=(0, 0), xytext=(-3.0, 2.5), textcoords="offset points", ha="right", va="bottom",
                      fontsize=7.2, color=INK)
# the shaded quadrant is named once, in the plane where its lower part holds no data
planes[1, 3].text(xlim[1] / 2, ylim[0] + 0.3, "Reversal\nin means", ha="center", va="bottom",
                  multialignment="center", fontsize=7.5, color="0.25", linespacing=1.1)

span = 4 * PLANE_W + 3 * GAP
planes[0, 0].set_ylabel(f"Boundary IoU,\n{sf.recipe('cfg_boundary_px'):.0f} px", labelpad=1.5)
planes[1, 0].set_ylabel(f"Thin boundary\nIoU, {sf.recipe('cfg_boundary_px_thin'):.0f} px", labelpad=1.5)
planes[1, 0].set_xlabel("Region IoU minus FPN (points)", labelpad=1.5)
planes[1, 0].xaxis.set_label_coords(span / 2 / PLANE_W, -0.165 / PLANE_H)

panel_title(0.04, "(a) Differences from the FPN (points)")

# ---------------------------------------------------------------- key: methods on the frozen backbone; FPN and marks
KEY_X = 0.12  # common left margin of the rows
KEY_ROWS = [BOTTOM + 0.150, BOTTOM - 0.005]  # text baselines


def method_handle(name):
    _, color, marker, size = STYLE[name]
    shown = {LINEAR: "Linear head", CONV: "Convolutional head", OURS: "StemFuse (ours)"}[name]
    return Line2D([], [], ls="none", marker=marker, ms=size, color=color, mec="white", mew=0.5, label=shown)


def legend_patch(legend, orig_handle, xdescent, ydescent, width, height, fontsize):
    x = width / 2 - xdescent
    if isinstance(orig_handle, FancyArrowPatch):
        return FancyArrowPatch((x, -ydescent - 1.0), (x, height - ydescent + 1.5), arrowstyle=HEAD,
                               mutation_scale=6.0, shrinkA=0, shrinkB=0)
    return Ellipse((x, height / 2 - ydescent), 2 * RING_RADIUS - 1.6, 2 * RING_RADIUS - 1.6)


def key_row(x, baseline, handles, **kw):
    """A one-row legend that starts at x with its text on the given baseline (inches)."""
    legend = fig.legend(handles=handles, loc="lower left", bbox_to_anchor=(x / W, baseline / H), frameon=False,
                        fontsize=7.5, ncol=len(handles), handlelength=1.0, handletextpad=0.35, columnspacing=0.9,
                        borderaxespad=0.0, borderpad=0.0, **kw)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    entry = legend.get_texts()[0]
    descent = renderer.get_text_width_height_descent("lp", entry.get_fontproperties(), ismath=False)[2]
    actual = (entry.get_window_extent(renderer).y0 + descent) / fig.dpi
    legend.set_bbox_to_anchor((x / W, (2 * baseline - actual) / H), transform=fig.transFigure)


lead = fig.text(KEY_X / W, KEY_ROWS[0] / H, "Frozen DINOv2:", ha="left", va="baseline", fontsize=7.5, color=INK)
key_row(KEY_X + text_width(lead) + 0.09, KEY_ROWS[0], [method_handle(name) for name in STYLE])
star = Line2D([], [], ls="none", label=FPN, **FPN_MARK)
solid = Ellipse((0, 0), 1, 1, fill=False, edgecolor=INK, lw=RING_WIDTH, ls=SOLID, label="Corrected reversal")
dashed = Ellipse((0, 0), 1, 1, fill=False, edgecolor=INK, lw=RING_WIDTH, ls=DASHED, label="Uncorrected only")
arrow = FancyArrowPatch((0, 0), (0, 1), arrowstyle=HEAD, color=INK, lw=0.8, label="Gain, uncorrected")


class _Handler(HandlerPatch):
    def create_artists(self, legend, orig_handle, xdescent, ydescent, width, height, fontsize, trans):
        patch = legend_patch(legend, orig_handle, xdescent, ydescent, width, height, fontsize)
        self.update_prop(patch, orig_handle, legend)
        patch.set_transform(trans)
        return [patch]


HANDLERS = {FancyArrowPatch: _Handler(), Ellipse: _Handler()}
key_row(KEY_X, KEY_ROWS[1], [star, solid, dashed, arrow], handler_map=HANDLERS)

# ---------------------------------------------------------------- (b) crops of the median case
CROP = 160  # side of the crop on the 448 px image (rule shared with the qualitative grid)
with open("results/qual/cases.json") as handle:
    cases = sorted(json.load(handle)["cases"], key=lambda c: c["percentile"])
middle = cases[len(cases) // 2]
case, percentile = middle["id"], middle["percentile"]


def load_png(name):
    return mpimg.imread(f"results/qual/{case}_{name}.png")


def load_mask(name):
    array = load_png(name)
    return (array if array.ndim == 2 else array[..., 0]) > 0.5


image = load_png("image")[..., :3]
truth, fpn, head, stem = (load_mask(n) for n in ("gt", "fpn_mitb2", "dino_head", "stemfuse"))

# window with the most pixels on which StemFuse and the convolutional head differ; ties: top-most, left-most
table = np.zeros((image.shape[0] + 1, image.shape[1] + 1), dtype=np.int64)
table[1:, 1:] = np.cumsum(np.cumsum((stem != head).astype(np.int64), axis=0), axis=1)
counts = table[CROP:, CROP:] - table[:-CROP, CROP:] - table[CROP:, :-CROP] + table[:-CROP, :-CROP]
y0, x0 = np.unravel_index(np.argmax(counts), counts.shape)


def contour(ax, mask, **style):
    """Trace the mask boundary. Level lines run only between pixels, so nothing is drawn along the image border."""
    for line in contourpy.contour_generator(z=mask.astype(float)).lines(0.5):
        ax.plot(line[:, 0], line[:, 1], scalex=False, scaley=False, **style)


tiles = [  # column, row, title, predicted mask, recipe name, colour role
    (0, 0, "Image", None, None, None),
    (1, 0, FPN, fpn, "fpn_mitb2", sf.color(FPN)),
    (0, 1, "Convolutional head", head, "dino_head", STYLE[CONV][1]),
    (1, 1, "StemFuse (ours)", stem, "stemfuse", STYLE[OURS][1]),
]
for col, row, title, prediction, key, color in tiles:
    left = B_LEFT + col * (TILE + TILE_GAP)
    bottom = TOP - TILE - row * (TILE + ROW_GAP)
    ax = add_axes(left, bottom, TILE, TILE)
    ax.imshow(image, interpolation="antialiased")
    if prediction is None:
        ax.add_patch(Rectangle((x0 - 0.5, y0 - 0.5), CROP, CROP, fill=False, edgecolor="white", lw=1.1,
                               path_effects=[pe.Stroke(linewidth=2.5, foreground="black"), pe.Normal()]))
    else:  # ground truth: dashed white over a continuous dark edge; prediction: solid with a thin white halo
        contour(ax, truth, color="black", linewidth=2.0, linestyle="-", zorder=3)
        contour(ax, truth, color="white", linewidth=1.0, linestyle=(0, (3, 2)), dash_capstyle="butt", zorder=3.1)
        contour(ax, prediction, color=color, linewidth=1.3, linestyle="-", zorder=4,
                path_effects=[pe.Stroke(linewidth=2.1, foreground="white"), pe.Normal()])
        ax.set_xlim(x0 - 0.5, x0 + CROP - 0.5)
        ax.set_ylim(y0 + CROP - 0.5, y0 - 0.5)
        ax.text(0.96, 0.04, f"{sf.recipe(f'qual_biou_{key}_p{percentile}'):.1f}", transform=ax.transAxes,
                ha="right", va="bottom", fontsize=7.5, color="black", zorder=6,
                bbox=dict(boxstyle="square,pad=0.16", facecolor="white", edgecolor="none"))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    if prediction is None:
        column_title(left + TILE / 2, title, 7.5)
    else:  # title in the method colour over a bar in the exact contour colour, as in the qualitative grid
        fig.text((left + TILE / 2) / W, (bottom + TILE + 0.075) / H, title, ha="center", va="baseline", fontsize=7.5,
                 color=text_shade(color), fontweight="semibold" if key == "stemfuse" else "normal")
        fig.add_artist(Line2D([left / W, (left + TILE) / W], [(bottom + TILE + 0.033) / H] * 2,
                              transform=fig.transFigure, color=color, linewidth=2.2, solid_capstyle="butt"))

panel_title(B_LEFT, f"(b) One image, {sf.recipe('qual_budget'):.0f} labels")

sf.save(fig, "teaser")
