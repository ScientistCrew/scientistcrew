"""Qualitative grid: five test cases fixed by a percentile rule (columns), six methods on the same crop (rows).

Case ids and their order come from results/qual/cases.json, contours from results/qual/<id>_<method>.png and
<id>_gt.png, and every printed number from sf.recipe.
"""
import json
from pathlib import Path

import contourpy
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import patheffects as pe
from matplotlib.colors import to_hex, to_rgb
from matplotlib.font_manager import FontProperties
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.textpath import TextPath
from PIL import Image

import scientistcrew_fig as sf

QUAL = Path("results/qual")
CROP = 160  # side of the crop square in pixels of the full image (same rule as Figure 1(b))
SMALL = 7.5   # text size in points, the theme's smallest (ticks and legends)
PAD = 0.8     # white margin in points around the digits of a score
STROKE = 1.7  # width in points of the widest contour stroke (halo or casing)
CORNERS = [("left", "bottom"), ("right", "bottom"), ("left", "top"), ("right", "top")]

# result-file key, row label, canonical name, colour role
METHODS = [
    ("unet_scratch", "U-Net\n(scratch)", "U-Net (scratch)", {}),
    ("unet_r34", "U-Net\n(ResNet-34)", "U-Net (ResNet-34)", {}),
    ("fpn_mitb2", "FPN\n(MiT-B2)", "FPN (MiT-B2)", {}),
    ("dino_linear", "Linear\nhead", "linear head", {}),
    ("dino_head", "Convolutional\nhead", "convolutional head", {"partner": True}),
    ("stemfuse", "StemFuse\n(ours)", "StemFuse", {"ours": True}),
]

# layout in inches
LEFT, RIGHT = 0.75, 0.025     # gutter for the row labels, right margin (room for a frame outside the last tile)
GAP, SPLIT = 0.025, 0.09      # between tiles; between the cases where StemFuse is behind and where it is ahead
HEAD, BOTTOM = 0.48, 0.025    # column headings; bottom margin
ROW_EXTRA = 0.045             # extra gap after the image row and before the compared pair of rows
FRAME = 1.6                   # width in points of the best-in-column frame


def load_mask(case, name):
    return np.asarray(Image.open(QUAL / f"{case}_{name}.png").convert("L")) > 127


def crop_window(a, b):
    """Top-left corner (x, y) of the CROP square with the most pixels where a and b differ.
    argmax returns the first maximum in row-major order: ties go to the top-most, then left-most window."""
    s = np.pad((a != b).astype(np.int64).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    n = s[CROP:, CROP:] - s[:-CROP, CROP:] - s[CROP:, :-CROP] + s[:-CROP, :-CROP]
    y, x = np.unravel_index(np.argmax(n), n.shape)
    return int(x), int(y)


def contour(ax, mask, window, **style):
    """Trace the mask boundary inside window = (x, y, side). Level lines run only between pixels, so nothing is
    drawn along the image border."""
    x, y, side = window
    left, top = max(x - 1, 0), max(y - 1, 0)  # one pixel of margin; the axes clip it
    part = mask[top:y + side + 1, left:x + side + 1]
    for line in contourpy.contour_generator(z=part.astype(float)).lines(0.5):
        turns = np.any(np.diff(line, n=2, axis=0) != 0, axis=1)  # drop the inner points of straight runs
        line = line[np.r_[True, turns, True]] + (left, top)
        ax.plot(line[:, 0], line[:, 1], scalex=False, scaley=False, **style)


def draw_truth(ax, mask, window, scale=1.0):
    """Dashed white over a continuous dark edge, so it reads as one line on light and dark backgrounds."""
    contour(ax, mask, window, color="black", linewidth=STROKE * scale, linestyle="-", zorder=3)
    contour(ax, mask, window, color="white", linewidth=0.9 * scale, linestyle=(0, (3, 2)), dash_capstyle="butt",
            zorder=3.1)


def draw_prediction(ax, mask, window, colour):
    contour(ax, mask, window, color=colour, linewidth=0.9, linestyle="-", zorder=4,
            path_effects=[pe.Stroke(linewidth=STROKE, foreground="white"), pe.Normal()])


def contour_pixels(mask, window):
    """The pixels of the crop where the mask boundary runs; as in contour(), the image border does not count."""
    x, y, side = window
    edge = np.zeros_like(mask)
    edge[:-1] |= mask[:-1] != mask[1:]
    edge[:, :-1] |= mask[:, :-1] != mask[:, 1:]
    return edge[y:y + side, x:x + side]


def score_box(text, weight):
    """The white backing of a score, fitted to the ink of the digits: width, height and, relative to the start of the
    baseline, the left and lower end of the ink, all in points."""
    font = FontProperties(family=plt.rcParams["font.family"], weight=weight, size=SMALL)
    ink = TextPath((0, 0), text, prop=font).get_extents()
    digits = TextPath((0, 0), "0123456789.", prop=font).get_extents()  # one height and baseline for every score
    return ink.width + 2 * PAD, digits.height + 2 * PAD, ink.x0, digits.y0


def quietest_corner(truth_edge, pred_edges, boxes, tile_pt):
    """The corner, the same for every row of a column, where the score boxes hide the fewest ground-truth and
    prediction contour pixels summed over the rows. A tie goes to the earlier corner in CORNERS (bottom first)."""
    hidden = {}
    for corner in CORNERS:
        total = 0
        for edge, (width, height, *_) in zip(pred_edges, boxes):
            # the box grown by half a contour stroke, in crop pixels: a line that close to it is partly covered
            w, h = (int(np.ceil((v + STROKE / 2) * CROP / tile_pt)) for v in (width, height))
            rows = slice(CROP - h, CROP) if corner[1] == "bottom" else slice(0, h)
            cols = slice(0, w) if corner[0] == "left" else slice(CROP - w, CROP)
            total += int(truth_edge[rows, cols].sum()) + int(edge[rows, cols].sum())
        hidden[corner] = total
    return min(CORNERS, key=hidden.get)


def draw_score(ax, text, weight, box, corner, tile_pt):
    """The score on its white backing, flush in the chosen corner of the tile."""
    width, height, ink_left, ink_low = box
    left = 0 if corner[0] == "left" else tile_pt - width
    low = 0 if corner[1] == "bottom" else tile_pt - height
    ax.add_patch(Rectangle((left / tile_pt, low / tile_pt), width / tile_pt, height / tile_pt, transform=ax.transAxes,
                           facecolor="white", edgecolor="none", zorder=6))
    ax.text((left + PAD - ink_left) / tile_pt, (low + PAD - ink_low) / tile_pt, text, transform=ax.transAxes,
            ha="left", va="baseline", fontsize=SMALL, fontweight=weight, color="black", zorder=6.1)


def signed(v):
    return f"{v:+.1f}".replace("-", "\N{MINUS SIGN}")


def text_shade(colour):
    """The theme colour, darkened only as far as small text on white needs (contrast of at least 4.5:1)."""
    rgb = np.array(to_rgb(colour))
    while True:
        linear = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
        if 1.05 / (linear @ [0.2126, 0.7152, 0.0722] + 0.05) >= 4.6:
            return to_hex(rgb)
        rgb = 0.98 * rgb


sf.use()
cases = json.loads((QUAL / "cases.json").read_text())["cases"]
diffs = [sf.recipe(f"qual_biou_diff_p{c['percentile']}") for c in cases]
n_behind = sum(d < 0 for d in diffs)
assert all(d < 0 for d in diffs[:n_behind]) and all(d > 0 for d in diffs[n_behind:]), "columns must split at one rule"
colours = {key: sf.color(name, **role) for key, _, name, role in METHODS}

fig, ax0 = sf.figure("column", aspect=1.2)
ax0.remove()
fig.set_layout_engine("none")
W = fig.get_size_inches()[0]
side = (W - LEFT - RIGHT - SPLIT - (len(cases) - 2) * GAP) / len(cases)
n_rows = len(METHODS) + 1
H = HEAD + n_rows * side + (n_rows - 1) * GAP + 2 * ROW_EXTRA + BOTTOM
fig.set_size_inches(W, H)

col_x = [LEFT + i * (side + GAP) + (SPLIT - GAP if i >= n_behind else 0) for i in range(len(cases))]
row_y = [HEAD]  # from the top; the first row is the image with the ground truth
for r in range(1, n_rows):
    extra = ROW_EXTRA if r == 1 or METHODS[r - 1][0] == "dino_head" else 0
    row_y.append(row_y[-1] + side + GAP + extra)


def fx(x):
    return x / W


def fy(y):
    return 1 - y / H


def tile(col, row):
    ax = fig.add_axes([fx(col_x[col]), fy(row_y[row] + side), side / W, side / H])
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    return ax


# row labels; a bar in the exact contour colour sits beside each method name
fig.text(fx(LEFT - 0.07), fy(row_y[0] + side / 2), "Image and\nground truth", ha="right", va="center",
         fontsize=SMALL, color="black", linespacing=1.1)
for r, (key, label, _, _) in enumerate(METHODS, start=1):
    mid = row_y[r] + side / 2
    fig.text(fx(LEFT - 0.07), fy(mid), label, ha="right", va="center", fontsize=SMALL, color=text_shade(colours[key]),
             fontweight="bold" if key == "stemfuse" else "normal", linespacing=1.1)
    fig.add_artist(Line2D([fx(LEFT - 0.035)] * 2, [fy(row_y[r]), fy(row_y[r] + side)], transform=fig.transFigure,
                          color=colours[key], linewidth=2.2, solid_capstyle="butt"))
fig.text(fx(LEFT - 0.07), fy(HEAD - 0.035), "Percentile,\n\N{GREEK CAPITAL LETTER DELTA} (points)", ha="right",
         va="bottom", fontsize=SMALL, color="black", linespacing=1.1)

# headings of the two groups of cases
groups = [(0, n_behind - 1, "StemFuse behind"), (n_behind, len(cases) - 1, "StemFuse ahead")]
for first, last, text in groups:
    centre = (col_x[first] + col_x[last] + side) / 2
    fig.text(fx(centre), fy(0.14), text, ha="center", va="bottom", fontsize=SMALL, color="black")
    fig.add_artist(Line2D([fx(col_x[first]), fx(col_x[last] + side)], [fy(0.165)] * 2, transform=fig.transFigure,
                          color="black", linewidth=0.7))

bests = []  # the highest-scoring method of each case
for i, (case, diff) in enumerate(zip(cases, diffs)):
    cid, pct = case["id"], case["percentile"]
    image = np.asarray(Image.open(QUAL / f"{cid}_image.png").convert("RGB"))
    truth = load_mask(cid, "gt")
    preds = {key: load_mask(cid, key) for key, *_ in METHODS}
    x0, y0 = crop_window(preds["stemfuse"], preds["dino_head"])
    scores = {key: sf.recipe(f"qual_biou_{key}_p{pct}") for key, *_ in METHODS}
    best = max(scores, key=scores.get)
    bests.append(best)
    if pct == 50:
        scratch_share = preds["unet_scratch"][y0:y0 + CROP, x0:x0 + CROP].mean()
    labels = {key: (f"{v:.1f}", "bold" if key == best else "normal") for key, v in scores.items()}
    boxes = {key: score_box(*label) for key, label in labels.items()}
    window = (x0, y0, CROP)
    corner = quietest_corner(contour_pixels(truth, window), [contour_pixels(preds[key], window) for key in labels],
                             list(boxes.values()), side * 72)

    # column heading: percentile of the case and StemFuse minus convolutional head on the whole image
    centre = col_x[i] + side / 2
    fig.text(fx(centre), fy(HEAD - 0.15), f"{sf.recipe(f'qual_percentile_p{pct}'):.0f}th", ha="center", va="bottom",
             fontsize=7.5, color="black")
    fig.text(fx(centre), fy(HEAD - 0.035), signed(diff), ha="center", va="bottom", fontsize=7.5, fontweight="bold",
             color=text_shade(colours["dino_head"] if diff < 0 else colours["stemfuse"]))

    # full image with the ground truth and the crop box
    ax = tile(i, 0)
    ax.imshow(image, interpolation="antialiased")
    draw_truth(ax, truth, (0, 0, image.shape[0]), scale=0.65)  # the full image is shown smaller than the crops
    ax.add_patch(Rectangle((x0 - 0.5, y0 - 0.5), CROP, CROP, fill=False, edgecolor="white", linewidth=1.0, zorder=5,
                           clip_on=False,  # a window on the image border keeps all four sides visible
                           path_effects=[pe.Stroke(linewidth=2.2, foreground="black"), pe.Normal()]))

    # one crop per method: prediction over ground truth
    for r, (key, *_) in enumerate(METHODS, start=1):
        ax = tile(i, r)
        ax.imshow(image, interpolation="antialiased")
        draw_truth(ax, truth, (x0, y0, CROP))
        draw_prediction(ax, preds[key], (x0, y0, CROP), colours[key])
        ax.set_xlim(x0 - 0.5, x0 + CROP - 0.5)
        ax.set_ylim(y0 + CROP - 0.5, y0 - 0.5)
        draw_score(ax, *labels[key], boxes[key], corner, side * 72)
        if key == best:  # the frame's inner edge is the tile edge, so it hides no pixel of the image
            out = FRAME / 2 / 72 / side  # half the line width, as a fraction of the tile
            ax.add_patch(Rectangle((-out, -out), 1 + 2 * out, 1 + 2 * out, transform=ax.transAxes, fill=False,
                                   edgecolor="black", linewidth=FRAME, clip_on=False, zorder=7))

# the caption states these two facts about the cases
assert [c["percentile"] for c, b in zip(cases, bests) if b == "stemfuse"] == [50], "caption: StemFuse best once"
assert scratch_share > 0.8, "caption: U-Net (scratch) marks almost the whole median crop as foreground"

sf.save(fig, "qual")
