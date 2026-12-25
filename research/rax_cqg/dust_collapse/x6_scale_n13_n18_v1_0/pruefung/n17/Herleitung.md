# N17 · Wie lange trägt ein Schnitt dieselben Randorte?

Die [Regel aus N15](../n15/Herleitung.md) liefert keine gegebene Materie. Der [Plan](Plan.md) untersucht zwei aus der Ordnung berechenbare Ersatzmarkierungen. Ein Kandidat muss bei jedem Defekt positiv sein, beim Kreis leer bleiben, sich umbenennen lassen und ohne künftige Geburten fortsetzbar sein. Wir prüfen alle 168 Fälle von N16 bis Höhe fünf. Die vier Kreise haben leeren Rand. Die folgende Tabelle zählt nur die 164 Fälle mit angehängtem Weg.

| Innenbereich | An allen Höhen positiv | Alle Übergänge ohne Verlust | Bei jedem Übergang bijektiv zuordenbar |
|---|---:|---:|---:|
| Grad ungleich zwei | 163 | 129 | 129 |
| Grad grösser zwei | 164 | 136 | 132 |

## Was hier mitgeführt wird

Jeder Schichtgraph hat ungerichtete Kanten zwischen Orten mit gemeinsamem direktem Elternort. In der Anfangsschicht werden die Kanten erst mit der zweiten Schicht lesbar. Diese beiden Schichten bilden gemeinsam die Saat. Die 840 gekürzten Historien ab Höhe eins ergeben jeweils den gleichen jüngsten Graphen wie die volle Geschichte. Alle 2016 Schnitte stimmen unter Umbenennung als Kantenmengen überein.

Eine Randkante hat genau ein Ende innen. Die Anzahl ist die Gradsumme innen abzüglich der doppelten Zahl innerer Kanten. Zu jeder alten Randkante entsteht genau ein Kind. Für den schwächeren Test muss dieses Kind an mindestens einer neuen Randkante liegen. Der stärkere Test verlangt eine vollständige Paarung alter und neuer Kanten über diese Kinder. Das [Programm](test.py) erweitert die Paarung über alternierende Wege, bis keine weitere Vergrösserung möglich ist. Der Satz über augmentierende Wege folgt hier direkt durch Vergleich mit einer grösseren Paarung. Die symmetrische Differenz beider Paarungen zerfiele in alternierende Kreise und Wege, darunter mindestens einen Weg mit einem zusätzlichen Paar. Existenz sagt nichts über Eindeutigkeit, einen kanonischen Transport oder Erhaltung von Staubladung aus.

## Gegenbeispiele und Mehrdeutigkeiten

Bei m = 12 und d = 6 lautet die erste Folge 4, 4, 4, 4, 4, 0. Alle vier alten Randkanten verlieren ihren Anschluss. Beim zweiten Leser lautet die Folge 3, 3, 3, 3, 3, 1. Der Übergang verliert zwei Anschlüsse. Die Wahl der Markierung verändert also sogar die Antwort auf die Frage nach einer positiven Untergrenze. Bei d = 5 lässt die zweite Regel alle Kinder am Rand, die Zahl steigt aber von drei auf vier. Eine Bijektion ist unmöglich.

Umgekehrt gibt es bei m = 24, 48, 96 jeweils 11, 35, 83 verschiedene Weglängen mit demselben Paar konstanter Folgen vier und drei. Schon die Kreisgrösse m−d unterscheidet ihre Anfangsordnungen. Auch das Bestehen des strengeren Tests identifiziert die Saat nicht. Das [Protokoll](Lauf.txt) nennt alle d, je sechs Randzahlen, fünf Verlustzahlen und fünf Indikatoren der Bijektion. Die leere Paarung im Kreis ist formal bijektiv.

## Welche Skalen offen bleiben

Die Schnitte zählen Kanten im Schichtgraphen. Der Ansatz A = ℓ² mal Randzahl, R² = A/(4π) setzt Flächengewicht und eine runde Deutung voraus. T = u mal Höhe ist eine weitere Hypothese. Das Programm variiert ℓ und u unabhängig zwischen eins und zwei. An allen positiven Schnitten nach Höhe null entstehen vier verschiedene Paare (4πR²,T²) mit derselben Ordnung. Dazu ändert sich die Beschleunigungsskala wie ℓ/u². Das ist eine fehlende Festlegung in dieser Konstruktion. Eine zusätzliche Einheitenwahl allein begründet weder die Kugelgeometrie noch eine mitbewegte Uhr. Der Wert D aus N16 ist nicht erhalten. Ein unabhängiger Massenmassstab fehlt ebenfalls.

Auf dem älteren Netz bleiben in N7 früh 13 Spuren austauschbar. In N8 gilt selbst mit vorgegebenem Rand für zwei Profile eine untere Fehlerschranke von 1,5076 Prozent für die Fläche. Der [erneute Vergleich](../vorarbeit/Herleitung.md) nutzt alle fünf positiven Profile. N9 ergänzt echte Zusatzdaten in der Kontrolle und erkennt in beiden Auflösungen alle 20 falschen Profilkombinationen pro Auflösung. Diese Daten stehen dem neuen Modell nicht zur Verfügung. Die vollständigen Versuche laufen im Paket unter ref/n7 bis ref/n9 mit. Damit fehlt für N18 die gemeinsame Eichung in einer X6-Historie. Der unabhängige klassische Kontrollzweig bleibt auswertbar.
