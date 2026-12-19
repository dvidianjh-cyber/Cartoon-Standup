"""Draw the locations for ep04 and ep05 ("Why I'm Not Afraid of AI", parts 1 and 2) in the
faceted low-poly style, portrait (720x1280). Same rules as art/make_rooms.py: James's eyes sit
at about y 520 with his head across x 225-495 and his shoulders filling the bottom, so the
detail is at the sides and top.

Usage: python3 art/make_ai.py   (from the series repo's top folder)

  show/backdrops/ministry/         grey government office: filing cabinets, pneumatic tubes, strip
                                   lights, the clerk's frosted window and NOW SERVING sign (static)
  show/backdrops/ministry_night/   the same office after hours, one strip light left on (static)
  show/backdrops/study/            sci-fi paperbacks either side, model rocket, globe lamp; the top
                                   band is left plain for the timeline strip (static)
  show/backdrops/control_room/     dark room, a wall of dim surveillance screens, a fine grid (static)
  show/backdrops/meadow/           rolling green hills, wildflowers, a big blue sky (static)
  show/sets/counter/               the ministry counter across the bottom of the frame (front)
  show/sets/form_stack/            a tall stack of FORM 27B/6 on the counter (front); slides in
  show/sets/ministry_door_l/_r/    ministry_night cut down the middle: two halves of the back wall
                                   (back). Put them over the meadow at x 180 and 540, y 1280, and
                                   `move:` them apart to step out into the sunlight
  show/sets/timeline/              a long strip of years and icons (back), 300 px per entry; slide
                                   it with `move:` so entry i sits mid-frame at x = 2610 - 300 i
  show/sets/red_triangle/          Samaritan: a glowing red triangle (back)
  show/sets/yellow_square/         The Machine: a quiet yellow square of corner brackets (back)
"""
import json
import math
from pathlib import Path

from lowpoly import faceted, gem, mix, poly, rect, seeded, shade, svg, text

SHOW = Path(__file__).resolve().parent.parent / "show"
W, H = 720, 1280


def write(kind, name, files):
    d = SHOW / kind / name
    d.mkdir(parents=True, exist_ok=True)
    for fn, content in files.items():
        (d / fn).write_text(content, encoding="utf-8")


def line(x0, y0, x1, y1, col, w, extra=""):
    return f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{col}" stroke-width="{w}"{extra}/>'


def tube(pts, w, col):
    """A pneumatic tube along a polyline: a dark pipe with a light stripe along its top."""
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return [f'<path d="{d}" fill="none" stroke="{shade(col, -0.35)}" stroke-width="{w + 6}" stroke-linejoin="round"/>',
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>',
            f'<path d="{d}" fill="none" stroke="{shade(col, 0.35)}" stroke-width="{w * 0.22:.1f}" stroke-linejoin="round" transform="translate(0 {-w * 0.22:.1f})"/>']


# ------------------------------------------------------------------ ministry
def ministry_body(night=False):
    """The office behind the counter. night: lights off but one, everything a shade darker."""
    rnd = seeded(41)
    dim = -0.45 if night else 0.0

    def d(c):
        return shade(c, dim) if dim else c
    b = faceted(0, 0, W, H, 8, 14, rnd, lambda cx, cy: d(shade(mix("#b9bfae", "#8f9686", cy / H), rnd.uniform(-0.04, 0.04))))
    # ceiling and strip lights
    b.append(rect(0, 0, W, 120, d("#7d8476")))
    b += faceted(0, 0, W, 120, 6, 2, rnd, lambda cx, cy: d(shade("#858c7e", rnd.uniform(-0.05, 0.05))))
    for i, x0 in enumerate((40, 290, 540)):
        on = (not night) or i == 1
        b.append(rect(x0, 34, 160, 26, "#5b6058"))
        if on:
            lit = "#f4f8e6" if i != 2 else "#cfd6bf"   # the right-hand tube is on its way out
            b.append(rect(x0 + 6, 40, 148, 14, lit))
            b.append(poly([(x0 - 30, 60), (x0 + 190, 60), (x0 + 260, 300), (x0 - 100, 300)], "#fbffe8", ' opacity="0.10"'))
        else:
            b.append(rect(x0 + 6, 40, 148, 14, "#6d7268"))
    # pneumatic tubes snaking across the top and down the right-hand wall
    brass = d("#b98d3e")
    b += tube([(-20, 150), (180, 150), (230, 190), (520, 190), (560, 150), (740, 150)], 26, d("#8d9e9a"))
    b += tube([(-20, 236), (110, 236), (140, 210), (300, 210)], 18, d("#9aa7a2"))
    b += tube([(660, 120), (660, 380), (690, 410), (740, 410)], 22, d("#8d9e9a"))
    for x, y in ((180, 150), (520, 190), (660, 300), (300, 210)):
        b += gem(x, y, 20, [brass, shade(brass, -0.2), shade(brass, 0.15)], n=8)
    # a capsule shooting through the top tube
    b.append(poly([(392, 180), (440, 180), (446, 190), (440, 200), (392, 200)], d("#c9a24f")))
    # sign above his head
    b.append(rect(210, 262, 300, 56, d("#1f3b5c")))
    b.append(text(360, 288, "YOUR QUERY IS IMPORTANT", 20, d("#f1f1e6")))
    b.append(text(360, 310, "TO US", 18, d("#f1f1e6")))
    # filing cabinets down the left wall
    for i, (x0, top) in enumerate(((0, 420), (110, 470))):
        c = d(["#6b7a72", "#76857c"][i])
        b.append(rect(x0, top, 110, H - top, c))
        b.append(rect(x0, top, 18, H - top, shade(c, -0.15)))
        for k in range(5):
            y = top + 14 + k * 150
            b.append(rect(x0 + 24, y, 76, 132, shade(c, 0.08)))
            b.append(rect(x0 + 48, y + 20, 30, 10, d("#c2c7c0")))
            b.append(rect(x0 + 44, y + 40, 36, 16, d("#ece6d2")))
        # paper spilling out of one drawer
        if i == 0:
            for k in range(4):
                b.append(poly([(x0 + 30 + k * 12, top + 300), (x0 + 70 + k * 12, top + 296), (x0 + 74 + k * 10, top + 330 + k * 6), (x0 + 26 + k * 12, top + 334)], d("#f4efdc")))
    # stacks of files on top of the cabinets
    for x0, top, n in ((8, 420, 6), (120, 470, 4)):
        for k in range(n):
            y = top - 14 * (k + 1)
            b.append(poly([(x0 + rnd.uniform(-4, 4), y), (x0 + 92 + rnd.uniform(-4, 4), y), (x0 + 94, y + 14), (x0 - 2, y + 14)],
                          d(rnd.choice(["#e8dcb5", "#d8c48f", "#f1e8cc", "#c7b27a"]))))
    # the clerk's window on the right: frosted glass, a slot, NOW SERVING
    wx0, wy0, wx1, wy1 = 500, 470, 720, 900
    b.append(rect(wx0 - 16, wy0 - 16, wx1 - wx0 + 32, wy1 - wy0 + 32, d("#55605a")))
    b += faceted(wx0, wy0, wx1, wy1, 3, 5, rnd, lambda cx, cy: d(shade(mix("#d4e0dc", "#aebdb8", (cy - wy0) / (wy1 - wy0)), rnd.uniform(-0.03, 0.04))))
    # the clerk: a blurred shape behind the glass
    b.append(f'<ellipse cx="612" cy="610" rx="46" ry="56" fill="{d("#8e9c97")}" opacity="0.7"/>')
    b.append(poly([(540, 900), (556, 700), (668, 700), (690, 900)], d("#8a9893"), ' opacity="0.7"'))
    b.append(rect(wx0, 840, wx1 - wx0, 60, d("#6d7a74")))
    b.append(rect(560, 856, 110, 14, d("#2d3430")))
    b.append(rect(530, 380, 170, 66, d("#1b1b1b")))
    b.append(text(615, 402, "NOW SERVING", 15, d("#e7e2cf")))
    b.append(text(615, 438, "0004", 32, "#e8473c" if not night else "#a8362d", family="Courier New, monospace", weight="700"))
    # ticket machine on a pole, left of the window
    b.append(rect(432, 640, 10, 420, d("#4b524c")))
    b.append(rect(408, 560, 58, 90, d("#c0392b")))
    b.append(rect(418, 620, 38, 8, d("#1b1b1b")))
    b.append(text(437, 590, "TAKE A", 11, d("#f6f1e2")))
    b.append(text(437, 604, "TICKET", 11, d("#f6f1e2")))
    if night:   # the dark: a blue cast over everything but the one light's pool
        b.append(rect(0, 0, W, H, "#0d1830", ' opacity="0.25"'))
        b.append(poly([(260, 60), (480, 60), (600, 800), (140, 800)], "#fbffe8", ' opacity="0.06"'))
    return b


def ministry():
    write("backdrops", "ministry", {"backdrop.svg": svg(W, H, ministry_body(), "The ministry: grey government office, filing cabinets left, pneumatic tubes, strip lights, the clerk's frosted window right. Made by art/make_ai.py.")})
    night = ministry_body(night=True)
    write("backdrops", "ministry_night", {"backdrop.svg": svg(W, H, night, "The ministry after hours: one strip light on. Made by art/make_ai.py.")})
    # the doors: the night office cut down the middle, each half its own piece (anchor bottom centre)
    for side, x0 in (("l", 0), ("r", 360)):
        body = [f'<g transform="translate({-x0} 0)">'] + night + ["</g>"]
        edge = 352 if side == "l" else 0
        body.append(rect(edge, 0, 8, H, "#2c322e"))
        write("sets", f"ministry_door_{side}", {
            "piece.svg": svg(360, H, body, f"The ministry's back wall after hours, {'left' if side == 'l' else 'right'} half, for the doors opening onto the meadow. Anchor: bottom centre. Made by art/make_ai.py."),
            "piece.json": json.dumps({"layer": "back"}) + "\n"})
    # the counter across the bottom
    c = [rect(0, 40, W, 200, "#6f6a5c"), rect(0, 40, W, 18, "#8a8474"), rect(0, 58, W, 8, "#55513f"),
         poly([(0, 66), (W, 66), (W, 240), (0, 240)], "#5f5a4c")]
    c.append(poly([(40, 30), (160, 26), (166, 44), (38, 48)], "#efe7cf"))   # a lone leaflet
    c.append(rect(60, 32, 80, 4, "#b9b19a"))
    write("sets", "counter", {"piece.svg": svg(W, 240, c, "The ministry counter's edge across the bottom of the frame. Anchor: bottom centre. Made by art/make_ai.py."),
                              "piece.json": json.dumps({"layer": "front"}) + "\n"})
    # FORM 27B/6: a tall leaning stack, 220 wide, standing on the counter
    rnd = seeded(42)
    f = []
    y = 460
    k = 0
    while y > 10:
        h = rnd.uniform(5, 9)
        lean = (460 - y) * 0.05
        x0 = 10 + rnd.uniform(-5, 5) + lean
        f.append(poly([(x0, y - h), (x0 + 200, y - h + rnd.uniform(-1, 1)), (x0 + 202, y), (x0 - 2, y)],
                      ["#f4efdc", "#e9e2c9", "#f8f4e6", "#efe4c3"][k % 4]))
        f.append(rect(x0, y - 1.5, 200, 1.5, "#c4bc9f"))
        y -= h
        k += 1
    f.append(rect(30, 40, 170, 70, "#f8f4e6"))
    f.append(text(115, 72, "FORM", 22, "#2b2b2b"))
    f.append(text(115, 100, "27B/6", 28, "#c0392b"))
    f.append(rect(30, 40, 170, 70, "none", ' stroke="#2b2b2b" stroke-width="3"'))
    write("sets", "form_stack", {"piece.svg": svg(220, 470, f, "A tall stack of FORM 27B/6 on the counter. Anchor: bottom centre. Made by art/make_ai.py."),
                                 "piece.json": json.dumps({"layer": "front"}) + "\n"})


# ------------------------------------------------------------------ study
BOOK_COLORS = ["#2f3e6e", "#c0392b", "#e9a23b", "#1d6b6b", "#5a3f7a", "#e4dcc5", "#22262c", "#d35400",
               "#3c8de8", "#7b8a3c", "#a83c64", "#f2d16b", "#406b9a", "#8b3a2b"]


def books(x0, y0, x1, y1, rnd):
    """Paperbacks on a shelf, spine out: upright strips of varied heights, a band across each."""
    out = []
    x = x0 + 2
    while x < x1 - 6:
        w = rnd.uniform(12, 22)
        w = min(w, x1 - x - 2)
        c = shade(rnd.choice(BOOK_COLORS), rnd.uniform(-0.12, 0.08))
        top = y0 + rnd.uniform(0, 30)
        out.append(rect(x, top, w, y1 - top, c))
        out.append(rect(x, top, w * 0.3, y1 - top, shade(c, -0.18)))
        out.append(rect(x + 2, top + (y1 - top) * 0.2, w - 4, 6, shade(c, 0.35)))
        x += w + rnd.uniform(0.5, 1.5)
    return out


def study():
    rnd = seeded(43)
    lamp = (600, 640)

    def wall(cx, cy):
        k = max(0.0, 1 - math.hypot(cx - lamp[0], cy - lamp[1]) / 900)
        return shade(mix("#4d3b4f", "#c89a76", k ** 1.4), rnd.uniform(-0.04, 0.04))
    b = faceted(0, 0, W, H, 9, 16, rnd, wall)
    wood, dark = "#7a4e2d", "#3a2618"
    for x0, x1 in ((0, 200), (520, 720)):
        b.append(rect(x0, 330, x1 - x0, H - 330, wood))
        for r in range(7):
            y = 350 + r * 140
            b.append(rect(x0 + 10, y, x1 - x0 - 20, 124, dark))
            if not (x0 == 520 and r == 2):
                b += books(x0 + 12, y + 18, x1 - 12, y + 124, rnd)
            b.append(rect(x0, y + 124, x1 - x0, 16, shade(wood, 0.12)))
        b.append(rect(x0, 330, x1 - x0, 14, shade(wood, 0.2)))
    # globe lamp in the right-hand gap
    b.append(rect(596, 700, 12, 54, "#2b2b2b"))
    b += gem(602, 664, 44, ["#f8e6b0", "#f2d48a", "#fbf0c8", "#eec776"], n=10)
    b.append(f'<circle cx="602" cy="664" r="120" fill="#ffe9a8" opacity="0.10"/>')
    # model rocket on top of the left shelves
    rx, ry = 100, 330
    b.append(poly([(rx - 22, ry - 30), (rx + 22, ry - 30), (rx + 22, ry - 180), (rx, ry - 236), (rx - 22, ry - 180)], "#eeeae0"))
    b.append(poly([(rx - 22, ry - 30), (rx, ry - 30), (rx, ry - 236), (rx - 22, ry - 180)], "#d6d1c4"))
    b.append(poly([(rx - 22, ry - 180), (rx + 22, ry - 180), (rx, ry - 236)], "#c0392b"))
    b.append(poly([(rx - 22, ry - 80), (rx - 50, ry - 10), (rx - 22, ry - 30)], "#c0392b"))
    b.append(poly([(rx + 22, ry - 80), (rx + 50, ry - 10), (rx + 22, ry - 30)], "#a83226"))
    b += gem(rx, ry - 130, 10, ["#3c8de8", "#2f6fb8"], n=8)
    # a stack of hardbacks on top of the right shelves, a tiny robot toy on them
    for k, c in enumerate(("#2f3e6e", "#c0392b", "#1d6b6b")):
        b.append(rect(560 + k * 4, 330 - 22 * (k + 1), 120 - k * 8, 22, c))
    bx, by = 616, 264
    b.append(rect(bx - 14, by - 30, 28, 30, "#9aa3ad"))
    b.append(rect(bx - 10, by - 52, 20, 20, "#b8c0c8"))
    b.append(rect(bx - 6, by - 46, 4, 4, "#3c8de8"))
    b.append(rect(bx + 2, by - 46, 4, 4, "#3c8de8"))
    b.append(line(bx, by - 52, bx, by - 64, "#9aa3ad", 2))
    write("backdrops", "study", {"backdrop.svg": svg(W, H, b, "James's study: sci-fi paperbacks either side, model rocket top left, globe lamp right; top band plain for the timeline strip. Made by art/make_ai.py.")})


# ------------------------------------------------------------------ timeline strip
# (label, title, author or source, icon). The first six are the dated stories, the rest the reading list.
ENTRIES = [
    ("1872", "EREWHON", "Samuel Butler", "book"),
    ("1909", "THE MACHINE STOPS", "E. M. Forster", "cells"),
    ("1965", "DUNE", "Frank Herbert", "dunes"),
    ("1968", "2001: A SPACE ODYSSEY", "Arthur C. Clarke", "lens"),
    ("1984", "THE TERMINATOR", "James Cameron", "plug"),
    ("1999", "THE MATRIX", "The Wachowskis", "cage"),
    ("", "THE CYLONS", "Battlestar Galactica", "visor"),
    ("", "ORAC", "Blake's 7", "box"),
    ("", "THE DROIDS", "Star Wars", "droid"),
    ("", "MARVIN", "Hitchhiker's Guide", "gloom"),
    ("", "BLADE RUNNER", "and Alien", "rain"),
    ("", "NEUROMANCER", "William Gibson", "circuit"),
    ("", "DATA", "Star Trek: TNG", "chip"),
    ("", "HOLLY & KRYTEN", "Red Dwarf", "star"),
    ("", "SKYWARD", "Brandon Sanderson", "wing"),
    ("", "SKIPPY", "Expeditionary Force", "can"),
]
STEP = 300
STRIP_H = 250


def icon(kind, cx, cy):
    """A plain 90 px icon for a story: shapes only, nobody's character design."""
    o = []
    if kind == "book":
        o += [poly([(cx - 46, cy - 30), (cx, cy - 20), (cx, cy + 34), (cx - 46, cy + 24)], "#f4efdc"),
              poly([(cx + 46, cy - 30), (cx, cy - 20), (cx, cy + 34), (cx + 46, cy + 24)], "#e4dcc5")]
        o += gem(cx, cy + 4, 16, ["#8a6a3a", "#a7824a"], n=8)
        o.append(f'<circle cx="{cx}" cy="{cy + 4}" r="6" fill="#f4efdc"/>')
    elif kind == "cells":
        for i, (dx, dy) in enumerate(((-34, -20), (0, -20), (34, -20), (-17, 10), (17, 10), (-34, 40), (0, 40), (34, 40))):
            o += gem(cx + dx, cy + dy - 10, 17, ["#6f8fa8" if i != 4 else "#e9a23b", "#5d7d96" if i != 4 else "#d08a2b"], n=6, rot=0)
    elif kind == "dunes":
        o += [poly([(cx - 50, cy + 34), (cx - 10, cy - 4), (cx + 30, cy + 34)], "#e0a458"),
              poly([(cx - 10, cy + 34), (cx + 24, cy + 4), (cx + 52, cy + 34)], "#c9873f")]
        o += gem(cx + 22, cy - 26, 14, ["#fff1c1"], n=10)
        o.append(poly([(cx - 44, cy - 34), (cx - 22, cy - 36), (cx - 30, cy - 14)], "#6b6f76"))
        o.append(poly([(cx - 16, cy - 30), (cx - 2, cy - 22), (cx - 12, cy - 12)], "#6b6f76"))
    elif kind == "lens":
        o += gem(cx, cy, 44, ["#1f1f24", "#2b2b30"], n=12)
        o += gem(cx, cy, 30, ["#5a0c0c", "#701010"], n=12)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="#ff3b2f"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="#ff3b2f" opacity="0.25"/>')
        o.append(f'<circle cx="{cx - 6}" cy="{cy - 6}" r="4" fill="#ffd3c9"/>')
    elif kind == "plug":
        o.append(poly([(cx - 34, cy - 40), (cx + 10, cy - 40), (cx + 10, cy + 10), (cx - 12, cy + 40), (cx - 34, cy + 10)], "#5a6d86"))
        o.append(poly([(cx - 34, cy - 40), (cx - 12, cy - 40), (cx - 12, cy + 40), (cx - 34, cy + 10)], "#4a5b72"))
        o.append(rect(cx + 18, cy - 8, 26, 22, "#2b2b2b"))
        o.append(rect(cx + 44, cy - 4, 10, 4, "#c8c8c8"))
        o.append(rect(cx + 44, cy + 6, 10, 4, "#c8c8c8"))
        o.append(f'<path d="M{cx + 18} {cy + 3} C{cx + 4} {cy + 3} {cx + 8} {cy + 40} {cx - 8} {cy + 46}" fill="none" stroke="#2b2b2b" stroke-width="6"/>')
    elif kind == "cage":
        o.append(poly([(cx - 30, cy + 10), (cx + 30, cy + 10), (cx + 30, cy + 36), (cx - 30, cy + 36)], "#a83226"))
        o.append(poly([(cx - 26, cy - 20), (cx + 26, cy - 20), (cx + 22, cy + 12), (cx - 22, cy + 12)], "#c0392b"))
        o.append(f'<path d="M{cx - 44} {cy + 40} L{cx - 44} {cy - 14} Q{cx} {cy - 64} {cx + 44} {cy - 14} L{cx + 44} {cy + 40}" fill="none" stroke="#d9b44a" stroke-width="5"/>')
        for dx in (-22, 0, 22):
            o.append(line(cx + dx, cy - 38 + abs(dx) * 0.4, cx + dx, cy + 40, "#d9b44a", 4))
        o.append(rect(cx - 50, cy + 40, 100, 6, "#d9b44a"))
    elif kind == "visor":
        o.append(poly([(cx - 40, cy - 30), (cx + 40, cy - 30), (cx + 34, cy + 36), (cx - 34, cy + 36)], "#9aa3ad"))
        o.append(poly([(cx - 40, cy - 30), (cx, cy - 30), (cx, cy + 36), (cx - 34, cy + 36)], "#b8c0c8"))
        o.append(rect(cx - 32, cy - 6, 64, 12, "#1b1b1b"))
        o.append(rect(cx + 2, cy - 4, 18, 8, "#ff3b2f"))
    elif kind == "box":
        o.append(poly([(cx - 44, cy - 20), (cx + 44, cy - 20), (cx + 44, cy + 30), (cx - 44, cy + 30)], "#cfe6f0", ' opacity="0.85"'))
        o.append(poly([(cx - 44, cy - 20), (cx - 30, cy - 34), (cx + 58, cy - 34), (cx + 44, cy - 20)], "#e6f3f8"))
        for i, c in enumerate(("#ff3b2f", "#f2d16b", "#3c8de8", "#5fbf4a", "#f2d16b")):
            o.append(f'<circle cx="{cx - 30 + i * 15}" cy="{cy + 6}" r="5" fill="{c}"/>')
    elif kind == "droid":
        o.append(rect(cx - 26, cy - 10, 52, 44, "#e9edf2"))
        o.append(f'<path d="M{cx - 26} {cy - 10} A26 26 0 0 1 {cx + 26} {cy - 10} Z" fill="#c9d0d8"/>')
        o.append(f'<circle cx="{cx}" cy="{cy - 22}" r="6" fill="#1b1b1b"/>')
        o.append(rect(cx - 36, cy - 4, 8, 44, "#c9d0d8"))
        o.append(rect(cx + 28, cy - 4, 8, 44, "#c9d0d8"))
        o.append(rect(cx - 16, cy + 6, 32, 6, "#3c8de8"))
    elif kind == "gloom":
        o += gem(cx, cy - 4, 34, ["#a7b0b8", "#949ea7"], n=10)
        o.append(rect(cx - 18, cy - 12, 12, 6, "#1b1b1b"))
        o.append(rect(cx + 6, cy - 12, 12, 6, "#1b1b1b"))
        o.append(f'<path d="M{cx - 14} {cy + 16} Q{cx} {cy + 6} {cx + 14} {cy + 16}" fill="none" stroke="#1b1b1b" stroke-width="4"/>')
        o.append(poly([(cx + 20, cy - 54), (cx + 46, cy - 54), (cx + 46, cy - 40), (cx + 26, cy - 40)], "#7d8791"))
    elif kind == "rain":
        for dx, h, c in ((-40, 60, "#2c3550"), (-16, 86, "#384365"), (10, 70, "#2c3550"), (32, 96, "#232b44")):
            o.append(rect(cx + dx, cy + 40 - h, 22, h, c))
            o.append(rect(cx + dx + 6, cy + 46 - h, 4, 4, "#f28c28"))
        for k in range(7):
            o.append(line(cx - 46 + k * 15, cy - 50, cx - 52 + k * 15, cy - 30, "#7fb2d6", 2))
    elif kind == "circuit":
        o.append(rect(cx - 40, cy - 40, 80, 80, "#12361f"))
        for (a, b2) in (((-30, -20), (10, -20)), ((10, -20), (10, 20)), ((-30, 10), (-10, 10)), ((-10, 10), (-10, 30)), ((20, 0), (30, 0))):
            o.append(line(cx + a[0], cy + a[1], cx + b2[0], cy + b2[1], "#5fe08a", 3))
        for (x, y) in ((-30, -20), (10, 20), (-30, 10), (-10, 30), (30, 0)):
            o.append(f'<circle cx="{cx + x}" cy="{cy + y}" r="4" fill="#5fe08a"/>')
    elif kind == "chip":
        o.append(rect(cx - 30, cy - 30, 60, 60, "#d9b44a"))
        o.append(rect(cx - 20, cy - 20, 40, 40, "#b8932f"))
        for k in range(4):
            for s in (-1, 1):
                o.append(rect(cx - 26 + k * 16, cy + s * 30 + (0 if s > 0 else -8), 6, 8, "#c8c8c8"))
                o.append(rect(cx + s * 30 + (0 if s > 0 else -8), cy - 26 + k * 16, 8, 6, "#c8c8c8"))
    elif kind == "star":
        o += gem(cx, cy, 40, ["#c0392b", "#a83226", "#d24a3a"], n=10)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="#ff6a4a" opacity="0.2"/>')
    elif kind == "wing":
        o.append(poly([(cx - 50, cy + 20), (cx + 50, cy - 20), (cx + 10, cy + 10)], "#d9dde3"))
        o.append(poly([(cx - 50, cy + 20), (cx + 10, cy + 10), (cx - 10, cy + 34)], "#aab2bc"))
        o.append(poly([(cx - 50, cy + 20), (cx - 62, cy + 14), (cx - 54, cy + 28)], "#f28c28"))
    elif kind == "can":
        o.append(rect(cx - 22, cy - 26, 44, 66, "#c9ced4"))
        o.append(rect(cx - 22, cy - 26, 14, 66, "#aeb4bb"))
        o.append(rect(cx - 22, cy - 6, 44, 24, "#3c8de8"))
        o.append(poly([(cx - 24, cy - 28), (cx - 16, cy - 50), (cx - 6, cy - 36), (cx, cy - 54), (cx + 6, cy - 36), (cx + 16, cy - 50), (cx + 24, cy - 28)], "#f2c230"))
    return o


def timeline():
    n = len(ENTRIES)
    w = n * STEP
    b = [rect(0, 20, w, STRIP_H - 40, "#1b2233", ' opacity="0.88"'),
         rect(0, 20, w, 6, "#f2c230"), rect(0, STRIP_H - 26, w, 6, "#f2c230"),
         rect(0, 60, w, 4, "#56607a")]
    for i, (year, title, by, kind) in enumerate(ENTRIES):
        cx = STEP / 2 + i * STEP
        b.append(f'<circle cx="{cx}" cy="62" r="9" fill="#f2c230"/>')
        b.append(text(cx, 52, year or "MY PICK", 30 if year else 18, "#f2c230"))
        b += icon(kind, cx, 122)
        b.append(text(cx, 196, title, min(22, round(250 / (0.72 * len(title)))), "#f7f1e1"))
        b.append(text(cx, 218, by, 15, "#aeb7cc", weight="400", family="Arial, Helvetica, sans-serif"))
        if i:
            b.append(rect(i * STEP - 1, 80, 2, 140, "#2d3650"))
    write("sets", "timeline", {
        "piece.svg": svg(w, STRIP_H, b, f"The timeline strip: {n} entries, {STEP} px each; entry i is centred mid-frame at x = {w // 2 + 360 - STEP // 2} - {STEP} i. Anchor: bottom centre. Made by art/make_ai.py."),
        "piece.json": json.dumps({"layer": "back"}) + "\n"})


# ------------------------------------------------------------------ control room
def control_room():
    rnd = seeded(44)
    b = faceted(0, 0, W, H, 8, 14, rnd, lambda cx, cy: shade(mix("#0e1626", "#060a12", cy / H), rnd.uniform(-0.05, 0.05)))
    # a wall of screens: 4 across, 6 down, the middle two columns dimmer behind his head
    for r in range(6):
        for c in range(4):
            x0, y0 = 14 + c * 176, 40 + r * 176
            b.append(rect(x0, y0, 164, 164, "#1a2233"))
            k = 0.45 if c in (1, 2) and r >= 1 else 1.0
            base = rnd.choice(["#3b4f66", "#33475c", "#45586e", "#2e4155"])
            b += faceted(x0 + 8, y0 + 8, x0 + 156, y0 + 156, 3, 3, rnd, lambda cx, cy: shade(base, rnd.uniform(-0.15, 0.1) - (1 - k) * 0.6))
            if rnd.random() < 0.5 and k == 1.0:   # someone in shot, a bracket box round them
                px, py = x0 + rnd.uniform(40, 120), y0 + rnd.uniform(50, 110)
                b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="12" fill="#6d8095"/>')
                b.append(poly([(px - 18, py + 50), (px - 14, py + 12), (px + 14, py + 12), (px + 18, py + 50)], "#6d8095"))
                s = 26
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        b.append(line(px + sx * s, py + sy * s, px + sx * s - sx * 10, py + sy * s, "#f7f1e1", 2))
                        b.append(line(px + sx * s, py + sy * s, px + sx * s, py + sy * s - sy * 10, "#f7f1e1", 2))
            b.append(rect(x0 + 10, y0 + 140, 50, 8, "#0b0f18", ' opacity="0.7"'))
            b.append(f'<circle cx="{x0 + 148}" cy="{y0 + 18}" r="4" fill="#e8473c"/>')
    # a fine grid over it all
    for x in range(0, W, 36):
        b.append(line(x, 0, x, H, "#7fb2d6", 1, ' opacity="0.08"'))
    for y in range(0, H, 36):
        b.append(line(0, y, W, y, "#7fb2d6", 1, ' opacity="0.08"'))
    b.append(rect(0, 0, W, H, "#050810", ' opacity="0.25"'))
    write("backdrops", "control_room", {"backdrop.svg": svg(W, H, b, "Dark room, a wall of dim surveillance screens and a fine grid. Made by art/make_ai.py.")})
    # the two AIs
    t = ['<polygon points="110,20 200,190 20,190" fill="#ff3b2f" opacity="0.18"/>',
         '<polygon points="110,40 186,182 34,182" fill="none" stroke="#ff3b2f" stroke-width="10" stroke-linejoin="round"/>',
         '<polygon points="110,74 158,166 62,166" fill="#c0392b" opacity="0.55"/>',
         '<polygon points="110,104 132,148 88,148" fill="#ff6a4a"/>']
    write("sets", "red_triangle", {"piece.svg": svg(220, 210, t, "Samaritan: a glowing red triangle. Anchor: bottom centre. Made by art/make_ai.py."),
                                   "piece.json": json.dumps({"layer": "back"}) + "\n"})
    s = ['<rect x="30" y="20" width="160" height="160" fill="#f2c230" opacity="0.08"/>']
    for sx, sy in ((30, 20), (190, 20), (30, 180), (190, 180)):
        dx = 40 if sx == 30 else -40
        dy = 40 if sy == 20 else -40
        s.append(f'<path d="M{sx + dx} {sy} L{sx} {sy} L{sx} {sy + dy}" fill="none" stroke="#f2c230" stroke-width="8"/>')
    s.append('<rect x="94" y="84" width="32" height="32" fill="#f2c230" opacity="0.8"/>')
    write("sets", "yellow_square", {"piece.svg": svg(220, 200, s, "The Machine: a quiet yellow square of corner brackets. Anchor: bottom centre. Made by art/make_ai.py."),
                                    "piece.json": json.dumps({"layer": "back"}) + "\n"})


# ------------------------------------------------------------------ meadow
def meadow():
    rnd = seeded(45)
    b = faceted(0, 0, W, 760, 7, 8, rnd, lambda cx, cy: shade(mix("#4f9fe0", "#cfe9f7", cy / 760), rnd.uniform(-0.03, 0.03)))
    # the sun, top right, and its glow
    b.append('<circle cx="580" cy="190" r="240" fill="#fff4c2" opacity="0.25"/>')
    b.append('<circle cx="580" cy="190" r="150" fill="#fff4c2" opacity="0.35"/>')
    b += gem(580, 190, 70, ["#fff6d0", "#ffeaa0", "#fff1b8"], n=12)
    # clouds
    for cx, cy, s in ((110, 160, 1.0), (300, 330, 0.7), (650, 420, 0.8)):
        for dx, dy, r in ((-50, 10, 34), (-14, -12, 44), (30, 0, 38), (64, 14, 26)):
            b += gem(cx + dx * s, cy + dy * s, r * s, ["#ffffff", "#f1f6fa", "#e6eef4"], n=8, squash=0.8)
    # hills, far to near
    for (top, amp, col, seed) in ((640, 50, "#8cc08a", 1), (720, 60, "#6fae64", 2), (820, 70, "#5a9c4e", 3), (950, 80, "#4c8c41", 4)):
        r2 = seeded(100 + seed)
        pts = [(-20, H)]
        n = 6
        for i in range(n + 1):
            x = -20 + i * (W + 40) / n
            pts.append((x, top + amp * math.sin(i * 1.3 + seed) + r2.uniform(-10, 10)))
        pts.append((W + 20, H))
        b.append(poly(pts, col))
        for i in range(n):   # a facet of light on each hill's sunny side
            a, c = pts[i + 1], pts[i + 2]
            b.append(poly([a, c, ((a[0] + c[0]) / 2, max(a[1], c[1]) + 60)], shade(col, 0.1)))
    # a tree on the far hill, left
    b.append(rect(96, 660, 10, 50, "#5a3f2a"))
    b += gem(101, 640, 34, ["#3f7a3a", "#4f8f45", "#5ea050"], n=8)
    # wildflowers in the near grass
    for _ in range(90):
        x, y = rnd.uniform(0, W), rnd.uniform(980, H)
        c = rnd.choice(["#f2c230", "#ffffff", "#e8473c", "#b38ad9", "#f28c28"])
        r = 3 + (y - 980) / 60
        b.append(line(x, y, x, y + r * 3, "#3f7a3a", 2))
        b += gem(x, y, r, [c, shade(c, -0.12)], n=5)
    write("backdrops", "meadow", {"backdrop.svg": svg(W, H, b, "Rolling green hills, wildflowers, the sun top right in a big blue sky. Made by art/make_ai.py.")})


# ------------------------------------------------------------------ chapter cards
# Silent title-card-style "chapter heading" pages between sections, in the look of the series'
# title cards (titles/titles.yaml): the plum background, each line on a scrap of cut paper.
PAPER = ["#e8473c", "#3c8de8", "#f7f1e1", "#5fbf4a", "#9b59d0", "#f28c28"]
CHAPTERS = {
    "chapter_stress_test": ["150 YEARS", "OF STRESS-TESTING", "THE FUTURE"],
    "chapter_transparency": ["THE", "TRANSPARENCY", "PARADOX"],
    "chapter_morality": ["LEARNING", "MORALITY", "FROM US"],
    "chapter_sunlight": ["STEPPING OUT", "INTO THE", "SUNLIGHT"],
}


def chapter_cards():
    for name, lines in CHAPTERS.items():
        rnd = seeded(sum(map(ord, name)))
        b = [rect(0, 0, W, H, "#2a1a24")]
        for _ in range(14):   # loose scraps of paper around the edges
            x, y = rnd.choice([rnd.uniform(0, 140), rnd.uniform(580, W)]), rnd.uniform(0, H)
            r = rnd.uniform(14, 34)
            b.append(poly([(x + r * math.cos(a) * rnd.uniform(0.7, 1.2), y + r * math.sin(a) * rnd.uniform(0.7, 1.2))
                           for a in (0.3, 1.9, 3.4, 4.8)], rnd.choice(PAPER), ' opacity="0.8"'))
        longest = max(map(len, lines))
        size = min(78, round(600 / (0.78 * longest)))
        y = H / 2 - (len(lines) - 1) * size * 0.75
        for i, ln in enumerate(lines):
            w = len(ln) * size * 0.78 + size * 0.6
            h = size * 1.3
            rot = (-3, 2.5, -1.5, 3)[i % 4]
            col = "#f7f1e1" if i != 1 else PAPER[(len(name) + i) % 2]
            ink = "#1b1b1b" if col == "#f7f1e1" else "#ffffff"
            j = [rnd.uniform(0, 8) for _ in range(6)]
            pts = [(-w / 2 + j[0], -h / 2 + j[1]), (w / 2 - j[2], -h / 2), (w / 2, h / 2 - j[3]), (-w / 2 + j[4], h / 2 - j[5])]
            b.append(f'<g transform="translate(360 {y:.0f}) rotate({rot})">')
            b.append(poly([(px + 5, py + 7) for px, py in pts], "#000000", ' opacity="0.3"'))
            b.append(poly(pts, col))
            b.append(text(0, size * 0.36, ln, size, ink, family="'Arial Black', 'Arial Bold', Impact, sans-serif"))
            b.append("</g>")
            y += size * 1.5
        write("backdrops", name, {"backdrop.svg": svg(W, H, b, f"Chapter card: {' '.join(lines)}. Made by art/make_ai.py.")})


def main():
    chapter_cards()
    ministry()
    study()
    timeline()
    control_room()
    meadow()
    print("wrote ministry, ministry_night, study, control_room, meadow and their set pieces")


if __name__ == "__main__":
    main()
