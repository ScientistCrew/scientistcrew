"""Qualitative grid: one test image (10th-percentile case), full view plus the same central crop for every method.

The crop is chosen by position only (central pixels), upscaled by pixel repetition, with no tonal changes.
PSNR values are whole-image values from results/qual/cases.json, read through the recipes.
"""
import json

import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from PIL import Image

import scientistcrew_fig as sf

CROP = 96     # width of the central detail crop, in image pixels
ASPECT = 0.75  # tile height over width: landscape tiles keep the figure short
CROP_H = int(CROP * ASPECT)
UPSCALE = 4   # nearest-neighbour factor (each pixel repeated), so no viewer can smooth the crop

sf.use()
import matplotlib.pyplot as plt  # noqa: E402  (after the theme is set)

# --- which image -----------------------------------------------------------------------------------------------------
with open("results/qual/cases.json") as f:
    cases = json.load(f)
(case,) = [c for c in cases["cases"] if c["percentile"] == sf.recipe("qual_pct_low")]
assert cases["sigma"] == sf.recipe("sigma_high")
assert cases["scenes"] == sf.recipe("scenes_e1")
assert cases["seed"] == sf.recipe("qual_seed")


def load_image(suffix):
    path = f"results/qual/{case['test_index']:03d}_{suffix}.png"
    return np.asarray(Image.open(path).convert("RGB"))


full = load_image("clean")
height, width = full.shape[:2]
# the wide view is the central part of the clean image with the tiles' aspect ratio
view_h = int(width * ASPECT)
view_top = (height - view_h) // 2
view = full[view_top:view_top + view_h]
top, left = (height - CROP_H) // 2, (width - CROP) // 2


def detail(suffix):
    crop = load_image(suffix)[top:top + CROP_H, left:left + CROP]
    return crop.repeat(UPSCALE, axis=0).repeat(UPSCALE, axis=1)


# --- styles by role ----------------------------------------------------------------------------------------------------
neutral = plt.rcParams["text.color"]
accent = sf.color("Noise2Noise", ours=True)
partner = sf.color("Blind spot", partner=True)
reference = sf.color("Clean target", reference=True)
SIZE = plt.rcParams["legend.fontsize"]

# (label, image file suffix, PSNR recipe or None, name colour, frame colour or None)
# The role colour sits on the tile frame. Only the accent is dark enough for small text, so the other names are neutral.
rows = [
    [("Clean image,\nwide view", "clean", None, neutral, None),
     ("Clean image,\ncrop", "clean", None, neutral, None),
     (f"Noisy input,\nlevel {sf.recipe('sigma_high'):.0f}", "noisy", "qual_psnr_noisy_p10", neutral, None),
     ("Wavelet\nshrinkage", "wavelet", "qual_psnr_wavelet_p10", neutral, None)],
    [("Non-local means", "nlm", "qual_psnr_nlm_p10", neutral, None),
     ("Blind spot", "n2s", "qual_psnr_n2s_p10", neutral, partner),
     ("Noise2Noise", "n2n", "qual_psnr_n2n_p10", accent, accent),
     ("Clean target", "n2c", "qual_psnr_n2c_p10", neutral, reference)],
]
NAME_LINES = [2, 1]      # lines reserved for names in each row, so the PSNR values align along a row

# --- geometry, in points measured from the top-left corner -------------------------------------------------------------
fig, ax0 = sf.figure("column", aspect=0.75)
ax0.remove()
fig.set_layout_engine("none")
W = fig.get_size_inches()[0] * 72

PAD, GUTTER = 1.8, 4.6
TILE = (W - 2 * PAD - 3 * GUTTER) / 4
TILE_H = TILE * ASPECT
LABEL_GAP = 2.4          # tile to name
LINE = 9.5               # one line of text
ASCENT = 7.2             # top of a text line to its baseline
ROW_GAP = 4.0
ROW_HEIGHTS = [TILE_H + LABEL_GAP + (n + 1) * LINE for n in NAME_LINES]
ROW_TOPS = [PAD, PAD + ROW_HEIGHTS[0] + ROW_GAP]
BRACKET_GAP, BRACKET_TICK = 2.0, 3.0
BRACKET_TEXT = 11.0
H = ROW_TOPS[1] + ROW_HEIGHTS[1] + BRACKET_GAP + BRACKET_TICK + BRACKET_TEXT
fig.set_size_inches(W / 72, H / 72)


def fx(x):
    return x / W


def fy(y):
    return 1 - y / H


def line(xs, ys, color, lw):
    fig.add_artist(Line2D([fx(x) for x in xs], [fy(y) for y in ys], transform=fig.transFigure,
                          color=color, lw=lw, solid_capstyle="butt", solid_joinstyle="miter"))


for r, row in enumerate(rows):
    y0 = ROW_TOPS[r]
    for c, (label, suffix, key, name_colour, frame) in enumerate(row):
        x0 = PAD + c * (TILE + GUTTER)
        ax = fig.add_axes([fx(x0), fy(y0 + TILE_H), TILE / W, TILE_H / H])
        overview = (r, c) == (0, 0)
        ax.imshow(view if overview else detail(suffix), interpolation="none")
        ax.set_axis_off()

        if overview:
            # the detail region: a white box with a dark edge, visible on the court and on its white lines
            for colour, lw in (("black", 1.9), ("white", 0.9)):
                ax.add_patch(Rectangle((left - 0.5, top - view_top - 0.5), CROP, CROP_H, fill=False, ec=colour,
                                       lw=lw))

        if frame is not None:
            lw = 1.5
            o = lw / 2    # drawn just outside the tile, so it hides no image pixel
            fig.add_artist(Rectangle((fx(x0 - o), fy(y0 + TILE_H + o)), (TILE + 2 * o) / W, (TILE_H + 2 * o) / H,
                                     transform=fig.transFigure, fill=False, ec=frame, lw=lw))

        centre = fx(x0 + TILE / 2)
        first_baseline = y0 + TILE_H + LABEL_GAP + ASCENT
        # each name line is its own text on a fixed baseline, so descenders cannot move a line up or down
        for i, text in enumerate(label.split("\n")):
            name = fig.text(centre, fy(first_baseline + i * LINE), text, ha="center", va="baseline",
                            fontsize=SIZE, color=name_colour)
            # a name slightly wider than its tile is nudged inward if it would leave the page
            box = name.get_window_extent(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
            shift = max(0.0, fx(0.6) - box.x0) - max(0.0, box.x1 - fx(W - 0.6))
            name.set_x(centre + shift)
        if key is not None:
            fig.text(centre, fy(first_baseline + NAME_LINES[r] * LINE), f"{sf.recipe(key):.2f} dB", ha="center",
                     va="baseline", fontsize=SIZE, color=neutral)

# --- bracket under Noise2Noise and clean target ------------------------------------------------------------------------
x_a = PAD + 2 * (TILE + GUTTER) + 4
x_b = PAD + 3 * (TILE + GUTTER) + TILE - 4
y_bar = ROW_TOPS[1] + ROW_HEIGHTS[1] + BRACKET_GAP + BRACKET_TICK
line([x_a, x_a, x_b, x_b], [y_bar - BRACKET_TICK, y_bar, y_bar, y_bar - BRACKET_TICK], neutral, 0.7)
fig.text(fx((x_a + x_b) / 2), fy(y_bar + 1.4), f"{abs(sf.recipe('qual_diff_p10')):.2f} dB apart",
         ha="center", va="top", fontsize=SIZE, color=neutral)

sf.save(fig, "qual")
