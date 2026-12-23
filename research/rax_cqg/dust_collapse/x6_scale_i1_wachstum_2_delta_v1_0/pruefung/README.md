# I1.18 · Herleitungen und Programme

Die sechs Untersuchungen beziehen sich auf [I1.17](../../x6_scale_i1_geschwister_4_5_6_v1_0/README.md) aus [PR 614](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/614). Diese Leseansicht verknüpft ältere Beweise mit ihrem damaligen Stand. Zum Rechnen enthält das [Prüfpaket](../X6_SCALE_I1_18_Pruefpaket.zip) alle benötigten Abhängigkeiten und die unveränderten Referenzdaten.

| Frage | Herleitung | Rechenprogramm |
|---|---|---|
| Wie entsteht die Einzelrolle? | [Koordinierte Zuteilung](Rolle.md) | [rolle.py](rolle.py) |
| Was liefert die vorgegebene Paarregel? | [Reduktion auf die Summe](Projektion.md) | [projektion18.py](projektion18.py) |
| Welche Daten müssen zu 2 gelangen? | [Übertragung der Präparation](Eingaben.md) | [eingaben.py](eingaben.py) |
| Wie gross ist der unvermeidliche Fehler der Direktregel? | [Fehler und Schranke der Enduhren](Grenzen.md) | [grenze.py](grenze.py) |
| Welche anderen Abschlüsse gibt es mit zwei Enden? | [Zwei Gegenproben](Zusatz.md) | [zusatz.py](zusatz.py) |
| Was erlauben 18 freie Enduhren? | [Start und Fortsetzung](Wachstum.md) | [start18.py](start18.py) und [wachstum18.py](wachstum18.py) |

## Nachrechnung

Das [Archiv](../X6_SCALE_I1_18_Pruefpaket.zip) entpacken und im Ordner **X6_SCALE_I1_18** mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der [Hauptprüfer](verify.py) prüft 431 SHA-256-Werte und die Daten der [interaktiven Ansicht](../X6_SCALE_I1_18.html). Er wiederholt die [sechs Untersuchungen](pruefung.py) und die Referenzrechnung. Die Ausgaben müssen mit [Lauf.txt](Lauf.txt) und [Referenzlauf.txt](Referenzlauf.txt) übereinstimmen. Optional prüft **python3 -IBS ansicht.py --node** mit [ansicht.py](ansicht.py) und Node.js alle 18 Kombinationen von Modus, Schalterstellung und Einzelrolle.

[Zur Studie](../README.md) · [Prüfsummen der Leseansicht](SHA256SUMS) · [Prüfsummen der Veröffentlichung](../SHA256SUMS)
