# Kausaler Vorbereich von 16 und 19

Hier stehen die Programme, die 84 Referenzfälle und das Protokoll zur Einsicht. Der [Schnittbeweis](schnitt.md) verweist für die Modellgleichungen auf die veröffentlichte Fassung. Der dortige gemeinsame Impuls je Quelle ist h = a/2. Die Programme verwenden a für die gesamte Änderung an 17 und 20.

Für eine vollständige Offline-Prüfung das [ZIP-Archiv](../X6_SCALE_I1_Vorbereich_Pruefpaket.zip) entpacken. Es enthält zusätzlich den unveränderten Ordner `old` mit der Vorstudie sowie die Originalfassung des Schnittbeweises mit lokalen Verweisen. Im entpackten Ordner `X6_SCALE_I1_Vorbereich` mit Python 3.12 starten.

~~~sh
python3 -IBS verify.py
~~~

[verify.py](verify.py) prüft das vollständige Archiv, wiederholt die Vorstudie und vergleicht die beiden Läufe mit den zugehörigen Protokollen. [kontrolllauf.py](kontrolllauf.py) prüft die aktuelle Rechnung ohne frühere Lösungstabellen. Eigene Ausgaben ausserhalb des Prüfordners speichern.

| Gegenstand | Dateien |
| --- | --- |
| Schalter und gemeinsame Vergangenheit | [schalter.py](schalter.py) |
| Freiheitsgrade und Randflüsse | [schnitt.md](schnitt.md) und [schnitt.py](schnitt.py) |
| Globale Iteration und Intervallschranken | [feld.py](feld.py) und [nachweis.py](nachweis.py) |
| Codierung und minimale Stufenzahl | [regler.py](regler.py) und [stufentest.py](stufentest.py) |
| Einsetzen in die ursprünglichen Gleichungen | [beispiele.py](beispiele.py) und [Beispiele.json](Beispiele.json) |
| Optionale Prüfung der Anzeige mit Node.js | [anzeige_test.py](anzeige_test.py) |

[Prüfprotokoll](Lauf.txt) · [SHA-256 dieser Ansicht](SHA256SUMS) · [Übersicht der Studie](../README.md)
