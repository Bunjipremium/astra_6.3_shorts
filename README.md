# Astra Shorts

Deutschsprachige Kurzfilme über Wissenschaft und Geografie. Jede Geschichte stellt eine Alltagsfrage, die sich mit einer Karte beantworten lässt.

**12. Dezember 2026 · Version 0.2 · Sichtung offen**  
[Zum neuen Schulbus-Test](piloten/02-point-roberts/README.md) · [Schnitt und Stimmen reproduzieren](produktion/bus/README.md) · [Bisherige Erkenntnisse](redaktion/best-practices.md)

![Viermal über die Grenze, sechs Szenen](piloten/02-point-roberts/szenen.webp)

## Wo steht das Projekt?

| Stand | Entscheidung | Material |
|---|---|---|
| 0.1 · Diomedes | Als Referenz archiviert. Erzählung, Gestaltung, Stimme und Musik überzeugten bei der Sichtung nicht. | [Skript, Untertitel und Kritik mit Zeitmarken](piloten/01-diomedes/README.md) |
| 0.2 · Point Roberts | 18 Sekunden, zwei KI-Stimmen, drei Tonfassungen. Gemeinsame Auswahl steht aus. | [Quellen und Hörvergleich](piloten/02-point-roberts/README.md) |
| Themenreserve | Ein deutsches Dorf mit zwei Postleitzahlen. | [Sprecherentwurf Büsingen](redaktion/idee-buesingen.md) |

## Was die Recherche trägt

- [Kanalvergleich](recherche/2026-12/kanalvergleich.md) mit [135 Dezemberclips](recherche/2026-12/clips.csv) und [21 Kanälen](recherche/2026-12/Kanaele.csv). Der Median von @der_lonell liegt bei 50.350. Das ist eine gezielte Auswahl, keine Plattformrangliste.
- [US-Vergleich](recherche/2026-12/usa.md) mit sieben aktuellen und vier älteren Beiträgen. Zehn verfügbare Untertitelspuren erlauben Aussagen zum gesprochenen Einstieg. Aufrufe sind weltweite Zähler.
- [Vergütung](recherche/2026-12/Verguetung.md) und [Sprach-APIs](recherche/2026-12/sprach-apis.md). Ein fester RPM-Aufschlag für Geografie ist nicht belegt.
- [Kartenanimation und Medienwerkzeuge](recherche/2026-12/animation.md). D3 Geo kam in Pilot 02 zum Einsatz.

## Wie wir weiterarbeiten

1. **Recherche** · Beobachtung, Quelle, Abrufdatum und offene Frage trennen. Fremde Skripte und Aufnahmen bleiben bei den Urhebern.
2. **Redaktion** · Die [Prüffragen](redaktion/best-practices.md) zuerst auf eine kurze Szene anwenden. Nach der Sichtung nur eine Variable ändern.
3. **Produktion** · [Schnittwerkzeuge](produktion/bus/README.md) und [Tests](tests/check.py) liegen im Repository. Ohne Mediendownload prüft `python tests/check.py` die Tabellen und relativen Links.
4. **Auswertung** · [Messplan und leere Vorlage](auswertung/README.md). Bisher ist kein Film auf TikTok erschienen. Es liegen keine eigenen Bindungs- oder Erlösdaten vor.

Die veröffentlichten Dateien enthalten keine Zugangsdaten, Modellgewichte oder privaten Analytics. Video-Master bleiben außerhalb von Git.

Contains modified Copernicus Sentinel data 2025. Die Stimme des Schulbus-Tests ist maschinell erzeugt.
