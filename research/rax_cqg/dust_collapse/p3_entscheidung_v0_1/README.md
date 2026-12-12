# X6 · CST-DUST · Etappe 2.9

[Prüfbericht mit interaktivem Leser](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_entscheidung_v0_1/X6_Entscheidung.html) · [Mathematischer Nachweis](Nachweis.md) · [Festlegung](Plan.md) · [Prüfprotokoll](Volltest.txt) · [Anschluss](Anschluss.md)

Bei der feinsten Rate entscheidet der bedingte Leser 671 von 672 gerundeten Anfragen richtig. Eine bleibt nachweislich offen. Diese Aussage setzt die Zugehörigkeit zu den 32 verankerten Zweigen und die gemeinsame Eichung voraus. Beides darf im operativen Einsatz nicht aus dem Ergebnis erschlossen werden. P3 bleibt HOLD.

## Veröffentlichung und Daten

[Studienübersicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_entscheidung_v0_1/) · [Vollständiges Prüfpaket als ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_entscheidung_v0_1/X6_Entscheidung_Pruefpaket.zip) · [SHA-256 der Quelldateien](SHA256SUMS)

[Ergebnisse](Ergebnis.json) · [Grenzbereiche](Grenzbereiche.csv) · [2’688 Testanfragen](Lesertest.csv) · [Gegenrechnung](Gegenrechnung.json) · [Kontrollen](Kontrollen.json)

[Kurven](Kurven.jsonl) · [Modelle](Modelle.json) · [Empfangspaare](Paare.json) · [Rationale Grenzen](Grenzen.json) · [Abfragen](Abfragen.jsonl)

GitHub Pages fügt drei Teile zu einer ZIP-Datei zusammen und prüft vor der Auslieferung den SHA-256-Wert `aca70d72cd9b46288a321e9f925aef8c6ac080670a5cb3da49d5afcc4ec9981b`. Das Paket enthält auch den vollständigen Vorgänger aus Etappe 2.8. Die Anleitung unten bezieht sich auf den entpackten Ordner. Der interaktive Bericht ist inhaltlich und bytegenau die geprüfte Fassung.

Bei einem lokalen Checkout lassen sich die Teile auch im Verzeichnis dieser Studie verbinden.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Entscheidung_Pruefpaket.zip.001 X6_Entscheidung_Pruefpaket.zip.002 X6_Entscheidung_Pruefpaket.zip.003 > X6_Entscheidung_Pruefpaket.zip
sha256sum X6_Entscheidung_Pruefpaket.zip
~~~

## Lokal nachrechnen

Unter Linux im frisch entpackten Verzeichnis X6_Entscheidung ausführen. Getestet mit Python 3.12.16 und der Standardbibliothek. Kein Netzwerk, keine GPU und keine Installation zusätzlicher Pakete erforderlich.

~~~sh
python3 -B verify.py --check
python3 -B verify.py
python3 -B verify.py --full
~~~

Die erste Variante prüft die Dateiliste und die SHA-256-Werte. Die zweite rechnet die Etappe ab dem geprüften Archiv von 2.8 vollständig nach. Die dritte startet zusätzlich den Volltest der Vorgängerkette. Das Protokoll enthält auch die Meldungen der Vorstudien. Die Dateien Kurven.jsonl und Modelle.json verwenden beliebig grosse Ganzzahlen. Bei den Kontrollen sind Python-Ganzzahlen und rationale Brüche massgebend. Der Leser im HTML verwendet BigInt, Tabellenwerte sind gerundet.

Für eine zusätzliche Kontrolle der HTML-Logik kann im selben Ordner `node berichtstest.cjs` aufgerufen werden. Dieser Test setzt Node.js voraus. Er vergleicht die JavaScript-Auswertung aller 2’688 Abfragen und der Beispielschaltflächen mit den Python-Ergebnissen in einer nachgebildeten Bedienoberfläche.

## Einzelne Abfrage

~~~sh
echo '[37,715096179272,664843535022]' | python3 -I -B leser29.py
~~~

Die Reihenfolge ist Exponent p, Anzeige bei 21, Anzeige bei 19. Eine Zeile pro Eingabe. Das Ergebnis enthält die kompatiblen Urteile, die bedingte Auskunft und den operativen Status. Das Pluszeichen bedeutet innen, das Minuszeichen aussen. Ein leerer oder mehrdeutiger Befund bleibt offen. Der Leser verwendet die komplette Datei Modelle.json. Vor einem Aufruf die Integrität des Pakets prüfen.

## Daten und Programme

- Start.sha256 bindet die interne Festlegung, das vollständige ZIP aus [Etappe 2.8](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7036c2fa4f189a7634d78f37d05f575463139ce0/research/rax_cqg/dust_collapse/p3_vergleich_v0_1) und den Ganzzahlvergleich aus der [Rechenprobe](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b20f5fec042ebc925900b5c452aa4c2d797ebdd1/research/rax_cqg/dust_collapse/p3_rechenprobe_v0_1). Die Prüfsummen dienen dem Inhaltsvergleich und enthalten keinen externen Zeitstempel.
- grund29.py prüft und entpackt das Archiv in einen temporären Ordner. kurven29.py erzeugt Kurven.jsonl. X ist die Variablenfolge, polynomials und radii sind Zähler mit Nenner 10⁴⁸. Zeitkoordinaten t und u sind relativ zu 0. far und near sind zusätzlich mit 32 multipliziert. Das Zeichen des ersten Ausdrucks entscheidet W.
- einschluss29.py erzeugt Modelle.json. Die Reihenfolge entspricht den lexikografisch sortierten Hintergrundnamen in Kurven.jsonl. Die Abfrage benötigt keinen Namen. Die Stellerkoordinate s hat m = 65s/16. Für die Ganzzahlbisektion ist s = i/(65·10²⁵). Das Umkehrpolynom und seine Restgrenze sind in model gespeichert.
- zaehlen29.py erzeugt Paare.json mit einer Zeilensumme und einer Prüfsumme für jeden Hintergrund und jede Rate. breite29.py erzeugt Grenzen.json mit inneren und äusseren Schranken. Grenzbereiche.csv enthält nach aussen gerundete Zahlen. Alle Felder mit der Endung _1e15 sind durch 10¹⁵ zu teilen. Die Anzahlen sind unskaliert.
- kontrollen29.py prüft die Erreichbarkeit, die historischen Gegenpaare und das affine Polygon. Abfragen.jsonl und Lesertest.csv enthalten 2’688 Anfragen. «alt» bezeichnet zwölf verschiedene Stellungen, «mitte» den Anker und «neu» acht zusätzliche Zwischenstellungen, jeweils pro Hintergrund und Rate. ambiguity_possible ist wahr, falls bei dieser Stellung mindestens eine mehrdeutige Eingabe möglich ist. Die tatsächlich gerundete Eingabe kann dennoch entscheidbar sein.
- gegen29.py berechnet die zweite Schranke und konkrete Gegenbeispiele. bilanz29.py schreibt Ergebnis.json und die beiden CSV-Tabellen. Alle mathematischen Behauptungen sind auf die beschriebenen endlichen Modelle und ihre kontrollierten Fortsetzungen beschränkt.

Die teilautomatisierten Gegenrechnungen verwenden gemeinsame Ausgangsdaten und Teile des Archivcodes. Sie sind keine unabhängige experimentelle Replikation. © 2026 Thomas Gfeller · X6 Spectral Astrolabium. Siehe LICENSE und NOTICE.
