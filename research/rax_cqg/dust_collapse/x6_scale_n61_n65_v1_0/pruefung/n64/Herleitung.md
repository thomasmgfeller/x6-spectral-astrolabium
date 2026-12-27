# N64 · Wiederholte Schichten und eine einzelne Gabel

## Verzweigte Lösungen bei vorgegebener Geometrie

Jede Schicht hat m unvergleichbare Orte zur gleichen Zeit. Von jeder Schicht zur nächsten gibt es alle möglichen Verbindungen. Zwischen zwei Orten im Schichtabstand j liegen genau (j−1)m Orte. Wir verwenden C(0…3)=(1,−9,16,−8), sonst null. Damit ändern sich die wirksamen Koeffizienten allein durch die Ordnung. Sei a der Zeitabstand zwischen Schichten, z=Ha², L die letzte koppelnde Schicht und M=m Σⱼ j² C((j−1)m). Im Inneren ist w=(531+zM)/4096.

| m | Koeffizienten pro Vorgänger bis L | M | Offene Orte rechts nach ganzer Schicht |
|---|---|---:|---:|
| 1 | 1, −9, 16, −8 | −19 | 4 |
| 2 | 1, 16 | 130 | 4 |
| 3 | 1, −8 | −93 | 6 |
| 4 | 1 | 4 | 4 |

Fixiere die ersten L Schichtzeiten als linken Rand. Die Gewichte folgen auch dort aus der jeweils vorhandenen Vergangenheit. Bei a=1 liegen alle strikt in (0,1). Nach jedem weiteren vollständigen Schichtaufbau verschwindet die Reaktion jedes inneren Orts mit je L Schichten auf beiden Seiten. Seine Eingangs- und Ausgangssummen betragen betragsgleich mw a Σ j C((j−1)m) mit entgegengesetztem Vorzeichen. Das gilt induktiv beliebig lange, wenn Breite, Verknüpfung und Schritt beibehalten werden. Innerhalb einer Schicht bleiben noch nicht ausgeglichene Beiträge offen. Zwei parallele getrennte Ketten benötigen zusammen acht offene Orte. Das Zusatzgesetz der vollständigen Verbindung reduziert dies bei m=2 auf vier und ändert die Gewichte. Kein Beweis, dass X6 eine solche Breite auswählt.

## Kann man nachträglich von einer Kette abzweigen?

Gegeben sei der rechte Gitterzustand aus N61 mit Zeiten 0,a,2a,3a und Gewicht W. Erzeuge gleichzeitig mindestens zwei unvergleichbare Nachfolger mit Zeiten xᵢ>3a und positiven Gewichten wᵢ. Jeder folgt auf alle vier. Anschliessend sollen alle künftigen Orte über der gesamten Gabel liegen. Die erste Freigabe verlangt Σ xᵢwᵢ=4aW. Daher Σ wᵢ<4W/3. Die zweite Reaktion nach der Gabel ist

    −16aW + 16 Σ (xᵢ−a)wᵢ = 16a(3W−Σ wᵢ) > 80aW/3.

Zum gemeinsamen Nachfolger liegen bereits mindestens vier Zwischenorte nach der zweiten Uhr, nämlich die dritte und vierte Uhr und beide Zweige. Deshalb ist diese zweite Reaktion endgültig eingefroren. Die verlangte Freigabe scheitert. Seitlich weiterlaufende Stränge ohne unmittelbare Wiedervereinigung sind davon nicht erfasst.

Konkreter Zeuge in Einheiten a mit z=3186/134 und vier links fest gesetzten Gewichten 1/8. Zwei neue Zeiten 5 ergeben w=(531−21z)/4096 und 10w=4W. Der gemeinsame Nachfolger bei 6 hat w=(531+18z)/4096. Seine Spalte lässt die ersten beiden Reaktionen unverändert. Das Programm baut jede Ordnung aus Elternlisten auf, zählt Zwischenorte und prüft Gewichtsgrenzen, alle Reaktionen sowie Summen- und Momentbilanz bei jedem Einfügen. Für die fünf Vergleichsordnungen rechnet es bis 14 Schichten. Die Endlichkeit dieser Tests ist von der Induktion zu unterscheiden.
