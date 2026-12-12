"""48 kHz mono-compatible location cues and a separate, optional marimba score."""

from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io.wavfile import read, write

import subprocess as sp

B = Path(__file__).resolve().parents[2] / "build"
fs = 48000
total = 18
starts = [0.10, 3.04, 4.76, 7.36, 9.40, 11.56, 15.76]
rng = np.random.default_rng(82)
tau = 2 * np.pi


def T(d):
    return np.arange(int(d * fs)) / fs


def noise(n, lo, hi):
    a = signal.sosfilt(
        signal.butter(3, [lo, hi], "bandpass", fs=fs, output="sos"), rng.normal(size=n)
    )
    return a / np.std(a)


def add(a, x, t):
    i = round(t * fs)
    n = min(len(a) - i, len(x))
    a[i : i + n] += x[:n]


def voice(letter):
    a = np.zeros(total * fs)
    for i, at in enumerate(starts):
        f, x = read(B / f"{letter}{i}.wav")
        x = signal.resample_poly(x.astype("float64") / 32768, fs, f)
        idx = np.flatnonzero(abs(x) > 0.009)
        x = x[max(0, idx[0] - 2500) : idx[-1] + 5700]
        x = signal.sosfilt(signal.butter(2, 70, "highpass", fs=fs, output="sos"), x)
        x[:400] *= np.linspace(0, 1, 400)
        x[-1100:] *= np.linspace(1, 0, 1100)
        x = x / np.sqrt(np.mean(x * x)) * 0.106
        x = 0.84 * np.tanh(x / 0.84)
        assert at + len(x) / fs < (starts + [total])[i + 1], (i, at + len(x) / fs)
        print(letter, i, round(at + len(x) / fs, 2))
        add(a, x, at - 0.04)
    return a


def foley():
    a = T(total) * 0
    t = T(4)
    env = (
        (1 - np.exp(-28 * t))
        * (0.28 + 0.72 * np.exp(-(((t - 2.57) / 0.5) ** 2)))
        * np.minimum(1, np.maximum(0, (3.41 - t) / 0.55))
    )
    phase = tau * (61 * t + 1.6 * t * t - 4 * np.maximum(0, t - 2.3) ** 2)
    add(
        a,
        env
        * (
            0.018 * np.sin(phase)
            + 0.014 * np.cos(2.07 * phase)
            + 0.014 * noise(len(t), 95, 460)
            + 0.004 * noise(len(t), 1000, 3300)
        ),
        0,
    )
    for at in [0.02, 0.22, 2.77]:
        t = T(0.24)
        add(
            a,
            0.044 * noise(len(t), 180, 880) * np.exp(-46 * t)
            + 0.014 * noise(len(t), 2300, 6800) * np.exp(-30 * t),
            at,
        )
    for at in [3.13, 4.84, 10.03, 12.23, 13.62, 14.93]:
        t = T(0.19)
        add(
            a,
            (0.045 * np.sin(tau * 300 * t) + 0.028 * noise(len(t), 300, 4000)) * np.exp(-52 * t)
            + 0.026 * np.sin(tau * 176 * t) * np.exp(-25 * t),
            at,
        )
    t = T(3.14)
    add(
        a,
        np.sin(np.pi * t / 3.14) ** 2
        * (0.0075 * noise(len(t), 120, 770) + 0.0018 * noise(len(t), 1300, 5200)),
        6.7,
    )
    return a


def score():
    a = T(total) * 0
    for at, m, g in [
        (0, 47, 0.68),
        (0.48, 54, 0.43),
        (1.24, 62, 0.7),
        (2.62, 64, 0.55),
        (3.1, 50, 0.72),
        (4.34, 57, 0.48),
        (4.78, 66, 0.66),
        (5.68, 62, 0.5),
        (6.16, 60, 0.55),
        (7.22, 55, 0.7),
        (8.64, 59, 0.55),
        (9.46, 47, 0.6),
        (10.02, 54, 0.5),
        (10.58, 62, 0.54),
        (11.14, 64, 0.55),
        (11.7, 66, 0.64),
        (12.26, 62, 0.5),
        (12.82, 57, 0.57),
        (13.38, 59, 0.64),
        (13.94, 62, 0.55),
        (14.5, 64, 0.5),
        (15.06, 50, 0.67),
        (16.93, 57, 0.7),
        (17.16, 64, 0.6),
    ]:
        t = T(1.95)
        f = 440 * 2 ** ((m - 69) / 12)
        x = sum(
            vol * np.sin(tau * ratio * f * t) * np.exp(-t * decay)
            for ratio, vol, decay in [
                (1, 1, 3.4),
                (2.002, 0.24, 7),
                (3.96, 0.28, 9),
                (9.1, 0.07, 21),
            ]
        )
        x *= np.minimum(1, t / 0.004) * g * 0.049
        add(a, x, at)
        add(a, x * 0.094, at + 0.108)
    a[-19000:] *= np.linspace(1, 0, 19000)
    return a


if __name__ == "__main__":
    fx = foley()
    music = score()
    v = {"A": voice("A"), "B": voice("B")}
    for n in ("A", "B", "C"):
        x = v["B" if n == "C" else n] + fx + (music if n == "C" else 0)
        write(B / f"roh{n}.wav", fs, np.int16(np.clip(x, -1, 1) * 32767))
        import json

        cmd = ["ffmpeg", "-hide_banner", "-y", "-i", str(B / f"roh{n}.wav"), "-af"]
        norm = "loudnorm=I=-16:TP=-1.8:LRA=6"
        stats = sp.run(
            cmd + [norm + ":print_format=json", "-f", "null", "-"], capture_output=True, check=True
        ).stderr.decode()
        r = json.loads(stats[stats.rindex("{") : stats.rindex("}") + 1])
        more = ":measured_I={input_i}:measured_LRA={input_lra}:measured_TP={input_tp}:measured_thresh={input_thresh}:offset={target_offset}:linear=true".format(
            **r
        )
        sp.run(
            cmd + [norm + more, "-ar", "48000", "-loglevel", "error", str(B / f"mix{n}.wav")],
            check=True,
        )
