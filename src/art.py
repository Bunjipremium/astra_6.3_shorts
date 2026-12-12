"""Vector artwork. Track coordinates are metres. The car drawing uses centimetres."""

import math
import random
from functools import lru_cache

import numpy as np
import skia as sk

from .episode import ROOT
from .traffic import LENGTH

R = LENGTH / (2 * math.pi)
PAPER = 0xFFF6FAFF
GOLD = 0xFFFFCF26
RED = 0xFFFF5449
MINT = 0xFF54F7C2
ICE = 0xFFABDFFC
DARK = 0xFF061323
LINEAR = sk.SamplingOptions(sk.FilterMode.kLinear)
RECT = sk.Rect.MakeXYWH
FONTS = ROOT / "assets/fonts"
BOLD, ITALIC = [
    sk.Typeface.MakeFromFile(str(FONTS / f"BarlowCondensed-{name}.ttf"))
    for name in ("ExtraBold", "BoldItalic")
]


def alpha(col, a):
    return int(max(0, min(255, a * 255))) << 24 | (col & 0xFFFFFF)


def ink(col, width=0):
    p = sk.Paint(AntiAlias=True)
    if isinstance(col, sk.Shader):
        p.setShader(col)
    else:
        p.setColor(col)
    if width:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(width)
        p.setStrokeCap(sk.Paint.kRound_Cap)
    return p


def grad(a, b, *colors):
    return sk.GradientShader.MakeLinear([a, b], colors)


def rect(c, x, y, w, h, col, r=0, width=0):
    c.drawRoundRect(RECT(x, y, w, h), r, r, ink(col, width))


def poly(c, pts, col, width=0):
    path = sk.Path()
    path.moveTo(*pts[0])
    for pt in pts[1:]:
        path.lineTo(*pt)
    if not width:
        path.close()
    c.drawPath(path, ink(col, width))


def dot(c, x, y, r, col, width=0):
    c.drawCircle(x, y, r, ink(col, width))


def glow(c, x, y, r, col, a=1.0, ratio=1.0):
    c.save()
    c.translate(x, y)
    c.scale(1, ratio)
    shader = sk.GradientShader.MakeRadial(
        (0, 0), r, [alpha(col, a), alpha(col, a * 0.36), alpha(col, 0)], [0, 0.45, 1]
    )
    dot(c, 0, 0, r, shader)
    c.restore()


def arc(c, x, y, r, start, sweep, col, width):
    c.drawArc(RECT(x - r, y - r, 2 * r, 2 * r), start, sweep, False, ink(col, width))


def text(c, s, x, y, size, col=PAPER, limit=900, face=BOLD, stroke=0, align=0):
    f = sk.Font(face, size)
    f.setSubpixel(True)
    f.setHinting(sk.FontHinting.kNone)
    w = f.measureText(s)
    c.save()
    c.translate(x, y)
    c.scale(min(1.0, limit / max(1, w)), 1.0)
    left = w * (align - 1) / 2
    if stroke:
        p = ink(0xE8020915, stroke)
        p.setStrokeJoin(sk.Paint.kRound_Join)
        c.drawString(s, left, 0, f, p)
    c.drawString(s, left, 0, f, ink(col))
    c.restore()


def pine(c, rnd, x, y, r):
    c.save()
    c.translate(x, y)
    c.scale(r, r)
    glow(c, 0.44, 0.69, 1.9, 0xFF011427, 0.88)
    c.rotate(rnd.randrange(360))
    for j in range(3):
        c.rotate(22)
        shade = [0xFF0B243C, 0xFF143650, 0xFF244963][j]
        snow = [0xFF477392, 0xFF729CBB, 0xFFB4DBF1][j]
        for i in range(8):
            c.rotate(45)
            h = rnd.uniform(0.75, 1.22)
            poly(c, [(-0.33, 0.23), (0, h), (0.32, 0.23), (0, -0.25)], shade)
            poly(c, [(-0.2, 0.36), (-0.07, h * 0.91), (0.11, 0.29), (0, 0)], snow)
            poly(c, [(0, 0.26), (0.14, h * 0.73), (0.25, 0.28)], 0x66496780)
        c.scale(0.69, 0.69)
    dot(c, 0, 0, 0.32, 0xFFDCEFFF)
    c.restore()


def lamp(c, r):
    glow(c, 0, -r, 8, 0xFFFF9128, 0.35)
    glow(c, 0, -r, 3.8, 0xFFFFAC47, 0.6)
    rect(c, -0.26, -r - 1.6, 0.52, 1.9, 0xFF0F2841, 0.14)
    rect(c, -0.14, -r - 1.7, 0.16, 1.9, 0xFF7FA4C1, 0.06)
    rect(c, -0.76, -r - 0.25, 1.52, 0.49, 0xFFFFE3AC, 0.16)
    glow(c, 0, -r, 1.6, 0xFFFFB053, 0.93)
    rect(c, -0.56, -r - 0.12, 1.12, 0.24, 0xFFFFFFF2, 0.09)


def circuit():
    size = 4096
    surface = sk.Surface(size, size)
    c = surface.getCanvas()
    c.clear(0xFF132D49)
    c.translate(size / 2, size / 2)
    c.scale(size / 184, size / 184)
    rnd = random.Random(421)
    dot(
        c,
        0,
        0,
        99,
        sk.GradientShader.MakeRadial(
            (0, 0), 95, [0xFF123552, 0xFF3B6C8F, 0xFF25506F, 0xFF081E33], [0, 0.46, 0.74, 1]
        ),
    )
    for _ in range(720):
        x, y = rnd.uniform(-80, 80), rnd.uniform(-92, 92)
        dot(c, x, y, rnd.uniform(1, 7), rnd.choice([0x08389DE9, 0x0BDBF8FF, 0x0B091424]))
    for _ in range(850):
        a = rnd.random() * math.tau
        d = rnd.uniform(55, 96)
        pine(c, rnd, math.cos(a) * d, math.sin(a) * d, rnd.uniform(1.2, min(4.6, d - 51)))
    for _ in range(115):
        a = rnd.random() * math.tau
        d = rnd.uniform(25, 34)
        pine(c, rnd, math.cos(a) * d, math.sin(a) * d, rnd.uniform(1.2, 3.2))
    # Clear the infield for measurements, with survey markings in the ice.
    dot(
        c,
        0,
        0,
        35,
        sk.GradientShader.MakeRadial(
            (0, 0), 35, [0xFF051426, 0xFF0A2036, 0x000B1C32], [0, 0.57, 1]
        ),
    )
    for r in (16, 20, 24, 29):
        dot(c, 0, 0, r, 0x265FBCE9, 0.08)
    for i in range(120):
        c.rotate(3)
        rect(c, -0.05, -24, 0.10, 1.2 if i % 5 == 0 else 0.44, 0x4FA2D7FF)
    for w, col in [
        (12, 0x77132C44),
        (10.7, 0xFF60819B),
        (10.2, 0xFFAAC9DC),
        (9.5, 0xFF4F647D),
        (8.7, 0xFF0D1929),
        (7.5, 0xFF28394D),
        (6.4, 0xFF1F2C3D),
        (3.8, 0xFF1B2737),
    ]:
        dot(c, 0, 0, R, col, w)
    for i in range(155):
        start = rnd.uniform(0, 360)
        arc(
            c,
            0,
            0,
            R + rnd.choice([-1, 1]) * rnd.uniform(0.38, 1.27),
            start,
            rnd.uniform(6, 87),
            rnd.choice([0x13011324, 0x16ABC8D6, 0x1B101328]),
            rnd.uniform(0.04, 0.21),
        )
    for sign in (-1, 1):
        dot(c, 0, 0, R + sign * 3.1, 0xFFB9CDDB, 0.12)
        dot(c, 0, 0, R + sign * 4.4, 0xFFC6DCEA, 0.16)
        for i in range(180):
            arc(
                c, 0, 0, R + sign * 3.65, 2 * i, 1.72, 0xFFB94D4B if i % 4 < 2 else 0xFFC9DCDF, 0.33
            )
    for i in range(60):
        c.rotate(6)
        for side in (-1, 1):
            rect(c, -0.19, -R + side * 4.45 - 0.17, 0.38, 0.34, 0xFF274768, 0.03)
            rect(c, -0.11, -R + side * 4.45 - 0.13, 0.22, 0.11, 0xFFBCE4FA)
        if i % 3 == 0:
            poly(c, [(-0.38, -R + 1.79), (0.32, -R + 2.17), (-0.38, -R + 2.55)], 0x93CCE8FA, 0.16)
        if i % 5 == 0:
            lamp(c, R + 4.8)
        if i % 5 == 2:
            c.save()
            c.translate(0, -R + 4.7)
            c.rotate(180)
            lamp(c, 0)
            c.restore()
    # Very fine grain is static in world space, even on tracking shots.
    pixels = surface.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)
    grain = np.random.default_rng(59).normal(0, 4, (size, size)).astype(np.int16)
    for i in range(3):
        pixels[:, :, i] = (pixels[:, :, i] + grain).clip(0, 255)
    return sk.Image.fromarray(
        pixels,
        colorType=sk.ColorType.kBGRA_8888_ColorType,
        alphaType=sk.AlphaType.kPremul_AlphaType,
        copy=True,
    )


@lru_cache(maxsize=1)
def backgrounds():
    large = circuit()
    med = large.resize(2048, 2048, LINEAR)
    return large, med, med.resize(1024, 1024, LINEAR)


@lru_cache(maxsize=8)
def car(yellow, braking, lights=False):
    # +X points forward. Layered bodywork, glass, door mirrors and light spill.
    s = sk.Surface(1180, 560)
    c = s.getCanvas()
    c.clear(0)
    c.translate(430, 280)
    base, mid, hi = (
        (0xFFE88B05, 0xFFFFC400, 0xFFFFE556) if yellow else (0xFF6685A6, 0xFFBDD3E5, 0xFFF0F9FF)
    )
    if lights:
        for side in (-1, 1):
            c.save()
            c.scale(1, side)
            poly(
                c,
                [(204, 51), (688, -15), (700, 205), (210, 85)],
                grad((209, 65), (696, 65), 0xABA3E4FF, 0x002C93FF),
            )
            glow(c, 254, 64, 146, 0xFF96ECFF, 0.65, 0.49)
            c.restore()
        return s.makeImageSnapshot()
    glow(c, -6, 19, 322, 0xFF000A16, 1, 0.54)
    for side in [-1, 1]:
        c.save()
        c.scale(1, side)
        rect(c, 109, 66, 73, 30, 0xFF010916, 7)
        rect(c, -166, 66, 73, 30, 0xFF010916, 7)
        if braking:
            glow(c, -238, 63, 149, 0xFFFF2121, 0.99, 0.73)
        else:
            glow(c, -223, 63, 48, 0xFFFC1638, 0.76)
        c.restore()
    rect(c, -225, -91, 448, 196, 0x9E030D16, 52)
    rect(c, -220, -93, 440, 186, grad((0, -93), (0, 93), hi, mid, mid, base), 49)
    rect(c, -220, -84, 423, 168, grad((0, -84), (0, 84), mid, hi, mid), 41)
    rect(c, -154, -85, 274, 170, 0xFF182A3A, 49)
    rect(c, -149, -80, 263, 160, grad((0, -86), (53, 74), 0xFF6D96B3, 0xFF163450, 0xFF061827), 38)
    poly(c, [(41, -65), (81, -79), (104, -68), (51, 53), (0, 56)], 0x3461A5CB)
    poly(c, [(-139, -48), (-104, -71), (-139, 29)], 0x4A91BCD6)
    for side in [-1, 1]:
        c.save()
        c.scale(1, side)
        poly(c, [(104, 62), (143, 70), (190, 61), (151, 58)], alpha(base, 0.62))
        poly(c, [(208, 28), (214, 45), (201, 72), (181, 80), (193, 49)], 0xFF162735)
        poly(c, [(212, 37), (209, 52), (198, 70), (188, 74), (199, 51)], 0xFFEEFDFF)
        rect(c, 65, 79, 16, 30, 0xFF07111D, 6)
        rect(c, 63, 91, 23, 22, mid, 7)
        rect(c, 76, 94, 6, 14, hi, 2)
        poly(c, [(-157, 72), (-89, 59), (26, 60), (119, 79)], mid, 6)
        rect(c, -53, 51, 9, 29, mid)
        rect(c, -207, 35, 18, 42, 0xFF55152A, 6)
        rect(c, -212, 36, 14, 39, 0xFFFF2426, 6)
        if braking:
            glow(c, -211, 55, 61, 0xFFFF3421, 1)
            rect(c, -214, 38, 10, 34, 0xFFFFEEE6, 4)
        glow(c, 205, 60, 37, 0xFFCDFFFF, 0.9)
        c.restore()
    rect(c, -98, -67, 142, 134, grad((0, -67), (0, 67), hi, mid, mid, base), 20)
    rect(c, -90, -63, 120, 5, alpha(PAPER, 0.47), 2)
    rect(c, -186, -77, 9, 154, base, 4)
    rect(c, -191, -75, 6, 150, hi, 4)
    rect(c, -158, -31, 6, 62, 0xFFFF1519 if braking else 0xFF741A29, 2)
    rect(c, 211, -24, 8, 48, 0xFF152433, 3)
    if yellow:
        for dy in (-12, 4):
            for x, w in [(-217, 57), (-96, 138), (120, 90)]:
                rect(c, x, dy, w, 8, 0xE71D2737, 2)
        dot(c, -29, 0, 47, DARK)
        text(c, "01", -30, 23, 68, PAPER, 80, ITALIC)
    return s.makeImageSnapshot()


@lru_cache(maxsize=16)
def sprite(yellow, braking, lights, small):
    img = car(yellow, braking, lights)
    if small:
        return img.resize(590, 280, LINEAR).resize(295, 140, LINEAR).resize(148, 70, LINEAR)
    return img
