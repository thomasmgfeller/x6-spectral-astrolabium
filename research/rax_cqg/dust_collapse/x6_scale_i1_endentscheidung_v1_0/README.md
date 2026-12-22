# X6-SCALE I1.8 · Kausale Herleitung der zusätzlichen Endverknüpfung

**22. Dezember 2026 · Offene Variante A · Interner mathematischer Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/) · [Entscheidung ausprobieren](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/X6_SCALE_I1_Endentscheidung.html) · [Forschungsbericht](X6_SCALE_I1_Endentscheidung.pdf) · [Prüfpaket](X6_SCALE_I1_Endentscheidung_Pruefpaket.zip) · [Nachweise](pruefung/) · [SHA-256](SHA256SUMS)

## Wann muss 13 mit dem zweiten Ausgang verbunden sein?

Wie in [I1.7](../x6_scale_i1_transfer_v1_0/) teilen wir das bisherige Endgewicht zu gleichen Teilen auf zwei unvergleichbare Ausgänge auf. N25 und N26 bezeichnen den Stamm vor der Teilung. Bleiben die inneren Zeiten und Gewichte aus [I1.6](../x6_scale_i1_wachstumsregel_v1_0/) fest, genügen die zwei Beträge, die Ereignis 15 vor der Geburt von 16 erhält.

| R = 19 × C₁₉ − C₁₆ | Stamm | Direkte Eltern jedes Ausgangs | Verbindung von 13 |
| --- | --- | --- | --- |
| unter 0,2059 | N25 | 23 | an keinem Ausgang |
| über 0,2059 | N26 | 11, 13, 23, 24 | an beiden Ausgängen |

Die [Ausleseregel](pruefung/bindung.md) trennt die Schalterstellungen in allen drei Parameterbereichen. Bei gleicher Dezimalrundung beider Beträge ohne Nebenwissen sind vier Nachkommastellen nötig und hinreichend. Gleichheit mit der Schwelle tritt nicht auf. Die eigentliche Gewichtsberechnung verwendet die ungerundeten Signale. Bei der Geburt der Ausgänge erkennen die lokalen Meldungen die passende Elternrolle, ohne die spätere Nummer 13 zu kennen.

## Was beweist die Eindeutigkeit?

Der [Nachweis](pruefung/starre.md) erfasst alle 102 378 Paare von Vorgängermengen in N25 und 119 316 in N26. Je Stamm ist genau ein Paar mit den festgehaltenen Feldern und den Reaktionsgleichungen verträglich. Die Endzeiten dürfen verschieden sein, sofern die Ordnung gewahrt bleibt. Auch die Randdaten bei 8, 9 und 10 dürfen sich ändern.

Bei exakter Stationarität und exakter Referenz gilt die Aussage für beliebige positive Gewichtsanteile mit unveränderter Summe. Für den erlaubten Restbetrag von 7 · 10⁻²¹ je Gleichung genügt ein kleinerer Anteil von mindestens 7,340032 · 10⁻¹³. Die [Gegenprobe](pruefung/entscheidung.py) zeigt, weshalb die endliche Toleranz bei winzigen Anteilen wichtig ist.

**Grenze des Ergebnisses.** Bei frei neu bestimmten inneren Feldern lassen dieselben frühen Daten verschiedene Verknüpfungen zu. In N26 erfüllen D1 und D2 sogar beide Gewichtsgrenzen bei unterschiedlicher Beteiligung von 13. Der [Vergleich der Vorgeschichten](pruefung/vergangenheit.md) erklärt diesen Unterschied. Die physikalische Herkunft der Bindung und der bisherigen Kalibrierung bleibt offen.

## Nachrechnen

Alle [168 frühen Entscheidungen](pruefung/Entscheidungen.json) stimmen mit den späteren Elternmengen überein. Die [5 712 direkten Gleichungsprüfungen](pruefung/Lauf.txt) sind bestanden. Eine unabhängige externe Replikation steht aus.

Das [Archiv](X6_SCALE_I1_Endentscheidung_Pruefpaket.zip) vollständig entpacken und im Verzeichnis **X6_SCALE_I1_Endentscheidung** mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer kontrolliert 202 SHA-256-Werte und wiederholt die Rechnung einschliesslich der Referenz I1.7. Er verwendet nur die Standardbibliothek. Der optionale Anzeigetest mit **python3 -IBS anzeige_test.py** benötigt zusätzlich Node.js.

SHA-256 des vollständigen ZIP-Archivs

~~~text
c923b926fd97c9ac7a543e68ac7f46ed47c4da13a2545e41d982d6518406823f
~~~
