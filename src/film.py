"""Camera, instrument overlays and the composited 9:16 frame."""

import math
import random

from . import traffic
from .art import (
    DARK,
    GOLD,
    ICE,
    ITALIC,
    LINEAR,
    MINT,
    PAPER,
    RECT,
    RED,
    R,
    alpha,
    arc,
    backgrounds,
    dot,
    glow,
    grad,
    poly,
    rect,
    sprite,
    text,
)
from .edit import clock, cues, ease, mix
from .episode import DURATION

X, Y = 518, 908
DEG = 360 / traffic.LENGTH
rng = random.Random(12)
FLAKES = [(rng.random() * 1080, rng.random() * 1920, rng.uniform(1, 4)) for i in range(165)]


def positions(state):
    for i, pos in enumerate(state.x):
        angle = pos / R
        yield i, R * math.sin(angle), -R * math.cos(angle), math.degrees(angle)


def draw_world(c, state, zoom, rotation, follow, ox=X, oy=Y, mark=True, gap=False):
    """Camera interpolates from a fixed overhead view to a tangent tracking shot."""
    c.save()
    c.translate(ox, oy)
    c.scale(zoom, zoom)
    c.rotate(rotation)
    c.translate(-follow[0], -follow[1])
    images = backgrounds()
    img = images[0 if zoom > 16 else 1 if zoom > 8 else 2]
    c.drawImageRect(img, RECT(-92, -92, 184, 184), LINEAR)
    dots = list(positions(state))
    for _, x, y, deg in dots:
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        c.drawImageRect(sprite(False, False, True, zoom < 15), RECT(-4.3, -2.8, 11.8, 5.6), LINEAR)
        c.restore()
    for i, x, y, deg in dots:
        braking = state.a[i] < -0.45 or state.v[i] < 1.5
        if braking:
            glow(c, x, y, 5.25, 0xFFFA1127, 0.58)
        if i == 0:
            glow(c, x, y, 6.6, GOLD, 0.42)
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        body = sprite(i == 0, braking, False, zoom < 15)
        c.drawImageRect(body, RECT(-4.3, -2.8, 11.8, 5.6), LINEAR)
        c.restore()
    if gap:
        # Measure between bumpers along the arc, not the chord.
        start = state.x[0] * DEG - 90 + traffic.CAR * DEG / 2
        span = state.gaps[0] * DEG
        arc(c, 0, 0, R, start + 0.7, max(0.1, span - 1.4), MINT, 0.18)
        for a in (start + 0.7, start + span - 0.7):
            c.save()
            c.rotate(a)
            rect(c, R - 0.62, -0.09, 1.24, 0.18, MINT, 0.08)
            c.restore()
    if mark and zoom < 27:
        _, x, y, _ = dots[0]
        dot(c, x, y, 3.54, GOLD, 0.33)
    c.restore()


def hit(c, x, y, col, scale=1):
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    for j in (0, -23):
        poly(
            c, [(-44, j - 25), (0, j), (44, j - 25), (44, j - 12), (0, j + 15), (-44, j - 12)], col
        )
    c.restore()


def plate(c, first, second, col=GOLD, at=0, t=1):
    k = ease(t - at, 0, 0.24)
    c.save()
    c.translate(X, 378)
    z = mix(0.94, 1, k)
    c.scale(z, z)
    accent = any(ch in second for ch in "ÄÖÜ")
    text(c, first, 0, -73 if accent else -49, 111, PAPER, 854, stroke=6)
    text(c, second, 0, 91, 165 if accent else 176, col, 854, stroke=7)
    c.restore()


def readout(c, label, value, suffix="", col=PAPER, x=X, y=Y):
    text(c, label, x, y - 70, 35, ICE, 400)
    text(c, value, x, y + 50, 152, col, 320, ITALIC)
    if suffix:
        text(c, suffix, x, y + 113, 44, PAPER, 320)


def scrub(c, t):
    # A two-chevron rewind mark.
    for i in range(2):
        x = X - 5 + i * 61
        poly(c, [(x, 701), (x - 57, 736), (x, 771)], GOLD)
    text(c, "ZURÜCK", X, 852, 74, PAPER, 500, ITALIC)
    text(c, f"{max(0, t):04.1f}".replace(".", ",") + " s", X, 992, 134, GOLD, 400)


def arrows(c, t):
    for j, (r, sign, col) in enumerate([(215, 1, ICE), (159, -1, RED)]):
        theta = ((t - 21.37) * 65 + 120) * sign
        arc(c, X, Y, r, theta, sign * 251, alpha(col, 0.76), 8)
        c.save()
        c.translate(X, Y)
        c.rotate(theta + 251 * sign)
        poly(c, [(r - 16, -sign * 3), (r, sign * 32), (r + 16, -sign * 3)], col)
        c.restore()
    text(c, "AUTOS", X, Y - 10, 52, ICE, 200, ITALIC)
    text(c, "WELLE", X, Y + 45, 52, RED, 200, ITALIC)


def shade(c):
    rect(c, 0, 0, 1080, 685, grad((0, 35), (0, 683), 0xFE031020, 0xE7061729, 0x00051425))
    rect(c, 0, 1150, 1080, 770, grad((0, 1170), (0, 1770), 0x00041326, 0xE4030F20, 0xFF030C19))


def front(c, t, alternate=False):
    for x, y, r in FLAKES:
        dot(
            c,
            (x + t * r * 4 + math.sin(t + r * 2) * 8) % 1080,
            (y + r * 29 * t) % 1920,
            r * 0.78,
            0x7CACDDF8,
        )
    # The upper and lower margins allow for TikTok's account and sound overlays.
    rect(c, 86, 180, 867, 4, 0x33B2D4EE, 2)
    rect(c, 86, 180, 867 * max(0.007, t / DURATION), 4, GOLD, 2)
    poly(c, [(88, 154), (104, 124), (120, 154), (111, 154), (104, 141), (97, 154)], GOLD)
    text(c, "A S T R A   /   01", 136, 154, 35, PAPER, 300, align=1)
    text(c, "SIMULATION", 950, 154, 33, ICE, 280, align=-1)
    for a, b, line in cues(alternate):
        if a <= t < b:
            size = 68 if len(line) < 25 else 63
            text(c, line, X, 1498 + 5 * (1 - ease(t - a, 0, 0.09)), size, PAPER, 855, stroke=10)
            break


def compare(c, t, u):
    c.clear(DARK)
    text(c, "ZEITRAFFER" if t < 57.95 else "NACH 80 SEKUNDEN", X, 296, 79, PAPER, 870)
    for b, y, col, label in [(False, 592, RED, "WIE ALLE"), (True, 1127, MINT, "MIT PUFFER")]:
        s = traffic.sample(u, b)
        c.save()
        c.clipRect(RECT(0, y - 256, 1080, 512))
        zoom = 4.93 + ease(t, 58, 65) * 0.18
        draw_world(c, s, zoom, 0, (0, 0), 350, y)
        if t >= 57.95:
            for i, dx, dy, _ in positions(s):
                if s.v[i] * 3.6 < 1:
                    dot(c, 350 + dx * zoom, y + dy * zoom, 16 + 2 * math.cos(5 * t), RED, 3.8)
            if b and t > 61.17:
                arc(c, 350, y, 165, -90, 359 * ease(t, 61.17, 62.12), MINT, 6)
        rect(c, 528, y - 256, 552, 512, grad((529, y), (711, y), 0x00031020, 0xFF061323))
        count = int((s.v * 3.6 < 1).sum())
        text(c, label, 782, y - 113, 47, col, 299, ITALIC)
        text(c, str(count), 782, y + 38, 187, PAPER, 248)
        text(c, "UNTER 1 km/h", 782, y + 95, 38, ICE, 260)
        if b and t >= 61.17:
            text(
                c, f"MIN. {s.v.min() * 3.6:.1f} km/h".replace(".", ","), 782, y + 155, 43, MINT, 275
            )
        text(c, "B" if b else "A", 350, y + 31, 98, col, 142, ITALIC)
        c.restore()
    rect(c, 64, 856, 900, 5, 0xFF456178, 2)
    if t < 57.95:
        rect(c, 429, 822, 178, 72, DARK, 34)
        text(c, f"{int(u)} s", X, 876, 51, GOLD, 165)


def scene(c, t):
    u = clock(t)
    if 50.04 <= t < 65:
        compare(c, t, u)
        front(c, t)
        return
    control = t >= 39.34
    s = traffic.sample(u, control)
    _, x, y, theta = next(positions(s))
    zoom, rotation, follow = 9.25, 0.0, (0.0, 0.0)
    offset = 0.0
    gap = False
    if t < 4.42:
        k = ease(t, 2.52, 4.42)
        zoom = (89 - 5 * t) ** (1 - k) * 9.25**k
        rotation = mix(-theta - 17 + 360, 0, k)
        coeff = 1 - k * 9.25 / zoom
        follow = (x * coeff, y * coeff)
    elif 10 <= t < 19.25:
        # Follow the successive cars as they respond.
        j = ease(t, 13.2, 14.4) + ease(t, 15.62, 16.93)
        previous = s.x[-1] - traffic.LENGTH
        px = mix(s.x[0], previous, j) if j < 1 else mix(previous, s.x[-2] - traffic.LENGTH, j - 1)
        rotation = -px * DEG - 14 + 1.7 * (t - 10)
        follow = (R * math.sin(px / R), -R * math.cos(px / R))
        zoom = mix(69, 32, ease(t, 11, 18.9))
    elif 28.58 <= t < 36.35:
        zoom = mix(27, 72, ease(t, 28.58, 34.5))
        rotation = -theta - 11
        follow = (x, y)
        offset = -101 * ease(t, 28.58, 30.74) + 101 * ease(t, 32, 34)
    elif 39.34 <= t < 50.04 or t >= 65:
        # Keep both ends of the changing gap on screen.
        gap = t < 46.59 or t >= 65
        distance = s.gaps[0] + traffic.CAR
        fraction = 0.48 if gap else 0.22
        px = s.x[0] + fraction * distance
        rotation = -px * DEG - 8
        follow = (R * math.sin(px / R), -R * math.cos(px / R))
        zoom = min(45, 715 / distance) if gap else mix(42, 53, ease(t, 46.59, 49.8))
    c.clear(DARK)
    draw_world(c, s, zoom, rotation, follow, X + offset, Y, gap=gap)
    shade(c)
    if t < 4.42:
        plate(c, "ER STECKT IM", "EIGENEN STAU.")
        if t < 2.65:
            hit(c, X, 718 + math.sin(t * 7) * 9, GOLD, 1.08)
            text(c, "AUTO 01", X, 1145, 54, GOLD, 400, ITALIC, 5)
    elif t < 6.85:
        plate(c, "KEIN UNFALL.", "KEINE BAUSTELLE.", PAPER, 4.42, t)
        if t < 5.85:
            readout(c, "FAST IM STILLSTAND", str(int((s.v * 3.6 < 1).sum())), "UNTER 1 km/h", RED)
        else:
            scrub(c, u)
    elif t < 10:
        plate(c, "EINE SPUR.", "22 AUTOS.", GOLD, 6.85, t)
        readout(c, "ALLE FAHREN", "27", "km/h", GOLD)
    elif t < 13.89:
        plate(c, "GELB BREMST", "1,6 SEKUNDEN.", GOLD, 10, t)
        hit(c, X, 747 + math.sin(t * 8) * 7, GOLD)
        text(c, f"{s.v[0] * 3.6:.0f} km/h", X, 1170, 109, GOLD, 480, ITALIC, 7)
    elif t < 19.25:
        plate(c, "EINER NACH", "DEM ANDEREN.", RED, 13.89, t)
        if t < 15.62 or t > 16.85:
            hit(c, X, 783 + math.sin(t * 7) * 8, RED)
        text(c, "ZEITLUPE", X, 1190, 63, ICE, 430, ITALIC, 6)
    elif t < 21.37:
        plate(c, "SIEH AUF DIE", "BREMSLICHTER.", RED, 19.25, t)
    elif t < 25.64:
        plate(c, "DIE WELLE LÄUFT", "RÜCKWÄRTS.", RED, 21.37, t)
        arrows(c, t)
    elif t < 28.58:
        plate(c, "STAU AUS", "DEM NICHTS.", RED, 25.64, t)
        readout(c, "LANGSAMSTES AUTO", f"{s.v.min() * 3.6:.0f}", "km/h", RED)
    elif t < 33.1:
        plate(c, "DA IST ER", "WIEDER.", GOLD, 28.58, t)
        hit(c, X + offset, 750 + math.sin(t * 7) * 7, GOLD)
        text(c, f"{s.v[0] * 3.6:.0f} km/h", X, 1160, 118, GOLD, 490, ITALIC, 8)
    elif t < 36.35:
        plate(c, "MITTEN IM", "PHANTOMSTAU.", RED, 33.1, t)
        text(c, f"{s.v[0] * 3.6:.1f} km/h".replace(".", ","), X, 1180, 147, RED, 660, ITALIC, 9)
    elif t < 39.34:
        plate(c, "NOCH MAL", "ZURÜCK.", GOLD, 36.35, t)
        scrub(c, u)
    elif t < 42.1:
        plate(c, "NUR GELB", "FÄHRT ANDERS.", GOLD, 39.34, t)
        text(c, "VERSUCH B", X, 1190, 69, MINT, 540, ITALIC, 6)
    elif t < 46.59:
        plate(c, "LÜCKE", "LASSEN.", MINT, 42.1, t)
        text(c, "ABSTAND", X, 1109, 49, PAPER, 500, stroke=6)
        text(c, f"{s.gaps[0]:.1f} m".replace(".", ","), X, 1236, 134, MINT, 568, ITALIC, 7)
    elif t < 50.04:
        plate(c, "DIE WELLE", "WIRD KLEINER.", MINT, 46.59, t)
        text(c, "GELB", X, 1094, 49, GOLD, 440, stroke=5)
        text(c, f"{s.v[0] * 3.6:.0f} km/h", X, 1222, 126, MINT, 500, ITALIC, 7)
    else:
        plate(c, "LÜCKE LASSEN", "ODER REINZIEHEN?", GOLD, 65, t)
        text(c, "WAS MACHST DU?", X, 1211, 79, PAPER, 739, ITALIC, 7)
    if 19.25 <= t < 36.35 or 39.34 <= t < 50.04:
        text(c, f"{int(u):02} s", X, 1378, 44, ICE, 210, ITALIC, 5)
    front(c, t)
