# I1.17 · Nachweise und Rechenprogramme

Diese Leseansicht enthält die fünf Herleitungen, die sechs neuen Untersuchungen und beide Protokolle. Die Verweise auf frühere Studien führen zum Stand von [I1.16](../../x6_scale_i1_reaktionen_6_7_v1_0/README.md) bei [PR 613](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/613). Die vollständige Ordnerstruktur einschliesslich der Referenzdaten ist im [Prüfpaket](../X6_SCALE_I1_17_Pruefpaket.zip) enthalten.

| Frage | Herleitung | Prüfung |
|---|---|---|
| Bestimmen die Vorgänger die Summe M? | [Kontrollpaar V0 und V1](Paar.md) | [summe.py](summe.py) |
| Ist die Aufteilung bei gleicher Summe eindeutig? | [Die Lösungen P und Q](Paar.md) | [paar.py](paar.py) |
| Wann ist Gleichteilung möglich? | [Rollen und Parameterbereiche](Symmetrie.md) | [symmetrie.py](symmetrie.py) |
| Was lässt sich mit der Uhr bei 3 rekonstruieren? | [Bedingte Herleitung](Lokal.md) | [lokal.py](lokal.py) |
| Welche Freiheit bleibt bei festen Anschlüssen und zwei Hauptkindern je Ende? | [Die sechs Enduhren](Sechsenden.md) | [sechsenden.py](sechsenden.py) |
| Wann können 4 und 5 verschiedene Gewichte haben? | [Gelockerte Bedingungen](Asymmetrie.md) | [asymmetrie.py](asymmetrie.py) |
| Wie genau ist der [interaktive Vergleich](../X6_SCALE_I1_17.html)? | [Protokoll](Lauf.txt) | [ansicht.py](ansicht.py) |

## Nachrechnung

Das [Archiv](../X6_SCALE_I1_17_Pruefpaket.zip) vollständig entpacken und im Ordner **X6_SCALE_I1_17** mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der [Hauptprüfer](verify.py) prüft die 408 SHA-256-Werte im Archiv und die Daten der Ansicht. Er wiederholt die [sechs Untersuchungen](pruefung.py) und die vollständige Referenzrechnung. Beide Ergebnisse müssen mit [Lauf.txt](Lauf.txt) und [Referenzlauf.txt](Referenzlauf.txt) übereinstimmen. Optional prüft **python3 -IBS ansicht.py --node** zusätzlich beide Fälle und die 2 501 Reglerstellungen mit Node.js.

[Zur Studie](../README.md) · [Prüfsummen der Leseansicht](SHA256SUMS) · [Prüfsummen der Veröffentlichung](../SHA256SUMS)
