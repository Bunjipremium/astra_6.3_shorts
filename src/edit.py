"""Editorial timeline in seconds. Vertical bars mark spoken caption breaks."""

import bisect
import wave
from functools import lru_cache

from .episode import ALT, DURATION, LINES, OUT, PREVIEW, VOICE

CUTS = [
    (0.0, 58.0),
    (5.85, 63.85),
    (6.85, -3.5),
    (10.35, 0.0),
    (13.45, 1.6),
    (19.25, 2.77),
    (21.37, 11.02),
    (25.64, 21.0),
    (28.58, 35.0),
    (30.74, 38.5),
    (33.1, 41.0),
    (36.35, 41.9),
    (37.75, 32.0),
    (39.34, 32.0),
    (42.1, 34.0),
    (46.59, 39.5),
    (50.04, 44.0),
    (57.95, 80.0),
    (65.0, 80.0),
]


def mix(x, y, k):
    return x + (y - x) * k


def ease(t, start=0, end=1):
    p = max(0, min(1, (t - start) / (end - start)))
    return p * p * (3 - 2 * p)


def clock(t):
    if t >= 65:
        return 36 + (t - 65)
    (a, x), (b, y) = CUTS[bisect.bisect_right([v[0] for v in CUTS], t) - 1 :][:2]
    return mix(x, y, ease(t, a, b) if x > y else (t - a) / (b - a))


def caption_string(s):
    return (
        s.replace("Eins Komma sechs", "1,6")
        .replace("zweiundzwanzig", "22")
        .replace("eins Komma sechs", "1,6")
        .replace("zweiunddreißig", "32")
        .replace("achtzig Sekunden", "80 Sekunden")
        .replace("sechsundzwanzig", "26")
        .replace("einem Kilometer pro Stunde", "1 km/h")
    )


@lru_cache(maxsize=2)
def cues(alternate=False):
    rows = []
    lines = ALT if alternate else LINES
    prefix = "b" if alternate else ""
    for i, (start, line) in enumerate(lines):
        with wave.open(str(VOICE / f"{prefix}{i:02}.wav"), "rb") as f:
            length = f.getnframes() / f.getframerate()
        stop = lines[i + 1][0] if i + 1 < len(lines) else (PREVIEW if alternate else DURATION)
        if start + length > stop:
            raise ValueError(f"Take {i} überschneidet den nächsten Schnitt")
        parts = line.split("|")
        durations = [len(part) for part in parts]
        end = min(start + length + 0.36, stop - 0.07)
        split = start + length * durations[0] / sum(durations)
        if i == 4:
            split = start + 1.01
        for j, part in enumerate(parts):
            rows.append(
                (
                    start if j == 0 else split,
                    end if j == len(parts) - 1 else split,
                    caption_string(part),
                )
            )
    return rows


def timestamp(seconds):
    m, s = divmod(round(seconds * 1000), 60000)
    return f"00:{m:02}:{s // 1000:02},{s % 1000:03}"


def write_srt():
    rows = [
        f"{i}\n{timestamp(a)} --> {timestamp(b)}\n{line}\n"
        for i, (a, b, line) in enumerate(cues(), 1)
    ]
    (OUT / "phantomstau.de.srt").write_text("\n".join(rows), encoding="utf-8")
