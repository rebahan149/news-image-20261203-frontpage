#!/usr/bin/env python3
"""
THE THURSDAY LEDGER - a one-page world newspaper for Thursday 3 December 2026.
Original PIL front-page generator, written for the make.fun news-image-20261203
competition. All artwork is drawn programmatically in this file; all news
content was verified against wire reporting on 4 Dec 2026 (see stories.md).
Layout modelled on the classic one-page world summary: masthead, a numbers
strip, three hero stories, ten numbered cards, a pinned world map and a
briefs column - 29 sourced stories in all.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1024, 1024
PAPER   = (246, 241, 228)
PAPER2  = (238, 231, 213)
INK     = (26, 23, 18)
FAINT   = (92, 84, 70)
RED     = (163, 22, 33)
DRED    = (120, 20, 30)
BLUE    = (29, 66, 120)
NAVY    = (16, 28, 50)
GOLD    = (196, 152, 52)
SKY     = (168, 196, 222)
SEA     = (120, 165, 205)
SAND    = (222, 198, 150)
GREEN   = (74, 120, 62)
GREY    = (120, 116, 108)
CREAM   = (250, 246, 232)
ORANGE  = (226, 110, 40)

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"
def F(path, size):
    return ImageFont.truetype(path, size)

SERIF_B   = lambda s: F(FL + "LiberationSerif-Bold.ttf", s)
SERIF     = lambda s: F(FL + "LiberationSerif-Regular.ttf", s)
SERIF_I   = lambda s: F(FL + "LiberationSerif-Italic.ttf", s)
SANS      = lambda s: F(FD + "DejaVuSans.ttf", s)
SANS_B    = lambda s: F(FD + "DejaVuSans-Bold.ttf", s)
MONO      = lambda s: F(FD + "DejaVuSansMono.ttf", s)
MONO_B    = lambda s: F(FD + "DejaVuSansMono-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def tw(font, s):
    return d.textlength(s, font=font)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(font, t) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, font, width, leading, color=INK, max_lines=None):
    lines = wrap(text, font, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and tw(font, last + "…") > width:
            last = last[:-1]
        lines[-1] = last + "…"
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=font, fill=color)
    return y + len(lines) * leading

def hline(x0, x1, y, color=INK, wdt=1):
    d.line([(x0, y), (x1, y)], fill=color, width=wdt)

def vline(x, y0, y1, color=INK, wdt=1):
    d.line([(x, y0), (x, y1)], fill=color, width=wdt)

def panel(x, y, w, h, fill=None, outline=INK, wdt=1):
    if fill:
        d.rectangle([x, y, x + w, y + h], fill=fill)
    d.rectangle([x, y, x + w, y + h], outline=outline, width=wdt)

def kicker(x, y, s, color=RED, font=None):
    d.text((x, y), s, font=font or SANS_B(8.5), fill=color)

def chip(x, y, s, fill=RED, fg=(255, 255, 255), font=None):
    f = font or SANS_B(8.5)
    wdt = tw(f, s) + 10
    d.rectangle([x, y, x + wdt, y + 13], fill=fill)
    d.text((x + 5, y + 2), s, font=f, fill=fg)
    return wdt

def tag(x_right, y, s, kind):
    """Status tag, right-aligned at x_right. kind: CONFIRMED/OFFICIAL/REPORTED/CLAIM"""
    fills = {"CONFIRMED": (46, 110, 62), "OFFICIAL": (29, 66, 120),
             "REPORTED": (196, 132, 30), "CLAIM": (150, 60, 130)}
    f = SANS_B(7.5)
    wdt = tw(f, s) + 8
    d.rectangle([x_right - wdt, y, x_right, y + 11], fill=fills[kind])
    d.text((x_right - wdt + 4, y + 1.5), s, font=f, fill=(255, 255, 255))

def num_badge(x, y, n, r=9):
    d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY)
    s = str(n)
    f = SANS_B(10 if n < 10 else 8.5)
    d.text((x - tw(f, s) / 2, y - 6), s, font=f, fill=CREAM)

# ---------------------------------------------------------------- scenes ----
# Every scene is drawn inside a box (x, y, w, h) with simple flat shapes.

def scene_mall(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 208, 220))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(150, 148, 140))
    # mall block
    bx, by, bw, bh = x + w * 0.08, y + h * 0.30, w * 0.52, h * 0.48
    d.rectangle([bx, by, bx + bw, by + bh], fill=(226, 224, 216), outline=INK)
    for r_ in range(2):
        for c_ in range(4):
            wx = bx + 8 + c_ * (bw / 4)
            wy = by + 8 + r_ * (bh / 2.4)
            d.rectangle([wx, wy, wx + bw / 5.2, wy + bh / 3.4], fill=(140, 170, 200), outline=(90, 100, 110))
    # cracked pane
    cx0, cy0 = bx + bw * 0.55, by + bh * 0.18
    for a in (0.3, 1.2, 2.2, 3.4, 4.6, 5.6):
        d.line([(cx0, cy0), (cx0 + 16 * math.cos(a), cy0 + 13 * math.sin(a))], fill=(60, 60, 66), width=1)
    # fire burst on the roof
    fx, fy = bx + bw * 0.72, by
    d.polygon([(fx - 14, fy), (fx - 5, fy - h * 0.20), (fx + 2, fy - h * 0.08), (fx + 8, fy - h * 0.24), (fx + 15, fy)], fill=ORANGE)
    d.polygon([(fx - 7, fy), (fx, fy - h * 0.13), (fx + 8, fy)], fill=(246, 190, 70))
    for i, (sx, sy, r) in enumerate([(0.86, 0.30, 8), (0.90, 0.18, 11), (0.94, 0.06, 14)]):
        d.ellipse([bx + bw * sx - r, fy - h * sy - r, bx + bw * sx + r, fy - h * sy + r], fill=(96, 92, 88))
    # drone with dashed path
    pts = []
    for i in range(13):
        t = i / 12.0
        pts.append((x + w * (0.98 - 0.30 * t), y + h * (0.06 + 0.20 * t * t)))
    for i in range(0, 12, 2):
        d.line([pts[i], pts[i + 1]], fill=DRED, width=2)
    dx, dy = pts[-1]
    d.polygon([(dx - 12, dy - 4), (dx + 10, dy - 1), (dx + 2, dy + 6), (dx - 8, dy + 5)], fill=(40, 40, 46))
    d.line([(dx - 14, dy - 8), (dx + 12, dy - 8)], fill=(40, 40, 46), width=2)
    # metro sign
    mx, my = x + w * 0.70, y + h * 0.52
    d.rectangle([mx, my, mx + w * 0.20, my + h * 0.20], fill=(30, 110, 70))
    d.text((mx + w * 0.055, my + h * 0.03), "M", font=SANS_B(13), fill=(255, 255, 255))
    d.rectangle([mx + 3, my + h * 0.26, mx + w * 0.17, my + h * 0.30], fill=(110, 106, 98))

def scene_climate(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 56))
    # rising bars
    vals = [0.22, 0.30, 0.38, 0.44, 0.52, 0.60, 0.70, 0.82, 0.97]
    cols = [(250, 214, 120), (250, 196, 100), (248, 178, 84), (246, 158, 66), (240, 138, 54),
            (234, 118, 44), (228, 98, 36), (220, 78, 28), (208, 56, 22)]
    bw = w * 0.055
    for i, (v, c) in enumerate(zip(vals, cols)):
        bx = x + w * 0.06 + i * (bw + w * 0.026)
        by = y + h * 0.88 - v * h * 0.72
        d.rectangle([bx, by, bx + bw, y + h * 0.88], fill=c)
    d.line([(x + w * 0.04, y + h * 0.88), (x + w * 0.72, y + h * 0.88)], fill=(200, 200, 210), width=1)
    # 2C dashed line
    ly = y + h * 0.88 - 0.90 * h * 0.72
    for sx in range(int(x + w * 0.04), int(x + w * 0.72), 9):
        d.line([(sx, ly), (sx + 5, ly)], fill=(255, 120, 110), width=1)
    # thermometer
    tx = x + w * 0.84
    d.rectangle([tx, y + h * 0.10, tx + w * 0.045, y + h * 0.72], fill=(235, 232, 224), outline=(160, 160, 160))
    d.rectangle([tx + 2, y + h * 0.16, tx + w * 0.045 - 2, y + h * 0.72], fill=(216, 60, 40))
    d.ellipse([tx - w * 0.028, y + h * 0.66, tx + w * 0.075, y + h * 0.92], fill=(216, 60, 40), outline=(160, 160, 160))
    d.text((x + w * 0.06, y + h * 0.03), "GLOBAL MEAN, BY MONTH", font=SANS_B(7.5), fill=(200, 205, 220))

def scene_india(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
    d.rectangle([x, y + h * 0.80, x + w, y + h], fill=(196, 178, 140))
    # parliament house: dome + colonnade
    cx = x + w * 0.50
    d.rectangle([cx - w * 0.34, y + h * 0.52, cx + w * 0.34, y + h * 0.80], fill=(238, 230, 210), outline=INK)
    for i in range(7):
        px = cx - w * 0.30 + i * w * 0.10
        d.rectangle([px, y + h * 0.56, px + w * 0.035, y + h * 0.78], fill=(206, 196, 168), outline=(120, 110, 88))
    d.pieslice([cx - w * 0.20, y + h * 0.10, cx + w * 0.20, y + h * 0.62], 180, 360, fill=(206, 188, 148), outline=INK)
    d.rectangle([cx - w * 0.015, y + h * 0.06, cx + w * 0.015, y + h * 0.14], fill=(150, 60, 48))
    # flag on top
    d.line([(cx, y + h * 0.02), (cx, y + h * 0.10)], fill=INK, width=2)
    d.rectangle([cx, y + h * 0.02, cx + w * 0.09, y + h * 0.055], fill=(240, 140, 50))
    d.rectangle([cx, y + h * 0.055, cx + w * 0.09, y + h * 0.09], fill=(250, 250, 246))
    d.rectangle([cx, y + h * 0.09, cx + w * 0.09, y + h * 0.125], fill=(50, 130, 70))
    # side wings
    d.rectangle([cx - w * 0.46, y + h * 0.62, cx - w * 0.35, y + h * 0.80], fill=(232, 224, 202), outline=INK)
    d.rectangle([cx + w * 0.35, y + h * 0.62, cx + w * 0.46, y + h * 0.80], fill=(232, 224, 202), outline=INK)

def scene_jobs(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 244, 238))
    for i in range(3):
        gy = y + h * (0.24 + i * 0.26)
        d.line([(x + 6, gy), (x + w - 6, gy)], fill=(190, 200, 190), width=1)
    pts = [(x + w * (0.06 + i * 0.13), y + h * (0.18 + i * 0.11)) for i in range(7)]
    d.line(pts, fill=GREEN, width=2)
    for px, py in pts:
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=GREEN)
    d.line([(x + w * 0.06, y + h * 0.94), (x + w * 0.94, y + h * 0.94)], fill=GREY, width=1)

def scene_visa(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 52, 96))
    # passport
    px, py, pw, ph = x + w * 0.34, y + h * 0.14, w * 0.30, h * 0.72
    d.rectangle([px, py, px + pw, py + ph], fill=(122, 30, 40), outline=(230, 220, 200))
    d.ellipse([px + pw * 0.28, py + ph * 0.16, px + pw * 0.72, py + ph * 0.52], outline=GOLD, width=2)
    d.text((px + pw * 0.16, py + ph * 0.62), "PASS", font=SANS_B(8), fill=(240, 230, 200))
    # no-entry sign over it
    cx, cy, r = px + pw * 0.86, py + ph * 0.72, w * 0.085
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(240, 70, 60), width=4)
    d.line([(cx - r * 0.7, cy + r * 0.7), (cx + r * 0.7, cy - r * 0.7)], fill=(240, 70, 60), width=4)
    # EU stars arc
    for i in range(6):
        a = math.radians(200 - i * 28)
        sx = x + w * 0.16 + w * 0.11 * math.cos(a)
        sy = y + h * 0.50 + h * 0.30 * math.sin(a)
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=GOLD)

def scene_chip(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 34))
    # chip
    cx, cy, s = x + w * 0.40, y + h * 0.50, w * 0.30
    d.rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], fill=(40, 90, 70), outline=(190, 220, 200), width=2)
    d.rectangle([cx - s * 0.28, cy - s * 0.28, cx + s * 0.28, cy + s * 0.28], outline=(190, 220, 200), width=1)
    for i in range(4):
        off = -s * 0.33 + i * s * 0.22
        d.line([(cx - s / 2 - 8, cy + off), (cx - s / 2, cy + off)], fill=(200, 200, 120), width=2)
        d.line([(cx + s / 2, cy + off), (cx + s / 2 + 8, cy + off)], fill=(200, 200, 120), width=2)
        d.line([(cx + off, cy - s / 2 - 6), (cx + off, cy - s / 2)], fill=(200, 200, 120), width=2)
        d.line([(cx + off, cy + s / 2), (cx + off, cy + s / 2 + 6)], fill=(200, 200, 120), width=2)
    # capitol dome hint at right
    bx = x + w * 0.80
    d.rectangle([bx - w * 0.10, y + h * 0.66, bx + w * 0.10, y + h * 0.86], fill=(70, 80, 100))
    d.pieslice([bx - w * 0.075, y + h * 0.30, bx + w * 0.075, y + h * 0.72], 180, 360, fill=(90, 100, 120))
    d.line([(bx, y + h * 0.22), (bx, y + h * 0.34)], fill=(200, 200, 210), width=2)
    # red route arrow to the dome
    d.line([(cx + s / 2 + 10, cy - 4), (bx - w * 0.11, cy - 4)], fill=(230, 90, 80), width=2)
    d.polygon([(bx - w * 0.11, cy - 8), (bx - w * 0.11, cy), (bx - w * 0.16, cy - 4)], fill=(230, 90, 80))

def scene_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(148, 158, 168))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(96, 116, 128))
    # rain streaks
    for i in range(14):
        rx = x + (i * 37) % int(w)
        ry = y + (i * 23) % int(h * 0.5)
        d.line([(rx, ry), (rx - 3, ry + 9)], fill=(220, 230, 240), width=1)
    # tents
    for tx_, tw_, col in [(0.06, 0.26, (226, 220, 200)), (0.38, 0.30, (206, 200, 184)), (0.72, 0.24, (220, 214, 196))]:
        X, Y = x + w * tx_, y + h * 0.66
        TW = w * tw_
        d.polygon([(X, Y), (X + TW / 2, Y - h * 0.30), (X + TW, Y)], fill=col, outline=(90, 88, 80))
        d.polygon([(X + TW * 0.38, Y), (X + TW / 2, Y - h * 0.19), (X + TW * 0.62, Y)], fill=(120, 116, 106))
    # flood ripples
    for i in range(3):
        wy = y + h * (0.76 + i * 0.09)
        d.arc([x + 8 + i * 14, wy, x + w * 0.5, wy + 7], 0, 180, fill=(210, 226, 238), width=2)
        d.arc([x + w * 0.5 + i * 10, wy + 3, x + w - 8, wy + 10], 0, 180, fill=(210, 226, 238), width=2)

def scene_nepal(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(186, 206, 226))
    # peaks
    d.polygon([(x, y + h * 0.62), (x + w * 0.26, y + h * 0.10), (x + w * 0.50, y + h * 0.62)], fill=(240, 244, 248), outline=(140, 155, 175))
    d.polygon([(x + w * 0.36, y + h * 0.62), (x + w * 0.62, y + h * 0.20), (x + w * 0.88, y + h * 0.62)], fill=(228, 234, 242), outline=(140, 155, 175))
    d.polygon([(x + w * 0.20, y + h * 0.24), (x + w * 0.26, y + h * 0.10), (x + w * 0.33, y + h * 0.26)], fill=(255, 255, 255))
    # broken glacier chunk
    d.polygon([(x + w * 0.55, y + h * 0.30), (x + w * 0.64, y + h * 0.26), (x + w * 0.66, y + h * 0.38), (x + w * 0.56, y + h * 0.40)], fill=(250, 252, 255), outline=(140, 155, 175))
    d.line([(x + w * 0.60, y + h * 0.40), (x + w * 0.58, y + h * 0.52)], fill=(120, 140, 165), width=2)
    # torrent
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(110, 140, 165))
    d.polygon([(x + w * 0.44, y + h * 0.62), (x + w * 0.58, y + h * 0.62), (x + w * 0.68, y + h), (x + w * 0.34, y + h)], fill=(168, 196, 216))
    for i in range(3):
        wy = y + h * (0.70 + i * 0.10)
        d.arc([x + w * (0.36 + i * 0.05), wy, x + w * (0.62 + i * 0.05), wy + 7], 0, 180, fill=(235, 244, 250), width=2)
    # houses on the bank
    for hx, hw in [(0.06, 0.13), (0.80, 0.15)]:
        X, Y = x + w * hx, y + h * 0.62
        d.rectangle([X, Y - h * 0.13, X + w * hw, Y], fill=(196, 168, 128), outline=INK)
        d.polygon([(X - 2, Y - h * 0.13), (X + w * hw / 2, Y - h * 0.22), (X + w * hw + 2, Y - h * 0.13)], fill=(150, 60, 48))

def scene_train(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 220, 232))
    d.rectangle([x, y + h * 0.74, x + w, y + h], fill=(150, 146, 134))
    # port cranes behind
    for cxx in (0.08, 0.24):
        X = x + w * cxx
        d.line([(X, y + h * 0.74), (X, y + h * 0.18)], fill=(90, 96, 110), width=3)
        d.line([(X, y + h * 0.18), (X + w * 0.13, y + h * 0.18)], fill=(90, 96, 110), width=3)
    # armoured train
    ty = y + h * 0.52
    d.rectangle([x + w * 0.30, ty, x + w * 0.97, ty + h * 0.20], fill=(38, 66, 44), outline=(16, 30, 20))
    d.rectangle([x + w * 0.30, ty, x + w * 0.97, ty + h * 0.055], fill=(28, 50, 34))
    for i in range(6):
        wx = x + w * (0.36 + i * 0.10)
        d.rectangle([wx, ty + h * 0.075, wx + w * 0.055, ty + h * 0.14], fill=(240, 226, 150))
    d.polygon([(x + w * 0.97, ty + h * 0.02), (x + w * 1.0, ty + h * 0.10), (x + w * 0.97, ty + h * 0.20)], fill=(30, 54, 36))
    for i in range(5):
        wx = x + w * (0.36 + i * 0.12)
        d.ellipse([wx, ty + h * 0.185, wx + w * 0.05, ty + h * 0.185 + w * 0.05], fill=(22, 22, 24))
    d.line([(x + w * 0.26, ty + h * 0.245), (x + w, ty + h * 0.245)], fill=(70, 66, 60), width=2)
    # two flags
    for fx, col in [(0.335, (216, 40, 46)), (0.375, (200, 30, 40))]:
        X = x + w * fx
        d.line([(X, ty - h * 0.16), (X, ty)], fill=INK, width=1)
        d.rectangle([X, ty - h * 0.16, X + w * 0.028, ty - h * 0.095], fill=col)

def scene_congo(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 216, 178))
    # hills
    d.polygon([(x, y + h * 0.55), (x + w * 0.30, y + h * 0.28), (x + w * 0.58, y + h * 0.55)], fill=(120, 152, 92))
    d.polygon([(x + w * 0.42, y + h * 0.55), (x + w * 0.72, y + h * 0.24), (x + w, y + h * 0.55)], fill=(104, 138, 80))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(178, 156, 110))
    # river bend
    d.polygon([(x + w * 0.55, y + h), (x + w * 0.72, y + h * 0.60), (x + w * 0.82, y + h * 0.60), (x + w * 0.72, y + h)], fill=(110, 150, 190))
    # walking figures with bundles
    for fx, col in [(0.14, (190, 90, 40)), (0.26, (60, 100, 170)), (0.38, (170, 60, 90))]:
        X, Y = x + w * fx, y + h * 0.66
        d.ellipse([X, Y, X + 6, Y + 6], fill=(110, 76, 50), outline=INK)
        d.line([(X + 3, Y + 6), (X + 3, Y + h * 0.16)], fill=col, width=4)
        d.line([(X + 3, Y + h * 0.16), (X, Y + h * 0.28)], fill=INK, width=2)
        d.line([(X + 3, Y + h * 0.16), (X + 7, Y + h * 0.28)], fill=INK, width=2)
        d.rectangle([X - 2, Y - 6, X + 8, Y - 1], fill=(236, 226, 190), outline=INK)
    # smoke on the horizon
    for i, (sx, sy, r) in enumerate([(0.88, 0.30, 5), (0.91, 0.20, 7), (0.94, 0.10, 9)]):
        d.ellipse([x + w * sx - r, y + h * sy - r, x + w * sx + r, y + h * sy + r], fill=(120, 116, 108))

def scene_brazil(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 216, 236))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(150, 170, 130))
    # Brasilia congress: twin towers, bowl and dome
    cx = x + w * 0.50
    for sgn in (-1, 1):
        tx = cx + sgn * w * 0.055
        d.rectangle([tx - w * 0.035, y + h * 0.26, tx + w * 0.035, y + h * 0.78], fill=(238, 236, 228), outline=INK)
        for i in range(5):
            wy = y + h * (0.32 + i * 0.09)
            d.line([(tx - w * 0.035, wy), (tx + w * 0.035, wy)], fill=(160, 160, 150), width=1)
    d.rectangle([cx - w * 0.30, y + h * 0.70, cx + w * 0.30, y + h * 0.78], fill=(232, 230, 220), outline=INK)
    d.pieslice([cx - w * 0.27, y + h * 0.52, cx - w * 0.05, y + h * 0.74], 180, 360, fill=(226, 224, 214), outline=INK)  # bowl
    d.pieslice([cx + w * 0.06, y + h * 0.56, cx + w * 0.26, y + h * 0.76], 180, 360, fill=(226, 224, 214), outline=INK)   # dome
    # shield
    sx, sy = x + w * 0.86, y + h * 0.16
    d.polygon([(sx - 10, sy), (sx + 10, sy), (sx + 10, sy + 12), (sx, sy + 22), (sx - 10, sy + 12)], fill=BLUE, outline=(240, 240, 240))
    d.text((sx - 4, sy + 3), "§", font=SANS_B(10), fill=(255, 255, 255))

def scene_quakehouse(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 216, 232))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=SEA)
    # house on the shore
    bx, by, bw, bh = x + w * 0.10, y + h * 0.34, w * 0.36, h * 0.28
    d.rectangle([x, y + h * 0.58, x + w * 0.55, y + h * 0.62], fill=SAND)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(240, 236, 224), outline=INK)
    d.polygon([(bx - 3, by), (bx + bw / 2, by - h * 0.13), (bx + bw + 3, by)], fill=(170, 70, 50))
    d.rectangle([bx + bw * 0.38, by + bh * 0.45, bx + bw * 0.60, by + bh], fill=(100, 76, 54))
    d.rectangle([bx + bw * 0.10, by + bh * 0.22, bx + bw * 0.28, by + bh * 0.55], fill=SKY, outline=INK)
    # seismic trace
    pts = []
    for i in range(41):
        t = i / 40.0
        amp = 0.03 + 0.30 * math.exp(-((t - 0.45) ** 2) / 0.008)
        pts.append((x + w * (0.56 + t * 0.42), y + h * (0.40 + amp * math.sin(t * 55))))
    d.line(pts, fill=RED, width=2)
    d.line([(x + w * 0.56, y + h * 0.40), (x + w * 0.98, y + h * 0.40)], fill=(150, 160, 170), width=1)
    # wave arcs
    for i in range(2):
        wy = y + h * (0.72 + i * 0.12)
        d.arc([x + w * 0.60 + i * 8, wy, x + w * 0.95, wy + 7], 0, 180, fill=(240, 248, 252), width=2)

def scene_clipper(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 30))
    # stars
    for i, (sx, sy) in enumerate([(0.06, 0.14), (0.20, 0.30), (0.88, 0.10), (0.70, 0.06), (0.55, 0.20), (0.94, 0.34)]):
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2.5, y + h * sy + 2.5], fill=(240, 240, 250))
    # earth: a planet disc kept fully inside the frame
    pcx, pcy, pr = x + w * 0.13, y + h * 0.66, h * 0.30
    d.ellipse([pcx - pr, pcy - pr, pcx + pr, pcy + pr], fill=(52, 104, 178), outline=(140, 180, 230))
    d.ellipse([pcx - pr * 0.55, pcy - pr * 0.45, pcx - pr * 0.05, pcy - pr * 0.05], fill=(74, 130, 84))
    d.ellipse([pcx + pr * 0.10, pcy + pr * 0.05, pcx + pr * 0.55, pcy + pr * 0.45], fill=(74, 130, 84))
    # trajectory arc
    pts = []
    for i in range(21):
        t = i / 20.0
        pts.append((x + w * (0.30 + 0.62 * t), y + h * (0.72 - 0.52 * math.sin(t * math.pi * 0.62))))
    for i in range(0, 20, 2):
        d.line([pts[i], pts[i + 1]], fill=(240, 200, 90), width=2)
    # spacecraft with wide solar wings
    cx, cy = pts[13]
    d.rectangle([cx - w * 0.11, cy - 3, cx - w * 0.03, cy + 3], fill=(52, 84, 160), outline=(150, 170, 220))
    d.rectangle([cx + w * 0.03, cy - 3, cx + w * 0.11, cy + 3], fill=(52, 84, 160), outline=(150, 170, 220))
    d.rectangle([cx - w * 0.028, cy - 6, cx + w * 0.028, cy + 6], fill=(226, 224, 216), outline=INK)
    d.ellipse([cx - 3, cy - 12, cx + 3, cy - 6], fill=(226, 224, 216), outline=INK)
    _jt = "JUPITER 2030 →"
    d.text((x + w - tw(SANS_B(7), _jt) - 4, y + h - 11), _jt, font=SANS_B(7), fill=(200, 210, 235))

# ------------------------------------------------------------- world map ----
MAP_POLYS = [
    [(18, 26), (52, 12), (104, 10), (150, 18), (168, 30), (150, 40), (128, 36), (118, 48), (100, 52), (84, 44), (70, 54), (54, 40), (40, 30)],
    [(104, 56), (124, 52), (140, 60), (136, 78), (122, 88), (110, 76), (102, 64)],
    [(296, 22), (318, 14), (338, 22), (334, 34), (316, 36), (300, 32)],
    [(300, 42), (330, 40), (352, 48), (356, 68), (344, 86), (322, 88), (306, 66), (298, 52)],
    [(356, 26), (392, 18), (448, 14), (520, 16), (566, 28), (560, 42), (520, 40), (492, 48), (452, 44), (420, 50), (392, 44), (366, 38)],
    [(452, 52), (478, 50), (496, 58), (486, 68), (462, 66), (450, 60)],
    [(520, 66), (556, 62), (574, 72), (560, 84), (532, 82), (520, 74)],
]
MAP_PINS = [  # (story no, fx, fy) on the 640x92 stylised map
    (1, 0.545, 0.24), (2, 0.935, 0.42), (3, 0.672, 0.44), (4, 0.205, 0.30),
    (5, 0.487, 0.235), (6, 0.225, 0.36), (7, 0.572, 0.415), (8, 0.700, 0.375),
    (9, 0.815, 0.315), (10, 0.515, 0.60), (11, 0.195, 0.755), (12, 0.868, 0.775),
    (13, 0.452, 0.50),
]

def world_map(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(203, 218, 231))
    sx, sy = w / 640.0, h / 92.0
    for poly in MAP_POLYS:
        pts = [(x + px * sx, y + py * sy) for px, py in poly]
        d.polygon(pts, fill=(166, 186, 156), outline=(108, 128, 98))
    for n, fx, fy in MAP_PINS:
        px, py = x + w * fx, y + h * fy
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=NAVY, outline=(255, 255, 255))
        s = str(n)
        f = SANS_B(8 if n < 10 else 7)
        d.text((px - tw(f, s) / 2, py - 4.5), s, font=f, fill=CREAM)


# ------------------------------------------------------------ top strip -----
d.rectangle([0, 0, W, 20], fill=INK)
d.text((18, 5), "THURSDAY · 3 DECEMBER 2026 · ALL TIMES UTC", font=SANS_B(8.5), fill=CREAM)
_r = "29 SOURCED STORIES · 13 DRAWN SCENES · 16 IN BRIEF"
d.text((W - 18 - tw(SANS_B(8.5), _r), 5), _r, font=SANS_B(8.5), fill=GOLD)

# -------------------------------------------------------------- masthead ----
d.rectangle([0, 20, W, 96], fill=NAVY)
d.text((18, 28), "ONE PAGE · THE WHOLE WORLD", font=SANS_B(9.5), fill=GOLD)
TITLE = "The Thursday Ledger"
tf = SERIF_B(44)
d.text((16, 40), TITLE, font=tf, fill=CREAM)
# compass rose at right of masthead
cx, cy = W - 46, 60
for ang, ln in [(0, 17), (90, 17), (180, 17), (270, 17), (45, 10), (135, 10), (225, 10), (315, 10)]:
    a = math.radians(ang)
    d.line([(cx, cy), (cx + ln * math.cos(a), cy - ln * math.sin(a))], fill=GOLD if ang % 90 == 0 else (150, 160, 185), width=2)
d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=CREAM)
d.text((cx - 3, cy - 33), "N", font=SANS_B(9), fill=CREAM)

# --------------------------------------------------------- headline strip ---
d.rectangle([0, 96, W, 118], fill=RED)
hs = "Kyiv mall hit by drone  ·  November breaches 2°C mark  ·  India backs 850-seat house  ·  Europa Clipper flies past Earth"
hf = SANS_B(11)
d.text(((W - tw(hf, hs)) / 2, 101), hs, font=hf, fill=(255, 255, 255))

# ------------------------------------------------------------ numbers strip -
NY = 124
d.text((18, NY + 2), "THURSDAY", font=SERIF_B(13), fill=INK)
d.text((18, NY + 17), "IN NUMBERS", font=SERIF_B(13), fill=INK)
NUMS = [
    ("4", "1", "killed in Kyiv shopping", "mall drone strike"),
    ("+2.05°C", "2", "November global heat", "above pre-industrial"),
    ("550→850", "3", "India lower-house seat cap", "backed by upper house"),
    ("181,000", "4", "new US jobless filings,", "lowest since May 1969"),
    ("4,902", "7", "displaced Gaza families", "hit by winter flooding"),
    ("3,915", "8", "missing from Nepal flood", "now declared dead"),
]
nx = 118
for val, sup, l1, l2 in NUMS:
    vf = SERIF_B(21)
    d.text((nx, NY), val, font=vf, fill=RED)
    d.text((nx + tw(vf, val) + 1, NY), sup, font=SANS_B(9), fill=INK)
    d.text((nx, NY + 26), l1, font=SANS(8), fill=INK)
    d.text((nx, NY + 36), l2, font=SANS(8), fill=INK)
    nx += 152
hline(18, W - 18, NY + 50, INK, 2)

# ----------------------------------------------------------------- heroes ---
HY = 182
HW3 = 322
def hero(x, n, scene, chip_txt, kick, head, deck, why, src, kind):
    panel(x, HY, HW3, 196, fill=(250, 247, 238))
    scene(x + 8, HY + 8, HW3 - 16, 66)
    num_badge(x + 16, HY + 16, n)
    chip(x + HW3 - 8 - (tw(SANS_B(8.5), chip_txt) + 10), HY + 8, chip_txt)
    kicker(x + 8, HY + 80, kick)
    yy = text_block(x + 8, HY + 92, head, SERIF_B(16.5), HW3 - 16, 19, max_lines=2)
    yy = text_block(x + 8, yy + 2, deck, SANS(9.5), HW3 - 16, 12, max_lines=3)
    d.text((x + 8, yy + 2), "WHY IT MATTERS: ", font=SANS_B(8.5), fill=RED)
    w1 = tw(SANS_B(8.5), "WHY IT MATTERS: ")
    wl = wrap(why, SANS(8.5), HW3 - 16 - w1)
    if wl:
        d.text((x + 8 + w1, yy + 2), wl[0], font=SANS(8.5), fill=INK)
        for i, ln in enumerate(wl[1:2], 1):
            d.text((x + 8, yy + 2 + i * 10.5), ln, font=SANS(8.5), fill=INK)
    d.text((x + 8, HY + 182), src, font=SERIF_I(8.5), fill=FAINT)
    tag(x + HW3 - 8, HY + 180, kind, kind)

hero(18, 1, scene_mall, "4 KILLED", "UKRAINE · WAR",
     "Russian drone strikes Kyiv shopping mall, killing four",
     "A daytime drone hit Obolon's Oasis mall minutes after an all-clear; five died across Kyiv and 30+ were hurt.",
     "Third straight day of daytime Kyiv strikes, hitting right above a busy metro hub.",
     "AP · Reuters · Kyiv Independent", "CONFIRMED")
hero(351, 2, scene_climate, "+2.05°C", "GLOBAL · CLIMATE",
     "November crosses 2°C heat mark for first time",
     "Preliminary Copernicus data puts November 2.05°C above pre-industrial levels — a first for any month.",
     "One month is not the long-term Paris limit, yet the margin keeps shrinking.",
     "AFP · Copernicus · Sci. American", "CONFIRMED")
hero(684, 3, scene_india, "550 → 850", "INDIA · PARLIAMENT",
     "India's upper house backs bill to enlarge parliament",
     "Lawmakers voted 177–65 to allow the lower house to grow to 850 seats before 2029 elections.",
     "State legislatures must still ratify the bill for India's growing population.",
     "Reuters · The Hindu", "CONFIRMED")

# ------------------------------------------------------------------ cards ---
CARDS = [
    (4, scene_jobs, "SINCE 1969", "US · ECONOMY",
     "US jobless claims fall to lowest since 1969",
     "Weekly filings dropped 10,000 to 181,000, showing a remarkably tight labor market.",
     "US Labor · Reuters", "OFFICIAL"),
    (5, scene_visa, "8 STEPS", "EUROPE · DIPLOMACY",
     "EU ministers agree to curb Russian visas",
     "Eight-step plan cuts non-essential Russian travel across Europe to a minimum.",
     "EU Council · Reuters", "OFFICIAL"),
    (6, scene_chip, "CHINA CHIPS", "US · TECH",
     "US Senate questions Nvidia chief on chips",
     "Huang concedes chips were smuggled into China, vows new compliance chiefs.",
     "USA Today · Le Monde", "CONFIRMED"),
    (7, scene_gaza, "4,902 FAMILIES", "GAZA · HUMANITARIAN",
     "Winter storm floods 67 Gaza tent camps",
     "Heavy rain swamped displaced shelters, affecting 4,902 families across the strip.",
     "Anadolu · Save the Children", "REPORTED"),
    (8, scene_nepal, "3,915 DEAD", "NEPAL · DISASTER",
     "Nepal lists 3,915 flood missing as dead",
     "Officials formally classify 3,292 Nepalis and 623 foreigners from August glacier floods.",
     "CNN · AP", "CONFIRMED"),
    (9, scene_train, "VISIT ENDS", "CHINA · N. KOREA",
     "Kim Jong Un wraps three-day China visit",
     "Tours Tianjin port and smart factory before boarding his armored train home.",
     "AP · KCNA · Reuters", "CONFIRMED"),
    (10, scene_congo, "6,000 FLED", "AFRICA · HUMANITARIAN",
     "Rebels force thousands to flee DR Congo",
     "Kabila-led rebels seized Luvungi; some 6,000 crossed into Burundi in days.",
     "BBC · ICRC", "REPORTED"),
    (11, scene_brazil, "ENACTED", "BRAZIL · POLITICS",
     "Brazil enacts sweeping security amendment",
     "Congress enacts unified national policing and tougher anti-gang laws.",
     "UPI · Agência Brasil", "CONFIRMED"),
    (12, scene_quakehouse, "M5.3 QUAKE", "AUSTRALIA · DISASTER",
     "M5.3 quake shakes Queensland coast",
     "Shallow offshore tremor off Mackay; 1,100+ felt reports, no tsunami threat.",
     "Geosci. Aust. · ABC", "OFFICIAL"),
    (13, scene_clipper, "20:14 UTC", "SPACE · SCIENCE",
     "NASA Europa Clipper completes Earth flyby",
     "Passed ~3,200 km off Africa, calibrating nine instruments toward Jupiter.",
     "NASA", "OFFICIAL"),
]
CY0 = 388
CW5, CH5, GAP = 191, 148, 8
for idx, (n, scene, chip_txt, kick, head, deck, src, kind) in enumerate(CARDS):
    cx = 18 + (idx % 5) * (CW5 + GAP)
    cy = CY0 + (idx // 5) * (CH5 + 8)
    panel(cx, cy, CW5, CH5, fill=(250, 247, 238))
    scene(cx + 5, cy + 5, CW5 - 10, 40)
    num_badge(cx + 13, cy + 13, n)
    chip(cx + CW5 - 5 - (tw(SANS_B(8), chip_txt) + 9), cy + 5, chip_txt, font=SANS_B(8))
    kicker(cx + 6, cy + 49, kick, font=SANS_B(7.5))
    yy = text_block(cx + 6, cy + 60, head, SERIF_B(12.5), CW5 - 12, 14.5, max_lines=2)
    text_block(cx + 6, yy + 1, deck, SANS(8.5), CW5 - 12, 10.5, max_lines=3)
    d.text((cx + 6, cy + CH5 - 13), src, font=SERIF_I(7.5), fill=FAINT)
    tag(cx + CW5 - 6, cy + CH5 - 14, kind, kind)

# ------------------------------------------------------------- bottom band --
BY = 712
panel(18, BY, 494, 218, fill=(250, 247, 238))
d.text((26, BY + 7), "THE DAY ON THE MAP", font=SANS_B(10.5), fill=INK)
d.text((26 + tw(SANS_B(10.5), "THE DAY ON THE MAP") + 10, BY + 8), "PINS 1–13", font=SANS(8.5), fill=FAINT)
world_map(26, BY + 26, 478, 150)
text_block(26, BY + 182, "Pins match stories 1–13. Pin 2 is global; pin 13 marks the Atlantic flyby, west of Africa.", SANS(8.5), 478, 11, max_lines=2)
text_block(26, BY + 204, "Map is a stylised sketch, not to scale.", SERIF_I(8), 478, 10, color=FAINT, max_lines=1)

panel(524, BY, 482, 218, fill=(250, 247, 238))
d.text((532, BY + 7), "ALSO ON THURSDAY 3 DECEMBER", font=SANS_B(10.5), fill=INK)
_r2 = "16 MORE STORIES · ALL SOURCED"
d.text((524 + 482 - 8 - tw(SANS_B(8), _r2), BY + 8), _r2, font=SANS_B(8), fill=RED)
BRIEFS = [
    ("CLIMATE", "UN agency forecasts strongest El Niño since 1950", "WMO"),
    ("SAUDI", "Houthi missile debris hits Riyadh tower; 4 hurt", "SPA · REUTERS"),
    ("EU · META", "Commission faults Meta on AI scam ads", "EU COMM."),
    ("DENMARK", "Joins France's nuclear deterrence pact in Paris", "REUTERS"),
    ("HAITI", "Joint force retakes Carrefour power plant", "AP · REUTERS"),
    ("US POLICY", "Trump signs bipartisan energy permitting law", "REUTERS · AP"),
    ("ARGENTINA", "BHP & Lundin approve $8.7B copper-gold mine", "WSJ"),
    ("OIL", "Brent crude falls 2.5% to $92.94 on US supply", "REUTERS"),
    ("MARKETS", "Wall St closes mixed; Nasdaq +0.3%, Dow −0.2%", "NASDAQ"),
    ("JAPAN", "Yen breaches 161/dollar; US–Japan hold FX talks", "NIKKEI"),
    ("ISRAEL", "Six MPs back Eisenkot bid to oust Netanyahu", "REUTERS"),
    ("LEBANON", "Hezbollah supporters clash with army in Beirut", "NNA · XINHUA"),
    ("IRAN", "Guards allege Hormuz mine; US sees no proof", "REUTERS · CLAIM"),
    ("MALAYSIA", "High Court acquits ex-PM Muhyiddin of sedition", "BERNAMA"),
    ("ETHIOPIA", "Parliament ratifies executive presidency overhaul", "REUTERS · BBC"),
    ("CHESS", "World Championship Game 8 drawn; Sindarov 5–3", "FIDE"),
]
def brief_col(x, y, w, items):
    for lab, txt, src in items:
        d.text((x, y), lab, font=SANS_B(8), fill=RED)
        lw = tw(SANS_B(8), lab + " ")
        lines = wrap(txt, SANS(8.5), w - lw)
        if lines:
            d.text((x + lw, y), lines[0], font=SANS(8.5), fill=INK)
            for i, ln in enumerate(lines[1:], 1):
                d.text((x, y + i * 10.5), ln, font=SANS(8.5), fill=INK)
        yy = y + max(1, len(lines)) * 10.5
        sw = tw(SERIF_I(7), src)
        last_w = tw(SANS(8.5), lines[-1]) if lines else 0
        if lines and len(lines) > 1:
            last_w = tw(SANS(8.5), lines[-1])
        elif lines:
            last_w = lw + tw(SANS(8.5), lines[0])
        if last_w + sw + 8 <= w:
            d.text((x + w - sw, yy - 9.5), src, font=SERIF_I(7), fill=FAINT)
            y = yy + 3.5
        else:
            d.text((x + w - sw, yy + 0.5), src, font=SERIF_I(7), fill=FAINT)
            y = yy + 12
    return y
brief_col(532, BY + 28, 232, BRIEFS[:8])
brief_col(772, BY + 28, 226, BRIEFS[8:])
vline(766, BY + 28, BY + 208, FAINT, 1)

# ----------------------------------------------------------------- footer ---
FY = 940
hline(18, W - 18, FY, INK, 1)
d.rectangle([18, FY + 8, 126, FY + 22], fill=RED)
d.text((23, FY + 11), "EXCLUDED · NOT 3 DEC", font=SANS_B(7), fill=(255, 255, 255))
d.text((132, FY + 10), "1 Dec: India lower-house passes the delimitation package · 2 Dec: BHP–Lundin take their final investment decision · 29 Nov: CENTCOM destroys an IRGC mine-laying drone", font=SANS(8.5), fill=INK)
d.text((18, FY + 30), "Sources: Reuters · AP · AFP · CNN · BBC · USA Today · Le Monde · NASA · WMO · Copernicus · US Labor Dept · EU Council · Geoscience Australia · WSJ · FIDE.  Full citations in stories.md.", font=SERIF_I(9), fill=FAINT)
d.text((18, FY + 44), "All 29 stories occurred or broke on Thursday 3 December 2026 (any time zone). Illustrations are drawn editorial artwork.", font=SERIF_I(9), fill=FAINT)
key = "CONFIRMED 2+ outlets · OFFICIAL agency/data · REPORTED aid/local tally · CLAIM unverified"
d.text((W - 18 - tw(SANS_B(8), key), FY + 62), key, font=SANS_B(8), fill=FAINT)

# Newsprint grain (fixed seed -> deterministic output)
import random as _rnd
_rng = _rnd.Random(20261203)
_px = img.load()
for _yy in range(H):
    for _xx in range(W):
        _n = _rng.randint(-1, 1)
        _r, _g, _b = _px[_xx, _yy]
        _px[_xx, _yy] = (max(0, min(255, _r + _n)), max(0, min(255, _g + _n)), max(0, min(255, _b + _n)))

_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(_out, optimize=True)
print("saved entry.png", os.path.getsize(_out), "bytes")
