"""Framework figure: StemFuse beside the frozen backbone, drawn as a U whose rows are resolutions.

One column, one panel, drawn at the column width (include at \\linewidth). Every printed number is read from the
recipes in paper/sources.py. Both predicted masks are the exported test predictions in results/qual/.
"""
from matplotlib.patches import Arc, Circle, FancyBboxPatch, Rectangle

import scientistcrew_diagram as sd
import scientistcrew_fig as sf

R = sf.recipe
QUAL = "results/qual/Bengal_67"

# ------------------------------------------------------------------ values
size_px = int(R("cfg_image_size"))
grid = int(R("arch_patch_grid"))
levels = [int(R(k)) for k in ("arch_level_stemfuse", "arch_level_stemfuse_l2", "arch_level_stemfuse_l4")]
res = [f"{n}×" if n == 1 else f"1/{n}" for n in levels]          # full, half and quarter resolution
stem_ch = [int(R(f"arch_stem_c{n}")) for n in levels]
dec_ch = [int(R(f"arch_dec_c{n}")) for n in levels]
vit_ch = f"{int(R('arch_vit_concat_dim')):,}"
proj_ch = int(R("arch_proj_width"))
head_ch = int(R("arch_head_width"))
trained = f"{R('params_m_stemfuse'):.2f}M trained"

# ------------------------------------------------------------------ vertical layout (inches, top down)
T = 0.50                                     # side of the three thumbnails
TOP = 0.38                                   # panel top to the full-resolution row: leg headers only
STEP = 0.34                                  # between resolution rows
DROP = 0.38                                  # quarter-resolution row to the backbone row
BRANCH = 0.47                                # backbone row to the dashed branch
FOOT = T / 2 + 0.012 + 0.11                  # below the branch: half the framed thumbnail and a margin
H = TOP + 2 * STEP + DROP + BRANCH + FOOT    # panel height
Y0 = 0.01

# ------------------------------------------------------------------ canvas and panel
W = 3.25
PX, PW = 0.03, 3.19                          # left edge and width of the panel
d = sd.canvas("column", height=H + 2 * Y0)
INK = sd.INK
OURS = d.pal["ours"]
PARTNER = sf.color("dino_head", partner=True)
GRAY, GRAY_EDGE = d.pal["grid"], d.pal["ref"]
WIRE = d.pal["edge"]
BG = d.soft["fills"][0]                                  # the pastel of the panel

d.panel(PX, Y0, PW, H, "", k=0)               # no title inside the figure: the caption names it


def rounded(x, y, w, h, r, **kw):
    patch = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", **kw)
    d.ax.add_patch(patch)
    return patch


# ------------------------------------------------------------------ StemFuse as a U over resolutions
ROW0 = Y0 + H - TOP
ROW = [ROW0, ROW0 - STEP, ROW0 - 2 * STEP]   # full, half and quarter resolution
Y_DINO = ROW[2] - DROP
Y_HEAD = Y_DINO - BRANCH
X_STEM, X_FUSE, X_MASK = 1.23, 2.07, 2.80
LEFT = 0.17                                  # shared left edge: photo, backbone box and key

photo = d.image(f"{QUAL}_image.png", LEFT, ROW[0] - T / 2, T, T)
d.text(LEFT + T / 2, ROW[0] - T / 2 - 0.09, f"{size_px} px", note=True, bg=BG)
captioned = sd.Region(LEFT, ROW[0] - T / 2 - 0.19, T, T + 0.19)      # photo with its size: the arrow starts below

d.text(X_STEM, ROW[0] + 0.215, r"Stem $\mathbf{S}_i$", case=None, note=True, bg=BG)
d.text(X_FUSE - 0.13, ROW[0] + 0.215, r"Fusion $\mathbf{Z}_i$", case=None, note=True, bg=BG)


def module(x, y, w, h, label):
    """A trained part of StemFuse: solid accent with white text."""
    region = d.box(x - w / 2, y - h / 2, w, h, "", fill=OURS, edge=OURS)
    d.text(x, y, label, case=None, color="white", weight="medium", bg=OURS)
    return region


stem = [module(X_STEM, y, w, h, f"{label}: {ch}")
        for y, label, ch, (w, h) in zip(ROW, res, stem_ch, [(0.70, 0.23), (0.64, 0.215), (0.58, 0.20)])]


def node(x, y, label, r=0.115):
    """A round fusion node of our trained decoder."""
    d.ax.add_patch(Circle((x, y), r, fc=OURS, ec=OURS, lw=1.0, zorder=3))
    d.text(x, y, label, color="white", weight="medium", bg=OURS)
    return sd.Region(x - r, y - r, 2 * r, 2 * r)


fuse = [node(X_FUSE, y, label) for y, label in zip(ROW, res)]
# channel widths of the fusion steps, and the output convolution
d.text(2.33, ROW[0] + 0.085, f"{dec_ch[0]}", note=True, bg=BG)
d.text(2.33, ROW[0] - 0.095, r"$\psi$", case=None, note=True, bg=BG)
for y, ch in zip(ROW[1:], dec_ch[1:]):
    d.text(2.31, y, f"{ch}", note=True, bg=BG)


def prediction(method, y, edge):
    """A predicted mask thumbnail, centred at (X_MASK, y), in a thin frame of its method colour."""
    d.image(f"{QUAL}_{method}.png", X_MASK - T / 2, y - T / 2, T, T)
    pad = 0.012
    frame = sd.Region(X_MASK - T / 2 - pad, y - T / 2 - pad, T + 2 * pad, T + 2 * pad)
    d.ax.add_patch(Rectangle((X_MASK - T / 2 - pad, y - T / 2 - pad), T + 2 * pad, T + 2 * pad,
                             fc="none", ec=edge, lw=1.2, zorder=5))
    return frame


ours_mask = prediction("stemfuse", ROW[0], OURS)
d.text(X_MASK, ROW[0] - T / 2 - 0.19, "Full-resolution\nmask", note=True, bg=BG, linespacing=1.1)

dino = d.box(LEFT, Y_DINO - 0.165, 0.75, 0.33, "", fill=GRAY, edge=GRAY_EDGE)
# padlock: the backbone receives no gradients
d.ax.add_patch(Arc((LEFT + 0.10, Y_DINO + 0.02), 0.085, 0.12, theta1=0, theta2=180, ec=INK, lw=1.4, zorder=4))
rounded(LEFT + 0.038, Y_DINO - 0.07, 0.124, 0.09, 0.018, fc=INK, ec="none", zorder=4)
d.text(LEFT + 0.455, Y_DINO, "Frozen\nDINOv2", weight="medium", bg=GRAY, linespacing=1.1)

patches = d.box(1.06, Y_DINO - 0.165, 0.67, 0.33, "", fill=GRAY, edge=GRAY_EDGE)
d.text(1.395, Y_DINO, f"$\\mathbf{{F}}$: {grid}×{grid}\n× {vit_ch}", case=None, bg=GRAY, linespacing=1.1)
proj = module(X_FUSE + 0.02, Y_DINO, 0.52, 0.26, rf"$\phi$: {proj_ch}")

wire = dict(color=WIRE, width=1.2, gap=0.0)
d.connect(photo, stem[0], **wire)
d.connect(stem[0], stem[1], head=0.8, **wire)
d.connect(stem[1], stem[2], head=0.8, **wire)
for left, right in zip(stem, fuse):
    d.connect(left, right, **wire)
d.connect(fuse[2], fuse[1], head=0.8, **wire)
d.connect(fuse[1], fuse[0], head=0.8, **wire)
d.connect(fuse[0], ours_mask, **wire)
d.connect(captioned, dino, **wire)
d.connect(dino, patches, head=0.8, **wire)
d.connect(patches, proj, head=0.8, **wire)
d.connect(proj, fuse[2], head=0.8, **wire)

# dashed branch: the baseline, a convolutional head on the same frozen features, with its upsampled prediction
HX, HW, HH = 1.39, 0.96, 0.33
rounded(HX, Y_HEAD - HH / 2, HW, HH, 0.05, fc="none", ec=PARTNER, lw=1.0, ls=(0, (3.5, 2.0)), zorder=3)
head = sd.Region(HX, Y_HEAD - HH / 2, HW, HH)
d.text(HX + HW / 2, Y_HEAD, f"Convolutional\nhead: {head_ch}", note=True, bg=BG, linespacing=1.1)
base_mask = prediction("dino_head", Y_HEAD, PARTNER)
d.text(X_MASK, Y_HEAD + T / 2 + 0.19, "Upsampled\nmask", note=True, bg=BG, linespacing=1.1)
branch = dict(color=PARTNER, width=0.9, gap=0.0, dashed=True, head=0.7)
d.connect(patches, head, **branch)
d.connect(head, base_mask, **branch)

# key: what is frozen and what StemFuse trains
for y, fill, edge, label in [(Y_DINO - 0.31, GRAY, GRAY_EDGE, "Frozen"),
                             (Y_DINO - 0.47, OURS, OURS, "Trained (StemFuse)")]:
    rounded(LEFT, y - 0.05, 0.13, 0.10, 0.025, fc=fill, ec=edge, lw=1.0, zorder=3)
    d.text(LEFT + 0.17, y, label, note=True, ha="left", bg=BG)
d.text(LEFT + 0.17, Y_DINO - 0.63, trained, note=True, weight="semibold", ha="left", bg=BG)

d.save("framework")
