# Warum die Welle zurückkommt

22 Wagen stehen im Modell mit jeweils 12,5 Metern Abstand von Fahrzeugmitte zu Fahrzeugmitte auf einem 275 Meter langen Ring. Jeder Wagen ist 4,4 Meter lang. Anfangs fahren alle 7,5 m/s, also 27 km/h. Im gleichmäßigen Zustand ist jede Beschleunigung null. Erst das Bremsmanöver von Gelb stört dieses Gleichgewicht.

[Die Rechnung](../src/traffic.py) verwendet pro Zeitschritt ein Dreißigstel einer Sekunde. Alle Wagen reagieren auf denselben Zustand vor dem Schritt. Die Position folgt aus der mittleren Geschwindigkeit vor und nach dem Schritt. Ein Durchlauf dauert 80 Modellsekunden. Der Schnitt zeigt Zeitlupe, Zeitraffer, Rücksprünge und einen angehaltenen Vergleich. Filmsekunden und Modellsekunden unterscheiden sich.

## Die Regeln

Mit dem Abstand d der Fahrzeugmitten entlang des Rings und der Geschwindigkeitsdifferenz Δv = vorn − hinten gelten in SI-Einheiten folgende Rechenregeln.

```text
v_ziel = begrenze(7,5 + 1,85 × (d − 12,5), 0, 12,5)
a      = (v_ziel − v) / 0,8 + 0,75 × Δv
```

Gelb bremst in beiden Läufen von Sekunde 0 bis 1,6 mit −3 m/s². Damit fällt seine Geschwindigkeit auf 9,72 km/h. Zunächst läuft dieselbe Störung durch beide Versuche. Weil die Reaktionen der Autos nacheinander einsetzen, verschiebt sich der Ort des Bremsens entgegen der Fahrtrichtung.

Ab Sekunde 32 verwendet nur Gelb in Versuch B die folgende Regel.

```text
a_gelb = 0,8 × (7,5 − v) + 0,6 × min(0, 0,6 × (d − 12,5) + Δv)
```

Bei einer großen Lücke zielt Gelb weiter auf 27 km/h. Es fährt dadurch eine Weile langsamer als sein Vordermann. Die Lücke wächst, bis der Verkehr weiter vorn wieder anzieht. Wird der Abstand knapp, reagiert Gelb weiterhin auf den Vordermann. Alle Beschleunigungen bleiben zwischen −5 und +2,5 m/s², die Geschwindigkeiten nichtnegativ.

## Prüfpunkte

| Modellzeit | A · gleiche Regel für alle | B · nur Gelb glättet sein Tempo |
| --- | --- | --- |
| 32 s | 26,13 km/h bei Gelb | Identische Ausgangslage |
| 38 s | 7,95 m freie Lücke vor Gelb | 30,71 m freie Lücke vor Gelb |
| 41,5 s | Gelb fährt 0,50 km/h | Gelb fährt 20,91 km/h |
| 80 s | 8 Wagen unter 1 km/h | 0 Wagen unter 1 km/h, Minimum 25,77 km/h |

„Unter 1 km/h“ ist eine Momentaufnahme. Jeder Wagen zählt zu diesem Zeitpunkt höchstens einmal. Auch im zweiten Durchlauf unterschreiten einzelne Autos kurzzeitig die Schwelle. Der Vergleich behauptet weder durchgehend störungsfreie Fahrt noch eine bestimmte Zeitersparnis.

Die Koeffizienten wurden für einen gut sichtbaren und kollisionsfreien Versuch gewählt. Das Modell hat eine Spur, identische Folgeparameter, keine Spurwechsel, keine explizite menschliche Reaktionsverzögerung und keine Wettereffekte. Die Schlussfrage öffnet ein hypothetisches Szenario für die nächste Folge. Die Rechnung ist keine verkehrstechnische Prognose und keine Fahrempfehlung.

Mit `python3 -m src.traffic` lassen sich beide Messreihen ausgeben. `make test` kontrolliert auch, dass in beiden Läufen der minimale Abstand der Stoßstangen mehr als einen Meter beträgt.
