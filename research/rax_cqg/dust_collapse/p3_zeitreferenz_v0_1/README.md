# X6 · CST-DUST 2.4.4 · Welche Zeitinformation erreicht Ereignis 21?

Arbeitsbericht vom 11. Dezember 2026. Die früh übermittelte Zeitvorgabe ermöglicht im Modell 128 richtige Fensterentscheidungen bei 160 stationären Zuständen. 32 bleiben offen. Die richtige Zuordnung ist entscheidend. Bei allen 64 gezielten Vertauschungen kippt die Entscheidung. Eine später verfügbare Kontrolle erkennt den Widerspruch. Die unabhängige physische Uhr bleibt offen.

[Bericht im Browser öffnen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeitreferenz_v0_1/X6_Zeitreferenz.html) · [Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeitreferenz_v0_1/) · [Vollständiges Prüfpaket](X6_Zeitreferenz_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Lesen und nachprüfen

- [HTML-Quelldatei des Berichts](X6_Zeitreferenz.html) mit Ergebnissen, Einschränkungen und einem konkreten Fallpaar.
- [Mathematischer Nachweis](Nachweis.md) mit der lokalen Nichtbestimmbarkeit, dem Übertragungsmodell und der getrennten Endauswertung.
- [Prüfplan](Plan.md) und [Anschlussversuch](Anschluss.md).
- [Einzelvergleich](Vergleich.csv) mit 864 Meldungen zu 160 Zuständen. [Hauptauswertung](Ergebnis.json), [nachträglicher Vergleich](Nachtest.json) und [getrennte Berichte](Verteilt.json).
- [Intervallrechnung](Lokaler_Rang.json) und [Gegenrechnung](Gegenrechnung.json) für die 32 schon aus dem Vorgänger bekannten Schnitte.

## Rechnen

Das [Original-ZIP](X6_Zeitreferenz_Pruefpaket.zip) in einen leeren Ordner entpacken. Im Verzeichnis X6_Zeitreferenz mit Python 3.12 ohne Optimierung starten. Nur die Standardbibliothek wird benötigt. Die Rechnung nutzt bis zu vier lokale Prozesse und benötigt keine Netzverbindung.

```sh
python3 -B verify.py
python3 -B verify.py --full
```

Der Kurztest prüft das paketinterne Manifest, die vier Stufen der internen Festlegung, den Fahrplan, sämtliche Messmeldungen, Vorhersagen, Entscheidungsreferenzen, Negativkontrollen, Zusatzrechnungen und Tabellen. Der Volltest rechnet zusätzlich die 32 Schnitte anhand der archivierten Zentren nach, prüft beide Rangnachweise, erzeugt alle 160 Zustände erneut und kontrolliert ihre Gleichungen auf einem zweiten Rechenweg. Die erzeugten Dateien werden bytegenau verglichen. Das Programm entpackt den Vorgänger und dessen Eingaben lokal. Für die vollständige Wiederholung aller älteren Studien stehen deren eigene Prüfprogramme zur Verfügung.

## Was die Tabelle zählt

Die Basis sind 32 Konfigurationen aus N25 und N26, je zwei Familien und acht Exponenten. Pro Konfiguration gibt es ein Lösungspaar A/B mit gleichen Randdaten, zwei Varianten minus/plus mit exakt denselben lokalen Uhren bei verschiedenen Randdaten und einen grenznahen Anker zero. Die Bezeichnung zero garantiert keine exakte Gleichheit am Schnitt. Die 160 Zustände sind voneinander abhängig.

- early bezeichnet den planmässigen Versuch an Ort 21. late verwendet die spätere Gegenmessung. lost, timeout und uncalibrated simulieren jeweils den Ausfall einer Voraussetzung des Zeitvergleichs. swapped steht für die absichtliche Vertauschung innerhalb eines Variantenpaars.
- true bezeichnet die Referenz aus den geprüften Feldintervallen. pred ist die vorab gespeicherte Entscheidung. low, high und past beziehen sich auf die untere Grenze, die obere Grenze und die frühere Anzeige 19. Plus bedeutet erfüllt, Minus verletzt und das Fragezeichen offen. local kombiniert genau diese drei Bedingungen. Die zusätzliche Zeitinformation ist darin bereits enthalten.
- side ist das Vorzeichen der terminalen Seitenbilanz. Null würde eine Enthaltung bezeichnen. Die Felder incomparable_clear und late_clear enthalten die zwei weiteren globalen Tests. full ist das vollständige Referenzurteil. upper_delta_center und upper_delta_radius beschreiben die Differenz obere Grenze minus y21 in Rohzeit als rationale Zahlen.

## Herkunft und Prüfkette

Grundlage ist [Etappe 2.4.3 auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1da5def0450230dcd12f4b500a6f3471e66bded3/research/rax_cqg/dust_collapse/p3_zweigauswahl_v0_1/). Das eingebettete Paket vorgaenger.zip hat SHA-256 `1308d4b9d2ed7051519d224c670ee27f3bcd54af92271f8357806095ede579e8`. Lizenz und Herkunftshinweis sind beigefügt. Die knappe Formulierung «je 32» im Plan meint insgesamt 32 Basiskonfigurationen, wie durch die Schleifen im vorab festgelegten Generator und die Gesamtzahl 160 festgelegt.

Stufe0 bindet Plan, Leser, Erzeugung und Grundlage. Stufe1 ergänzt Seed und Sollzeiten vor der Lösungssuche. Stufe2 bindet die Wurzeln, die Zuordnung und den gemischten Datenstrom. Stufe3 bindet die Vorhersagen vor dem Vergleich. Der Leser erhält ausschliesslich Meldungen und besitzt keine Fallzuordnung. Der Generator prüft bereits Eigenschaften der Lösungen. Die spätere Punktevergabe, die zweite Rangrechnung, der Vergleich aus vier Anzeigen und die Aufteilung auf zwei Endberichte wurden nach der Vorhersage ausgearbeitet. Die Trennung ist intern. Die Prüfsummen liefern weder einen unabhängig beglaubigten Zeitpunkt noch eine externe Replikation.

P3 bleibt auf HOLD. Die acht Pilotradien und 60 Prüfpunkte wurden hier nicht berechnet.

Die online angebotenen Prüfsummen betreffen die Dateien dieses Studienordners. Das unveränderte ZIP enthält zusätzlich alle Python-Programme, die Eingaben, die vier Prüfstufen und ein eigenes Manifest. Der SHA-256-Wert des ZIP ist `b5ebeb2da1cc90fda0ce4058fdd0c28182bfbf71e59fda489d2f749ad5d88d9c`.

[Vorstudie 2.4.3](../p3_zweigauswahl_v0_1/README.md) · [Forschungsübersicht](../README.md)
