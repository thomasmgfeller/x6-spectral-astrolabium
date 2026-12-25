# N23 · Lässt sich die Bewegung aus der Saat vorhersagen?

**Aus der Saat lässt sich exakt vorhersagen, welche Orte Ladung tragen. Die Grenze dieses Gebiets kann einen Teil der Ladung nach innen abgeben.** Nach den Ausfällen in N20 untersuchen wir daher eine Alternative zur wiederholten Gradmessung. Wir bilden den Rand dort, wo tatsächlich positive Ladung an leere Orte grenzt.

## Eine Prognose ohne späte Eingaben

In der zweischichtigen Saat von N19 seien S₀ die Orte vom Grad ≠ 2, alternativ vom Grad > 2. Die Normierung der Ladung spielt für den folgenden Satz keine Rolle. Fehlen Quellen und fliesst von jedem besetzten Ort ein strikt positiver Anteil zu jedem seiner Kinder, so gilt

    Sₜ₊₁ = {e aus E(Gₜ) mit e ∩ Sₜ nicht leer}.

Ein besetzter Elternort genügt. Ohne einen solchen Elternort entsteht keine Ladung. Induktiv ist ein späterer Ort genau dann besetzt, wenn seine strikte Vergangenheit eine besetzte Wurzel enthält. Das gilt für beide Verteilungsregeln aus N19 trotz ihrer unterschiedlichen Ortsprofile. Die Prognose bildet Kantengraphen aus der Saat. Die Kontrolle berechnet für alle fünf späteren Höhen den Träger aus den Vergangenheitsmengen einer separat erzeugten Ordnung. Die Anzahlen der besetzten Orte und der Schnittkanten stimmen in allen 1 680 Vergleichen überein. Die vier Kreise bleiben bei beiden Regeln leer.

Eine neue Schnittkante verbindet zwei alte Kanten mit gemeinsamem Endpunkt. Die unbesetzte davon hat zwei leere Eltern, also ist der gemeinsame Elternort leer. Die besetzte Kante ist folglich eine alte Schnittkante. Damit hat jede neue Randkante genau einen möglichen Vorgänger. Eine vollständige Paarung besteht genau dann, wenn jeder Vorgänger genau einen Nachfolger besitzt. Alle Konstruktionen sind unter Umbenennung kovariant.

| Startträger | Rand durchgehend vorhanden | Eindeutige Paarung | Vollständiger Verbleib |
|---|---:|---:|---:|
| Grad ≠ 2 | 163/164 | 133/164 | 0/164 |
| Grad > 2 | 164/164 | 132/164 | 0/164 |

Die 133 Fälle betreffen die fortgeschriebene Trägermenge. N20 findet 129 bei erneuter Gradwahl. Beispielsweise ergeben m = 12 und d = 1 im ersten Verfahren stets zwei Randkanten. N20 findet auf Höhe 1 vier. Die Änderung der Leseregel erklärt den Unterschied.

## Gegenrechnung nach dem ersten Lauf

Die leeren Orte bilden zwei getrennte Wege, wobei einer fehlen darf. Im Kreis bleiben m−d−1 leere Orte, im Anhang d−1 bzw. d. Jedes leere Kind entspricht einer Kante innerhalb eines leeren Weges. Ein Weg mit s leeren Orten hat daher auf Höhe t noch max(s−t,0) leere Nachkommen. Er hat auf der Kreisseite zwei Anschlüsse und im Anhang zwei bzw. einen. Solange mindestens zwei Orte verbleiben, hat jede Anschlusskante genau eine Fortsetzung über die nächste leere Wegkante. Beim letzten Ort erlöschen die Anschlüsse. Folglich lautet die Randzahl für d ≥ 1 mit [A] = 1 bei wahrer Aussage A und sonst 0

    bₜ = 2 [m−d−1 > t] + 2 [d−1 > t]   für Grad ≠ 2,
    bₜ = 2 [m−d−1 > t] +   [d > t]     für Grad > 2.

Für fünf erfolgreiche Übergänge braucht man m−d ≥ 7 und im ersten Fall d = 1 oder d ≥ 7, im zweiten Fall d ≥ 6. Das Programm prüft die Formel für jede Höhe und die Bedingung für jede Defektsaat. Eine solche Schnittzahl bleibt konstant oder sinkt, weil ein leerer Weg erschöpft ist. Das ist kein Flächengesetz.

## Warum die Ladung die Grenzspur verlässt

Bereits in der Saat liegt eine Kreiskante vom besetzten Verzweigungspunkt zu einem leeren Nachbarn vor. Ihr Kind teilt den Verzweigungspunkt mit den beiden anderen dort geborenen Kindern. Beide sind ebenfalls besetzt. Die beiden Verbindungen führen daher ins Innere. Bei Gleichteilung verlassen so mindestens zwei Drittel der Probe dieses Kindes im ersten Schritt die Randspur. Diese Aussage gilt unabhängig von der Weglänge für alle hier verwendeten Saaten. Die Gesamtladung bleibt erhalten.

Das [Protokoll](Lauf.txt) enthält pro Fall sechs Paare aus Trägerzahl und Schnittzahl, danach fünf Tripel. Sie zählen Randkinder ohne Anschluss, mit mehreren Anschlüssen und mit mindestens einer Verbindung ins Innere. Nur die ersten vier Übergänge betreffen beidseitig geborene Träger. Das fünfte Tripel ist eine geometrische Diagnose. [Plan](Plan.md) · [Rechnung](test.py)

## Drei mögliche Bewegungen bei gleichem Datenstand

N21 liefert an den ursprünglichen Rändern keine geschlossene Dreiecksfläche. Auch für den neuen Schnitt gilt der allgemeine Einwand gegen die vollständige Cliquenfüllung, weil jeder Schnitt bipartit ist. N22 liefert nur eine bedingte Uhr. Wir fragen daher, ob sogar das Hinzufügen früher Flächendaten und einer Einheitsuhr genügt. Dafür koppeln wir gedanklich ein äusseres Messobjekt wie das Oktaeder aus N21 an jede Höhe. Seine Längen multiplizieren wir mit

    b(t) = 1 + σ max(t−2,0)²/100,    σ in {−1, 0, 1}.

Die Fläche skaliert mit b², der Flächenradius mit b. Alle drei Zusätze lassen Ordnung, Ströme und Uhr unverändert. In Einheiten des Anfangsradius sind die ersten drei Radien exakt eins. Der Schrumpfweg bis t = 5 ist −9σ/100, die einwärts gezählte zweite Differenz bei t = 4 ist −σ/50. Die Endpunkte jeder Wertemenge zwingen jeden gemeinsamen Punktschätzer zu mindestens 9/100 bzw. 1/50 maximalem Absolutfehler. Die mittlere Variante erreicht beide Grenzen.

Diese Ergänzungen illustrieren fehlende Information bei freier Geometrie. Sie sind keine Lösungen einer zusätzlichen metrischen Feldgleichung. Ohne Kopplung der Längen an die Ordnung, physikalische Masseneinheit und mitbewegte Uhr bleibt die X6-Beschleunigung offen. Deshalb untersucht N24 separat die Genauigkeit der Auswertung.
