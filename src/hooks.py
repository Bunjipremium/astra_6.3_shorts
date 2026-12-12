"""Private hook comparison. A is the start of the actual episode, B is a question."""

import math
import subprocess

import skia as sk

from . import traffic
from .art import DARK, GOLD, ITALIC, R, text
from .edit import ease, mix
from .episode import FPS, OUT, PREVIEW
from .film import X, draw_world, front, hit, plate, shade
from .sound import mix as mix_audio


def challenge(c, t):
    s = traffic.sample(t - 0.09)
    angle = s.x[0] / R
    k = ease(t, 2.4, 4.4)
    zoom = 82 ** (1 - k) * 9.25**k
    d = R * (1 - k * 9.25 / zoom)
    follow = (d * math.sin(angle), -d * math.cos(angle))
    c.clear(DARK)
    draw_world(c, s, zoom, mix(-math.degrees(angle) - 16, 0, k), follow)
    shade(c)
    if t < 2.28:
        plate(c, "EINMAL BREMSEN.", "1,6 SEKUNDEN.")
        hit(c, X, 737, GOLD)
        text(c, f"{s.v[0] * 3.6:.0f} km/h", X, 1180, 104, GOLD, 450, ITALIC, 6)
    else:
        plate(c, "REICHT DAS", "FÜR EINEN STAU?", GOLD, 2.28, t)
    if t >= 4.42:
        text(c, "?", X, 996, 247, GOLD, 300, ITALIC)
    front(c, t, alternate=True)


def build():
    common = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    encode = [
        "-t",
        str(PREVIEW),
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        "-movflags",
        "+faststart",
    ]
    mix_audio(alternate=True)
    pixels = sk.Pixmap()
    surf = sk.Surface(540, 960)
    c = surf.getCanvas()
    c.scale(0.5, 0.5)
    fmt = "bgra" if surf.imageInfo().colorType() == sk.ColorType.kBGRA_8888_ColorType else "rgba"
    cmd = (
        common
        + [
            "-f",
            "rawvideo",
            "-s",
            "540x960",
            "-pix_fmt",
            fmt,
            "-r",
            str(FPS),
            "-i",
            "pipe:0",
            "-i",
            str(OUT / "intro.wav"),
            "-af",
            "loudnorm=I=-15:TP=-1.8:LRA=8",
            "-ar",
            "48000",
        ]
        + encode
        + [str(OUT / "einstieg-b.mp4")]
    )
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for i in range(round(PREVIEW * FPS)):
            challenge(c, i / FPS)
            if not surf.peekPixels(pixels):
                raise RuntimeError("Kein Zugriff auf die Bilddaten")
            encoder.stdin.write(pixels.addr())
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("Encoding fehlgeschlagen")
    subprocess.run(
        common
        + ["-i", str(OUT / "phantomstau.mp4"), "-vf", "scale=540:960"]
        + encode
        + [str(OUT / "einstieg-a.mp4")],
        check=True,
    )


if __name__ == "__main__":
    build()
