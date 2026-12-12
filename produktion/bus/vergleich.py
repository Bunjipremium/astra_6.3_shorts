"""Pack a self-contained offline review with a single picture and three synchronized mixes."""

from pathlib import Path
import base64

base = Path(__file__).resolve().parents[2] / "build"
page = Path(__file__).with_name("vergleich.html").read_text()
for tag, file in [("FILM", "Bild.mp4")] + [(f"MIX_{s}", f"mix{s}.wav") for s in "ABC"]:
    assert page.count("@@" + tag + "@@") == 1
    page = page.replace("@@" + tag + "@@", base64.b64encode((base / file).read_bytes()).decode())
(base / "Stimmvergleich.html").write_text(page)
