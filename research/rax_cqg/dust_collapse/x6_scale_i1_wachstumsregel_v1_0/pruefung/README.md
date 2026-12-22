# I1.6 · Nachweise zur Wachstumsregel

Hier lassen sich die Programme und Herleitungen einzeln lesen. Der [Bericht](../X6_SCALE_I1_Wachstumsregel.pdf) erläutert das Ergebnis. Im [Modellversuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/X6_SCALE_I1_Wachstumsregel.html) lassen sich die Wahl bei 2 und die drei Eingaben verändern.

## Nachrechnen

Das [vollständige Prüfpaket](../X6_SCALE_I1_Wachstumsregel_Pruefpaket.zip) enthält auch den erforderlichen Referenzordner `ref`. Das ZIP entpacken und im Ordner `X6_SCALE_I1_Wachstumsregel` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

[verify.py](verify.py) prüft den Dateibestand und SHA-256. Es führt die [neue Rechnung](pruefung.py) und die Referenz I1.5 mit ihren Vorstufen aus und vergleicht beide Protokolle zeilenweise. Die Hauptprüfung verwendet nur die Standardbibliothek. Eigene Ausgaben ausserhalb des entpackten Ordners speichern. Die Verweise auf frühere Studien führen in dieser Leseansicht zu den entsprechenden GitHub-Dateien.

## Einzelne Ergebnisse prüfen

| Fragestellung | Herleitung und Programme |
| --- | --- |
| Welche Meldungen bestimmen die Eltern des Endereignisses? | [Paarregel](abschluss.md) und [vollständige Zählung](abschluss.py) |
| Warum brauchen 4, 5 und 6 eine Rollenverteilung? | [Beweis](geschwister.md) und [Gegenprobe](geschwister.py) |
| Woher kommen die Koeffizienten? | [Herleitung](herleitung.md), [Rechnung](polynom.py), [Erzeugung](daten.py), [Koeffizienten](Felder.json) und [Fehlerschranken](zertifikat.py) |
| Wie viele Signale sind nötig? | [Stetige Signale](signalzahl.md), [endliche Nachrichten](quellen.md) und [Schranken](quellen.py) |
| Was lässt sich aus einem Gewicht ablesen? | [Beweis](ruecklesen.md), [Umkehrung](ruecklesen.py) und [Uhrenprobe](uhren.py) |
| Wie entsteht das fertige Modell? | [Ablauf](vorwaerts.md), [Vorwärtslauf](wachstum.py) und [Vergleich mit der Referenz](kontrolllauf.py) |
| Stimmen die Anzeigen? | [Koeffizienten](Anzeige.json) und [optionaler Test mit Node.js](anzeige_test.py) |

[Protokoll I1.6](Lauf.txt) · [Protokoll I1.5](Referenzlauf.txt) · [SHA-256 dieser Leseansicht](SHA256SUMS) · [Übersicht](../README.md)
