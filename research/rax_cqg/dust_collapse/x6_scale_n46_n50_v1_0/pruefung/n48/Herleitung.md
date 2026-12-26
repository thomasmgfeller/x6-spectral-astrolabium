# N48 · Zwei Gesetze für dieselbe Endbedingung

## Was hier gezählt wird

Die sechs gleich präparierten Arme erhalten Rechennamen 0 bis 5. Jede der neun unvergleichbaren Geburten wird durch ein anderes ungeordnetes Armpaar bezeichnet. Wir setzen die kubische Endbedingung der N45-Probe fest voraus. Ein gemeinsamer Ursprung wird bei jeder Armvertauschung festgehalten. Kein Teil des Versuchs leitet das Ende, den gemeinsamen Zeittakt oder die Sollreaktionen aus Anfangsdaten her.

Aus den 5 005 Neunermengen der 15 Paare bleiben 70 einfache kubische Graphen. Die 720 Armvertauschungen erzeugen aus K₃,₃ genau 10 und aus dem Dreiecksprisma genau 60 benannte Endgraphen. Diese beiden Bahnen sind disjunkt und erschöpfen die 70 Treffer. Die Stabilisatoren haben daher Ordnung 72 und 12. Der Quotient zählt zwei Endgeometrien. Die 9! möglichen Aufdeckungsfolgen pro benanntem Endgraphen sind keine weiteren Geometrien.

Kovarianz bei Armvertauschung bedeutet für die Masse μ eines Endgraphen G Gleichheit auf jeder Bahn. Für jedes α zwischen 0 und 1 einschliesslich ist daher

    μ(G) = α/10 für K₃,₃,    μ(G) = (1−α)/60 für das Prisma

zulässig, und dies sind alle solchen normierten Masse. L gibt jeder benannten Realisierung dasselbe Gewicht und damit α = 1/7. U verteilt erst gleich auf beide Klassen und dann gleich auf deren Namen, also α = 1/2. Beide Vorschriften kommen ohne angepasste Zahlen aus. Die Wahl des Grundmasses ist selbst eine zusätzliche Annahme. Gleichheit der Wirkung bei vorgegebenem Rand legt dieses Mass nicht fest.

## Von den Endgraphen zu Präfixen

Zusätzlich fordern wir gleiche Masse für jede der 9! Reihenfolgen eines benannten Endgraphen. Für eine Menge S von r schon aufgedeckten Paaren seien C_K(S) und C_P(S) die Zahlen der vollständigen Graphen beider Bahnen, die S enthalten. Definiere

    M(S) = α C_K(S)/10 + (1−α) C_P(S)/60.

Die Wahrscheinlichkeit eines bestimmten geordneten Präfixes mit Paarmenge S ist M(S)(9−r)!/9!, denn jede mögliche Vollendung lässt genau (9−r)! Anordnungen der Restpaare zu. Für die Präfixmenge allein ergibt sich M(S)/binom(9,r). Bei r < 9 und M(S) > 0 folgt für ein noch nicht aufgedecktes Paar e

    p(e | S) = M(S ∪ {e}) / [(9−r) M(S)].

Jede Vollendung trägt auf der rechten Seite über alle e genau 9−r Mal zum Zähler bei. Also summieren sich die Übergänge zu eins. Das Produkt entlang jeder Folge bis S kürzt sich zur genannten Präfixmasse der geordneten Folge. Insbesondere ist jede Vertauschung der Aufdeckungsreihenfolge bei gleichem Endgraphen neutral. Der Beweis gilt auch bei α = 0 oder 1 auf dem jeweiligen Träger. Mit vollem Träger bleibt das gesamte offene Intervall. Schon zwei Gesetze widerlegen Eindeutigkeit unter diesen Bedingungen.

Das Programm kontrolliert die Vollendungszahlen unter einer Transposition und einem Sechserzyklus, die alle Armvertauschungen erzeugen. Es prüft an jeder der 10 418 erreichbaren Paarmengen beide Zählrekursionen und an sämtlichen 58 905 Übergängen beider Gesetze die eingehenden Produkte. Die Gleichheit folgt induktiv ab der leeren Menge. Der Pfadzähler erhöht bei jedem Übergang die Zielanzahl um die Quellanzahl. Damit sind 25 401 600 vollständige Pfade erfasst, ohne sie als unabhängige Stichproben zu behandeln.

Dies ist Konsistenz unter dem Weglassen späterer Einträge einer endlichen Aufdeckung. Die Konstruktion benutzt die vorgegebene Endbedingung und die Gesamtheit der Vollendungen. Sie belegt weder kausale Verfügbarkeit noch Konsistenz zwischen verschiedenen Systemgrössen oder eine Bewegung über mehrere Schichten.

## Wann zeigt sich der Unterschied?

Für die ersten beiden Paare stimmen die Verteilungen überein. Nach einem Paar bleiben in jedem kubischen Endgraphen vier angrenzende und vier disjunkte Paare. Die Armvertauschungen sind innerhalb jeder dieser beiden Möglichkeiten transitiv. Die erste Trennung entsteht beim dritten Paar. Der Abstand in totaler Variation ist dann 5/147, am Ende 5/14. Dafür halbiert der Test je Tiefe die Summe der absoluten Differenzen der Präfixmengenwahrscheinlichkeiten. Die Reihenfolge innerhalb jeder Menge ist unter beiden Gesetzen gleichverteilt und ändert den Abstand nicht.

Die ersten drei gezogenen Paare bilden genau dann ein Dreieck, wenn die Dreiermenge eines der beiden Prismadreiecke trifft. Unter dem Prisma beträgt die Wahrscheinlichkeit 2/binom(9,3) = 1/42, unter K₃,₃ null. Unter L ergibt sich 1/49 und unter U 1/84. Dies ist ein Vergleich unter der Aufdeckungskonvention. Die drei ersten Einträge sind keine von der Kausalordnung ausgezeichneten Kinder.

## Zwei Kontrollen der Schrittregel

Betrachte das Präfix 02, 03, 05, 14, 23. Die Paare 12 und 25 haben jeweils die ungeordneten Endpunktgrade {1,2}. Nach 12 vollenden 15, 34 und 45 den Graphen. Nach 25 sind 0 und 2 gesättigt. 1 und 4 sind schon verbunden und brauchen beide je zwei weitere Nachbarn. Nur 3 und 5 bleiben, beide mit nur einem freien Anschluss. Eine Vollendung entfällt. Eine Wahl, deren Paargewichte ausschliesslich von den beiden Graden und der Schrittnummer abhängen, kann dem ersten Paar keine positive und dem zweiten keine verschwindende Wahrscheinlichkeit geben. Auch eine gemeinsame Normierung aller Paargewichte hilft nicht. Das Argument setzt vollen Träger sämtlicher zulässiger Pfade und sichere Erfüllung der Endbedingung ohne Verwerfen oder Rücknahme voraus. Die laufenden Grade wären für einen Betrachter der strikten Vergangenheit eines einzelnen Kindes bereits zusätzliche Information.

Selbst mit Kenntnis der Vollendbarkeit versagt eine naheliegende Gleichverteilung. Nach 01 und 02 sind 13 nächste Paare vollendbar. Nach zusätzlichem 03 sind es 10, nach zusätzlichem 12 sind es 12. Beide Wege zur Menge {01,02,03,12} sind möglich. Gleichverteilung nur über die jeweils noch vollendbaren Paare ergibt bedingt auf den gemeinsamen Anfang die Produkte 1/130 und 1/156. Sie verletzt die geforderte Pfadgleichheit.

Die Ausschlüsse betreffen diese beiden Schrittvorschriften. Eine zusätzliche lokale Dynamik, korrelierte Anfangsdaten oder eine andere Trägerwahl wären jeweils gesondert zu begründen. P3 bleibt HOLD.
