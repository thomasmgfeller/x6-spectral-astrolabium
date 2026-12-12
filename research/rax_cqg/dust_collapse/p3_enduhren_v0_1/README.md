# X6 Spectral Astrolabium · CST-DUST · 2.4.5

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_enduhren_v0_1/X6_Enduhren.html) · [Reproduktionspaket](X6_Enduhren_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Volltest der veröffentlichten Fassung](Volltest.txt)

Der externe Vergleich über die Ereignisse 3 und 19 ergab bei 1 894 abhängigen Messreihen 1 648 richtige, 246 offene und keine falsche Entscheidung innerhalb der Modellannahmen. Die ungesicherte Gleichsetzung der Enduhren führte zu 256 falschen Urteilen. Im separaten Zusatzversuch lagen beide Lösungen auf allen 192 untersuchten Bögen bei einer Erhöhung von 1/32 768 oberhalb des Fensters.

[Messreihen](Vergleich.csv) · [Hauptergebnis](Ergebnis.json) · [Kontrollen](Kontrollen.csv) · [Historien](Historien.csv) · [Aufträge](Auftraege.csv) · [Zusatzversuch](Zusatzergebnis.json) · [Bögen](Bogengrenzen.csv) · [Schnitte](Schnittpunkte.csv) · [Bereich](Bereich.csv)

Die SHA-256-Prüfsumme des unveränderten ZIP lautet `120e6b4ef08b31533d31b42e11318738e5797b529dfa29fdc72a0fb5b74c4e29`. Die Programme, Rohmeldungen, vollständigen Feldboxen, Lizenz und Herkunftshinweise stehen im ZIP. Das Manifest hier gilt für den Studienordner auf GitHub.


[Bericht offline lesen](X6_Enduhren.html) · [Mathematischer Nachweis](Nachweis.md) · [Prüfplan](Plan.md) · [Zusatzplan](Zusatzplan.md) · [Nächster Versuch](Anschluss.md)

Zwei gemeinsame Marken reichen im Modell zum späteren externen Fenstervergleich. Die Gleichsetzung der Enduhren ist dafür entbehrlich. Die reale Übermittlung der Marken und die Entscheidung am Ereignis 21 bleiben offen. P3 bleibt auf HOLD.

## Reproduktion

In einen leeren Ordner entpacken. Im Ordner X6_Enduhren mit Python 3.12 ohne Optimierung ausführen. Vier lokale Prozesse, nur Standardbibliothek, keine Netzverbindung. Referenzlauf unter Linux mit Python 3.12.16.

```sh
python3 -B verify.py
python3 -B verify.py --full
```

Die erste Variante prüft SHA-256, die interne Prüfkette, alle errechneten gültigen neuen Wurzeln über die ursprünglichen Kanten, Messungen, Leser, Auswertung, Register und die gesamte Bogenanalyse. Der Volltest rechnet zusätzlich die Vorgängerstudie 2.4.4 sowie alle 1 280 Aufträge einschliesslich der 186 abgebrochenen Newton-Läufe erneut. Die generierten Dateien werden bytegenau verglichen. Der Prüfer lässt das Archiv unverändert. Die im ZIP enthaltene Datei Volltest.txt protokolliert den Lauf vor Ergänzung der Begleittexte. Der hier verlinkte Volltest umfasst die 42 Dateien des endgültigen ZIP-Manifests. Das Manifest ist keine externe Zeitbeglaubigung.

## Datensätze

- Auftraege.csv verzeichnet die 1 280 Neuberechnungen. Felder.json enthält die Zentren, Radien und Kontraktionsdaten. OPEN ist der Status der ersten Suche. Die lokale Erklärung ergibt sich aus der Nachanalyse.
- Historien.csv bindet alle 2 080 geplanten Zeilen an Eingabe, Versuchskennung und, falls verfügbar, Feldbox und Berichtspaar. Die 1 894 auswertbaren Zeilen verwenden 1 254 verschiedene Feldboxen. Die Eingabe bindet Ordnung, Koeffizienten und gehaltene Parameter. Die Feldbox bindet zusätzlich alle Werte und Radien. Der Berichtshash bezieht sich auf die JSON-Zeile ohne Zeilenende. NA kennzeichnet in der Studie fehlende physische Daten.
- Vergleich.csv enthält die 1 894 regulären Messreihen. 160 Referenzen, 640 Anzeigestörungen und 1 094 Neulösungen. Der Ausgangszustand wird durch N, Familie, Exponent und Variante bezeichnet. A und B haben dieselben Randdaten. zero ist ein sehr grenznaher Anker. plus und minus sind die Paarvarianten mit identischen lokalen Uhren der Vorgängerstudie.
- ref ist die unveränderte Messung. F steht für den reinen Anzeigefehler an T, T für die Randänderung an T, Y für die Randänderung an 7 und C für die gleich grosse Randänderung an beiden. Zahl und Vorzeichen geben den Exponenten und die Richtung des Schritts ±2⁻ᵖ an. Die Parameter shift und error stehen in Modellzeit.
- Die Zeichenketten in truth, baseline, early, naive, guard, external und conventional enthalten in Reihenfolge untere Grenze, obere Grenze, Vorläufer und Konjunktion. Bei sieben Stellen folgen zusätzlich die Freigabe der unvergleichbaren Orte, die Nachläufer und das Vollurteil. Plus bedeutet erfüllt, Minus verletzt, Fragezeichen offen. direction ist das Vorzeichen des wirksamen Versatzes. upper ist B−y21 mit Radius error. dy21 ist die Änderung gegenüber dem Ausgangszustand mit Radius dy_error.
- Kontrollen.csv listet 1 248 zusätzliche Kontrollmeldungen. Ergebnis.json enthält Auszählungen. In Nachrichten.jsonl und Meldungen.jsonl stehen 3 × 1 894 reguläre und 1 248 Kontrollmeldungen. Zuordnung.json enthält den getrennten Schlüssel. Die Reihenfolge wurde gehasht. Der Leser erhielt nur Zählerdaten und die zugelassenen Protokollmerkmale. Die Trennung ist programmatisch und intern. Es gab keine unabhängige Verwahrung.
- Boegen.json enthält die Polynome und Radien mit Skalierung 10⁴⁸. Bogengrenzen.csv fasst die 192 Fortsetzungen zusammen. Schnittpunkte.csv enthält die gesonderten 384 kleineren und 12 grösseren Schnitte. Zusatzergebnis.json zählt sie getrennt. Bereich.csv dokumentiert die dyadischen Teilintervalle als Anzahlen, maximale Tiefe und gesicherte Mindestreserve. Die Fortsetzung war eine Nachanalyse. Die zusätzliche durchgehende Schranke wurde erst nach den einzelnen Schnitten geprüft.
- Für die Bildschirmansicht werden ausgewählte Ergebnisse gerundet. Die maschinellen Belege benutzen ganze Zahlen und rationale Brüche.

## Herkunft

[Fixierter Stand auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/a173a995be15b47bebae719be602f45d99a00840/research/rax_cqg/dust_collapse/p3_zeitreferenz_v0_1). Das unveränderte Paket X6_Zeitreferenz_Pruefpaket.zip mit SHA-256 b5ebeb2da1cc90fda0ce4058fdd0c28182bfbf71e59fda489d2f749ad5d88d9c enthält auch die älteren Rechenquellen und Modellzustände. feld.py und bogen245.py passen Verfahren der Vorstudien an die neuen Randdaten an. Lizenz und Herkunftshinweis liegen bei.

[Vorstudie 2.4.4](../p3_zeitreferenz_v0_1/README.md) · [Forschungsübersicht](../README.md)
