"""The README and website animation, assets/crew.gif: a terminal runs `scientistcrew run` while a map of the nine teams
lights up in step with the log. Work travels between teams as packets and every hand-off passes a check. One number,
84.8%, fails its check, springs back to the writer, is corrected to 81.8% and passes. The run ends with the checked paper.

The log lines use the formats of a real run log (.scientistcrew/run.log) and PaperAnchor's real failure message; the
session counts and timings are those of the example run in examples/demo-output. The failing number is an illustration.

Run: python tools/make_demo_gif.py [OUT.gif]      (needs Pillow and numpy; fonts are in tools/fonts)
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets" / "crew.gif"
SUMMARY = json.loads((ROOT / "examples" / "demo-output" / "run_summary.json").read_text())

W, H, S = 900, 506, 2                  # final size in pixels; S is the supersampling factor
FPS, SPEED = 25, 1.28                  # the storyboard below is written in seconds and played at this speed
COLORS = 64

NIGHT, TERM, TITLE, NIGHT3, RULE = "#17121F", "#0F0B16", "#231B30", "#2B2139", "#3A3048"
PARCH, EDGE, MIST, DIM, LILAC = "#F4EDE0", "#CDBB93", "#A79FB4", "#7D748E", "#C3B6DD"
BRASS, BRASS_HI, BRASS_DK = "#D2AE62", "#EBCB86", "#9A7A36"
OX, OXL, PURPLE = "#B32B40", "#F0A3A9", "#4E2A84"
P1, P2, P3, P4 = "#A08CCB", "#7C5FB0", "#5A3592", "#3B1D6B"
INK, SKIN = "#2B2F36", "#FBF4EA"
TXT = {P1: "#C3B6DD", P2: "#AE98DC", P3: "#9A80D2", P4: "#8A6FC6"}     # the ramp, lightened for text on night


def font(name, px):
    return ImageFont.truetype(str(HERE / "fonts" / name), int(round(px * S)))


MONO = font("DejaVuSansMono.ttf", 11.2)
LABEL = font("SourceSerif4-SemiBold.ttf", 11.5)
SMALL = font("CormorantGaramond-Bold.ttf", 12.5)
CHIP = font("DejaVuSansMono.ttf", 11)
FACT = font("SourceSerif4-SemiBold.ttf", 12.5)
TITLEF = font("DejaVuSansMono.ttf", 10.5)


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, t):
    a, b = (rgb(a) if isinstance(a, str) else a), (rgb(b) if isinstance(b, str) else b)
    t = max(0.0, min(1.0, t))
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def out_back(t, k=1.9):
    t = max(0.0, min(1.0, t)) - 1
    return 1 + (k + 1) * t ** 3 + k * t ** 2


def ramp(t, t0, dur):
    return max(0.0, min(1.0, (t - t0) / dur))


def sc(*v):
    return [x * S for x in v]


# ---- the crew map ---------------------------------------------------------------------------------------------------
TEAMS = [("Discovery", P1, (648, 96)), ("Literature", P1, (750, 96)), ("Venue study", P1, (852, 96)),
         ("Story", P2, (790, 186)), ("Visuals", P2, (660, 186)),
         ("Writing", P3, (612, 276)), ("Checking", P3, (762, 276)),
         ("Review", P4, (826, 366)), ("Finish", P4, (700, 366))]
PHASES = [("I", "Understand", (546, 46), "l"), ("II", "Plan", (546, 186), "l"), ("III", "Write", (884, 276), "r"),
          ("IV", "Review", (546, 366), "l")]
R = 19                                                    # node radius
PAGE = (566, 418, 44, 58)                                 # the finished page: x, y, w, h
BEND = [-13, -13, 34, 13, -26, -15, 30, 13, -24]          # how far each hand-off path bows to one side
ENDS = [TEAMS[i][2] for i in range(9)] + [(PAGE[0] + PAGE[2] + 2, PAGE[1] + 18)]


def bez(i, t):
    """A point on hand-off path i (from team i to team i + 1, or to the page), t in 0..1."""
    (x0, y0), (x1, y1) = ENDS[i], ENDS[i + 1]
    mx, my, d = (x0 + x1) / 2, (y0 + y1) / 2, math.hypot(x1 - x0, y1 - y0)
    cx, cy = mx - (y1 - y0) / d * BEND[i], my + (x1 - x0) / d * BEND[i]
    u = 1 - t
    return u * u * x0 + 2 * u * t * cx + t * t * x1, u * u * y0 + 2 * u * t * cy + t * t * y1


def polyline(d, i, t0, t1, color, width):
    n = max(2, int(40 * (t1 - t0)) + 2)
    pts = [bez(i, t0 + (t1 - t0) * k / (n - 1)) for k in range(n)]
    d.line([(x * S, y * S) for x, y in pts], fill=color, width=int(width * S), joint="curve")


def diamond(d, x, y, r, fill, outline=None, width=1.2):
    d.polygon([(x * S, (y - r) * S), ((x + r) * S, y * S), (x * S, (y + r) * S), ((x - r) * S, y * S)], fill=fill,
              outline=outline, width=int(width * S))


def disc(d, x, y, r, fill=None, outline=None, width=1.0):
    d.ellipse(sc(x - r, y - r, x + r, y + r), fill=fill, outline=outline, width=int(round(width * S)))


def node(d, i, a, pulse):
    """Team i as a medallion with its character; a in 0..1 is how lit it is, pulse in 0..1 breathes while it works."""
    name, col, (x, y) = TEAMS[i]
    glow = mix(col, P2, 0.45)                              # the dark end of the ramp still has to glow on night
    for k, (dr, s) in enumerate(((13, 0.10), (8.5, 0.2), (4.5, 0.36))):
        rr = R + dr * (0.55 + 0.45 * pulse)
        if a > 0.02:
            disc(d, x, y, rr, fill=mix(NIGHT, glow, s * a * (0.7 + 0.3 * pulse)))
    disc(d, x, y, R, fill=mix(NIGHT3, PARCH, a), outline=mix(RULE, BRASS, a), width=1.6)
    body, skin, ink = mix(mix(NIGHT3, col, 0.45), col, a), mix("#4B405C", SKIN, a), mix("#221A2E", INK, a)
    d.rounded_rectangle(sc(x - 10, y + 1, x + 10, y + 14.5), radius=5.5 * S, fill=body)
    disc(d, x, y - 4.5, 7.2, fill=skin, outline=ink, width=0.9)
    for dx in (-2.5, 2.5):
        disc(d, x + dx, y - 5.2, 0.9, fill=ink)
    d.arc(sc(x - 3.2, y - 6.4, x + 3.2, y - 0.6), 25, 155, fill=ink, width=int(0.9 * S))
    w = d.textlength(name, font=LABEL)
    d.text((x * S - w / 2, (y + R + 4) * S), name, font=LABEL, fill=mix(DIM, PARCH, a))


def seal(d, x, y, r, a=1.0):
    pts = []
    for k in range(28):
        rr = r if k % 2 == 0 else r * 0.86
        pts.append(((x + rr * math.cos(math.pi * k / 14)) * S, (y + rr * math.sin(math.pi * k / 14)) * S))
    d.polygon(pts, fill=mix(NIGHT, PURPLE, a), outline=mix(NIGHT, BRASS_HI, a), width=int(1.2 * S))
    d.line([((x - 0.42 * r) * S, (y + 0.02 * r) * S), ((x - 0.08 * r) * S, (y + 0.32 * r) * S),
            ((x + 0.46 * r) * S, (y - 0.34 * r) * S)], fill=mix(NIGHT, BRASS_HI, a), width=int(max(1, 0.2 * r) * S),
           joint="curve")


def tick(d, x, y, r, color):
    d.line([((x - r) * S, y * S), ((x - 0.25 * r) * S, (y + 0.7 * r) * S), ((x + r) * S, (y - 0.8 * r) * S)],
           fill=color, width=int(1.8 * S), joint="curve")


# ---- the storyboard -------------------------------------------------------------------------------------------------
PROMPT, CMD = "~/my-research-repo $ ", "scientistcrew run"
TYPE0, TYPE_DT = 0.45, 0.055
FLY = 0.46                                                # seconds a packet takes along one hand-off

# (time, log lines, action): "on i" lights team i, "send i" sends a packet along path i, others are named below
SCRIPT = [
    (1.60, ["", "== scout (after the start)", "[scout      ] start scout (scout, sonnet)"], "on 0"),
    (2.10, ["[scout      ] done scout: 16 turns, 94 s, 14,560 output tokens", "[scout      ] scout done"], "send 0"),
    (2.62, ["", "== search (after scout)", "[search     ] start search (searcher, sonnet)",
            "[venueread  ] start venue-01 (venue_reader, sonnet)"], None),
    (3.05, ["[search     ] done search: 98 turns, 686 s, 13,401 output tokens"], "send 1"),
    (3.55, ["[venueread  ] done venue-01: 8 turns, 36 s, 4,630 output tokens"], "send 2"),
    (4.07, ["", "== ledger (after stats, experiments)",
            "[ledger     ] start ledger (cartographer, sonnet)"], None),
    (4.50, ["[ledger     ] done ledger: 31 turns, 416 s, 67,577 output tokens"], "send 3"),
    (5.02, ["[tables     ] start table-drops (tablesetter, sonnet)"], None),
    (5.42, ["[tables     ] done table-drops: 41 turns, 173 s, 25,614 output tokens"], "send 4"),
    (5.94, ["", "== draft (after notation, library, critique, tables)",
            "[draft      ] start write-05_drops (writer, sonnet)"], None),
    (6.40, ["[draft      ] done write-05_drops: 27 turns, 108 s, 16,511 output tokens"], "try"),
    (6.72, ["[draft      ] check: recipe gives 81.84, which does not round to 84.8 at the printed precision",
            "[draft      ] asking the agents to fix 1 problem(s)"], "fail"),
    (7.30, ["[draft      ] start write-05_drops (writer, sonnet)"], "roll"),
    (8.15, ["[draft      ] draft done"], "send 5"),
    (8.67, ["", "== citecheck (after edit)", "[citecheck  ] start citecheck (cite_auditor, sonnet)"], None),
    (9.05, ["[citecheck  ] done citecheck: 37 turns, 118 s, 18,674 output tokens"], "send 6"),
    (9.57, ["[review0    ] start review-clarity (reviewer, sonnet)"], None),
    (9.95, ["[review0    ] done review-clarity: 43 turns, 244 s, 36,094 output tokens"], "send 7"),
    (10.47, ["[inspect    ] start inspect (layout_inspector, sonnet)"], None),
    (10.85, ["[inspect    ] done inspect: 29 turns, 172 s, 24,278 output tokens", "[package    ] package done"],
     "send 8"),
    (11.40, ["", "all stages done. Paper: paper/main.pdf; report: .scientistcrew/report.html (and report.md)"],
     "paper"),
]
T_PAPER = 11.40
T_SEAL = T_PAPER + 0.55
FACTS = [(f"{SUMMARY['tagged']} numbers recompute", T_SEAL + 0.35),
         (f"{SUMMARY['citations']} citations fetched", T_SEAL + 0.6),
         (f"{SUMMARY['sessions']} agent sessions", T_SEAL + 0.85)]
T_RESET = T_SEAL + 2.6                                    # everything eases back to the first frame for the loop
T_END = T_RESET + 0.5

STAGE_TEAM = {"scout": 0, "search": 1, "venueread": 2, "ledger": 3, "tables": 4, "draft": 5, "citecheck": 6,
              "review0": 7, "inspect": 8, "package": 8}
ON, SEND = {}, {}                                         # team -> time it lights; path -> time its packet leaves
T_TRY = T_FAIL = T_ROLL = None
for t, _, act in SCRIPT:
    if not act:
        continue
    if act.startswith("on"):
        ON[int(act.split()[1])] = t
    elif act.startswith("send"):
        i = int(act.split()[1])
        SEND[i] = t
        if i + 1 < 9:
            ON[i + 1] = t + FLY * 0.92
    elif act == "try":
        T_TRY = t
    elif act == "fail":
        T_FAIL = t
    elif act == "roll":
        T_ROLL = t
WORKING = {}                                              # team -> (from, to): when its character breathes
for i in range(9):
    WORKING[i] = (ON[i], SEND[i] + 0.1)

# ---- the terminal ---------------------------------------------------------------------------------------------------
TX, TY, TW, TH, BAR = 16, 18, 506, 470, 26
PAD, LH = 13, 16.2
COLS = int((TW - 2 * PAD) * S // MONO.getlength("M"))
ROWS = int((TH - BAR - 2 * PAD + 4) // LH)


def wrap(line):
    """Wrap a log line at the terminal width, as a terminal would (at a space when there is one)."""
    out = []
    while len(line) > COLS:
        k = line.rfind(" ", 0, COLS + 1)
        k = k if k > COLS * 0.6 else COLS
        out.append(line[:k])
        line = line[k:].lstrip()
    return out + [line]


def spans(line, cont_of=None):
    """Color a log line: the stage tag in its team's color, then the message by its kind."""
    src = cont_of or line
    if src.startswith("=="):
        return [(line, DIM)]
    if src.startswith("all stages done"):
        return [(line, BRASS_HI)]
    if not src.startswith("["):
        return [(line, PARCH)]
    stage = src[1:12].strip()
    msg = src[14:]
    col = TXT[TEAMS[STAGE_TEAM[stage]][1]]
    kind = (OXL if msg.startswith("check:") else BRASS if msg.startswith("asking") else
            MIST if msg.startswith("start") else BRASS_HI if msg.endswith(" done") else PARCH)
    if cont_of:
        return [(line, kind)]
    return [(line[:13], col), (line[13:], kind)]


TERMLINES = []                                            # (time, text, spans)
for t, lines, _ in SCRIPT:
    for ln in lines:
        parts = wrap(ln)
        for k, p in enumerate(parts):
            TERMLINES.append((t, spans(p, ln if k else None)))


def base_layer():
    """Everything that never changes: the terminal window, the phase names, the dim paths."""
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(sc(TX - 1, TY - 1, TX + TW + 1, TY + TH + 1), radius=11 * S, fill=rgb(TERM), outline=rgb(RULE),
                        width=int(1.4 * S))
    d.rounded_rectangle(sc(TX, TY, TX + TW, TY + BAR + 10), radius=10 * S, fill=rgb(TITLE))
    d.rectangle(sc(TX, TY + BAR, TX + TW, TY + BAR + 12), fill=rgb(TERM))
    d.line(sc(TX, TY + BAR, TX + TW, TY + BAR), fill=rgb(RULE), width=S)
    for k, c in enumerate(("#B5626C", BRASS, "#7E9C86")):
        disc(d, TX + 18 + 17 * k, TY + BAR / 2, 5, fill=rgb(c))
    title = "scientistcrew  ·  my-research-repo"
    d.text(((TX + TW / 2) * S - d.textlength(title, font=TITLEF) / 2, (TY + 6.5) * S), title, font=TITLEF, fill=rgb(MIST))
    for num, name, (x, y), side in PHASES:                # "II  PLAN": a brass numeral, then the name letterspaced
        gap, track = 7 * S, 1.5 * S
        wn = d.textlength(num, font=SMALL)
        wl = sum(d.textlength(ch, font=SMALL) + track for ch in name.upper()) - track
        xx = x * S if side == "l" else x * S - (wn + gap + wl)
        d.text((xx, (y - 8) * S), num, font=SMALL, fill=rgb(BRASS_HI))
        xx += wn + gap
        for ch in name.upper():
            d.text((xx, (y - 8) * S), ch, font=SMALL, fill=rgb(BRASS))
            xx += d.textlength(ch, font=SMALL) + track
    for i in range(9):
        polyline(d, i, 0, 1, rgb(RULE), 1.5)
    return im


MOTES = [(np.random.default_rng(11).uniform(0, 1, (22, 4)))][0]


def motes(d, t):
    """Slow brass dust that drifts up and loops exactly with the animation."""
    u = t / T_END
    for k, (a, b, c, e) in enumerate(MOTES):
        x = 536 + a * 356 + 5 * math.sin(2 * math.pi * (u + c))
        y = (b * H - u * H * (1 + k % 2)) % H
        s = 0.35 + 0.3 * math.sin(2 * math.pi * (2 * u + e))
        disc(d, x, y, 0.7 + 0.7 * c, fill=mix(NIGHT, BRASS_HI, s))


def frame(t, base):
    live = 1 - ease(ramp(t, T_RESET, 0.4))                # 1 during the run, 0 once the loop has reset
    im = Image.new("RGB", (W * S, H * S), rgb(NIGHT))
    d = ImageDraw.Draw(im)
    motes(d, t)
    im.paste(base, (0, 0), base)
    # ---- terminal text
    typed = int(max(0, min(len(CMD), (t - TYPE0) / TYPE_DT)))
    lines = [[(PROMPT[:-2], LILAC), ("$ ", BRASS), (CMD[:typed], PARCH)]]
    if t < T_RESET + 0.12:
        lines += [sp for tt, sp in TERMLINES if tt <= t]
    else:
        lines = [[(PROMPT[:-2], LILAC), ("$ ", BRASS)]]
    busy = t < T_RESET + 0.12 and typed == len(CMD) and t > TYPE0 + len(CMD) * TYPE_DT + 0.15
    done = t >= T_PAPER
    if done and t < T_RESET + 0.12:
        lines.append([(PROMPT[:-2], LILAC), ("$ ", BRASS)])
    elif busy:
        lines.append([])
    lines = lines[-ROWS:]
    for k, sp in enumerate(lines):
        x, y = (TX + PAD) * S, (TY + BAR + PAD - 3 + k * LH) * S
        for text, col in sp:
            d.text((x, y), text, font=MONO, fill=rgb(col))
            x += d.textlength(text, font=MONO)
        if k == len(lines) - 1 and (not busy or done or int(t * 2.5) % 2 == 0 or t - max(
                [tt for tt, _ in TERMLINES if tt <= t] or [0]) < 0.3):
            d.rectangle([x + S, y + 1.5 * S, x + 7.4 * S, y + 14.5 * S], fill=rgb(PARCH if not busy or done else MIST))
    # ---- paths that work has already passed
    for i, t0 in SEND.items():
        p = ease(ramp(t, t0, FLY))
        if p > 0:
            polyline(d, i, 0, p, mix(RULE, BRASS_DK, live), 1.8)
    if T_TRY <= t < SEND[5]:
        p = 0.5 * ease(ramp(t, T_TRY, T_FAIL - T_TRY)) if t < T_FAIL else 0.5 * (1 - out_back(ramp(t, T_FAIL + 0.12, 0.42)))
        if p > 0.01:
            polyline(d, 5, 0, p, rgb(BRASS_DK), 1.8)
    # ---- the check on every hand-off
    for i in range(9):
        x, y = bez(i, 0.5)
        t_hit = SEND[i] + FLY * 0.5
        passed = ease(ramp(t, t_hit - 0.04, 0.12)) * live
        fill, edge, r = mix(NIGHT, BRASS_HI, passed), mix(RULE, BRASS, passed), 5.2
        if i == 5 and T_FAIL <= t < t_hit:                # the failed check: an oxblood flash that settles back
            f = 1 - ease(ramp(t, T_FAIL + 0.5, 0.5))
            fill, edge = mix(NIGHT, OX, f), mix(RULE, OXL, f)
            x += 2.2 * math.sin((t - T_FAIL) * 60) * max(0, 1 - (t - T_FAIL) / 0.35)
            q = ramp(t, T_FAIL, 0.5)
            if 0 < q < 1:
                disc(d, x, y, 6 + 15 * ease(q), outline=mix(OX, NIGHT, q), width=2.2 * (1 - q) + 0.6)
        q = ramp(t, t_hit, 0.45)
        if 0 < q < 1:                                     # a brass ring when work passes its check
            disc(d, x, y, 6 + 13 * ease(q), outline=mix(BRASS_HI, NIGHT, q), width=2.0 * (1 - q) + 0.6)
        diamond(d, x, y, r + 1.6 * math.sin(math.pi * ramp(t, t_hit, 0.3)), fill, edge)
        if passed > 0.5:
            tick(d, x, y, 2.3, rgb(NIGHT))
    # ---- packets, each with a fading trail
    def packet(i, p, col=BRASS_HI):
        for k in range(7, -1, -1):
            pp = p - 0.035 * k
            if pp < 0:
                continue
            x, y = bez(i, pp)
            disc(d, x, y, 3.6 - 0.36 * k, fill=mix(col, NIGHT, k / 8))
        return bez(i, p)
    chip = None
    for i, t0 in SEND.items():
        if t0 <= t < t0 + FLY:
            xy = packet(i, ease((t - t0) / FLY))
            if i == 5:
                chip = (xy, "81.8%", BRASS_HI)
    if T_TRY <= t < SEND[5]:
        if t < T_FAIL:
            xy, val, col = packet(5, 0.5 * ease(ramp(t, T_TRY, T_FAIL - T_TRY)) * 0.93), 84.8, PARCH
        else:
            back = out_back(ramp(t, T_FAIL + 0.12, 0.42))
            xy = packet(5, max(0.0, 0.465 * (1 - back)), OXL if t < T_ROLL else BRASS_HI)
            val = 84.8 - 3.0 * ease(ramp(t, T_ROLL + 0.05, 0.6))
            col = OXL if t < T_ROLL + 0.65 else BRASS_HI
            k = ease(ramp(t, T_FAIL + 0.4, 0.3))          # the number comes to rest beside the writer
            xy = (xy[0] + (ENDS[5][0] - 50 - xy[0]) * k, xy[1] + (ENDS[5][1] + 18 - xy[1]) * k)
        chip = ((xy[0] + 16 * (1 - ease(ramp(t, T_FAIL + 0.4, 0.3))), xy[1]), f"{val:.1f}%", col)
    # ---- the nine teams
    for i in range(9):
        a = ease(ramp(t, ON[i], 0.4)) * live
        w0, w1 = WORKING[i]
        pulse = 0.5 + 0.5 * math.sin((t - w0) * 7) if w0 <= t <= w1 else 0.5
        if i == 5 and T_FAIL <= t <= SEND[5]:
            pulse = 0.5 + 0.5 * math.sin((t - T_FAIL) * 7)
        node(d, i, a, pulse)
    if chip:                                              # the number the packet carries, on a small plate
        (x, y), s, col = chip
        w = d.textlength(s, font=CHIP) / S
        d.rounded_rectangle(sc(x - w / 2 - 6, y - 27, x + w / 2 + 6, y - 9), radius=4 * S, fill=rgb(TERM),
                            outline=rgb(col), width=int(1.3 * S))
        d.text(((x - w / 2) * S, (y - 24.6) * S), s, font=CHIP, fill=rgb(col))
    # ---- the paper, its seal and what the run counted
    px, py, pw, ph = PAGE
    a = ease(ramp(t, T_PAPER - 0.1, 0.45)) * live
    d.rectangle(sc(px, py, px + pw, py + ph), fill=mix(NIGHT, PARCH, a), outline=mix(RULE, EDGE, a), width=int(1.2 * S))
    if a < 0.05:
        w = d.textlength("paper", font=SMALL) / S
        d.text(((px + pw / 2 - w / 2) * S, (py + ph / 2 - 8) * S), "paper", font=SMALL, fill=rgb(DIM))
    for k in range(8):
        q = ease(ramp(t, T_PAPER + 0.05 * k, 0.3)) * live
        if q > 0:
            full = (pw - 12) * (0.55 if k == 0 else (1, 0.92, 0.7, 1, 0.85, 0.95, 0.6)[k - 1])
            yy = py + 8 + k * 5.6
            d.line(sc(px + 6, yy, px + 6 + full * q, yy), fill=mix(PARCH, INK if k == 0 else "#B9A98A", a),
                   width=int((2.2 if k == 0 else 1.6) * S))
    q = ramp(t, T_SEAL, 0.3)
    if q > 0 and live > 0.02:
        sx, sy = px + pw - 3, py + ph - 5
        seal(d, sx, sy, 11 * (2.2 - 1.2 * out_back(q, 2.4)), min(1.0, q * 2.5) * live)
        qq = ramp(t, T_SEAL + 0.22, 0.5)
        if 0 < qq < 1:
            disc(d, sx, sy, 12 + 16 * ease(qq), outline=mix(BRASS_HI, NIGHT, qq), width=2.0 * (1 - qq) + 0.6)
    for k, (text, t0) in enumerate(FACTS):
        q = ease(ramp(t, t0, 0.3)) * live
        if q > 0:
            x, y = px + pw + 22 + 8 * (1 - q), py + 3 + k * 19.5
            tick(d, x, y + 8, 4.2, mix(NIGHT, BRASS_HI, q))
            d.text(((x + 10) * S, y * S), text, font=FACT, fill=mix(NIGHT, PARCH, q))
    return im.resize((W, H), Image.LANCZOS)


def encode(frames, out):
    """One shared palette; each frame stores only the pixels that changed, which keeps a 25 fps GIF small."""
    step = max(1, len(frames) // 12)
    keys = frames[::step][:12]
    sheet = Image.new("RGB", (W * 4, H * 3))
    for k, f in enumerate(keys):
        sheet.paste(f, ((k % 4) * W, (k // 4) * H))
    ref = sheet.quantize(colors=COLORS - 1, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = ref.getpalette()[:(COLORS - 1) * 3] + [255, 0, 255]
    trans = COLORS - 1
    idx = [np.asarray(f.quantize(palette=ref, dither=Image.Dither.NONE)) for f in frames]
    out_frames = []
    for k, a in enumerate(idx):
        b = a.copy()
        if k:
            b[a == idx[k - 1]] = trans
        im = Image.fromarray(b, "P")
        im.putpalette(pal)
        out_frames.append(im)
    out.parent.mkdir(parents=True, exist_ok=True)
    out_frames[0].save(out, save_all=True, append_images=out_frames[1:], duration=int(1000 / FPS), loop=0,
                       transparency=trans, disposal=1, optimize=False)


def main():
    base = base_layer()
    n = int(round(T_END / SPEED * FPS))
    frames = [frame(k / n * T_END, base) for k in range(n)]
    encode(frames, OUT)
    print(f"{OUT}: {OUT.stat().st_size // 1024} KB, {W}x{H}, {n} frames, {n / FPS:.1f} s at {FPS} fps")
    return frames


if __name__ == "__main__":
    main()
