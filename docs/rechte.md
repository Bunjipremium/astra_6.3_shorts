# Herkunft der Bestandteile

- **Bild** · Die Strecke, Bäume, Fahrzeugformen, Lichtkegel, Messanzeigen und die Kamera werden aus [Vektorgeometrie](../src/art.py) und [animierten Szenen](../src/film.py) berechnet. Keine Fremdclips, Stockaufnahmen oder Automarken.
- **Musik und Geräusche** · [Eigene Synthese](../src/sound.py) mit Sinustönen, gefiltertem Rauschen, Hüllkurven und einer programmierten Akkordfolge. Keine importierten Songaufnahmen.
- **Stimme** · Lokale Sprachsynthese mit [Piper](https://github.com/OHF-Voice/piper1-gpl), Modell [de_DE-thorsten-high](https://huggingface.co/rhasspy/piper-voices/blob/main/de/de_DE/thorsten/high/MODEL_CARD). Die Modellkarte nennt CC0 für den Datensatz. [Thorsten-Voice](https://www.thorsten-voice.de/) nennt ausdrücklich die kommerzielle Nutzung. Im Projekt liegen die gesprochenen Takes. Das Sprachmodell wird nur für neue Takes separat heruntergeladen und auf seine SHA-256-Prüfsummen geprüft.
- **Typografie** · Barlow Condensed ExtraBold und BoldItalic von [The Barlow Project Authors](https://github.com/google/fonts/tree/main/ofl/barlowcondensed). Der [vollständige OFL-Lizenztext](../assets/fonts/OFL.txt) liegt bei den unveränderten Schriften.
- **Wissenschaft** · Die [Publikationen](recherche.md#fachquellen) dienen als Hintergrund. Alle Werte im Video kommen aus unserem vereinfachten Modell.

Die jeweiligen Drittanbieter-Lizenzen gelten für ihre eigenen Bestandteile. Es wurde keine zusätzliche pauschale Lizenz für die Projektdateien vergeben. Die Aufnahme in ein Vergütungsprogramm bewertet TikTok separat.
