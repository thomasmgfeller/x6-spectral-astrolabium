# N699–N738 nachrechnen

Das ZIP entpacken und im Verzeichnis X6_SCALE_N699_N738 aufrufen

    python3 -IBS verify.py

Getestet unter Linux mit CPython 3.12.16. Alle Rechnungen benötigen nur die Standardbibliothek. Sie arbeiten offline, ohne Zufallsstichprobe und ohne Seed. Das Prüfprogramm vergleicht die SHA-256-Werte, kontrolliert die 40 nummerierten Abschnitte und erzeugt in einem temporären Verzeichnis alle vier JSON-Dateien neu. Erwartet werden PASS für sensor, partner, wirkung, folge und kontrolle. Der physikalische Folgelauf bleibt NOT_RUN und P3 HOLD. Ein Integritätsvergleich belegt die Übereinstimmung mit dem Archiv. Die analytischen Argumente sind gesondert zu begutachten.

| Datei | Verfahren und Daten |
|---|---|
| [sensor.py](sensor.py) | Rationale Rechnung zur Rampenarbeit bei den gerundeten Eingaben von N675 und zu zwei Stössen. Zeiten in der Hilfsvariablen. [Daten](sensor.json) |
| [partner.py](partner.py) | Exakte Anzahlen und Gewichte. In jeder Ebene zählt no_return_to_block die Folgen ohne erneuten Besuch einer deterministischen Blockade nach dem Start. Schlüssel der Klassen als Zeilenfolge. [Daten](partner.json) |
| [wirkung.py](wirkung.py) | Intervallkontrolle auf vollständigen Ordnungen. [kern.py](kern.py) aus N698 ist bytegleich mit historischem Einführungstext. Das interne Intervallraster hat Schrittweite 10⁻⁵². [Daten](wirkung.json) |
| [folge.py](folge.py) | Bestätigte Einzelaufträge, Speicherverfeinerung, Quittungsverlust, Phasenprodukt und Detektorstatistik. Exakte Brüche, vierte Einheitswurzeln. [Daten](folge.json) |
| [kontrolle.py](kontrolle.py) | Zweiter Zählweg ohne Klassenbildung. Bei bekannter Rundensumme bestimmen die ersten vier Einträge links oben die übrigen fünf. Vier Ziffern zur Basis 64 genügen bis Runde 37. Zusätzliche Kontrollen der Sensorenergie aus Endwerten, der Wirkungsdifferenz über die geschlossene Formel sowie der Zustandszahlen. |

[Prüfplan](Pruefplan.md) · [Herleitung und Literatur](Herleitung.md) · [Entscheidung](Entscheidung.md) · [Laufangaben](lauf.json)

Abhängigkeiten, Konventionen und Quellen stehen bei den Rechnungen. Code unter Apache-2.0, siehe LICENSE und NOTICE.
