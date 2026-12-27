# X6-SCALE N66–N72 · Offline-Nachrechnung

Im entpackten Verzeichnis X6_SCALE_N66_N72 mit Python 3.12 ohne Internet oder Zusatzpakete ausführen.

    python3 -IBS verify.py

Referenz Linux, Python 3.12.16. Keine Zufallszahlen. Der Lauf prüft die Dateiliste, SHA-256 und die Ausgaben aller neun Programme. Die Intervallrechnung nutzt bis zu fünf lokale Prozesse und benötigt je nach Rechner einige Minuten. Für einen sequenziellen Rechner kann die Zahl der Prozesse in einer Arbeitskopie verringert werden. Änderungen machen die originale Prüfsumme ungültig.

[Entscheidungen](Entscheidung.md) und [Vorserie](Referenzlauf.txt). In jedem Teilordner stehen Herleitung.md, test.py und Lauf.txt. N66 enthält zusätzlich die ursprüngliche Prüfnotiz und deren Python-Programm. Zu N67 gehören auch kontrolle67, flucht und das Beispiel mit dem unveränderten N62-Programm aus der im Entscheid genannten Basis. N72 verwendet den N68-Kern. PASS bestätigt die reproduzierten technischen Prüfungen einschliesslich der negativen Ergebnisse. Der physikalische Prüfstand bleibt HOLD.
