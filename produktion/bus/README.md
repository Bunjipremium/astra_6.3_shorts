# Schulbus-Probe erzeugen

Linux mit Python 3.12, Node.js mit npm, FFmpeg mit libx264 und AAC, ffprobe und den Schriften aus dem Debian-Paket `fonts-urw-base35`. Im Repository-Stamm ausführen. Die ersten Schritte laden die öffentlichen Satellitenkacheln und das Sprachmodell. Etwa 2 GB freien Platz zuzüglich Python-Umgebung einplanen.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r produktion/bus/requirements.txt
npm ci --prefix produktion/bus --ignore-scripts
python produktion/bus/cache.py
python produktion/bus/sat.py
node produktion/bus/projektion.mjs
python produktion/bus/stimmen.py
python produktion/bus/ton.py
python produktion/bus/schnitt.py
python produktion/bus/vergleich.py
python tests/check.py --video
```

Der lokale Ordner `build/` enthält danach die drei MP4-Dateien und den Offline-Vergleich. Im heruntergeladenen HTML lässt sich der Ton auch per A, B oder C wechseln. Der Browser muss Web Audio und H.264 unterstützen.

**Versionen** · Der Probelauf verwendete [Supertonic 3, Revision 3cadd1e](https://huggingface.co/Supertone/supertonic-3/tree/3cadd1ee6394adea1bd021217a0e650ede09a323). Bei vorhandenem Modell den Pfad zum Ordner mit `onnx/` und `voice_styles/` über `SUPERTONIC_DIR` setzen. Sonst lädt das SDK seine Standardfassung. Das kann bei künftigen Änderungen Ton und Timing verändern. ZIPs, Sprachmodelle und Caches werden nicht versioniert.

**Anpassen** · `stimmen.py` enthält sieben Texte und die zwei Presets. Die Einsatzzeiten stehen in `ton.py`, Beschriftungen und Schnitt in `schnitt.py`. Nach einer Textänderung die drei Stellen abgleichen. Die Timing-Prüfung schlägt bei Überlappungen an. `projektion.mjs` richtet die Ortsmarken per D3 Geo auf die Rasterprojektion aus. Die Kurve des schematischen Landwegs wurde am Mosaik entworfen. Nach Änderungen des Kartenausschnitts muss sie neu eingepasst werden.

**Weitergabe** · Bei Veränderungen [Quellen, maschinelle Sprache und Lizenzhinweise](../../piloten/02-point-roberts/README.md) mitführen. Das Rendern löst keinen Social-Media-Upload aus.
