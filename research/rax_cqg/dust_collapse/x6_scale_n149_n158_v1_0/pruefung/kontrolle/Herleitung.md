# N158 · Interne Kontrolle durch exakte Feldproben

[Programm](test.py) · [Lauf](Lauf.txt)

Die Hauptkontrolle beginnt mit den beiden veröffentlichten Zahlentabellen aus N146 und der Wirkung aus N144. Ausgangspunkt ist die Vorserie mit bekanntem Ergebnis 2 und 0 bei festgehaltenen Gewichten. Das Programm verwendet keine Hesse-Formeln oder Matrizen der parallelen Hauptrechnung. Es übernimmt die Vielfachheiten direkt aus dem Protokoll und bestimmt die Schichten über die letzten vier Ränge der jeweiligen Vorgängerketten. Die Vorserie und die Modellannahmen sind gemeinsame Eingaben. Eine externe Replikation steht aus.

## Wie sich exakte Krümmungen aus Wirkungswerten gewinnen lassen

Wir speichern die Zeiten in Sechzehnteln und die Gewichte in Einheiten von 1/L mit L = 256 · 4096 · 137. Das Programm bildet K S mit K = 2 · 137 · 256 L² als ganze Zahl. Bei allen Proben bleibt die Ordnung fest. Die Probe wertet die polynomiale Fortsetzung aus. Das ist auch dann eine Koeffizientenbestimmung, wenn eine Hilfsstelle ausserhalb der erlaubten Präparation liegt.

Sei B(h,v) = S(X+hv) + S(X−hv) − 2S(X) mit h = 1/16. Für das kubische Polynom ist B(h,v)/h² genau die zweite Richtungsableitung. Für die stationäre Nachführung werden vor jeder Auswertung die Gewichte aller Orte ab F aus ihren eigenen Zeitdifferenzen neu berechnet. Die ersten vier Gewichte bleiben fest. Nun hat die Wirkung höchstens Grad vier. Die Kombination

    [16 B(h,v) − B(2h,v)] / (12 h²)

löscht den Term vierter Ordnung exakt. Aus den Einzelrichtungen und Paaren folgt Hᵢⱼ = [D²(eᵢ+eⱼ) − D²(eᵢ) − D²(eⱼ)]/2. Der Test der freien ersten Ableitungen nutzt die höchstens quadratische Abhängigkeit der ursprünglichen Wirkung von jeder einzelnen Koordinate.

## Was die Matrizen unterscheiden

Die Trägheit zählt positive, negative und verschwindende Eigenwerte in dieser Reihenfolge. Für die ganzzahlige Matrix verwenden wir symmetrische Elimination. Fehlt eine von null verschiedene Diagonale, liefert die Summe zweier gekoppelter Basisvektoren einen Pivot. Eine symmetrische Vertauschung oder solche Addition ändert weder Determinante noch Trägheit. Die ganzzahlige Rekursion teilt jede neue Zelle durch den vorigen Pivot und verlangt Rest null. Die unskalierten Pivotvorzeichen sind die Zeichen der Quotienten zweier aufeinanderfolgender Pivots, beginnend bei eins. Eine Nullrestmatrix liefert die Nullität. Die Determinante der regulären Matrix ist der letzte ganzzahlige Pivot geteilt durch die entsprechende Potenz des gemeinsamen Nenners.

| Laufkennung | Variablen | I | II |
|---|---|---|---|
| fix | F, A₁, B₁ mit festen Gewichten | (1,1,1) | (1,1,1) |
| frei | dieselben Uhren und 37 freie Gewichte | (37,3,0) | (37,3,0) |
| nach | drei Uhren, 37 Gewichte stationär nachgeführt | (0,3,0) | (0,3,0) |
| 41 | sämtliche Uhren mit festen Gewichten | (15,16,10) | (15,14,12) |
| 78 | sämtliche Uhren und 37 freie Gewichte | (41,36,1) | (42,35,1) |
| 82 | sämtliche Uhren und sämtliche Gewichte | (45,36,1) | (46,35,1) |
| 41nach | sämtliche Uhren, 37 Gewichte stationär nachgeführt | (4,36,1) | (5,35,1) |

Bei den drei ursprünglichen freien Uhren stimmen die jeweiligen Matrizen sogar eintragsweise überein. Die reduzierte Determinante ist −4850605697433272198280712917/3549713295277354385408. Mit den 37 freien Gewichten tritt der Faktor 2048³⁷ hinzu. Die Spitzen liegen mit ihren letzten vier Rängen vollständig ausserhalb der drei freien Uhren. Daher bleibt sogar das Wirkungspolynom in den freien Feldern nach Zuordnung der Spitzen nach Rangsumme gleich.

Die Zeilen „deltaSpur“ vergleichen die Spuren der Potenzen eins bis vier, jeweils I minus II, in den gegebenen Koordinaten. Dort bezeichnen „fix“, „voll“ und „nach“ die Matrizen 41, 82 und 41nach. Bereits die dritte Potenz unterscheidet die ersten beiden Matrixtypen zwischen I und II, die zweite den dritten Typ. Die Zeilen „s14“ vergleichen die gemischten Reaktionen der alten Enduhren mit der durch die ursprüngliche Rangsumme 14 bestimmten Gruppe, geteilt durch das Produkt aus z und Ausgangsgewicht. I liefert 2 und 74/45, II zweimal null. Die beiden Spalten stehen für feste und algebraisch nachgeführte Gewichte. Die zusätzlichen Richtungen ändern die Randdaten. Die Unterschiede belegen keine dynamische Auswahl.

## Nachträglich mitgeteilte Zusatzprobe

Nach der Hauptkontrolle wurden die Variante III mit Zeilen 00101, 01030, 10401, 03010, 10100 und die beiden Probeuhren A₈, B₈ mitgeteilt. Das Programm prüft diese Frage gesondert. Die gemischte Krümmung der stationär nachgeführten Wirkung in Einheiten von z²/2048 beträgt für I, II, III jeweils **0, −8, −4**. Alle sechs gemischten Einträge dieser beiden Uhren mit F, A₁ und B₁ verschwinden in jeder Variante. Der freie reduzierte Dreierblock ist auch in III unverändert, da kein Beitrag der Spitzen diese Uhren erreicht. Seine Invertierbarkeit und die verschwindenden Kopplungen ergeben eine verschwindende Schur-Korrektur. Eine zusätzliche stationäre Anpassung der drei freien Uhren ändert diesen gemischten Eintrag also nicht. Für III erfolgte keine vollständige neue Spektralrechnung.
