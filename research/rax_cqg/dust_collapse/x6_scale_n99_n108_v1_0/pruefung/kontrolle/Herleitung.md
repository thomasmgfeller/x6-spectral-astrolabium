# Gegenrechnung zu N101 · Welche Bewegung verliert zuerst die Definitheit?

[Programm](test.py) · [Lauf](Lauf.txt) · [Randbedingungen](../uhr/Herleitung.md)

Die zweite Implementierung setzt die Felder direkt in die negative reduzierte Wirkung ein. Mit Zeiten in Vierteln ist 1096 plus die gewichtete Quadratsumme genau 16 U. Der Energiename im Code bezeichnet nur die zu differenzierende Hilfsfunktion. Für jedes Richtungspolynom p bis Grad vier ist

    p″(0) = [16(p(1)+p(−1)) − p(2) − p(−2) − 30p(0)]/12.

Die Auswertungen sind reine Polynomidentitäten. Die verschobenen Zeiten müssen dafür keine zulässigen Ordnungen bilden. Polarisation ergibt die gemischten Einträge. Die Spalte einer Zeit enthält nur ihre vier nächsten Vorgänger. Auf einem Arm wiederholt sich der gleiche Koeffizient für jeden festen Abstand, denn auch dem ersten Armort gehen vier äquidistante Zeiten voraus. Neun Orte je Arm genügen für die ersten fünf Zeilen. An der Gabel kommt die nicht gleichförmige Stammspalte hinzu.

Für gleiche Auslenkungen auf beiden Armen lautet die Matrix in den Koordinaten F und Armwerte oben links 14630, sonst zweimal der Armkern. Bei entgegengesetzten Auslenkungen entfällt die erste Zeile und Spalte, weil die Gabel fest bleibt. Beide Unterräume sind orthogonal bezüglich der Form, da sie unter Vertauschung der Arme verschiedene Vorzeichen haben. Die Determinanten der führenden Hauptminoren werden durch ganzzahlige Elimination mit exakten Divisionen berechnet. Die Quotienten zweier aufeinanderfolgender Determinanten sind die Diagonaleinträge der symmetrischen Elimination. Bis n = 32 gibt es je einen Vorzeichenwechsel, bei 22 im symmetrischen Teil und bei 23 im antisymmetrischen. Das erklärt die beiden negativen Richtungen der ersten Rechnung. Diese interne Gegenrechnung kennt deren Ergebnis.
