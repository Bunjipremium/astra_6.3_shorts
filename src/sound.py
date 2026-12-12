"""Original 120 BPM score, foley, narration and final stereo mix."""

import json
import re
import subprocess

import numpy as np
from scipy import signal
from scipy.io import wavfile

from .episode import ALT, DURATION, LINES, OUT, PREVIEW, VOICE

SR = 48000
TAU = np.pi * 2


def times(length):
    return np.arange(round(length * SR)) / SR


def sine(hz, t):
    return np.sin(TAU * hz * t)


def hz(note):
    return 440 * 2 ** ((note - 69) / 12)


def filtered(wave, freq, kind):
    return signal.sosfilt(signal.butter(3, freq, btype=kind, fs=SR, output="sos"), wave)


def put(track, at, wave, level=1.0, pan=0.0):
    start = round(at * SR)
    segment = track[start : start + len(wave)]
    segment += level * wave[: len(segment), None] * np.sqrt([1 - pan, 1 + pan])


def score():
    music = np.zeros((SR * DURATION, 2))
    rng = np.random.default_rng(108)
    # D minor pulse moves into the relative major as the intervention takes effect.
    dark = [(38, 53, 57, 64, 69), (34, 53, 57, 62, 65), (36, 52, 55, 62, 67), (33, 52, 57, 61, 64)]
    light = [(41, 53, 60, 64, 69), (36, 55, 60, 62, 67), (38, 53, 57, 62, 65), (34, 53, 57, 60, 65)]
    for bar in range(34):
        start = bar * 2
        chord = (dark if start < 40 else light)[bar % 4]
        t = times(2.48)
        pad = np.zeros_like(t)
        for i, note in enumerate(chord[1:]):
            f = hz(note)
            pad += sine(f, t) + 0.48 * sine(f + 1.23, t) + 0.18 * sine(2 * f, t)
        put(music, start, pad * np.sin(np.pi * t / 2.48) ** 1.4, 0.011, (-1) ** bar * 0.31)
        for eighth in range(8):
            at = start + eighth * 0.25
            if 5.75 <= at < 6.75 or 32.75 <= at < 37.75 or at >= 65:
                continue
            if eighth in [0, 3, 6]:
                t = times(0.54)
                f = hz(chord[0])
                bass = (
                    (sine(f, t) + 0.43 * sine(f * 2, t) + 0.16 * sine(f * 3, t))
                    * np.exp(-7 * t)
                    * (1 - np.exp(-170 * t))
                )
                put(music, at, bass, 0.096)
            if eighth == 0 or (eighth == 4 and start > 7) or (eighth == 6 and 20 <= start < 32):
                t = times(0.45)
                kick = np.sin(TAU * (49 * t + 2.6 * (1 - np.exp(-44 * t)))) * np.exp(-14 * t)
                put(music, at, kick, 0.22)
            if eighth in (2, 6) and start > 9:
                t = times(0.23)
                snare = filtered(rng.normal(size=len(t)), [980, 8100], "bandpass") + 0.35 * sine(
                    183, t
                )
                put(music, at, snare * np.exp(-29 * t), 0.053, 0.11)
            if start > 11 and (eighth % 2 or 25 < at < 32):
                t = times(0.085)
                hat = filtered(rng.normal(size=len(t)), 8400, "highpass")
                put(music, at, hat * np.exp(-81 * t), 0.038, (-1) ** (eighth // 2) * 0.48)
            if eighth in (0, 3, 5) or (eighth == 7 and 18 <= at <= 57):
                t = times(0.8)
                note = chord[{0: 1, 3: 3, 5: 4, 7: 2}[eighth]] + 12
                f = hz(note)
                bell = (
                    sine(f, t)
                    + 0.24 * sine(2.003 * f, t)
                    + 0.12 * sine(3.998 * f, t) * np.exp(-30 * t)
                )
                bell *= np.exp(-8 * t) * (1 - np.exp(-310 * t))
                level = 0.045 if bar % 2 == 0 else 0.03
                put(music, at, bell, level, (-1) ** eighth * 0.32)
                put(music, at + 0.375, bell, level * 0.29, -0.45)
    # Close passes, the two rewinds and a pitch-falling stop.
    for at, duration in [
        (0, 0.72),
        (2.6, 1.66),
        (5.79, 1.02),
        (9.63, 0.65),
        (13.1, 0.94),
        (15.64, 1.1),
        (18.81, 0.61),
        (27.97, 0.78),
        (30.58, 2.2),
        (36.33, 1.44),
        (39.1, 0.6),
        (46.3, 0.52),
        (49.55, 0.61),
        (64.65, 0.53),
    ]:
        t = times(duration)
        x = t / duration
        noise = filtered(rng.normal(size=len(t)), [175, 2320], "bandpass")
        wind = (noise + 0.19 * sine(134 - 33 * x, t)) * np.sin(np.pi * x) ** 2
        put(music, at, wind, 0.115, 0.39 if at > 20 else -0.39)
        if at in (5.79, 36.33):
            rewind = sine(244 + 320 * x, t) * (0.53 + 0.47 * sine(13, t)) * np.sin(np.pi * x) ** 2
            put(music, at, rewind, 0.076)
    for at, note in [
        (10.36, 74),
        (14.26, 72),
        (16.84, 69),
        (32.95, 50),
        (57.97, 74),
        (61.2, 77),
        (61.45, 81),
        (64.96, 84),
    ]:
        t = times(1.15)
        chime = (sine(hz(note), t) + 0.28 * sine(hz(note) * 2, t)) * np.exp(-5 * t)
        put(music, at, chime, 0.09)
    return music


def mix(alternate=False):
    music = score()
    voice = np.zeros_like(music)
    gain = np.ones(len(voice))
    lines = ALT if alternate else LINES
    prefix = "b" if alternate else ""
    for i, (start, _) in enumerate(lines):
        rate, take = wavfile.read(VOICE / f"{prefix}{i:02}.wav")
        take = signal.resample_poly(take.astype(float) / 32768, SR, rate)
        take = filtered(take, 84, "highpass")
        take += 0.17 * filtered(take, [1400, 4200], "bandpass")
        rms = np.sqrt(np.mean(take**2))
        take = 0.78 * np.tanh(take * 0.215 / rms)
        take[:200] *= np.linspace(0, 1, 200)
        take[-400:] *= np.linspace(1, 0, 400)
        put(voice, start, take)
        a = round(start * SR)
        b = a + len(take)
        left = max(0, a - int(0.10 * SR))
        right = min(len(voice), b + int(0.33 * SR))
        env = np.interp(np.arange(left, right), [left, a, b, right], [1, 0.55, 0.55, 1])
        gain[left:right] = np.minimum(gain[left:right], env)
    mix = voice + 0.78 * music * gain[:, None]
    mix[-SR // 2 :] *= np.linspace(1, 0, SR // 2)[:, None]
    if alternate:
        mix = mix[: round(PREVIEW * SR)]
        mix[-2000:] *= np.linspace(1, 0, 2000)[:, None]
    wavfile.write(OUT / ("intro.wav" if alternate else "mix.wav"), SR, mix.astype(np.float32))


def master():
    # Two-pass EBU R128 measurement and peak-limited gain before AAC encoding.
    norm = "loudnorm=I=-15:LRA=8:TP=-1.8"
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-nostats",
        "-i",
        str(OUT / "mix.wav"),
        "-af",
        norm + ":print_format=json",
        "-f",
        "null",
        "-",
    ]
    log = subprocess.run(cmd, capture_output=True, text=True, check=True).stderr
    data = json.loads(re.search(r"\{[^{}]+\}", log).group())
    for name in ["I", "LRA", "TP", "thresh"]:
        norm += f":measured_{name}=" + data["input_" + name.lower()]
    norm += ":offset=" + data["target_offset"] + ":linear=true"
    subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(OUT / "mix.wav"),
            "-af",
            norm,
            "-ar",
            str(SR),
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            str(OUT / "audio.m4a"),
        ],
        check=True,
    )


if __name__ == "__main__":
    mix()
    master()
