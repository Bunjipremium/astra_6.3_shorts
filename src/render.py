"""Render only the image track. Reuse it for sound and subtitle iterations."""

import argparse
import subprocess
import time

import skia as sk
from PIL import Image

from .edit import write_srt
from .episode import DURATION, FPS, OUT
from .film import scene


def still(t, target, width=1080):
    surface = sk.Surface(width, width * 16 // 9)
    canvas = surface.getCanvas()
    canvas.scale(width / 1080, width / 1080)
    scene(canvas, t)
    im = surface.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
    Image.fromarray(im).convert("RGB").save(target, quality=95, subsampling=0)


def render():
    surface = sk.Surface(1080, 1920)
    fmt = "bgra" if surface.imageInfo().colorType() == sk.ColorType.kBGRA_8888_ColorType else "rgba"
    pix = sk.Pixmap()
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-s",
        "1080x1920",
        "-pix_fmt",
        fmt,
        "-r",
        str(FPS),
        "-i",
        "pipe:0",
        "-an",
        "-vf",
        "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-colorspace",
        "bt709",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        "18",
        "-maxrate",
        "7M",
        "-bufsize",
        "12M",
        "-threads",
        "3",
        "-g",
        str(FPS * 2),
        str(OUT / "picture.mp4"),
    ]
    start = time.monotonic()
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for i in range(DURATION * FPS):
            scene(surface.getCanvas(), i / FPS)
            if not surface.peekPixels(pix):
                raise RuntimeError("Kein Zugriff auf die Bilddaten")
            encoder.stdin.write(pix.addr())
            if i % (5 * FPS) == 0:
                print(
                    f"{i // FPS:2}/{DURATION} s | {time.monotonic() - start:.1f} s Renderzeit",
                    flush=True,
                )
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg konnte die Bildspur nicht schreiben.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stills", action="store_true", help="Nur Cover, Vergleich und SRT")
    args = parser.parse_args()
    still(0.62, OUT / "cover.jpg")
    still(62.5, OUT / "vergleich.jpg")
    write_srt()
    if not args.stills:
        render()
