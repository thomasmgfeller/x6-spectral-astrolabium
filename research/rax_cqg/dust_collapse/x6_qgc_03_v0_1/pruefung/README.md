# X6-QGC-03 · Was die Wegprobe zeigen kann

**MTP-P0 · Rechenstudie v0.1 vom 23.12.2026 · Integration NOT_READY · Hardware und CHSH NOT_RUN · P3 HOLD**

Der [Forschungsbericht](X6_QGC_03.pdf) und die [interaktive Fassung](X6_QGC_03.html) erläutern die zwei Diagnosen im Entwurf mit zwei Strahlversetzern. Die HTML-Datei arbeitet lokal ohne externe Skripte. Die Quellenlinks erfordern Netz. Der [mathematische Anhang](Nachweis.md) leitet die Messachsen, das optische Fehlerbudget, die Nullklassen und die statistischen Grenzen her. Die zusätzliche [Winkeltabelle](Stellungen.csv) und der [Prüfplan](Pruefplan.json) enthalten keine Gerätebefehle. Die Annahmen zur Präzision und die Grenzen für die gemeinsame Gegenprobe sind verschiedene Anforderungen.

## Offline wiederholen

Nach dem Entpacken im Verzeichnis X6_QGC_03 mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer vergleicht SHA-256 und den Dateibestand, wiederholt die Referenz- und Modellläufe und prüft die reproduzierte HTML-Datei. Er liest keine Geräte und schreibt keine Messwerte. Geprüft mit Python 3.12.16 unter Linux. Unterschiedliche Mathematikbibliotheken können letzte Gleitkommastellen verändern. Der PDF-Satz ist per Prüfsumme gebunden. Die A4-Ausgabe stammt aus der Druckansicht der HTML-Datei mit aktiviertem Hintergrund und ohne Seitentitel. Ein browserübergreifend byteidentischer PDF-Satz wird nicht vorausgesetzt.

Optional vergleicht `python3 -IBS verify.py --repo /Pfad/zum/Repository` die 21 Ursprungseingaben mit den angegebenen Dateien in einem vorhandenen Checkout. Grundlage ist [X6-QGC-02](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/343258decaf75b0b01c490deafa396aa85b424ba/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/). Pfade, Stand und Dateiprüfsummen sind in [Quellen.json](Quellen.json) dokumentiert. [SHA256SUMS](SHA256SUMS) sichert den Inhalt gegen versehentliche Änderungen, die Herkunft ist separat zu prüfen.

| Rechnung | Methode | Ausgabe |
|---|---|---|
| [Mechanik](q03_halter/README.md) | Vergleich mit Masszeichnung und Reservierungsflächen | [Lauf](q03_halter/Lauf.txt) |
| [Örtliche Toleranzen](q03_optik/Grenzen.md) | Rationale Schranken und Jones-Gegenbeispiele | [Grenzen](q03_optik/Grenzen.txt) |
| [Spektrum](q03_spektrum/README.md) | Komplexer Übertrag, Quadratur und Interpolationsfehler | [Lauf](q03_spektrum/Lauf.txt) |
| [Richtungswechsel](q03_test/README.md) | Exakter Vorzeichentest und Poisson-Planung | [Lauf](q03_test/Lauf.txt) |
| [Analyseplatten](analyse.py) | Direkte Ausbreitung und Vektorvergleich | [Analyse](Analyse.txt) |
| [Gemeinsame Gegenprobe](zeuge.py) | Grenzen, feste Stichprobe und Sensitivität | [Zeuge](Zeuge.txt) |
| [Separate Implementierung](q03_kontrolle/Momente.md) | Vierfelderrechnung mit Dezimalzahlen | [Lauf](q03_kontrolle/Lauf.txt) |

Der Status gilt für eine interne Nachrechnung. Die getrennten Implementierungen verwenden gemeinsame Annahmen. Ein positiver Labortest wäre nur unter belegten Voraussetzungen interpretierbar. Der Versuchsplan ist weder eingefroren noch real ausgeführt. Bestehende Lizenz- und Quellenhinweise befinden sich in [quelle/original/original](quelle/original/original/).
