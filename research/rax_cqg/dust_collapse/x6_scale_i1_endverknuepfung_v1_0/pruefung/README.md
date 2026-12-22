# I1.5 · Nachweise zur Endverknüpfung

Diese Leseansicht enthält die Programme, vier Herleitungen und [zwölf Beispiele](Beispiele.json) für die [interaktive Ansicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/X6_SCALE_I1_Endverknuepfung.html). Für die vollständige Prüfung das [Offline-Prüfpaket](../X6_SCALE_I1_Endverknuepfung_Pruefpaket.zip) entpacken und im entpackten Verzeichnis mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Das Archiv enthält den erforderlichen Ordner `ref` mit der Referenz aus [I1.4](../../x6_scale_i1_vorbereich_v1_0/). Das Programm [verify.py](verify.py) prüft sämtliche SHA-256-Werte und vergleicht die neu berechneten Protokolle mit den Referenzen. Zusätzliche Ausgaben ausserhalb des entpackten Verzeichnisses speichern. Die im Archiv lokalen Verweise auf frühere Studien führen hier zu den entsprechenden GitHub-Dateien.

| Fragestellung | Herleitung und Code |
| --- | --- |
| Welche Endverknüpfungen sind möglich? | [Auszählung](ordnung.py), [Modellgleichungen](boxen.py), [Gesamttest](endtest.py) |
| Wo liegen die Grenzen für zulässige Lösungen? | [Beweis](differenzen.md), [Schwellen](schwellen.py), [Vergleich](vergleich.py) |
| Kann es eine zweite zulässige Lösung geben? | [Sekantenbeweis](sekanten.md) und [84 Prüfungen](sekanten.py) |
| Wie lassen sich zwei vorgegebene Flüsse aufteilen? | [Herleitung](basisfall.md), [Matrix](transfer.py), [Skalarprüfung](basisfall.py) |
| Was ändert eine andere Quellensteifigkeit? | [Gegenprobe](steifigkeit.md) und [Programm](steifigkeit.py) |
| Stimmen die Werte im interaktiven Vergleich? | [Direkte Kantensummen](messung.py), [optionaler Logiktest mit Node.js](anzeige_test.py) |

[Prüfprotokoll](Lauf.txt) · [SHA-256 dieser Leseansicht](SHA256SUMS) · [Übersicht der Studie](../README.md)
