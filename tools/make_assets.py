"""README and social visuals for ScientistCrew: banner.png, pipeline.png, social_preview.png in assets/.

Run: python tools/make_assets.py   (needs matplotlib; fonts are in tools/fonts, SIL OFL / DejaVu licenses)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
for f in (HERE / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))
SERIF, DISPLAY, MONO = "Source Serif 4", "Cormorant Garamond", "DejaVu Sans Mono"

NIGHT, NIGHT2 = "#17121F", "#211A2D"
PARCH, PARCH_EDGE, PARCH2 = "#F4EDE0", "#C9B994", "#EADFCB"
BRASS, BRASS_DK = "#D2AE62", "#9A7A36"
OXBLOOD, PURPLE, PURPLE_DK, LILAC, LAV = "#A3202B", "#4E2A84", "#2E1A52", "#C3B6DD", "#ECE8F2"
INK, MUTED, TEAL, ARROW = "#1E1A17", "#4B443D", "#2F5D62", "#2B2530"


def canvas(w, h, dpi, bg):
    fig = plt.figure(figsize=(w, h), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    fig.patch.set_facecolor(bg)
    return fig, ax


def ledger(ax, w, h, step=0.24):
    y = step
    while y < h:
        ax.plot([0, w], [y, y], color=NIGHT2, lw=0.6, zorder=0)
        y += step
    ax.add_patch(FancyBboxPatch((0.12, 0.12), w - 0.24, h - 0.24, boxstyle="round,pad=0,rounding_size=0.12",
                                fc="none", ec=BRASS_DK, lw=0.9, zorder=1))


def box(ax, x, y, w, h, fc, ec, lw=1.0, r=0.08, z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw,
                                zorder=z))


def arrow(ax, a, b, color=ARROW, lw=1.3, z=3):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>,head_length=0.62,head_width=0.3", mutation_scale=5.5 + 2.6 * lw,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0, zorder=z))


def quill(ax, cx, cy, s, color):
    """A small quill: a curved feather and a nib, drawn with two filled paths."""
    from matplotlib.path import Path as MP
    from matplotlib.patches import PathPatch
    v = [(0.0, 0.0), (0.18, 0.35), (0.55, 0.9), (1.0, 1.0), (0.85, 0.55), (0.45, 0.18), (0.0, 0.0)]
    codes = [MP.MOVETO, MP.CURVE3, MP.CURVE3, MP.LINETO, MP.CURVE3, MP.CURVE3, MP.CLOSEPOLY]
    pts = [(cx + s * (x - 0.5), cy + s * (y - 0.5)) for x, y in v]
    ax.add_patch(PathPatch(MP(pts, codes), fc=color, ec="none", zorder=6))
    ax.plot([cx - 0.5 * s, cx + 0.42 * s], [cy - 0.5 * s, cy + 0.42 * s], color=NIGHT, lw=0.8 * s / 0.5, zorder=7,
            solid_capstyle="round")


def logo_tile(ax, x, y, s):
    box(ax, x, y, s, s, PURPLE, BRASS, lw=1.4, r=0.16 * s, z=5)
    quill(ax, x + 0.5 * s, y + 0.52 * s, 0.62 * s, PARCH)
    ax.plot([x + 0.2 * s, x + 0.8 * s], [y + 0.16 * s, y + 0.16 * s], color=BRASS, lw=1.4, zorder=6)


def paper_card(ax, x, y, w, h, fs=1.0):
    box(ax, x, y, w, h, PARCH, PARCH_EDGE, lw=1.0, r=0.06, z=4)
    t = lambda yy, s, **k: ax.text(x + 0.22, yy, s, fontfamily=SERIF, color=INK, zorder=6, va="center", **k)
    t(y + h - 0.32, "4  Results", fontsize=13 * fs, fontweight="semibold")
    t(y + h - 0.68, "The filter recovers most of the", fontsize=10.5 * fs)
    t(y + h - 0.98, "accuracy that label noise costs:", fontsize=10.5 * fs)
    ax.text(x + 0.22, y + h - 1.30, "92.6%", fontfamily=SERIF, fontsize=10.5 * fs, color=INK, zorder=6, va="center")
    ax.text(x + 0.92, y + h - 1.30, "\\src{acc}", fontfamily=MONO, fontsize=8.5 * fs, color=PURPLE, zorder=6,
            va="center")
    ax.text(x + w - 0.24, y + h - 1.30, "✓ recomputes", fontfamily="DejaVu Sans", fontsize=9 * fs, color=TEAL, zorder=6,
            va="center", ha="right", fontweight="semibold")
    t(y + h - 1.62, "vs. 83.6% for logistic regression [5].", fontsize=10.5 * fs)
    ax.text(x + w - 0.24, y + h - 1.62, "✓ cited", fontfamily="DejaVu Sans", fontsize=9 * fs, color=TEAL, zorder=6,
            va="center", ha="right", fontweight="semibold")
    for i, ww in enumerate([0.86]):
        ax.plot([x + 0.22, x + 0.22 + (w - 0.44) * ww], [y + 0.24] * 2, color=PARCH_EDGE, lw=2.2,
                zorder=5, solid_capstyle="round")


# ---- the dark-academia scene shared by the banner and the social preview -------------------------------------------
BRASS_HI, P1, P2, P3, P4 = "#EBCB86", "#A08CCB", "#7C5FB0", "#5A3592", "#3B1D6B"
AV_INK, SKIN = "#2B2F36", "#FBF4EA"
CREW = [("Discovery", P1, "flask"), ("Literature", P1, "book"), ("Venue study", P1, "stack"), ("Story", P2, "map"),
        ("Visuals", P2, "palette"), ("Writing", P3, "pen"), ("Checking", P3, "shield"), ("Review", P4, "clip"),
        ("Finish", P4, "rosette")]


def _rgb(hexc):
    return np.array([int(hexc[i:i + 2], 16) for i in (1, 3, 5)], dtype=float) / 255


def backdrop(ax, w, h, glows, seed=7, nstars=90):
    """Night sky lit by soft glows: each glow is (x, y, radius, color, strength). Then a dusting of brass motes."""
    ny, nx = int(h * 120), int(w * 120)
    yy, xx = np.mgrid[0:ny, 0:nx]
    xx, yy = xx / 120, h - yy / 120
    img = np.ones((ny, nx, 3)) * _rgb(NIGHT)
    for gx, gy, r, col, k in glows:
        a = k * np.exp(-(((xx - gx) / r) ** 2 + ((yy - gy) / (r * 0.8)) ** 2))
        img = img * (1 - a[..., None]) + _rgb(col) * a[..., None]
    vig = 1 - 0.28 * (((xx - w / 2) / (w / 2)) ** 2 * 0.6 + ((yy - h / 2) / (h / 2)) ** 2 * 0.4)
    ax.imshow(np.clip(img * vig[..., None], 0, 1), extent=[0, w, 0, h], zorder=0, aspect="auto",
              interpolation="bilinear")
    rng = np.random.default_rng(seed)
    for _ in range(nstars):
        x, y, r = rng.uniform(0.25, w - 0.25), rng.uniform(0.25, h - 0.25), rng.uniform(0.004, 0.013)
        ax.add_patch(Circle((x, y), r, fc=BRASS_HI, ec="none", alpha=rng.uniform(0.15, 0.6), zorder=1))


def diamond(ax, x, y, r, color=BRASS, z=5):
    ax.add_patch(Polygon([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], closed=True, fc=color, ec="none", zorder=z))


def frame(ax, w, h, m=0.11):
    """A double brass rule with a diamond set into each corner."""
    for k, (col, lw) in enumerate(((BRASS_DK, 1.3), (BRASS_DK, 0.5))):
        mm = m + 0.055 * k
        ax.add_patch(Rectangle((mm, mm), w - 2 * mm, h - 2 * mm, fc="none", ec=col, lw=lw, zorder=2))
    for x in (m + 0.0275, w - m - 0.0275):
        for y in (m + 0.0275, h - m - 0.0275):
            diamond(ax, x, y, 0.075, NIGHT, z=3)
            diamond(ax, x, y, 0.05, BRASS, z=4)


def _prop(ax, kind, x, y, s, c, z):
    P = lambda pts, **k: ax.add_patch(Polygon([(x + a * s, y + b * s) for a, b in pts], closed=True, zorder=z, **k))
    L = lambda xs, ys, col, lw: ax.plot([x + a * s for a in xs], [y + b * s for b in ys], color=col, lw=lw * s / 0.4,
                                         solid_capstyle="round", zorder=z + 1)
    W = dict(fc="#FFFFFF", ec=AV_INK, lw=0.7)
    if kind == "flask":
        P([(-.05, .2), (.05, .2), (.05, .07), (.16, -.12), (-.16, -.12), (-.05, .07)], **W)
        P([(-.1, -.03), (.1, -.03), (.16, -.12), (-.16, -.12)], fc=c, ec="none")
    elif kind == "book":
        P([(-.15, -.14), (.15, -.14), (.15, .2), (-.15, .2)], **W)
        P([(-.15, -.14), (-.09, -.14), (-.09, .2), (-.15, .2)], fc=c, ec="none")
        for k in range(3):
            L([-.04, .1], [.12 - .09 * k] * 2, AV_INK, 0.5)
    elif kind == "stack":
        P([(-.1, -.1), (.17, -.1), (.17, .21), (-.1, .21)], **W)
        P([(-.15, -.14), (.12, -.14), (.12, .17), (-.15, .17)], **W)
        L([-.1, .07], [.08, .08], AV_INK, 0.5)
        L([-.1, .04], [0, 0], AV_INK, 0.5)
    elif kind == "map":
        P([(-.17, -.12), (-.06, -.16), (.06, -.1), (.17, -.14), (.17, .16), (.06, .2), (-.06, .14), (-.17, .18)], **W)
        L([-.1, -.02, .06, .12], [-.02, .08, -.04, .08], c, 0.9)
    elif kind == "palette":
        ax.add_patch(Circle((x, y + .03 * s), .18 * s, zorder=z, **W))
        for dx, dy, col in ((-.08, .08, P1), (.05, .1, BRASS), (.1, -.02, P3), (-.09, -.04, P4)):
            ax.add_patch(Circle((x + dx * s, y + (.03 + dy) * s), .036 * s, fc=col, ec="none", zorder=z + 1))
    elif kind == "pen":
        P([(-.14, -.16), (-.12, -.05), (-.03, -.12)], fc=AV_INK, ec="none")
        P([(-.12, -.05), (-.03, -.12), (.16, .09), (.1, .17)], fc=BRASS, ec=AV_INK, lw=0.7)
    elif kind == "shield":
        P([(-.15, .18), (.15, .18), (.15, 0), (0, -.18), (-.15, 0)], fc=c, ec="#FFFFFF", lw=0.9)
        L([-.07, -.015, .08], [.04, -.03, .1], "#FFFFFF", 1.2)
    elif kind == "clip":
        P([(-.13, -.15), (.13, -.15), (.13, .21), (-.13, .21)], **W)
        P([(-.06, .17), (.06, .17), (.06, .24), (-.06, .24)], fc=AV_INK, ec="none")
        for k in range(3):
            L([-.07, .07], [.1 - .09 * k] * 2, c, 0.8)
    elif kind == "rosette":
        P([(-.06, -.04), (-.13, -.22), (-.02, -.17)], fc=BRASS, ec="none")
        P([(.06, -.04), (.13, -.22), (.02, -.17)], fc=BRASS, ec="none")
        ax.add_patch(Circle((x, y + .06 * s), .16 * s, zorder=z + 1, **W))
        ax.plot([x - .07 * s, x - .01 * s, x + .08 * s], [y + .06 * s, y, y + .13 * s], color=PURPLE, lw=1.3 * s / 0.4,
                solid_capstyle="round", zorder=z + 2)


def medallion(ax, x, y, r, color, prop, z=6):
    """One crew member in a parchment medallion with a brass ring: the same character as in the paper's figures."""
    ax.add_patch(Circle((x, y), r * 1.5, fc=BRASS, ec="none", alpha=0.10, zorder=z - 2))
    ax.add_patch(Circle((x, y), r * 1.14, fc=NIGHT, ec=BRASS_DK, lw=0.6, zorder=z - 1))
    ax.add_patch(Circle((x, y), r, fc=PARCH, ec=BRASS, lw=1.5, zorder=z))
    s = r * 1.5
    cx, cy = x - 0.05 * s, y + 0.06 * s
    ax.add_patch(FancyBboxPatch((cx - 0.34 * s, cy - 0.5 * s), 0.68 * s, 0.46 * s,
                                boxstyle=f"round,pad=0,rounding_size={0.19 * s}", fc=color, ec="none", zorder=z + 1))
    ax.add_patch(Circle((cx, cy + 0.13 * s), 0.23 * s, fc=SKIN, ec=AV_INK, lw=0.7, zorder=z + 2))
    for dx in (-0.08, 0.08):
        ax.add_patch(Circle((cx + dx * s, cy + 0.15 * s), 0.028 * s, fc=AV_INK, ec="none", zorder=z + 3))
    t = np.radians(np.arange(215, 326, 10))
    ax.plot(cx + 0.1 * s * np.cos(t), cy + 0.1 * s + 0.1 * s * np.sin(t), color=AV_INK, lw=0.6, zorder=z + 3,
            solid_capstyle="round")
    _prop(ax, prop, cx + 0.3 * s, cy - 0.22 * s, s, color, z + 4)


def seal(ax, x, y, r, z=9):
    n = 14
    pts = [(x + (r if i % 2 == 0 else r * 0.86) * np.cos(np.pi * i / n),
            y + (r if i % 2 == 0 else r * 0.86) * np.sin(np.pi * i / n)) for i in range(2 * n)]
    ax.add_patch(Polygon(pts, closed=True, fc=PURPLE, ec=BRASS_HI, lw=1.0, zorder=z))
    ax.plot([x - 0.42 * r, x - 0.08 * r, x + 0.46 * r], [y + 0.02 * r, y - 0.3 * r, y + 0.34 * r], color=BRASS_HI,
            lw=2.0 * r / 0.16, zorder=z + 1, solid_capstyle="round", solid_joinstyle="round")


def checked_page(ax, x, y, w, h, fs=1.0):
    """The checked paper: a parchment page with one recomputed number, one checked citation and a seal."""
    for k in range(6):
        ax.add_patch(Rectangle((x + 0.02 + 0.012 * k, y - 0.03 - 0.012 * k), w, h, fc="#000000", ec="none",
                               alpha=0.07, zorder=3))
    ax.add_patch(Rectangle((x, y), w, h, fc=PARCH, ec=PARCH_EDGE, lw=0.9, zorder=4))
    ax.add_patch(Rectangle((x + 0.05, y + 0.05), w - 0.1, h - 0.1, fc="none", ec=PARCH_EDGE, lw=0.4, zorder=5))
    lx, rx = x + 0.17, x + w - 0.17
    ax.text(lx, y + h - 0.26, "4  Results", fontfamily=DISPLAY, fontweight="bold", fontsize=12.5 * fs, color=INK,
            zorder=6, va="center")
    bar = lambda yy, f: ax.plot([lx, lx + (rx - lx) * f], [yy, yy], color="#D9CBAA", lw=2.6 * fs, zorder=5,
                                solid_capstyle="round")
    yy = y + h - 0.5
    bar(yy, 1.0)
    bar(yy - 0.13, 0.82)
    for i, (a, b) in enumerate((("81.8%", "recomputes"), ("[4]", "source read"), ("claim", "in scope"))):
        ty = yy - 0.37 - i * 0.26
        ax.add_patch(FancyBboxPatch((lx - 0.04, ty - 0.1), rx - lx + 0.08, 0.2, boxstyle="round,pad=0,rounding_size=0.03",
                                    fc="#F1E3BD", ec=BRASS_DK, lw=0.5, zorder=5))
        ax.text(lx + 0.03, ty, a, fontfamily=SERIF, fontweight="semibold", fontsize=8.4 * fs, color=INK, va="center",
                zorder=6)
        ax.text(rx - 0.02, ty, "✓ " + b, fontfamily="DejaVu Sans", fontsize=6.3 * fs, color=PURPLE, va="center",
                ha="right", zorder=6, fontweight="bold")
    by = yy - 0.37 - 3 * 0.26 + 0.02
    k = 0
    while by - k * 0.13 > y + 0.2:
        bar(by - k * 0.13, (1.0, 0.9, 0.62, 0.95)[k % 4] * (0.72 if by - k * 0.13 < y + 0.5 else 1))
        k += 1
    seal(ax, x + w - 0.24, y + 0.26, 0.2)


def wordmark(ax, x, y, size, tile):
    logo_tile(ax, x, y - tile / 2, tile)
    ax.text(x + tile + 0.2, y - 0.02, "ScientistCrew", fontfamily=DISPLAY, fontweight="bold", fontsize=size,
            color=PARCH, va="center", zorder=6)


def spaced(s):
    return " ".join(s.upper())


def banner(w=10.0, h=3.2, dpi=200, name="banner.png"):
    fig, ax = canvas(w, h, dpi, NIGHT)
    backdrop(ax, w, h, [(7.3, 1.7, 2.6, BRASS_DK, 0.30), (8.9, 1.6, 1.1, BRASS, 0.22), (0.4, 0.1, 2.4, PURPLE, 0.55),
                        (4.2, 3.3, 2.0, P4, 0.35)])
    frame(ax, w, h)
    ax.text(0.5, h - 0.45, spaced("Claude Code plugin  ·  arXiv 2611.39546"), fontfamily=DISPLAY,
            fontweight="semibold", fontsize=8.8, color=BRASS, va="center", zorder=6)
    wordmark(ax, 0.5, h - 1.0, 44, 0.7)
    ax.text(0.52, h - 1.6, "A multi-agent crew of AI scientists that", fontfamily=SERIF, fontsize=13.5,
            color=BRASS_HI, va="center", style="italic", zorder=6)
    ax.text(0.52, h - 1.87, "writes, checks, and polishes your paper.", fontfamily=SERIF, fontsize=13.5,
            color=BRASS_HI, va="center", style="italic", zorder=6)
    ax.plot([0.52, 2.0], [h - 2.1, h - 2.1], color=BRASS_DK, lw=0.8, zorder=5)
    diamond(ax, 2.08, h - 2.1, 0.035)
    for i, s in enumerate(["Every number recomputes from your data.", "Every citation is fetched and checked.",
                           "Every hand-off between 30 agents is checked in code."]):
        yy = h - 2.34 - 0.225 * i
        diamond(ax, 0.58, yy, 0.04, BRASS)
        ax.text(0.74, yy, s, fontfamily=SERIF, fontsize=10.8, color="#DCD3EA", va="center", zorder=6)
    # the crew as a constellation: nine medallions in hand-off order, linked in brass, ending at the checked paper
    cols, rows, r = (5.62, 6.42, 7.22), (2.42, 1.6, 0.78), 0.235
    pos = []
    for i in range(9):
        rr, cc = divmod(i, 3)
        if rr == 1:
            cc = 2 - cc
        pos.append((cols[cc], rows[rr] + 0.1))
    page = (8.08, 0.52, 1.45, 2.16)
    path = pos + [(page[0], pos[-1][1])]
    ax.plot([p[0] for p in path], [p[1] for p in path], color=BRASS, lw=1.1, zorder=3, alpha=0.9,
            solid_joinstyle="round")
    ax.plot([p[0] for p in path], [p[1] for p in path], color=BRASS_HI, lw=4.5, zorder=2, alpha=0.10)
    for i in range(len(path) - 1):                               # a check diamond on every hand-off
        f = 0.5 if path[i][1] == path[i + 1][1] else 0.66          # vertical links: below the team's name
        mx, my = path[i][0] + f * (path[i + 1][0] - path[i][0]), path[i][1] + f * (path[i + 1][1] - path[i][1])
        diamond(ax, mx, my, 0.05, NIGHT, z=4)
        diamond(ax, mx, my, 0.032, BRASS_HI, z=5)
    for (x, y), (nm, col, prop) in zip(pos, CREW):
        medallion(ax, x, y, r, col, prop)
        ax.text(x, y - r - 0.115, nm, fontfamily=DISPLAY, fontweight="bold", fontsize=8.6, color=PARCH, ha="center",
                va="center", zorder=7, bbox=dict(boxstyle="round,pad=0.18", fc="#1B1522", ec="none", alpha=0.8))
    checked_page(ax, *page)
    fig.savefig(OUT / name, dpi=dpi, facecolor=NIGHT)
    plt.close(fig)


WRITES = ["sources.py  setup.json  lit/cards", "ledger.json  outline.json  figures/", "paper/*.tex  audit.json",
          "reviews/  report.html  arxiv.tar.gz"]


def pipeline(dpi=200):
    w, h = 10.0, 4.6
    fig, ax = canvas(w, h, dpi, "white")
    phases = [
        ("1", "Understand", [("Discovery", "scout, experimentalist, results analyst, statistician"),
                             ("Literature and venue", "searcher, readers, librarian, venue readers, analyst")],
         ["setup quotes its source file", "verdicts match their p-values", "only papers a search returned"]),
        ("2", "Plan", [("Story", "cartographer, architects, outliner, terminologist"),
                       ("Visuals", "figure planner, plot maker, diagram artist, critic, tables")],
         ["claims carry their evidence", "figures pass lint and a critic", "one name per thing"]),
        ("3", "Write", [("Writing", "writers in parallel, contests, editor, line editors"),
                        ("Checking", "claim auditor, citation auditor, typesetter")],
         ["PaperAnchor at every edit", "flagged lines must change", "citations match the paper"]),
        ("4", "Review", [("Review", "venue reviewers, area chair, reviser"),
                         ("Finish", "compliance, proofreaders, layout inspector")],
         ["kept only if the score holds", "else rolled back", "every stage in git history"]),
    ]
    pw, gap, x = 2.16, 0.3, 0.19
    top = h - 0.22
    for k, (num, title, teams, checks) in enumerate(phases):
        box(ax, x, 1.32, pw, top - 1.32, LAV if k % 2 else PARCH, PARCH_EDGE if k % 2 == 0 else LILAC, lw=1.0, r=0.1)
        ax.add_patch(Circle((x + 0.3, top - 0.3), 0.15, fc=PURPLE, ec="none", zorder=4))
        ax.text(x + 0.3, top - 0.3, num, fontfamily=SERIF, fontsize=10, color="white", ha="center", va="center",
                zorder=5)
        ax.text(x + 0.55, top - 0.3, title, fontfamily=SERIF, fontsize=13, color=INK, va="center")
        for i, (nm, who) in enumerate(teams):
            yy = top - 0.98 - i * 0.86
            box(ax, x + 0.16, yy - 0.36, pw - 0.32, 0.74, "white", PURPLE if k % 2 else PARCH_EDGE, lw=0.9, r=0.06)
            ax.text(x + 0.3, yy + 0.18, nm, fontfamily=SERIF, fontsize=10.5, color=PURPLE_DK, va="center",
                    fontweight="semibold")
            words, line, lines = who.split(), "", []
            for wd in words:
                if len(line) + len(wd) > 30:
                    lines.append(line.strip())
                    line = ""
                line += wd + " "
            lines.append(line.strip())
            for j, ln in enumerate(lines[:2]):
                ax.text(x + 0.3, yy - 0.06 - j * 0.19, ln, fontfamily=SERIF, fontsize=8.2, color=MUTED, va="center")
        ax.text(x + 0.18, 1.5, WRITES[k], fontfamily=MONO, fontsize=6.4, color=MUTED, va="center")
        if k < len(phases) - 1:
            arrow(ax, (x + pw + 0.04, 2.9), (x + pw + gap - 0.04, 2.9))
        box(ax, x, 0.16, pw, 1.0, "#FBF6EA", BRASS_DK, lw=0.9, r=0.08)
        ax.text(x + 0.16, 0.98, "checked in code", fontfamily=SERIF, fontsize=8.4, color=BRASS_DK, va="center",
                style="italic")
        for i, c in enumerate(checks):
            ax.text(x + 0.16, 0.72 - i * 0.22, "✓", fontfamily="DejaVu Sans", fontsize=9, color=TEAL, va="center",
                    fontweight="semibold")
            ax.text(x + 0.36, 0.72 - i * 0.22, c, fontfamily=SERIF, fontsize=8.3, color=INK, va="center")
        x += pw + gap
    fig.savefig(OUT / "pipeline.png", dpi=dpi, facecolor="white")
    plt.close(fig)


def social():
    """The link preview, 1280 x 640: a large wordmark, the tagline, three facts and the crew, readable as a thumbnail."""
    w, h = 6.4, 3.2
    fig, ax = canvas(w, h, 200, NIGHT)
    backdrop(ax, w, h, [(5.2, 2.6, 2.2, BRASS_DK, 0.34), (0.3, 0.1, 2.0, PURPLE, 0.6), (3.2, 0.5, 2.6, P4, 0.3)],
             nstars=60)
    frame(ax, w, h)
    wordmark(ax, 0.5, 2.42, 47, 0.78)
    ax.text(0.52, 1.76, "A multi-agent crew of AI scientists that", fontfamily=SERIF, fontsize=15.5, color=BRASS_HI,
            va="center", style="italic", zorder=6)
    ax.text(0.52, 1.43, "writes, checks, and polishes your paper.", fontfamily=SERIF, fontsize=15.5, color=BRASS_HI,
            va="center", style="italic", zorder=6)
    x = 0.52
    for s in ("30 agents, nine teams", "Numbers recompute", "Citations checked"):
        t = ax.text(x + 0.26, 1.06, s, fontfamily=SERIF, fontsize=10.2, color=PARCH, va="center", zorder=6)
        ww = t.get_window_extent(fig.canvas.get_renderer()).width / 200 + 0.4
        ax.add_patch(FancyBboxPatch((x, 0.93), ww, 0.27, boxstyle="round,pad=0,rounding_size=0.135", fc=NIGHT,
                                    ec=BRASS_DK, lw=0.9, zorder=5))
        diamond(ax, x + 0.15, 1.065, 0.035, BRASS_HI, z=6)
        x += ww + 0.1
    xs = [0.74 + i * 0.573 for i in range(9)]
    y, r = 0.52, 0.2
    ax.plot([xs[0], w - 0.5], [y, y], color=BRASS, lw=1.1, zorder=3)
    ax.plot([xs[0], w - 0.5], [y, y], color=BRASS_HI, lw=4.5, zorder=2, alpha=0.10)
    for xx, (nm, col, prop) in zip(xs, CREW):
        medallion(ax, xx, y, r, col, prop)
    seal(ax, w - 0.5, y, 0.17)
    fig.savefig(OUT / "social_preview.png", dpi=200, facecolor=NIGHT)
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    banner()
    pipeline()
    social()
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("*.png"))))
