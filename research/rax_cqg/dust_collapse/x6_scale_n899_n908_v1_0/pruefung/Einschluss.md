# N899 und N902 · Was der Impuls anzeigt

[Plan](Pruefplan.md) · [Herleitung](Algebra.md) · [Gegenrechnung](Integral.md) · [frühere Zeugen](Zeuge.md)

## Herkunft und Abdeckung

Aus #693 wurden kern.py und die fünf Rechnungen motor, kontrolle, fehler, paar und probe mit den zugehörigen JSON-Daten unverändert übernommen und erneut ausgeführt. paar.json liefert im dritten und vierten Intervall jeder Zeile die Impulsdifferenzen. Die Umrechnung auf Änderungen in fehler.increment und paar.pair betrifft nur die Ortszeilen. Die alte Gegenrechnung probe schliesst Nichtnullfälle ein. Ihr einzelner Zeuge zur falschen Nullanzeige liefert **keine** Schranke für sämtliche Nullpräparationen. Diese Lücke schliesst [integral.py](integral.py) über eine eigene Störrechnung. Für eine untere Schranke genügt eine kleinere Zahl. Unterschiede der Schranken bedeuten daher keine Abweichung zweier Punktmessungen.

motor und kontrolle erzeugen die 55 Matrizen direkt bzw. als Summen dreier Permutationen. Letzteres ist vollständig durch dreimaliges Abziehen eines perfekten Matchings im regulären bipartiten Multigraphen. Von 4620 Tripeln treffen 4324 die gesperrten C-Enden. Alle 72 Umbenennungen transportieren die Sperren und Kopien mit, insgesamt 332 640 Prüfungen. Jede Kontaktkopie trifft je einen Zweig pro Seite. Daher bestimmen die sechs Endhäufigkeiten sämtliche Beiträge der drei gewählten X und der gemeinsamen Stammvorgänger. Einschliesslich der beiden C-Nullhäufigkeiten bleiben 16 Listen und drei sortierte Dynamiken. Die Zweige gehen als Multimenge in die Gleichungen ein. Keine Mittelung über Fälle. motor prüft jeden der 296 Graphen, probe baut die 16 Signaturen unabhängig auf. Die früheren 16 stationären Ausfälle sind die Gruppe mit zwei gemeinsamen Eltern. Die Zuordnung erfolgt erst beim Sollvergleich.

## Kontinuierliche Hauptrechnung

Der Intervallkern rundet auf einem Raster von 10⁻⁵² nach aussen. Auf 16 Schritten der Länge 1/1600 liegt je Komponente Schrittweite mal maximaler Feldbetrag im erweiterten Kasten strikt unter dem Erweiterungsradius. Ein erster Austritt ist ausgeschlossen. Das polynomiale Feld ist lokal Lipschitz, die Einschlüsse liefern Fortsetzung und Eindeutigkeit bis 0,010. Faltungen aus den Anfangsboxen liefern die Taylorgrade 1 bis 7. Grad 8 auf dem ganzen Kasten umfasst den Rest. Dreifache Intervallsummen umfassen drei unabhängig gestörte Glieder. Die Reihen beider Arme werden vor Horner-Auswertung über den ganzen Schritt subtrahiert. Die acht letzten abgeschlossenen Schritte überdecken das Lesefenster.

[impuls.py](impuls.py) prüft für Nennstart, Gleichtaktbeispiel und volle unabhängige Box drei Profile mit je fünf Betriebsarten an beiden Empfängern. Die Vergleichsbeschleunigungen in tube[32] und tube[35] liegen betragsmässig unter 24. Die Zusatzunsicherheit ist daher höchstens 27,23 Millionstel einschliesslich Versatz, Messung, Rechnung und Speicher. Die Skala wird durch ganzzahlige Wurzelschranken eingeschlossen. Die Schwellentoleranz kommt separat hinzu.

In Millionsteln des rohen Impulses gelten folgende **abgerundete Betragsuntergrenzen nach additiven Fehlern**. Die Nullzeile zeigt aufgerundete Obergrenzen. Vorzeichen gelten für die ganze jeweilige Box.

| Eingang | W | Y | Zeichen W / Y |
|---|---:|---:|---|
| konstant | ≤115,588 | ≤1235,319 | beliebig |
| −50 | 1064 | 1779 | + / − |
| +50 | 1064 | 1779 | − / + |
| +100 | 2206 | 4059 | − / + |
| 232 Nein | 1710 | 3063 | + / − |
| 48 Ja | 950 | 1546 | − / + |
| 16 Ja | 2166 | 3973 | − / + |

A gilt exakt unter den Identitätsbedingungen aus Algebra.md. Bei B sind +100 und +50 am selben Signalzeitpunkt sogar bei zwei unabhängig gestörten Messungen um mehr als 988 bzw. 1279 Millionstel getrennt. Dazu werden beide Signalreihen und zwei Kopien der Vergleichsbox auf demselben Zeitschritt subtrahiert. Die Gegenrechnung garantiert über 940 bzw. 1031. Das ist kein zeitloser Amplitudencode. C enthält die freie Bewegung mit Rückwirkung. Der Z-Abstand von der konstanten Bahn bleibt für Nichtnull über 0,0005.

## Vergleich der Nachweise

| Rechnung und Ort | Null höchstens | Nichtnull mindestens | Reserve der gemeinsamen Regel mindestens |
|---|---:|---:|---:|
| Taylor W | 115,588 | 950,783 | 23,016 |
| Taylor Y | 1235,319 | 1546,303 | 59,636 |
| Integral W | 113,756 | 901,817 | 24,848 |
| Integral Y | 1271,104 | 1391,217 | 23,852 |

Auch diese Werte sind Millionstel. Die kleinste Reserve über beide Verfahren übertrifft das verlangte eine Millionstel. Die vorbekannten Näherungen vermischen unterschiedliche Einschlussweiten. Insbesondere folgen 1403 als Untergrenze bei Y aus der Hauptrechnung, aber nicht aus der gröberen unabhängigen Schranke allein. Beide Verfahren bestätigen auch die zwei alten Einzelschwellen. [abgleich.py](abgleich.py) verlangt kompatible Rohintervalle, gleiche Richtungen und die vorab festgelegten Abstände.

## Lasten und Schutz

Die sechs übrigen X bleiben innerhalb 2·10⁻⁶ um T. fehler prüft die Einbettung in die Graphhüllen, motor und probe die Ordnungsabstände und inneren Gewichte. Der Schutz 118/36/2 setzt die unveränderte Stammpräparation voraus. Die 198 Stammhalter liefern die jeweiligen Gegenkräfte. Für die Graphlasten gilt eine Spitze unter 22 325, bei vorgegebenem Z kommt dort höchstens 200 zur inneren Kraft hinzu. Die Schieber werden getrennt von den Ausgängen belastet. Die Gegenrechnung begrenzt die Wandlerlasten auf unter 566, die einzelne Mittellast auf unter 29 und deren Differenz auf unter 2,2. paar.py prüft auch die Gesamtsummen der beweglichen Vergleichsgruppen, Gewichte, Abstände, Rotoren und Wärme. Alle einzelnen Lastgrenzen von 25 000 bleiben gewahrt. Der ideale Impulsabgriff trägt Last null per Annahme. Die mechanischen Zusatzannahmen sind in Algebra.md aufgeführt.
