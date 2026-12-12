"""Generate two German takes from the fixed Supertonic 3 presets. Label as AI speech."""

from pathlib import Path
import numpy as np
from supertonic import TTS

import os

B = Path(__file__).resolve().parents[2] / "build"
B.mkdir(exist_ok=True)
text = [
    "Viermal über die Grenze. Für einen einzigen Schultag.",
    "Du wohnst hier, in den USA.",
    "Deine Schule liegt da drüben. Auch in den USA.",
    "Aber dazwischen liegt diese Bucht.",
    "Der Schulbus muss also durch Kanada.",
    "Einmal raus, einmal rein. Und nachmittags das Ganze zurück.",
    "Wer hat denn hier die Grenze gezogen?",
]
if __name__ == "__main__":
    tts = TTS(
        model_dir=os.environ.get("SUPERTONIC_DIR"),
        auto_download="SUPERTONIC_DIR" not in os.environ,
        intra_op_num_threads=2,
    )
    for name, preset, speed in [("A", "F4", 1.045), ("B", "M3", 1.025)]:
        style = tts.get_voice_style(voice_name=preset)
        for i, line in enumerate(text):
            np.random.seed(321 + i)
            wav, d = tts.synthesize(line, voice_style=style, total_steps=10, speed=speed, lang="de")
            tts.save_audio(wav, str(B / f"{name}{i}.wav"))
            print(name, i, round(float(d[0]), 2), flush=True)
