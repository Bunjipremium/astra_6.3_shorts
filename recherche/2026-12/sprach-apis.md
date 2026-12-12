# Deutsche Sprecherstimmen für monetarisierte Videos

Stand 12. Dezember 2026 · API-Tarife in US-Dollar · Vorgefertigte Stimmen für eigene Texte

**Erste Wahl zum Ausprobieren ist Google Cloud Text-to-Speech mit Chirp 3 HD.** Das monatliche Freikontingent reicht für eine regelmäßige Kurzvideoserie. Google erlaubt die Verwendung des erzeugten Tons in Videos unter den Cloud-Bedingungen. Eine gesonderte Zusage für monetarisierte TikToks fehlt. Wer eine ausdrückliche Erlaubnis für kommerzielle Nutzung bevorzugt, findet sie bei Azure im Bezahltarif oder bei ElevenLabs ab einem kostenpflichtigen Abo.

| API und deutsche Stimmen | Kosten | Was für die Veröffentlichung gilt |
|---|---|---|
| Google Cloud Chirp 3 HD · `de-DE-Chirp3-HD-Kore`, `de-DE-Chirp3-HD-Charon` | 1 Mio. Zeichen pro Monat frei, darüber 30 USD je Mio. | Google nennt Videos ausdrücklich. Für das monatliche Freikontingent ist in den geprüften Regeln keine Beschränkung auf private Nutzung ausgewiesen. Abrechnung muss aktiviert sein. |
| Google Cloud WaveNet · `de-DE-Wavenet-G`, `de-DE-Wavenet-H` | 4 Mio. Zeichen pro Monat frei, darüber 4 USD je Mio. | Gleiche Medienregel. Standard und WaveNet haben dieselbe Abrechnungsnummer. Für die Planung ein gemeinsames Kontingent ansetzen. |
| Azure Speech · `de-DE-KatjaNeural`, `de-DE-ConradNeural` | F0 bietet 500.000 Zeichen pro Monat. Der Preis für S0 hängt von der Region ab. | Microsoft gewährt das Nutzungsrecht für die Ausgabe vorgefertigter neuronaler Stimmen ausdrücklich nur im Bezahltarif. Für die Veröffentlichung direkt in S0 erzeugen. |
| ElevenLabs Multilingual v2 · Deutsch mit passender deutscher Stimme | Free enthält 10.000 Zeichen. Starter kostet regulär 6 USD pro Monat für 75.000 Zeichen. | Free erlaubt nur nichtkommerzielle Nutzung mit Namensnennung. Ein späteres Upgrade deckt alte Aufnahmen nicht ab. Im bezahlten Abo neu erzeugen. Für Beta-Dienste gilt keine kommerzielle Freigabe. |
| Amazon Polly Neural · `Vicki`, `Daniel` | 16 USD je Mio. Zeichen laut Standardpreisliste. Neukunden können befristete AWS-Guthaben nutzen. | AWS ordnet die Ausgabe dem Kunden zu und erlaubt die Wiederverwendung. Die Rechte am Eingabetext müssen vorliegen. Der kostenlose Neukundenplan endet nach spätestens sechs Monaten oder bei Verbrauch des Guthabens. |

## Aufnahme und Kosten prüfen

1. **Stimmen vergleichen.** Für beide Google-Stimmen dieselben zwei Sätze mit Ortsnamen und Zahlen verwenden. Ein Beispiel wäre „Sind es von München nach Reykjavík mehr als zweitausend Kilometer? Wir messen die Strecke auf der Karte.“ Auf dem Handy auf Betonung, Verständlichkeit und Pausen achten. Die Auswahl oben beruht auf Dokumentation. Ein Hörtest steht aus.
2. **Pausen setzen.** Bei synchroner Chirp-3-HD-Synthese unterstützt Google SSML, etwa `<speak>Schau auf die Küste.<break time="350ms"/>Jetzt steigt der Meeresspiegel.</speak>`. Pro synchroner Anfrage höchstens 5.000 UTF-8-Bytes einplanen. Streaming unterstützt dieses SSML nicht.
3. **Verbrauch begrenzen.** 30 Texte × 1.000 Zeichen × zwei vollständige Aufnahmen ergeben 60.000 Zeichen. Das entspricht 6 % des Chirp-Kontingents. Google zählt Leerzeichen, Zeilenumbrüche und fast alle SSML-Tags mit. Ein eigenes Monatslimit vor dem Absenden prüfen und fertige Audiodateien wiederverwenden. Bei aktivierter regulärer Abrechnung kostet Mehrverbrauch automatisch Geld.

Die Freimengen beziehen sich auf die genannten Modelle. Für Gemini-TTS weist Google keine entsprechende Freimenge aus. Anbieterrechte und die Teilnahmebedingungen der Videoplattform getrennt prüfen.

## Offizielle Quellen

- **Google Cloud** · [Preise](https://cloud.google.com/text-to-speech/pricing) · [Mediennutzung](https://docs.cloud.google.com/text-to-speech/docs/basics) · [Vertragsbedingungen](https://cloud.google.com/terms) · [Stimmen und Hörbeispiele](https://docs.cloud.google.com/text-to-speech/docs/list-voices-and-types) · [Chirp 3 HD und SSML](https://docs.cloud.google.com/text-to-speech/docs/chirp3-hd) · [Größenlimits](https://docs.cloud.google.com/text-to-speech/quotas)
- **Microsoft** · [Preise](https://azure.microsoft.com/en-us/pricing/details/speech/) · [Product Terms, Abschnitt „TTS Service output use rights“](https://www.microsoft.com/licensing/terms/productoffering/MicrosoftAzure/MCA) · [Deutsche Stimmen](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)
- **ElevenLabs** · [API-Preise](https://elevenlabs.io/pricing/api) · [EU-Bedingungen](https://elevenlabs.io/terms-of-use-eu) · [Veröffentlichungsrechte](https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform) · [Modelle und Sprachen](https://elevenlabs.io/docs/overview/models)
- **AWS** · [Polly-Preise](https://aws.amazon.com/polly/pricing/) · [Gratisplan](https://aws.amazon.com/free/free-tier-faqs/) · [Rechte an Aufnahmen](https://aws.amazon.com/polly/faqs/) · [Deutsche Stimmen](https://docs.aws.amazon.com/polly/latest/dg/available-voices.html)
