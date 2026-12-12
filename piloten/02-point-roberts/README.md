# 02 · Viermal über die Grenze

**Arbeitsprobe 0.2 · 18 Sekunden · offen für die gemeinsame Sichtung**  
Ein US-Schulbus fährt von Point Roberts nach Blaine. Weshalb muss er dafür durch ein anderes Land? Auf dem Rückweg wiederholt sich der Umweg.

![Sechs Einzelbilder der Busfahrt und der Karte](szenen.webp)

## Was wir prüfen

Im [Vergleich amerikanischer Beiträge](../../recherche/2026-12/usa.md) war die nützlichste Parallele das Dilemma bei Hausarrest und einem Brand. Eine Alltagshandlung stößt auf eine Regel. Der ältere Beitrag zu Point Nemo gibt dem Zuschauer eine konkrete räumliche Aufgabe. Hier verbinden wir diese zwei Erzählweisen mit einem eigenen Thema. Die Recherche belegt keinen aktuellen Hype um Point Roberts.

| Zeit | Was der Zuschauer erfährt | Was das Bild leistet |
|---|---|---|
| 0–3 s | Vier Grenzübertritte für einen Schultag | Ein selbst gezeichneter, fahrender Bus stellt den Alltag her. Berge und Sonne illustrieren die Szene. |
| 3–7,3 s | Wohnung und Highschool liegen beide in den USA. | Den ersten Ort zeigen und das zweite Ufer aufziehen. |
| 7,3–9,3 s | Rund 24 Kilometer Luftlinie führen quer über Wasser. | Eine gepunktete Linie scheitert an der Bucht. |
| 9,3–15,6 s | Hin und zurück entstehen vier Grenzübertritte. | Die Linie fährt um die Bucht, der Zähler reagiert an der Grenze. |
| 15,6–18 s | Wer legte die Grenze fest? | Der Schluss verweist auf den Vertrag von 1846. Diese Frage ließe sich in der Langfassung mit dem Dokument vertiefen. |

## Hörvergleich

| Fassung | KI-Stimme | Ton | Messung im MP4 |
|---|---|---|---|
| A | Supertonic 3 · F4 | Dezente Fahr- und Ortsgeräusche | −16,0 LUFS, −1,8 dBTP |
| B | Supertonic 3 · M3 | Dieselben Geräusche | −16,1 LUFS, −1,5 dBTP |
| C | Supertonic 3 · M3 | Wie B, dazu eigene kurze Marimba-Figuren | −16,1 LUFS, −1,4 dBTP |

A und B vergleichen die Lesarten mit leicht angepasstem Tempo. B und C isolieren die Musik. Die Bilder sind in den drei MP4-Dateien bitgleich. Mit [vergleich.py](../../produktion/bus/vergleich.py) lässt sich eine HTML-Datei zum lokalen Umschalten bauen. Der Text der Sprecher steht in [stimmen.py](../../produktion/bus/stimmen.py).

**Redaktionelle Präferenz vor dem Publikumstest** · B. Bei der Bucht klingt die weibliche Stimme fragend. Die tiefere Lesart trennt die Ortsangaben klarer. Die musikalischen Akzente von C lenken bei der Rückfahrt etwas vom Zählen ab. Diese Einschätzung ist subjektiv. Ob die Retention steigt, wissen wir erst nach einer Veröffentlichung.

**Offene Entscheidung** · Zuerst klären, ob der Schulweg neugierig macht. Dann Stimme und Musik wählen. Falls die Idee trägt, an der Textstelle aus Artikel I zeigen, wie die Linie des 49. Breitengrades über die Halbinsel läuft. Zum Schluss zur Rückfahrt zurückkehren. Bleibt diese Vertiefung schwach, kann die Geschichte kurz bleiben.

## Quellen und Grenzen der Darstellung

- [Blaine School District](https://www.blainesd.org/page/transportation) beschreibt den Campus in Blaine und die separate Primary School in Point Roberts. Die Geschichte betrifft den Bus zur Highschool in Blaine. Es gibt eine Grundschule vor Ort.
- [Atlas Obscura](https://www.atlasobscura.com/places/point-roberts) beschreibt beide Grenzübertritte, die Rückfahrt und den Highschool-Bus. [Viewpoint Vancouver](https://viewpointvancouver.ca/2020/08/24/point-roberts-gets-emergency-covid-ferry-service-to-american-mainlandat-a-cost/) dokumentiert den Schulbus ebenfalls. Die Szene stellt diesen beschriebenen Schulweg dar. Sie beansprucht keinen aktuellen Fahrplan.
- [International Boundary Commission](https://www.internationalboundarycommission.org/en/about/history.php) und [Oregon-Vertrag, Artikel I](https://avalon.law.yale.edu/19th_century/br-1846.asp). Die USA und Großbritannien vereinbarten 1846 diesen Grenzabschnitt. Die Linie ist am 49. Breitengrad vereinfacht, keine Aussage zum Verlauf der Seegrenze.
- **Contains modified Copernicus Sentinel data 2025**. Zwei Sentinel-2C-Aufnahmen vom 22. August 2025, Kacheln 10UDV und 10UEV, L2A, True Color. [Quelle und Verarbeitung](../../produktion/bus/sat.py) · [Nutzungshinweise](https://sentinels.copernicus.eu/documents/247904/690755/Sentinel_Data_Legal_Notice). Für den Film zum Mosaik verbunden, projiziert, beschnitten und beschriftet. Die gelbe Strecke ist eine Skizze. Die [beiden Ortsmarker](../../produktion/bus/projektion.mjs) sind repräsentative Punkte. Der Großkreisabstand liegt bei rund 24 km. Die Marker sind keine Wohn- oder Haltestellenadressen.
- [Supertonic, Software und Lizenz](../../recherche/2026-12/animation.md). Sprache ist generiert. Alle Geräusche und die Musik wurden lokal synthetisiert. Es sind keine fremden Filmsequenzen oder Musikaufnahmen enthalten.
