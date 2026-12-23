# I1.15 · Nachweise und Rechenprogramme

Diese Leseansicht enthält die neuen Programme und Protokolle sowie die mathematischen Nachweise mit Verweisen auf die veröffentlichten Vorstufen. Die vollständige Verzeichnisstruktur mit Eingabedaten und allen Referenzen befindet sich im [Prüfarchiv](../X6_SCALE_I1_15_Pruefpaket.zip). Die [Prüfsummen dieser Ansicht](SHA256SUMS) gelten nur hier.

## Reproduktion aus dem Archiv

Nach dem Entpacken im Ordner **X6_SCALE_I1_15** mit Python 3.12 ohne Zusatzpakete starten.

~~~sh
python3 -IBS verify.py
~~~

Der [Hauptprüfer](verify.py) prüft 366 Dateien und gleicht den [aktuellen Lauf](Lauf.txt) und den [Referenzlauf](Referenzlauf.txt) mit den neu berechneten Ergebnissen ab. [pruefung.py](pruefung.py) führt nur die neuen Prüfungen aus.

| Teil | Nachweis | Rechnung |
|---|---|---|
| Gewichte aus der vollständigen Präparation | [Herleitung](Auswahl.md) | [Rechner](auswahl.py), [216 Fälle](positiv.py), [Punktprüfung](punktbeweis.py) |
| Sechs vollständige Parameterbereiche | [Monotonie und Intervallschranken](Monotonie.md) | [Intervallrechnung](monoton.py) |
| Gleichungen bei 6 und 7 | [Zwei freie Gewichte im Teilsystem](Zweifrei.md) | [24 Eingriffe und Rangprüfung](zweifrei.py) |
| Unvollständige Präparationsdaten | [Informationsgrenze](Informationsgrenze.md) | [Acht Kurven gleichen Gewichts bei 16](informationsgrenze.py) |
| Offline-Rechner | [Interaktive Berechnung](../X6_SCALE_I1_15.html) | [Abgleich der JavaScript- und Python-Ergebnisse](ansicht_test.py) |

Der optionale Vergleich der JavaScript- und Python-Werte läuft im entpackten Archiv mit **python3 -IBS ansicht_test.py** und benötigt zusätzlich Node.js.

[Zur Studie](../README.md) · [I1.14 auf GitHub](../../x6_scale_i1_gewicht_21_v1_0/README.md) · [Ausgangsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/611)
