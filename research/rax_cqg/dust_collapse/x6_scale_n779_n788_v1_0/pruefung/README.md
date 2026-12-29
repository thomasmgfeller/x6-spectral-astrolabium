# Reproduktion N779–N788

Im entpackten Verzeichnis unter Python 3.12 ausführen. Nur Standardbibliothek, deterministisch, kein Netz und keine Zufallsstichprobe.

```sh
python3 -IBS verify.py
```

Erwartet wird `PASS N779–N788 | N783 PASS | N773 STOP | N774–777 NOT_RUN | P3 HOLD`. Der Prüfer kontrolliert die Prüfsummen und das Manifest und führt vier Programme aus. Jedes Programm kann einzeln mit denselben Optionen ausgeführt werden und liefert JSON auf der Standardausgabe.

* vergleich.py prüft den Aufbau mit kern.py aus N759–768, die Zählung und drei Kopplungsbeispiele.
* kontrolle.py prüft die Absorptionsgleichungen und ordnet sechs unterscheidbare Anschlüsse je Seite zu.
* enden.py berechnet exakte Endverteilungen und Mittelwerte. Brüche stehen als Zeichenketten, die Spalten jeder Verteilung sind Klasse, X6, CSG. Das Feld totals gibt die beiden Anzahlen vor Normierung an. H ist die zeilenweise gelesene Vorbereitung, k der zusätzliche Rand. D zählt Kontaktpaare mit gleichen Eltern.
* klassencheck.py liefert für k = 2 die unmarkierten Klassen mit Zählern bezogen auf 36 bzw. 720 Möglichkeiten. Die Prüfung vergleicht jede Zeile mit der anderen Methode.

[Plan](Pruefplan.md) · [Beschluss](N783.md) · [Quellen und Befunde](Herleitung.md) · [Unabhängige Kontrolle](Kontrolle.md) · [Vorarbeiten und separate Befehle](Referenzen.md) · [Status](Entscheidung.md) · [Lauf](lauf.json)
