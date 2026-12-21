# Gewichte bei 16 und 19 nachrechnen

Für die vollständige Nachrechnung das [Prüfpaket](../X6_SCALE_I1_Gewichte_Pruefpaket.zip) entpacken und im Ordner X6_SCALE_I1_Gewichte mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Programme und Tabellen in dieser Ansicht sind aus dem Archiv übernommen. Im Eindeutigkeitsnachweis führt der Verweis auf die Modellgrundlage zur veröffentlichten Fassung. Die Vorstudie mit ihren Modell- und Hilfsdateien liegt im Archiv unter i13. Die Hauptprüfung stellt die Tafel in einem leeren Verzeichnis her, kontrolliert alle stationären Gleichungen und prüft anschliessend die Vorstudie erneut.

Für eine einzelne Auswertung im vorliegenden Ordner genügen [empfaenger.py](empfaenger.py) und [Tafel.json](Tafel.json). Beide Beispiele verwenden dieselbe Präparation und unterschiedliche Impulse von 2 nach 15.

~~~sh
python3 -IBS empfaenger.py L 0.001941 0.388394
python3 -IBS empfaenger.py L 0.001941 0.328655
~~~

- [Entwurf](entwurf.py), [Konvergenz und Fehlerschranken](reihe.py), [Herstellung der Tafel](erzeugen.py) und [Gleichungsabgleich](abgleich.py)
- [Eindeutigkeit](eindeutigkeit.md), [zweite Rechnung](skalar.py) und [Prüfung der affinen Regeln](affin.md)
- [Kanalinformation](kanal.py), [Einstellung bei 3](stellwort.py) und [Endgewicht](endgewicht.py)
- [Protokoll](Lauf.txt), [SHA-256](SHA256SUMS) und [Studie](../README.md)
