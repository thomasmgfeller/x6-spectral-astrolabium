# N15 · Was speichert eine veränderliche Ordnung?

**Ein lokaler Strukturfehler lässt sich in einer eigens konstruierten Ordnung wiederfinden. Ein physikalischer Materienachweis bleibt offen.** Das Beispiel führt eine neue Wachstumsregel ein. Alle stationären Referenzlösungen und ihre Ausschlüsse bleiben erhalten.

## Warum die Eingabe wechseln muss

Bei I1.36 haben 3 und 15 dieselbe strikte Vergangenheit. Die lokalen Uhren und Gewichte unterscheiden sich. Sogar dieselbe vollständige Ordnung mit denselben Kopplungen lässt bei geändertem Hilfsuhrenversatz verschiedene Werte von w₁₆ zu. Die zugelassenen Eingaben sind also entscheidend. Bei N6 stammen die festen Kanten aus einer geometrischen Kontrolle. Sie sind auf jeder Auflösung für alle fünf positiven Profile und das Vakuum gleich. Funktionen dieser Kanten können diese Fälle nicht trennen. Die vorangegangene Ordnungsprobe im Gesamtpaket prüft diese Einschränkungen gesondert.

## Ein kombinatorischer Versuch

Die Anfangsordnung hat zwei Höhen. Der Rechengraph G₀ gibt an, welche Paare der ersten Höhe gemeinsame Kinder in der zweiten haben. Umgekehrt erhält jede Kante des einfachen Graphen ein eigenes Kind mit den beiden Endpunkten als Eltern. Damit lassen sich die Kanten aus der Ordnung rekonstruieren. Im anschliessenden Wachstum erzeugt jedes Paar der jüngsten Schicht mit mindestens einem gemeinsamen direkten Elternort genau ein Kind. Die ganze Schicht wird gleichzeitig ergänzt. Die Regel setzt eine solche organisierte Abfolge voraus. Sie führt kein äusseres Feld, keine metrischen Längen und keine regulierende Kraft ein.

Die beiden zusammenhängenden Anfangsgraphen sind

* der Kreis Cₘ als reguläre Kontrolle,
* der Kreis Cₘ₋₁ mit einem angefügten Blatt als Defektkandidat.

Beide ergeben 2m Ereignisse und 2m gerichtete Links. Unter den m unteren Ereignissen besitzt der Kreis ausschliesslich Ausgangsgrad 2. Der Defekt besitzt einen Ausgangsgrad 1, einen Grad 3 und sonst Grad 2. Die umbenennungsinvariante Grösse

    D₀ = ½ Σᵥ (Grad(v) − 2)²

hat daher die Werte 0 und 1. Die Eingabe enthält die Information bereits in der Vernetzung. Der Leser braucht mindestens die ersten zwei Höhen. Auf der blossen Antikette der Höhe 0 wäre kein Unterschied erkennbar.

## Rekonstruktion und Gegenprüfung

Die strikte Vergangenheit P(x) bestimmt die Höhe als Länge der längsten Kette in P(x), gezählt in Orten. Ihre maximalen Elemente sind die unmittelbaren Eltern. Für t ≥ 1 liefert die gemeinsame Elternschaft den Graphen Gₜ bereits beim Vorliegen der Höhe t. Ein Ort in Höhe t entspricht einer Kante von Gₜ₋₁. Zwei solche Kanten besitzen dann und nur dann einen gemeinsamen Endpunkt, wenn die entsprechenden Orte in Gₜ benachbart sind. Gₜ ist also der Kantengraph seines Vorgängers. Die Aussage folgt für jede Höhe durch Induktion. Jede Umbenennung induziert auf den ungeordneten Paaren wieder eine Umbenennung.

Die erste Implementierung bildet ganze strikte Vergangenheiten. Ein Leser gewinnt daraus die Schichten samt Nachbarschaften zurück. Die zweite Implementierung paart inzidente Kanten direkt an jedem Knoten. Der Test vergleicht Schichtgrössen, Kantenzahlen, Gradlisten und Dₜ beider Wege. Zusätzlich vergleicht er sämtliche Nachbarschaften vor und nach Umbenennung der Ereignisse. In jedem Versuch entfernt die Negativkontrolle genau ein erforderliches Kind auf Höhe 2. Alle zwölf Manipulationen werden erkannt.

| Anfang | m | n₀ bis n₅, Zahl der Orte je Höhe | D₀ |
|---|---:|---|---:|
| Kreis | alle vier | m, m, m, m, m, m | 0 |
| Kreis mit Blatt | 12 | 12, 12, 13, 16, 26, 71 | 1 |
| Kreis mit Blatt | 24 | 24, 24, 25, 28, 38, 83 | 1 |
| Kreis mit Blatt | 48 | 48, 48, 49, 52, 62, 107 | 1 |
| Kreis mit Blatt | 96 | 96, 96, 97, 100, 110, 155 | 1 |
| Zwei getrennte Kreise | alle vier | m, m, m, m, m, m | 0 |

Zwei getrennte Kreise unterscheiden sich in der Zahl der Zusammenhangskomponenten von einem einzelnen Kreis. Trotzdem bleiben Dₜ und nₜ gleich. Dₜ ist folglich kein vollständiges Kennzeichen der Topologie. Die neue Ablesung erlaubt eine bedingte Unterscheidung der beiden ausgewählten Anfangsklassen. Sie erklärt weder ihre Präparation noch liefert sie den Materieinhalt, die Masseneinheit oder das Feld w der bisherigen X6-Wirkung. Die Frage nach der Erhaltung wird in N16 geprüft.

[Plan](Plan.md) · [Programm](test.py) · [Lauf](Lauf.txt) · [N6-Generator der Kontrolle](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n6/praeparieren.py) · [I1.36](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/pruefung/a36/Herleitung.md)
