"""Optional offline narration. The checked-in takes keep standard builds deterministic."""

import argparse
from hashlib import sha256
from urllib.request import urlretrieve

import numpy as np
from scipy.io import wavfile

from .episode import ALT, DURATION, LINES, PREVIEW, ROOT, VOICE

MODEL = "de_DE-thorsten-high.onnx"
URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/de/de_DE/thorsten/high/"
DIGESTS = {
    MODEL: "9df1c43c61149ef9b39e618e2b861fbe41e1fcea9390b2dac62e8761573ea4f1",
    MODEL + ".json": "6de734444e4c3f9e33b7ebe2746dbc19b71e85f613e79c65acf623200b99a76a",
}


def model():
    directory = ROOT / ".cache/voice"
    directory.mkdir(exist_ok=True, parents=True)
    for name, digest in DIGESTS.items():
        path = directory / name
        if not path.exists():
            urlretrieve(URL + name, path)
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Prüfsumme für {name} stimmt nicht")
    return directory / MODEL


def trim(data, sr):
    active = np.flatnonzero(abs(data) > 0.009)
    start = max(0, active[0] - int(0.048 * sr))
    return data[start : active[-1] + int(0.10 * sr)]


def record(alternate=False):
    import onnxruntime as rt
    from piper import PiperVoice, SynthesisConfig

    rt.set_seed(247)
    voice = PiperVoice.load(model())
    VOICE.mkdir(exist_ok=True, parents=True)
    lines = ALT if alternate else LINES
    prefix = "b" if alternate else ""
    for i, (start, line) in enumerate(lines):
        span = (
            lines[i + 1][0] if i + 1 < len(lines) else (PREVIEW if alternate else DURATION)
        ) - start
        spoken = line.replace("|", " ")
        config = SynthesisConfig(length_scale=1.05, noise_scale=0.45, noise_w_scale=0.42)
        chunks = [c.audio_float_array for c in voice.synthesize(spoken, config)]
        sr = voice.config.sample_rate
        data = trim(np.concatenate(chunks), sr)
        length = len(data) / sr
        print(
            f"{i:02} {length:.2f} / {span:.2f}  {length / (span - 0.14):.2f}  {spoken}", flush=True
        )
        wavfile.write(VOICE / f"{prefix}{i:02}.wav", sr, np.int16(data * 30000))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--alternate", action="store_true")
    record(parser.parse_args().alternate)
