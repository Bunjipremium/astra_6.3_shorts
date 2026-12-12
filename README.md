# ASTRA · Er steckt im eigenen Stau

Ein gelbes Auto bremst 1,6 Sekunden. Kurz darauf holt es seinen eigenen Stau ein. Im zweiten Versuch ändert sich genau eine Regel. Was macht das mit den übrigen 21 Autos?

[**Pilotfilm ansehen · 68 Sekunden**](output/phantomstau.mp4) · [Einstieg A](output/einstieg-a.mp4) · [Einstieg B](output/einstieg-b.mp4) · [Deutsche Untertitel](output/phantomstau.de.srt)

<a href="output/phantomstau.mp4"><img src="output/cover.jpg" width="285" alt="Nahaufnahme des gelben Wagens im eigenen Stau"></a>
<a href="output/vergleich.jpg"><img src="output/vergleich.jpg" width="285" alt="Zwei simulierte Kreisbahnen nach 80 Sekunden"></a>

**Stand** · Fertiger deutschsprachiger Pilot mit Einstieg A. H.264, 1080 × 1920, 30 fps, AAC Stereo, eingebrannte deutsche Untertitel. Die beiden kurzen Einstiege dienen dem internen Vergleich. Keine Veröffentlichung auf TikTok. Keine gemessenen Reichweiten oder Umsätze.

## Redaktion

| Frage | Datei |
| --- | --- |
| Warum dieses Thema, welche Daten gibt es und wie funktioniert Creator Rewards? | [Recherche und Quellen](docs/recherche.md) |
| Welche Beschreibung passt, wo steht der Schnittplan und wie geht der nächste Test? | [Redaktion und Veröffentlichung](episodes/01-phantomstau/redaktion.md) |
| Woher kommen die acht langsamen Autos und der Vergleichswert? | [Modell und Grenzen](docs/modell.md) |
| Woher kommen Stimme, Sound und Schrift? | [Materialnachweise](docs/rechte.md) |

## Lokal starten

Für Linux mit Python 3.12, GNU Make und FFmpeg inklusive ffprobe, libx264 und AAC. Die Standardproduktion nutzt die mitgelieferten Sprachaufnahmen. Nach dem Installieren der Pakete funktioniert sie offline.

```bash
git clone --branch studio/phantomstau --single-branch https://github.com/Bunjipremium/astra_6.3_shorts.git
cd astra_6.3_shorts
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
make check
```

| Befehl | Ergebnis |
| --- | --- |
| `make` | Film, zwei Einstiege, Standbilder, Untertitel, Tests und technische Abnahme |
| `make stills` | Schnellvorschau von Cover und Vergleich, SRT-Datei |
| `make video` | Bild und Ton komplett neu rendern und zusammenführen |
| `make audio mux` | Ton neu erzeugen und mit der vorhandenen lokalen Bildspur verbinden |
| `make hooks` | Zwei 6,8-Sekunden-Ausschnitte. Benötigt den fertigen Pilotfilm. |
| `python3 -m src.traffic` | Modellwerte für A und B |
| `make test` | Sechs Prüfungen für Modell, Zeitachse und Text |
| `make check` | Tests, vollständiges Decodieren aller drei Filme und Abgleich mit den Exportvorgaben |

Die Versionierung enthält die Endprodukte in `output/`. Zwischenstände wie `picture.mp4`, `audio.m4a` und `mix.wav` bleiben lokal. Für eine reine Tonänderung nach einem frischen Klon zuerst `make picture` ausführen. Die Branch hat eine eigenständige Historie.

## Eine Folge bearbeiten

1. Im Ordner [episodes/01-phantomstau](episodes/01-phantomstau) enthält `text.json` Startzeit und Sprechtext. Ein senkrechter Strich trennt zwei Untertitelteile. `einstieg-b.json` beschreibt die alternative Eröffnung. Bei Änderungen die Sprachaufnahmen passend ersetzen.
2. [src/traffic.py](src/traffic.py) berechnet den Verkehr. [src/edit.py](src/edit.py) ordnet Filmzeit und Versuchszeit einander zu. Nach jeder Modelländerung die Behauptungen im Text und die Tests neu prüfen.
3. [src/art.py](src/art.py) zeichnet Fahrzeuge und Strecke, [src/film.py](src/film.py) steuert Kamera und Einblendungen. [src/sound.py](src/sound.py) erzeugt Musik und mischt die Stimme. [src/hooks.py](src/hooks.py) rendert den alternativen Einstieg.
4. Mit `make stills` die Gestaltung und mit `make` die vollständige Ausgabe prüfen. Versionsstände können je nach Encoder binär abweichen.

### Optional neue Sprecheraufnahmen erzeugen

```bash
python3 -m pip install -r requirements-voice.txt
make voice
make
```

`make voice` lädt beim ersten Mal das Modell nach `.cache/voice/` und ersetzt die WAV-Dateien in `assets/voice/`. Vor der Übernahme anhören. Eigene Aufnahmen können die nummerierten Mono-WAVs im 16-Bit-PCM-Format ersetzen. Die Lautstärke wird beim Mischen angeglichen.
