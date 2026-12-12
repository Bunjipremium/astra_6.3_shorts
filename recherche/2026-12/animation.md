# Kartenanimation und Medienwerkzeuge

Stand 12. Dezember 2026. Entscheidungsfrage für den Schulbusversuch ist, wie ein Zuschauer in kurzer Zeit zwei Grenzübertritte versteht. Relevante Kriterien sind kontrollierbare Koordinaten, lesbare Schrift im Hochformat, wiederholbare Einzelbilder und getrennte Rechte an Software und Daten.

## Was aus den Repositories brauchbar ist

| Projekt | Was es übernimmt | Entscheidung |
|---|---|---|
| [D3 Geo](https://github.com/d3/d3-geo) · [ISC](https://github.com/d3/d3-geo/blob/main/LICENSE) | Projiziert Ortsmarken und Geometrien in die gewählte Kartenansicht. | **Im Probeschnitt eingesetzt.** Die Mercator-Projektion ist an das Satellitenbild gebunden. Die Bewegung kommt aus der eigenen Schnittdatei. |
| [VersaTiles Map Animator](https://github.com/versatiles-org/versatiles-map-animator) · [MIT](https://github.com/versatiles-org/versatiles-map-animator/blob/main/LICENSE) | Kamerafahrten mit Wegpunkten, Zoom, Neigung, Drehung und einstellbarer Beschleunigung. Renderer für Filmexport. | Erste Wahl für einen Folgetest mit Gelände oder einer längeren Anflugsequenz. Vorab die verwendeten Kachelquellen und die Reproduzierbarkeit der Ansicht prüfen. |
| [mapcast](https://github.com/21prnv/mapcast) · [MIT](https://github.com/21prnv/mapcast/blob/main/LICENSE) | Länder und Regionen in JSON beschreiben, hervorheben, Kamerafahrten und MP4s erzeugen. | Für schnelle Entwürfe auf Länderebene interessant. Für ein Dorf an einer Bucht brauchen wir präzisere örtliche Kontrolle. |
| [Motion Canvas](https://github.com/motion-canvas/motion-canvas) · [MIT](https://github.com/motion-canvas/motion-canvas/blob/main/LICENSE) | Kombiniert Text, Formen und Bewegung mit einer Vorschau und zeitlich steuerbaren Szenen. | Kandidat für manuelles Timing und animierte Dokumente. Die Datenprojektion bleibt eine separate Aufgabe. |
| [Map Documentary Maker](https://github.com/mrgoraya/map-documentary-maker) · [MIT](https://github.com/mrgoraya/map-documentary-maker/blob/main/LICENSE) | Verbindet Recherche, Faktenprüfung, Erzählung, Medienbeschaffung und Karten zu einer Produktionsanleitung. | Das getrennte Prüfen von Fakten und Timing ist nützlich. Stimmen, Lizenzen und Bildmaterial pro Szene eigenständig auswählen. |

D3 wurde mit den Daten des Piloten ausgeführt. Die übrigen Einträge sind Prüfungen der Projektbeschreibungen und Lizenzen. Es gab keinen vergleichenden Render-Benchmark. Weder MIT noch ISC klären die Rechte an fremden Kacheln, Schriften, Stimmen oder Videos.

## Bild- und Videogenerierung

Im verfügbaren Werkzeugkatalog gibt es Bildgenerierung, Videoanalyse und über die Integrationen Runway und fal auch generative Videowerkzeuge. Ob eine Generierung möglich und im Preis enthalten ist, hängt von der jeweiligen Freischaltung und dem Modell ab.

Für den Schulbus entstand eine eigene animierte Illustration. Ein generiertes Bild eignet sich als Konzept für eine stilisierte Eröffnung. Falls ein künftiger Clip zusätzlich eine synthetische Nahaufnahme verwendet, vor dem Render Stil, Bildgrenzen und Länge festlegen und den Beispielcharakter sichtbar machen. Ortsnamen, Karten, Belege und die Route werden separat gesetzt. Die Filmkritik nutzt aus der Storytelling-Anleitung die Frage, was jede Einstellung neu zeigt. Es wurde kein externes Video generiert.

## Lokale Sprachsynthese

[Supertonic 3](https://huggingface.co/Supertone/supertonic-3/tree/3cadd1ee6394adea1bd021217a0e650ede09a323) läuft auf der CPU. Verwendet wurden zwei fertige Stilprofile. Die [OpenRAIL-M-Lizenz](https://huggingface.co/Supertone/supertonic-3/blob/3cadd1ee6394adea1bd021217a0e650ede09a323/LICENSE) enthält kein generelles Verbot kommerzieller Ausgaben. Abschnitt 6 belässt die Verantwortung für die Ausgabe beim Anwender. Anlage A verlangt unter anderem den ausdrücklichen Hinweis auf maschinell erzeugte Inhalte. Die Proben enthalten „KI-Stimme“. Keine echte Person imitieren. Es werden keine Gewichte weitergegeben.

[Cloud-APIs und Kosten](sprach-apis.md) · [Prüfung der Umsetzung](../../piloten/02-point-roberts/README.md)
