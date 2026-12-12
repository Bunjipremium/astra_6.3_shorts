"""18 s portrait cut. One picture master for both AI voices and the score test."""

from pathlib import Path
import json, subprocess as sp, sys
import numpy as np
import skia as sk
from functools import lru_cache
from math import sin, cos, pi

B = Path(__file__).resolve().parents[2] / "build"
W = 1080
H = 1920
cream = 0xFFFFF8E6
sun = 0xFFFFC43B
ink = 0xFF0A2226
asphalt = 0xFF26363B
chalk = 0xFFFBF4DF
black = 0xFF091719
red = 0xFFF56D45
sat = sk.Image.MakeFromEncoded(sk.Data.MakeFromFileName(str(B / "delta.jpg"))).makeRasterImage()
P = json.loads((B / "punkte.json").read_text())


def color(a, opacity):
    return (a & 0xFFFFFF) | (int(255 * min(max(opacity, 0), 1)) << 24)


def p(col):
    return (
        sk.Paint(AntiAlias=True, Color=col)
        if isinstance(col, int)
        else sk.Paint(AntiAlias=True, Shader=col)
    )


def rect(x, y, w, h, col):
    c.drawRect(sk.Rect.MakeXYWH(x, y, w, h), p(col))


def roundrect(x, y, w, h, r, col):
    c.drawRoundRect(sk.Rect.MakeXYWH(x, y, w, h), r, r, p(col))


def roundel(x, y, r, col):
    c.drawCircle(x, y, r, p(col))


def line(x, y, x1, y1, w, col):
    pen = p(col)
    pen.setStrokeWidth(w)
    pen.setStrokeCap(sk.Paint.kRound_Cap)
    c.drawLine(x, y, x1, y1, pen)


def poly(a, col):
    pa = sk.Path()
    pa.moveTo(*a[0])
    for pt in a[1:]:
        pa.lineTo(*pt)
    pa.close()
    c.drawPath(pa, p(col))


def grad(y, z, *colors):
    return sk.GradientShader.MakeLinear([(0, y), (0, z)], list(colors))


def ease(t, lo, hi):
    u = min(1, max(0, (t - lo) / (hi - lo)))
    return u * u * (3 - 2 * u)


@lru_cache(None)
def font(n, k=0):
    family = [
        "NimbusSans-Bold",
        "P052-Bold",
        "P052-Italic",
        "NimbusSansNarrow-Bold",
        "NimbusSans-Regular",
    ][k]
    f = sk.Font(
        sk.Typeface.MakeFromFile("/usr/share/fonts/opentype/urw-base35/" + family + ".otf"), n
    )
    f.setSubpixel(True)
    f.setHinting(sk.FontHinting.kSlight)
    return f


def text(s, x, y, n, col=cream, k=0, align=0.5, shadow=0):
    f = font(n, k)
    w = f.measureText(s)
    x -= w * align
    if shadow:
        pen = p(color(black, 0.68))
        pen.setStyle(sk.Paint.kStrokeAndFill_Style)
        pen.setStrokeWidth(shadow)
        pen.setStrokeJoin(sk.Paint.kRound_Join)
        c.drawString(s, x, y + shadow * 0.27, f, pen)
    c.drawString(s, x, y, f, p(col))


def pine(x, y, h, col):
    rect(x - h * 0.018, y - h * 0.8, h * 0.036, h * 0.8, col)
    for k in range(5):
        a = h * (0.063 + 0.027 * k)
        q = y - h * (1 - 0.155 * k)
        poly([(x - a, q + h * 0.31), (x, q), (x + a, q + h * 0.31)], col)


def bus(x, y, s, t):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for xx in [186, 864]:
        roundel(xx, 0, 85, black)
        roundel(xx, 0, 57, 0xFF293A3E)
        roundel(xx, 0, 47, 0xFFAEB1A6)
        roundel(xx, 0, 33, 0xFF5B6969)
        roundel(xx, 0, 20, 0xFF263637)
        for k in range(8):
            a = k * pi / 4 - t * 5.4
            roundel(xx + 26 * cos(a), 26 * sin(a), 4.4, cream)
        roundel(xx, 0, 13, 0xFF9FA6A0)
    c.translate(0, 1.55 * sin(t * 12))
    rect(23, -78, 953, 71, black)
    roundrect(0, -357, 840, 306, 39, 0xFFCF791C)
    roundrect(0, -355, 840, 254, 38, sun)
    rect(0, -289, 848, 228, sun)
    poly([(790, -339), (853, -296), (890, -172), (1024, -147), (1032, -31), (785, -41)], 0xFFFFB426)
    rect(0, -150, 838, 108, 0xFFFFB429)
    rect(12, -302, 700, 129, ink)
    for i in range(10):
        xx = 20 + 69 * i
        rect(xx, -294, 62, 107, grad(-295, -183, 0xFF9BAEA6, 0xFF36595D))
        poly([(xx, -238), (xx + 26, -294), (xx + 56, -294), (xx + 5, -186), (xx, -186)], 0x33EEE9CC)
        rect(xx, -242, 62, 5, ink)
        roundrect(xx + 3, -211, 32, 28, 5, 0xFF344749)
    for xx in [9, 695, 798]:
        rect(xx, -347, 26, 10, 0xFFD24D28)
        rect(xx, -346, 14, 4, 0xFFFFF2B1)
    rect(0, -167, 714, 10, ink)
    rect(0, -111, 720, 8, ink)
    rect(0, -83, 720, 8, ink)
    rect(1, -62, 699, 16, 0xFFD1871E)
    roundrect(709, -307, 96, 272, 4, ink)
    for xx in (718, 761):
        for yy in (-298, -159):
            rect(xx, yy, 35, 111, grad(yy, yy + 104, 0xFF7C9691, 0xFF2A4B51))
    poly([(815, -304), (849, -289), (880, -183), (815, -183)], ink)
    poly([(824, -292), (843, -281), (870, -190), (824, -190)], 0xFF86A4A4)
    rect(815, -167, 65, 10, ink)
    rect(889, -154, 64, 5, 0xFFFCE786)
    rect(1002, -142, 27, 84, ink)
    rect(972, -132, 25, 25, 0xFFFEF3B2)
    for i in range(6):
        rect(1004, -136 + 11 * i, 23, 4, 0xFF697676)
    rect(964, -53, 80, 30, ink)
    rect(-9, -54, 83, 27, ink)
    for xx in [186, 864]:
        c.save()
        c.clipRect(sk.Rect.MakeXYWH(xx - 99, -102, 198, 66))
        roundel(xx, 0, 96, ink)
        roundel(xx, 0, 88, black)
        c.restore()
    for i in range(11):
        roundel(24 + i * 66, -316, 2.1, 0xFF925F20)
    text("SCHOOL BUS", 442, -124, 33, black, 3)
    rect(68, -150, 35, 32, red)
    rect(73, -144, 24, 5, cream)
    line(864, -265, 922, -287, 6, ink)
    roundrect(913, -304, 24, 62, 8, ink)
    rect(0, -221, 11, 45, 0xFFA93122)
    c.restore()


def opening(t):
    c.clear(0xFFE6E2CD)
    rect(0, 0, W, 982, grad(0, 959, 0xFFA6CDCC, 0xFFF4E9CB, 0xFFF6BB75))
    roundel(813, 765, 140, 0xFFFFDF7B)
    for i, col in enumerate((0xFF88A5A0, 0xFF517E7B, 0xFF285E5D)):

        def mountain(x):
            u = x + (14 + i * 24) * t
            return (
                780
                + i * 84
                + sin(0.007 * u + i * 5) * 62
                + cos(0.023 * u + i) * 25
                + sin(0.061 * u) * 5
            )

        a = [(x, mountain(x)) for x in range(-10, 1101, 10)]
        poly(a + [(1100, 1300), (-10, 1300)], col)
        if i == 2:
            for x in range(-100, 1500, 10):
                xx = x - 62 * t
                pine(xx, mountain(xx) + 11, 42 + 24 * sin(x), col)
    for x, h in [
        (-50, 420),
        (70, 380),
        (165, 225),
        (1000, 501),
        (1090, 423),
        (1189, 335),
        (1360, 420),
        (1550, 508),
    ]:
        pine(x - t * 149, 1160, h, 0xFF123E3D)
    rect(0, 1124, W, 796, ink)
    rect(0, 1154, W, 224, asphalt)
    rect(0, 1177, W, 6, 0xFF879893)
    for j in range(10):
        rect((j * 320 - t * 480) % 3200 - 320, 1326, 159, 9, 0xFFC7B785)
    u = 109 + 60 * t + 499 * ease(t, 2.29, 3.33)
    c.drawOval(sk.Rect.MakeXYWH(u - 55, 1218, 915, 50), p(0x9A071B1C))
    bus(u - 38, 1182, 0.886, t)
    text("Viermal über", 500, 396, 134, ink, 1)
    text("die Grenze.", 513, 546, 143, ink, 1)
    text("USA   /   KANADA", 510, 223, 31, ink)
    line(425, 254, 595, 254, 3, ink)
    if t > 1.18:
        text("Für einen einzigen", 500, 1480, 67, cream, 0)
        text("Schultag.", 500, 1562, 76, sun, 0)
    else:
        text("Mit dem Schulbus.", 500, 1510, 63, cream)
    text("Illustration   ·   KI-Stimme", 502, 1663, 28, 0xFFB5C5BD, 4)


def ort(x, y, name, second, when, t, shift=0):
    if t < when or x < 42 or x > 945:
        return
    q = ease(t, when, when + 0.27)
    roundel(x, y, 21, ink)
    roundel(x, y, 14, sun)
    line(x, y + 21, x + shift, y + 68, 4, cream)
    text(name, max(x + shift, 216), y + 120 + 16 * (1 - q), 46, cream, 0, shadow=7)
    text(second, max(x + shift, 216), y + 161 + 16 * (1 - q), 31, sun, 0, shadow=6)


def make_route():
    # Simplified route around Boundary Bay based on the visible coast. No street directions.
    a = np.array(
        [
            P["start"],
            [596, 2940],
            P["boundary"],
            [599, 2635],
            [563, 2510],
            [677, 2350],
            [684, 2130],
            [715, 2048],
            [837, 1993],
            [1280, 1990],
            [1472, 1990],
            [1536, 1915],
            [1690, 1911],
            [1831, 1907],
            [2043, 1969],
            [2244, 1975],
            [2304, 2108],
            [2399, 2255],
            [2460, 2326],
            [2590, 2510],
            [2650, 2660],
            P["crossing"],
            [2700, 2911],
            P["school"],
        ]
    )
    out = []
    for i in range(1, len(a) - 1):
        for j in range(12):
            q = j / 12
            out.append(
                (1 - q) ** 2 * (a[i - 1] + a[i]) * 0.5
                + 2 * q * (1 - q) * a[i]
                + q * q * (a[i] + a[i + 1]) * 0.5
            )
    pts = np.array([a[0], *out, a[-1]])
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    return pts, d / d[-1]


route, d = make_route()


def trail(transform, q, col, width, reverse=False, head=True):
    aa, dd = (route[::-1], 1 - d[::-1]) if reverse else (route, d)
    upto = min(len(dd) - 1, np.searchsorted(dd, q, side="right"))
    u = (q - dd[upto - 1]) / (dd[upto] - dd[upto - 1])
    end = aa[upto - 1] * (1 - u) + aa[upto] * u
    path = sk.Path()
    path.moveTo(*transform(aa[0]))
    for xy in aa[1:upto]:
        path.lineTo(*transform(xy))
    path.lineTo(*transform(end))
    for w, co in [(width + 6, 0x990C161B), (width, col)]:
        pen = p(co)
        pen.setStyle(sk.Paint.kStroke_Style)
        pen.setStrokeCap(sk.Paint.kRound_Cap)
        pen.setStrokeJoin(sk.Paint.kRound_Join)
        pen.setStrokeWidth(w)
        c.drawPath(path, pen)
    if head:
        xy = transform(end)
        roundel(*xy, 20, ink)
        roundel(*xy, 15, cream)
        roundel(*xy, 9, col)


def mapshot(t):
    q = ease(t, 4.14, 5.83)
    v = ease(t, 7.23, 9.12)
    z = ease(t, 15.46, 17.92)
    scale = 1.125 * (1 - q) + 0.334 * q + 0.010 * v + 0.34 * z
    centerx = 561 * (1 - q) + 1682 * q - 935 * z
    centerx = min(3200 - 569 / scale, max(511 / scale, centerx))
    centery = 2947 * (1 - q) + 2649 * q - 34 * v + 217 * z

    def tr(pt):
        return 511 + (pt[0] - centerx) * scale, 926 + (pt[1] - centery) * scale

    x, y = tr((0, 0))
    c.clear(ink)
    c.drawImageRect(
        sat,
        sk.Rect.MakeXYWH(x, y, 3200 * scale, 5000 * scale),
        sk.SamplingOptions(sk.FilterMode.kLinear),
    )
    rect(0, 0, W, H, 0x29112926)
    rect(0, 0, W, 735, grad(0, 735, 0xFF081D20, 0xDB081D20, 0x00081D20))
    rect(0, 1020, W, 900, grad(1020, 1780, 0x00071D20, 0xF3071D20, 0xFF071D20))
    a = tr(P["start"])
    b = tr(P["school"])
    by = tr(P["boundary"])[1]
    rect(0, by, W, 1920 - by, 0x163984A6)
    for x in range(-5, W, 32):
        line(x, by, x + 18, by, 7, 0x99061819)
        line(x, by, x + 18, by, 3.5, cream)
    if 5.52 < t < 15.60:
        text("K A N A D A", 510, 563, 47, cream, 0, shadow=5)
        text("Boundary Bay", 509, 943, 45, 0xFFDEEFEB, 2, shadow=4)
    if t >= 7.32 and t < 9.28:
        f = ease(t, 7.33, 8.56)
        for x in np.arange(a[0] + 28, a[0] + (b[0] - a[0] - 53) * f, 26):
            roundel(x, a[1] - 7, 4.7, cream)
        if t >= 8.22:
            for sign in (-1, 1):
                line(487, a[1] - 7 + sign * 19, 529, a[1] - 7 - sign * 19, 10, red)
    if 9.28 <= t < 15.6:
        f = ease(t, 9.28, 12.41)
        trail(tr, f, sun, 12, False, t < 13.0)
        if t >= 13.02:
            trail(tr, ease(t, 13.02, 14.95), 0xFFFFEFB8, 7, True, t < 15.4)
    if t < 5.39:
        text("Point Roberts", 491, 363, 108, cream, 1, shadow=3)
        text("WASHINGTON   /   USA", 485, 427, 35, sun)
        text("KANADA", 484, by - 32, 37, cream, shadow=6)
        text("USA", 484, by + 62, 37, cream, shadow=6)

        if a[0] > 35:
            roundel(*a, 27, ink)
            roundel(*a, 18, sun)
        if t < 4.21:
            line(a[0], a[1] + 35, a[0], a[1] + 135, 4, cream)
            text("Dein Zuhause", a[0], a[1] + 209, 60, cream, 0, shadow=7)
    elif t < 15.6:
        ort(*a, "Point Roberts", "USA", 5.12, t, 109)
        ort(*b, "Blaine", "USA", 5.2, t, -81)
        if t < 7.28:
            text("Die Schule", 503, 352, 110, cream, 1)
            text("BLAINE HIGH SCHOOL", 503, 419, 36, sun)
        elif t < 9.28:
            text("Rund 24 km", 503, 354, 106, cream, 1)
            text("LUFTLINIE", 503, 423, 34, sun)
        elif t < 15.6:
            # The counter changes at the actual crossing of the line by the marker.
            k = ease(t, 9.28, 12.41)
            r = ease(t, 13.02, 14.95)
            d1 = np.interp(2847.13, route[:38, 1][::-1], d[:38][::-1])
            d2 = np.interp(2847.13, route[-38:, 1], d[-38:])
            n = sum([k >= d1, k >= d2, r >= 1 - d2, r >= 1 - d1])
            text(str(n) + " ×", 504, 360, 149, sun, 0)
            text("ÜBER DIE GRENZE", 501, 430, 39, cream)
    else:
        text("USA und", 502, 296, 85, cream, 1)
        text("Großbritannien", 502, 390, 95, cream, 1)
        text("OREGON-VERTRAG   /   1846", 505, 460, 34, sun)
        text("KANADA", 502, by - 39, 39, cream, 0, shadow=5)
        text("USA", 496, by + 65, 39, cream, 0, shadow=5)
        text("49° N", 819, by - 26, 33, sun, 0, shadow=5)
        roundel(*a, 17, sun)
    for lo, hi, lines in subs:
        if lo <= t < hi:
            base = 1482 if len(lines) > 1 else 1518
            for j, s in enumerate(lines):
                text(s, 498, base + j * 72, 62, cream, 0, shadow=4)
    text("Weg schematisch   ·   KI-Stimme", 491, 1636, 28, 0xFFD5DDCF, 4)
    text("Contains modified Copernicus Sentinel data 2025", 491, 1676, 26, 0xFFD5DDCF, 4)


subs = [
    (3, 4.58, ["Du wohnst hier,", "in den USA."]),
    (4.66, 6.08, ["Deine Schule liegt", "da drüben."]),
    (6.08, 7.22, ["Auch in den USA."]),
    (7.28, 9.15, ["Aber dazwischen", "liegt diese Bucht."]),
    (9.31, 11.38, ["Der Schulbus muss", "also durch Kanada."]),
    (11.48, 12.97, ["Einmal raus, einmal rein."]),
    (13, 15.22, ["Und nachmittags", "das Ganze zurück."]),
    (15.58, 17.96, ["Wer hat denn hier", "die Grenze gezogen?"]),
]
# Light monochrome print grain on the opening illustration.
noise = np.random.default_rng(2026).integers(0, 22, (H, W), dtype="uint8")
pix = np.zeros((H, W, 4), dtype="uint8")
pix[:, :, 3] = noise
grain = sk.Image.fromarray(pix, colorType=sk.ColorType.kRGBA_8888_ColorType)


def frame(t):
    global c
    s = sk.Surface(W, H)
    c = s.getCanvas()
    if t < 2.96:
        opening(t)
        c.drawImage(grain, 0, 0)
    else:
        mapshot(t)
    return s.makeImageSnapshot()


def render():
    cmd = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-s",
        "1080x1920",
        "-pix_fmt",
        "bgra",
        "-r",
        "30",
        "-i",
        "pipe:0",
        "-an",
        "-vf",
        "scale=out_color_matrix=bt709,format=yuv420p",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-vcodec",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "17",
        "-threads",
        "2",
        str(B / "Bild.mp4"),
    ]
    with sp.Popen(cmd, stdin=sp.PIPE) as proc:
        for i in range(540):
            proc.stdin.write(frame(i / 30).tobytes())
        proc.stdin.close()
        if proc.wait():
            raise ValueError("ffmpeg")
    for n in ("A", "B", "C"):
        sp.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                B / "Bild.mp4",
                "-i",
                B / f"mix{n}.wav",
                "-c:v",
                "copy",
                "-c:a",
                "aac",
                "-b:a",
                "160k",
                "-movflags",
                "+faststart",
                B / f"Schulbus-{n}.mp4",
            ],
            check=True,
        )


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for i in sys.argv[1:]:
            frame(float(i)).save(str(B / (i + ".jpg")), sk.kJPEG, 95)
    else:
        render()
