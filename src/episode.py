"""One clock for the traffic, the edit, the audio mix and the subtitle file."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
EP = ROOT / "episodes/01-phantomstau"
VOICE = ROOT / "assets/voice"
FPS = 30
DURATION = 68
LINES = json.loads((EP / "text.json").read_text(encoding="utf-8"))
ALT = json.loads((EP / "einstieg-b.json").read_text(encoding="utf-8"))
PREVIEW = 6.8
