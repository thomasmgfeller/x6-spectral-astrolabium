# I1.16 · Nachweise und Rechenprogramme

Diese Leseansicht enthält die neuen Nachweise, Quelltexte und Protokolle. Die Links zu den Vorstufen zeigen auf den geprüften Stand von I1.15. Für die Nachrechnung wird die vollständige Ordnerstruktur aus dem [Prüfarchiv](../X6_SCALE_I1_16_Pruefpaket.zip) benötigt.

| Frage | Nachweis | Rechner und Prüfungen |
|---|---|---|
| Was bestimmt die Vorgeschichte von 6? | [Zwei Lösungen mit identischen Vorgängern](Sechs.md) | [sechs.py](sechs.py) |
| Wann lässt sich die Uhr von 7 berechnen? | [Drei Reaktionszeilen und die Grenze der Formel](Projektion.md) | [vorgaenger.py](vorgaenger.py), [projektion.py](projektion.py) |
| Welche Ausgänge folgen unter der festen Paarregel? | [Schrittweise Bilanz und Rekonstruktion bei 7 bis 10](Sieben.md) | [sieben.py](sieben.py) |
| Was verändert die Wahl der Endeltern? | [Zehn Fälle mit gleicher Präparation](Abschlussprobe.md) | [abschlussprobe.py](abschlussprobe.py) |
| Können die beiden Ausgangssummen unabhängig variieren? | [Stetige Familie bei freier Teilung](Freiheit.md) | [frei.py](frei.py) |
| Wie genau sind die Werte im [interaktiven Vergleich](../X6_SCALE_I1_16.html)? | [Protokoll](Lauf.txt) | [ansicht.py](ansicht.py) |

## Vollständige Nachrechnung

Im entpackten Ordner **X6_SCALE_I1_16** mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der [Hauptprüfer](verify.py) kontrolliert 387 SHA-256-Werte. Er führt die [sechs neuen Prüfungen](pruefung.py) sowie den gesamten [Referenzlauf](Referenzlauf.txt) aus und vergleicht die Ergebnisse mit beiden Protokollen. Optional prüft **python3 -IBS ansicht.py --node** zusätzlich die Anzeige von 800 Differenzen mit Node.js.

[Zur Studie](../README.md) · [Prüfsummen der Leseansicht](SHA256SUMS) · [I1.15](../../x6_scale_i1_autonome_gewichte_v1_0/README.md) · [PR 612](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/612)
