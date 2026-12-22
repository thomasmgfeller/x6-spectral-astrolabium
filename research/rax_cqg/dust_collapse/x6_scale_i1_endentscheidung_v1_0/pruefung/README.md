# I1.8 · Nachweise, Quellcode und Daten

[Übersicht](../README.md) · [Bericht](../X6_SCALE_I1_Endentscheidung.pdf) · [Interaktive Ansicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/X6_SCALE_I1_Endentscheidung.html) · [Prüfpaket](../X6_SCALE_I1_Endentscheidung_Pruefpaket.zip)

Für die Reproduktion bitte das vollständige ZIP mit der Referenz **ref** entpacken und darin **python3 -IBS verify.py** ausführen. In dieser Leseansicht führen die Verweise auf ältere Stufen zum Stand von [I1.7 aus #604](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/604). Die [Prüfsummen](SHA256SUMS) gelten für die Dateien in diesem Ordner.

| Frage | Herleitung und Prüfung |
| --- | --- |
| Was ist vor der Geburt von 16 bereits bekannt? | [Identische Vorgeschichten](vergangenheit.md) · [Programm](vergangenheit.py) |
| Wie kann Ereignis 15 die beiden Fälle unterscheiden? | [Signale und Rundung](bindung.md) · [Programm](bindung.py) |
| Was erzwingt die direkte Verbindung? | [Eindeutigkeit und Fehlergrenze](starre.md) · [Intervallprüfung](starre.py) |
| Stimmen die frühen Entscheidungen mit den späteren Eltern überein? | [Vorhersagen](Entscheidungen.json) · [Direkter Test](entscheidung.py) |
| Wie werden die Ergebnisse angezeigt? | [Interaktive Ansicht](ansicht.py) · [Anzeigetest](anzeige_test.py) · [PDF-Quelle](bericht.py) |

[Gesamtprüfung](verify.py) · [Teilprüfungen](pruefung.py) · [Protokoll I1.8](Lauf.txt) · [Referenzprotokoll](Referenzlauf.txt)
