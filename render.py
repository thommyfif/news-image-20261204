#!/usr/bin/env python3
"""Render THE WORLD'S DAY — Friday 4 December 2026 — as a 1024x1024 PNG.

One dense newspaper front page: masthead, 3 illustrated leads, a UTC
timeline strip, a numbers strip, 10 mid stories, a world map with numbered
pins and a region legend, 31 briefs, and a red DATE CHECK footer.
Flat vector art drawn in code with Pillow only. No photo, no copied art.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stories as S

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
GREY = (90, 86, 78)
LIGHT_GREY = (200, 195, 184)
RED = (178, 32, 42)
DARK_RED = (140, 20, 30)
BLUE = (38, 70, 110)
GOLD = (201, 162, 39)
SEA = (214, 226, 232)
LAND = (226, 220, 205)
MAP_LINE = (150, 143, 128)

SERIF_DIR = "/usr/share/fonts/truetype/liberation"
SANS_DIR = "/usr/share/fonts/truetype/liberation"


def font(name, size):
    return ImageFont.truetype(f"{SERIF_DIR}/{name}.ttf", size)


SERIF_B = lambda s: font("LiberationSerif-Bold", s)
SERIF = lambda s: font("LiberationSerif-Regular", s)
SERIF_I = lambda s: font("LiberationSerif-Italic", s)
SANS_B = lambda s: font("LiberationSans-Bold", s)
SANS = lambda s: font("LiberationSans-Regular", s)
SANS_I = lambda s: font("LiberationSans-Italic", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, leading=None, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(fnt.size * 1.25)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def chip(draw, x, y, n, size=16):
    """Black square with a white story number."""
    draw.rectangle([x, y, x + size, y + size], fill=INK)
    f = SANS_B(11)
    tw = draw.textlength(str(n), font=f)
    draw.text((x + (size - tw) / 2, y + 2), str(n), font=f, fill=(255, 255, 255))
    return x + size + 5


# ---------------------------------------------------------------- continents
# Rough equirectangular outlines (lon, lat), schematic but recognisable.
NORTH_AMERICA = [
    (-168, 66), (-158, 58), (-152, 60), (-140, 60), (-132, 56), (-126, 49),
    (-124, 42), (-120, 34), (-114, 29), (-108, 24), (-102, 19), (-96, 16),
    (-90, 14), (-85, 12), (-81, 9), (-79, 9), (-82, 26), (-81, 25),
    (-80, 32), (-76, 35), (-73, 41), (-69, 43), (-64, 44), (-59, 47),
    (-54, 49), (-60, 55), (-66, 58), (-72, 62), (-78, 62), (-85, 66),
    (-92, 66), (-100, 69), (-115, 69), (-130, 70), (-145, 70), (-158, 71),
    (-166, 68),
]
SOUTH_AMERICA = [
    (-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
    (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
    (-66, -55), (-67, -50), (-65, -45), (-62, -40), (-57, -35), (-52, -32),
    (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
    (-44, -2), (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11),
    (-72, 12), (-76, 10),
]
AFRICA = [
    (-17, 15), (-16, 20), (-13, 27), (-10, 30), (-6, 33), (-2, 35),
    (5, 37), (10, 37), (11, 34), (15, 32), (19, 30), (25, 32), (30, 31),
    (32, 31), (34, 28), (37, 22), (39, 18), (40, 15), (43, 12), (48, 11),
    (51, 10), (51, 2), (48, -2), (42, -8), (40, -15), (36, -20), (32, -26),
    (28, -33), (20, -35), (17, -32), (15, -27), (13, -20), (12, -15),
    (13, -10), (9, -1), (9, 4), (4, 6), (-3, 5), (-8, 5), (-13, 8),
    (-16, 12),
]
EUROPE = [
    (-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49),
    (0, 51), (3, 53), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60),
    (5, 62), (10, 64), (13, 66), (18, 69), (25, 71), (30, 70), (35, 68),
    (40, 67), (45, 68), (50, 68), (55, 68), (60, 69), (65, 68), (68, 66),
    (60, 64), (55, 60), (50, 58), (45, 55), (40, 52), (38, 47), (35, 45),
    (30, 45), (28, 44), (23, 40), (22, 37), (20, 39), (15, 38), (12, 44),
    (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36),
]
ASIA = [
    (30, 36), (33, 36), (36, 36), (36, 33), (39, 31), (42, 33), (44, 36),
    (48, 38), (50, 40), (52, 42), (55, 44), (58, 45), (60, 46), (65, 45),
    (68, 44), (70, 42), (72, 40), (75, 40), (78, 42), (80, 44), (85, 45),
    (90, 46), (95, 48), (100, 50), (105, 52), (110, 53), (115, 55),
    (120, 56), (125, 58), (130, 60), (135, 60), (140, 60), (142, 59),
    (145, 59), (150, 60), (155, 60), (158, 58), (160, 55), (162, 52),
    (160, 48), (158, 45), (155, 42), (150, 40), (145, 38), (142, 35),
    (140, 32), (138, 30), (135, 28), (132, 25), (130, 22), (128, 20),
    (126, 18), (125, 15), (122, 12), (120, 10), (118, 8), (115, 6),
    (112, 4), (110, 2), (108, 0), (105, -2), (103, -5), (100, -6),
    (98, -8), (95, -10), (92, -12), (90, -15), (88, -18), (86, -20),
    (84, -22), (82, -25), (80, -28), (78, -30), (76, -32), (74, -35),
    (72, -38), (70, -40), (68, -42), (66, -44), (64, -46), (62, -48),
    (60, -50), (58, -52), (56, -54), (54, -55), (52, -53), (50, -50),
    (48, -47), (46, -44), (44, -41), (42, -38), (40, -36), (38, -34),
    (36, -33), (34, -34), (32, -35), (30, -36), (28, -37), (26, -38),
    (24, -39), (22, -40), (20, -41), (18, -42), (16, -43), (14, -44),
    (12, -45), (10, -46), (8, -47), (6, -48), (4, -49), (2, -50),
    (0, -51), (-2, -52), (-4, -53), (-6, -54), (-8, -55), (-10, -56),
    (30, 45), (28, 45), (26, 42), (24, 40), (22, 38), (20, 40),
]
# Asia above is drawn as one big polygon; the tail after (30,36) is a
# simplification artefact — replaced below by a cleaner mainland outline.
ASIA = [
    (30, 36), (36, 36), (39, 31), (43, 33), (47, 37), (50, 40), (54, 43),
    (58, 45), (63, 45), (68, 44), (72, 41), (76, 41), (80, 44), (86, 46),
    (92, 47), (98, 49), (104, 51), (110, 53), (116, 54), (122, 56),
    (128, 58), (134, 59), (140, 60), (146, 59), (152, 60), (157, 59),
    (160, 55), (162, 51), (159, 46), (156, 42), (151, 40), (146, 38),
    (142, 34), (139, 31), (136, 28), (132, 24), (129, 20), (127, 17),
    (124, 13), (121, 10), (118, 7), (115, 5), (111, 2), (108, 1),
    (104, 1), (103, 2), (100, 6), (98, 10), (97, 15), (94, 17),
    (92, 21), (89, 22), (86, 20), (83, 17), (80, 13), (77, 8),
    (74, 12), (72, 18), (70, 21), (67, 24), (64, 25), (60, 25),
    (57, 26), (54, 27), (51, 28), (48, 30), (50, 26), (54, 24),
    (58, 22), (55, 17), (50, 15), (45, 13), (43, 12), (40, 15),
    (38, 20), (36, 24), (34, 28), (35, 30), (36, 36),
]
AUSTRALIA = [
    (113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
    (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
    (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
    (140, -17), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14),
    (122, -17), (118, -20), (114, -21),
]
NEW_GUINEA = [
    (131, -1), (136, -2), (141, -3), (146, -6), (150, -8), (147, -9),
    (142, -8), (137, -5), (132, -3),
]
CONTINENTS = [NORTH_AMERICA, SOUTH_AMERICA, AFRICA, EUROPE, ASIA, AUSTRALIA,
              NEW_GUINEA]


# ---------------------------------------------------------------- illustrations
def draw_bitcoin(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(250, 248, 240), outline=INK, width=1)
    # chart frame
    cx0, cy0, cx1, cy1 = x + 14, y + 12, x + w - 70, y + h - 22
    for gy in range(4):
        gy_y = cy0 + (cy1 - cy0) * gy // 3
        draw.line([(cx0, gy_y), (cx1, gy_y)], fill=(225, 220, 210), width=1)
    # dashed $50,000 floor — label at the left end, clear of the coin
    fy = cy0 + (cy1 - cy0) * 2 // 3
    for dx in range(cx0, cx1, 8):
        draw.line([(dx, fy), (min(dx + 5, cx1), fy)], fill=DARK_RED, width=2)
    draw.text((cx0 + 4, fy - 14), "$50,000", font=SANS_B(10), fill=DARK_RED)
    # plunging price line
    pts = [
        (cx0, cy0 + 6), (cx0 + 40, cy0 + 14), (cx0 + 80, cy0 + 10),
        (cx0 + 120, cy0 + 30), (cx0 + 160, cy0 + 26), (cx0 + 195, cy0 + 52),
        (cx0 + 225, cy0 + 78), (cx0 + 245, cy0 + 96),
    ]
    draw.line(pts, fill=DARK_RED, width=3, joint="curve")
    for px, py in pts:
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=DARK_RED)
    # falling coin
    coin_cx, coin_cy, r = x + w - 36, y + h - 30, 17
    draw.ellipse([coin_cx - r, coin_cy - r, coin_cx + r, coin_cy + r],
                 fill=GOLD, outline=(120, 90, 10), width=2)
    draw.text((coin_cx - 6, coin_cy - 10), "B", font=SERIF_B(20), fill=(90, 66, 0))
    # red arrow down
    draw.polygon([(x + 18, y + 8), (x + 26, y + 8), (x + 22, y + 18)], fill=RED)


def draw_tanker(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SEA, outline=INK, width=1)
    # sky band
    draw.rectangle([x, y, x + w, y + 34], fill=(233, 236, 238))
    # blast burst
    bx, by = x + w - 78, y + 26
    for dx, dy, r in [(0, 0, 13), (-12, 4, 9), (12, 4, 9), (-6, -9, 8), (7, -8, 8)]:
        draw.ellipse([bx + dx - r, by + dy - r, bx + dx + r, by + dy + r],
                     fill=(232, 120, 30))
    draw.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(245, 200, 60))
    # smoke
    for dx, dy, r in [(-26, -8, 8), (-18, -16, 10), (-8, -20, 9)]:
        draw.ellipse([bx + dx - r, by + dy - r, bx + dx + r, by + dy + r],
                     fill=(120, 118, 112))
    # sea
    draw.rectangle([x, y + 62, x + w, y + h], fill=(120, 150, 175))
    for wy in (72, 86, 98):
        for wx in range(x + 8, x + w - 20, 34):
            draw.line([(wx, y + wy), (wx + 18, y + wy)], fill=(90, 120, 150), width=2)
    # tanker hull
    draw.polygon([(x + 16, y + 62), (x + 200, y + 62), (x + 216, y + 78),
                  (x + 206, y + 92), (x + 26, y + 92), (x + 14, y + 78)],
                 fill=(40, 40, 44))
    draw.rectangle([x + 30, y + 44, x + 90, y + 62], fill=(70, 70, 76))
    draw.rectangle([x + 100, y + 50, x + 150, y + 62], fill=(70, 70, 76))
    draw.rectangle([x + 168, y + 38, x + 188, y + 62], fill=(178, 32, 42))
    # mine
    mx, my = x + 250, y + 84
    draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=INK)
    for ang in range(0, 360, 45):
        import math
        dx = int(10 * math.cos(math.radians(ang)))
        dy = int(10 * math.sin(math.radians(ang)))
        draw.line([(mx, my), (mx + dx, my + dy)], fill=INK, width=2)


def draw_papua(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(238, 228, 210), outline=INK, width=1)
    # dusk sky
    draw.rectangle([x, y, x + w, y + 46], fill=(214, 190, 160))
    # buildings
    draw.rectangle([x + 18, y + 46, x + 78, y + h - 8], fill=(74, 66, 60))
    draw.rectangle([x + 88, y + 30, x + 150, y + h - 8], fill=(58, 54, 50))
    draw.rectangle([x + 160, y + 52, x + 216, y + h - 8], fill=(74, 66, 60))
    for wx in range(x + 28, x + 70, 14):
        draw.rectangle([wx, y + 56, wx + 7, y + 64], fill=(245, 200, 90))
    for wx in range(x + 98, x + 142, 14):
        draw.rectangle([wx, y + 42, wx + 7, y + 50], fill=(245, 200, 90))
    # flames at street level
    for fx, fh in [(x + 30, 16), (x + 52, 22), (x + 74, 14), (x + 180, 20), (x + 200, 14)]:
        draw.polygon([(fx - 9, y + h - 8), (fx, y + h - 8 - fh),
                      (fx + 9, y + h - 8)], fill=(232, 120, 30))
        draw.polygon([(fx - 5, y + h - 8), (fx, y + h - 8 - fh + 7),
                      (fx + 5, y + h - 8)], fill=(245, 200, 60))
    # smoke plume
    for dx, dy, r in [(0, 0, 12), (14, -10, 10), (26, -20, 12), (38, -28, 9)]:
        draw.ellipse([x + 240 + dx - r, y + 30 + dy - r,
                      x + 240 + dx + r, y + 30 + dy + r], fill=(120, 118, 112))
    # broken sign post
    draw.line([(x + 250, y + 60), (x + 250, y + h - 8)], fill=INK, width=3)
    draw.polygon([(x + 250, y + 52), (x + 292, y + 58), (x + 250, y + 66)],
                 fill=RED)


ILLUSTRATIONS = {"bitcoin": draw_bitcoin, "tanker": draw_tanker, "papua": draw_papua}


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.text((8, 2), S.MASTHEAD, font=SERIF_B(56), fill=INK)
    mw = d.textlength(S.MASTHEAD, font=SERIF_B(56))
    d.text((8 + mw + 14, 22), "EST. 2026", font=SANS_B(11), fill=GREY)
    d.line([(8, 66), (1016, 66)], fill=INK, width=3)
    d.text((8, 70), S.DATE_LINE, font=SERIF_B(30), fill=INK)
    dw = d.textlength(S.DATE_LINE, font=SERIF_B(30))
    d.text((8 + dw + 16, 80), "THE DAY, ON ONE PAGE", font=SANS_B(11), fill=RED)
    d.text((8, 102), "All prices in US dollars. All times UTC unless marked.",
           font=SANS_I(9), fill=GREY)
    d.text((1016 - d.textlength(S.EDITION_LINE, font=SANS_B(10)), 102),
           S.EDITION_LINE, font=SANS_B(10), fill=INK)
    d.line([(8, 118), (1016, 118)], fill=INK, width=2)

    # ---- leads: three columns
    lead_y, lead_h = 124, 218
    col_w, gap = 328, 12
    for i, (headline, body, region, field, source, ill) in enumerate(S.LEADS):
        x = 8 + i * (col_w + gap)
        n = i + 1
        nx = chip(d, x, lead_y, n)
        d.text((nx, lead_y + 1), f"{region.upper()}  \u00b7  {field.upper()}",
               font=SANS_B(10), fill=RED)
        ILLUSTRATIONS[ill](d, x, lead_y + 22, col_w, 88)
        y = lead_y + 116
        y = draw_wrapped(d, x, y, headline, SERIF_B(17), col_w, leading=20, max_lines=2)
        y = draw_wrapped(d, x, y + 3, body, SANS(11), col_w, leading=13, max_lines=3)
        d.text((x, lead_y + lead_h - 10), f"Source: {source}",
               font=SANS_I(9), fill=GREY)
    d.line([(8, 348), (1016, 348)], fill=INK, width=1)

    # ---- timeline strip
    ty = 354
    d.text((8, ty), "THE DAY IN UTC", font=SANS_B(11), fill=RED)
    tw = 1008 // len(S.TIMELINE)
    for i, (t, text) in enumerate(S.TIMELINE):
        x = 8 + i * tw
        d.text((x, ty + 16), t, font=SANS_B(11), fill=INK)
        draw_wrapped(d, x, ty + 30, text, SANS(9), tw - 10, leading=11, max_lines=2)
    d.line([(8, 408), (1016, 408)], fill=INK, width=1)

    # ---- numbers strip
    ny = 412
    d.text((8, ny), "BY THE NUMBERS", font=SANS_B(11), fill=RED)
    nw = 1008 // len(S.NUMBERS)
    for i, (fig, label) in enumerate(S.NUMBERS):
        x = 8 + i * nw
        d.text((x, ny + 14), fig, font=SERIF_B(24), fill=INK)
        draw_wrapped(d, x, ny + 42, label, SANS(9), nw - 10, leading=11, max_lines=1)
    d.line([(8, 466), (1016, 466)], fill=INK, width=1)

    # ---- mids: 2 columns x 5 rows
    my, mrow_h = 472, 37
    mid_w = 496
    for i, (headline, body, region, field, source) in enumerate(S.MIDS):
        col, row = i % 2, i // 2
        x = 8 + col * (mid_w + 16)
        y = my + row * mrow_h
        n = 4 + i
        nx = chip(d, x, y + 1, n, size=15)
        d.text((nx, y + 2), headline, font=SERIF_B(13), fill=INK)
        sw = d.textlength(f"  {source}", font=SANS_I(9))
        d.text((1016 - sw if col == 1 else x + mid_w - sw, y + 2),
               f"  {source}", font=SANS_I(9), fill=GREY)
        draw_wrapped(d, x, y + 18, body, SANS(10), mid_w, leading=12, max_lines=2)
    d.line([(8, 664), (1016, 664)], fill=INK, width=1)

    # ---- map + legend
    map_x, map_y, map_w, map_h = 8, 672, 612, 168
    d.text((map_x, map_y), "WHERE IT HAPPENED", font=SANS_B(11), fill=RED)
    d.rectangle([map_x, map_y + 18, map_x + map_w, map_y + map_h],
                fill=(238, 234, 222), outline=MAP_LINE, width=1)
    # equirectangular fit: lon -180..180, lat 90..-60
    scale = min(map_w / 360.0, (map_h - 18) / 150.0)
    ox = map_x + (map_w - 360 * scale) / 2
    oy = map_y + 18

    def proj(lon, lat):
        return (ox + (lon + 180) * scale, oy + (90 - lat) * scale)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=MAP_LINE)
    for n, lon, lat, label in S.PINS:
        px, py = proj(lon, lat)
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1)
        f = SANS_B(10)
        tw = d.textlength(str(n), font=f)
        d.text((px - tw / 2, py - 6), str(n), font=f, fill=(255, 255, 255))
        # label offsets (dx, dy from the pin centre) — staggered so the
        # crowded Middle East / Africa / S. Asia cluster does not collide.
        off = {
            2: (12, -18),    # Hormuz: above-right
            3: (-46, -5),    # Papua: left
            4: (11, -5),     # Washington: right
            7: (-36, -5),    # Paris: left
            8: (-39, -5),    # Sarov: left
            9: (11, -5),     # Havana: right
            10: (11, -5),    # Caracas: right
            12: (-42, -22),  # Seoul: above-left
            22: (11, -5),    # Dakar: right
            23: (-25, 14),   # Blue Nile: below
            24: (11, 9),     # New Delhi: below-right
        }.get(n, (11, -5))
        lx, ly = px + off[0], py + off[1]
        d.line([(px, py), (lx + 4, ly + 4)], fill=GREY, width=1)
        d.text((lx, ly), label, font=SANS(9), fill=INK)

    # legend
    lx = 636
    d.text((lx, map_y), "BY REGION", font=SANS_B(11), fill=RED)
    ly = map_y + 20
    for region, nums in S.LEGEND:
        d.text((lx, ly), region, font=SANS_B(10), fill=INK)
        d.text((lx + 108, ly), ", ".join(str(n) for n in nums),
               font=SANS(10), fill=INK)
        ly += 15
    ly += 4
    d.text((lx, ly), "Numbers on the map match the story numbers.",
           font=SANS_I(9), fill=GREY)
    ly += 14
    d.text((lx, ly), "Every story is dated 4 December 2026;",
           font=SANS_I(9), fill=GREY)
    ly += 14
    d.text((lx, ly), "each names its reporting source.",
           font=SANS_I(9), fill=GREY)
    d.line([(8, 848), (1016, 848)], fill=INK, width=1)

    # ---- briefs: 3 columns
    by = 856
    d.text((8, by), "IN BRIEF", font=SANS_B(11), fill=RED)
    bcol_w = 328
    rows = 11
    for i, (headline, region, field, source) in enumerate(S.BRIEFS):
        col, row = i // rows, i % rows
        x = 8 + col * (bcol_w + 12)
        y = by + 16 + row * 11
        n = 14 + i
        d.text((x, y), f"{n}.", font=SANS_B(9), fill=RED)
        d.text((x + 20, y), headline, font=SANS(9), fill=INK)
        hw = d.textlength(headline, font=SANS(9))
        d.text((x + 20 + hw + 4, y), f"\u2014 {source}", font=SANS_I(9), fill=GREY)
    d.line([(8, 998), (1016, 998)], fill=INK, width=1)

    # ---- DATE CHECK footer
    fy = 1004
    d.text((8, fy), "DATE CHECK", font=SANS_B(9), fill=RED)
    fx = 8 + d.textlength("DATE CHECK  ", font=SANS_B(9))
    draw_wrapped(d, fx, fy, S.DATE_CHECK_STALE, SANS(8), 1016 - fx,
                 fill=DARK_RED, leading=9, max_lines=1)
    draw_wrapped(d, fx, fy + 9, S.DATE_CHECK_NOT_YET, SANS(8), 1016 - fx,
                 fill=INK, leading=9, max_lines=1)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, optimize=True)
    print(f"saved {out} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
