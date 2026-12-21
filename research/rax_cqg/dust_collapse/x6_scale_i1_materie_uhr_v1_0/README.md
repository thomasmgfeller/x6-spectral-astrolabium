# X6-SCALE I1 · Lokale Gewichte und Uhr bei 21

**21. Dezember 2026 · Interner Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/) · [Interaktive Ansicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_materie_uhr_v1_0/X6_SCALE_I1_Materie_Uhr.html) · [Bericht](X6_SCALE_I1_Materie_Uhr.pdf) · [LaTeX-Quelle](X6_SCALE_I1_Materie_Uhr.tex) · [Offline-Prüfpaket](X6_SCALE_I1_Materie_Uhr_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Ergebnis

Die offene S1-Variante A erlaubt für N25 und N26 eine lokale Berechnung von zwei Gewichten und der Uhrzeit bei 21. Der [Algorithmus](pruefung/vorwaerts.py) liest keine spätere Ordnungsnummer. Er benötigt die frühe Impulsdifferenz d und einen zusätzlichen Zustand s, der den Zweig bereits festlegt. Die Konstanten wurden mit beiden Zielordnungen kalibriert.

| Aufteilung | Bereich von d | Bisherige Präparationen je Ordnung |
| --- | --- | --- |
| Veränderlich | 0,001901 bis 0,002099 | 11 von 11 |
| Feste Sollquote 5/36 | 0,001941 bis 0,002021 | 9 von 11, bei exakter Quote optimal |

Die Konstruktionen gelten für H, k = 32, W = 2049, K = 2²² und die symmetrischen Impulse des Berichts. Die Quotengleichheit setzt den zweiten Präparationsfehler f = 0 voraus. Für die übrigen Felder wurde die Existenz stationärer Ergänzungen nachgewiesen. Die positive Ladungsbilanz lässt die physikalische Energiebilanz und die Herkunft der zusätzlichen Informationen offen.

## Gemeinsamer früher Rand

Wenn ein einzelner Auslöser ausschliesslich seinen eigenen Ort und seine Zukunft beeinflusst, bleiben nur die Ereignisse 0, 1 und 2 als Kandidaten. In der konstruierten Familie mit veränderlicher Aufteilung unterscheiden sich die Reaktionen J₀ der beiden Ordnungen bei gleichem d um mehr als 0,02045. Ein gesondertes stationäres Paar bei d = 0,001941 hat identische J₀ und J₁, während sich J₂ um mehr als 0,05973885 unterscheidet. Offen bleibt ein gemeinsames lokales Gesetz mit diesem frühen Rand über ein ganzes Intervall.

[Früherer I1-Prüfvermerk](../x6_scale_i1_pruefvermerk_v1_0/) · [Autonomie 7](../p3_autonomie_7_v0_1/pruefung/Nachweis.md) · [Geprüfter Referenzstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e1f104598b1ac3089afc6e0f9cb1eab340c15c21)

## Nachrechnung

Das [vollständige Paket](X6_SCALE_I1_Materie_Uhr_Pruefpaket.zip) entpacken und im Ordner `X6_SCALE_I1_Materie_Uhr` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer kontrolliert die SHA-256-Werte und rechnet die Zertifikate ohne Netz nach. Die interne Gegenprüfung umfasst 18 Boxen, 14 Übergänge, 11’349 Monomspalten und das gesonderte Lösungspaar. Eine externe Replikation steht aus.

[Prüfprogramme](pruefung/) · [Protokoll](pruefung/Lauf.txt) · [Quellen mit Prüfsummen](pruefung/Quellen.json)

~~~text
ed303e114ff66a69aef56176bfbf68beaaad707b5d2ca4537d7c2fb708726ef6  X6_SCALE_I1_Materie_Uhr.html
adf7085248c29fc70e105d2a094086a2dafbdcc82af1394e9b2f84e4a4ba693a  X6_SCALE_I1_Materie_Uhr.pdf
19310afbc425eaa7f36041a3f565d2e85a5f8441e544a5a393d8e8d9a43cdd2d  X6_SCALE_I1_Materie_Uhr_Pruefpaket.zip
~~~
