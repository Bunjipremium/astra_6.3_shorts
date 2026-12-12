"""Public repository and optional local master checks. No platform access required."""

import csv, re, sys, json, statistics, subprocess as sp
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = root / "recherche/2026-12"


def load(n):
    with (data / n).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


rows = load("clips.csv")
accounts = load("Kanaele.csv")
assert len(rows) == len(set(r["url"] for r in rows)) == 135
assert len(accounts) == len(set(r["user"] for r in rows)) == 21
for acct in accounts:
    clips = [r for r in rows if r["user"] == acct["Kanal"]]
    views = [int(r["views"]) for r in clips]
    assert len(clips) == int(acct["Videos"])
    assert max(views) == int(acct["Maximum"])
    if len(clips) > 1:
        assert statistics.median(views) == float(acct["Median"])
for path in root.rglob("*.md"):
    if {"node_modules", "build", ".venv"} & set(path.parts):
        continue
    for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if "://" in target or target.startswith("#"):
            continue
        assert (path.parent / target.split("#")[0]).is_file(), (path, target)
print("OK · 135 Videos, 21 Konten, Mediane, Spitzenwerte und relative Links")
if "--video" not in sys.argv:
    sys.exit(0)
hashes = set()
for v in "ABC":
    path = root / "build" / ("Schulbus-" + v + ".mp4")
    p = json.loads(
        sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", path])
    )
    vid, aud = p["streams"]
    assert (
        vid["width"],
        vid["height"],
        vid["codec_name"],
        vid["nb_frames"],
        vid["avg_frame_rate"],
    ) == (1080, 1920, "h264", "540", "30/1")
    assert aud["codec_name"] == "aac" and aud["sample_rate"] == "48000"
    assert all(abs(float(z["duration"]) - 18) < 0.01 for z in [vid, aud])
    hashes.add(
        sp.check_output(
            ["ffmpeg", "-v", "error", "-i", path, "-map", "0:v", "-c", "copy", "-f", "hash", "-"]
        )
    )
    res = sp.run(
        [
            "ffmpeg",
            "-v",
            "info",
            "-xerror",
            "-i",
            path,
            "-af",
            "ebur128=peak=true:framelog=verbose",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        check=True,
    )
    stats = res.stderr.decode().split("Summary:")[-1]
    loud = float(re.search(r"I:\s+(-?[\d.]+) LUFS", stats)[1])
    peak = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", stats)[1])
    print(f"{v} · {loud} LUFS · {peak} dBTP · 18,00 s")
    assert abs(loud + 16) <= 0.6 and peak < -0.8
assert len(hashes) == 1
print("OK · Videoströme aller drei Fassungen sind bitgleich")
