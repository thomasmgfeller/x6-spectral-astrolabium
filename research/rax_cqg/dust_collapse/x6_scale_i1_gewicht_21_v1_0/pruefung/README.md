# I1.14 · Nachweise und Rechenprogramme

Diese Leseansicht enthält die neuen Programme und Protokolle sowie die mathematischen Nachweise mit Verweisen auf die veröffentlichten Vorstufen. Die vollständige Verzeichnisstruktur mit Eingabedaten und allen Referenzen befindet sich im [Prüfarchiv](../X6_SCALE_I1_14_Pruefpaket.zip). Die [Prüfsummen dieser Ansicht](SHA256SUMS) gelten nur hier.

## Reproduktion aus dem Archiv

Nach dem Entpacken im Ordner **X6_SCALE_I1_14** mit Python 3.12 ohne Zusatzpakete starten.

~~~sh
python3 -IBS verify.py
~~~

Der [Hauptprüfer](verify.py) prüft 346 Dateien und gleicht den [aktuellen Lauf](Lauf.txt) und den [Referenzlauf](Referenzlauf.txt) mit den neu berechneten Ergebnissen ab. [pruefung.py](pruefung.py) führt nur die neuen Prüfungen aus.

| Teil | Nachweis | Rechnung |
|---|---|---|
| Uhr und Gewicht bei 21 | [Herleitung](Herleitung.md) | [Rechner](ort21.py) und [Vorwärtsläufe](vorwaerts.py) |
| Sechs Parameterbereiche | [Fehlerschranken](Herleitung.md) | [Intervallrechnung](band.py) |
| Rolle der Gleichung bei 18 | [Variation im Teilsystem](Kegel.md) | [Zwölf Eingriffe](kegel.py) |
| Wahl der Endeltern | [Zwei stationäre Gegenbeispiele](Gegenprobe.md) | [Fixpunktzertifikate](gegenprobe.py) und [Vergleich der Endspalten](strukturtest.py) |
| Offline-Rechner | [216 Eingaben](ansicht.py) | [Python-Vergleich](ansicht_vergleich.py) und [JavaScript-Test](ansicht_test.cjs) |

Der optionale Vergleich der JavaScript- und Python-Werte läuft im entpackten Archiv mit **python3 -IBS ansicht_vergleich.py** und benötigt zusätzlich Node.js.

[Zur Studie](../README.md) · [I1.13 auf GitHub](../../x6_scale_i1_schnittbilanzen_v1_0/README.md) · [Ausgangsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/610)
