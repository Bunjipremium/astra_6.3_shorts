"""Decode the deliverables and check timing, geometry, audio and image files."""

import json
import subprocess
from fractions import Fraction

from PIL import Image

from .edit import cues, timestamp
from .episode import DURATION, FPS, OUT, PREVIEW


def require(ok, label):
    if not ok:
        raise ValueError(label)


def verify(path, seconds, width):
    result = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]
    )
    info = json.loads(result)
    streams = {s["codec_type"]: s for s in info["streams"]}
    video, audio = streams["video"], streams["audio"]
    require(video["codec_name"] == "h264" and video["pix_fmt"] == "yuv420p", "H.264 / 4:2:0")
    require(video["width"] == width and video["height"] * 9 == width * 16, "9:16")
    require(Fraction(video["avg_frame_rate"]) == FPS, "Bildrate")
    require(int(video["nb_frames"]) == round(seconds * FPS), "Bildanzahl")
    require(audio["codec_name"] == "aac" and audio["channels"] == 2, "AAC Stereo")
    require(int(audio["sample_rate"]) == 48000, "Abtastrate")
    for s in (video, audio):
        require(abs(float(s["duration"]) - seconds) < 0.05, "Spurdauer")
    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-xerror", "-i", str(path), "-f", "null", "-"], check=True
    )
    print(f"{path.name} · {seconds} s · {video['nb_frames']} Bilder · vollständig decodiert")


def main():
    verify(OUT / "phantomstau.mp4", DURATION, 1080)
    for h in "ab":
        verify(OUT / f"einstieg-{h}.mp4", PREVIEW, 540)
    for stem in ("cover", "vergleich"):
        with Image.open(OUT / f"{stem}.jpg") as im:
            require(im.size == (1080, 1920), "Standbild")
            im.verify()
    srt = (OUT / "phantomstau.de.srt").read_text(encoding="utf-8")
    for a, b, line in cues():
        require(
            f"{timestamp(a)} --> {timestamp(b)}\n{line}\n" in srt, "SRT und Text unterscheiden sich"
        )


if __name__ == "__main__":
    main()
