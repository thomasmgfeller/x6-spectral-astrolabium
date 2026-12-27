# N165 und N166 · Welche Geburt sagt die Symmetrie voraus?

[Prüfer](test.py) · [Lauf](Lauf.txt) · [N89](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/pruefung/wachstum/Herleitung.md) · [Matrizen N154](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/pruefung/auswahl/Lauf.txt) · [Zählung N155](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/pruefung/wachstum/Herleitung.md)

Wir betrachten nur die Ordnung. Bei jedem Schritt kommt genau ein maximales Element hinzu. Eine konkrete Geburt ist die Wahl seiner gesamten Vergangenheit D, einer nach unten abgeschlossenen Teilmenge der bisherigen Ordnung. Das schliesst die leere Menge ein. Alle früheren Relationen bleiben gleich. Ein Pfad entspricht einer natürlich nummerierten Relation. Mehrere konkrete Geburten können zur gleichen unbeschrifteten Ordnung führen.

## N165 · Gegenprobe mit drei Orten

Sei a(Y) die Grösse der Automorphismengruppe der Kindordnung Y. Wir prüfen zwei Konventionen. Bei der ersten erhält jedes D das Gewicht 1/a(Y). Bei der zweiten erhält die ganze Kindklasse dieses Gewicht, verteilt auf ihre m konkreten Geburten mit je 1/(ma(Y)). Danach normieren wir beim aktuellen Elternzustand. Beide Regeln respektieren Umbenennungen, weil diese die Ideale bijektiv transportieren und a wie m erhalten.

Nach einem Startpunkt sind die Zweierkette K und die Zweierantichain A mit Wahrscheinlichkeiten 2/3 und 1/3 erreichbar. Die Gewichte aus K sind 1, 1/2, 1, die aus A sind 1/6, 1, 1, 1/2, in beiden Fällen nach Grösse von D geordnet. Ziel E sei eine einzige Relation plus ein isolierter Punkt. Von K führt nur die leere Vergangenheit zu E. Von A sind es beide Einzelmengen, jeweils mit derselben Kindklasse.

| Normierung | K, dann isolierter Punkt | A, dann über Punkt 1 | A, dann über Punkt 2 |
|---|---:|---:|---:|
| Je Ideal | 4/15 | 1/8 | 1/8 |
| Je Kindklasse, gleich verteilt | 4/15 | 1/10 | 1/10 |

Damit scheitert die Gleichheit der Pfadprodukte für dieselbe Endordnung bereits auf drei Orten. Bis zwei Orte hat jede Klasse nur eine natürlich nummerierte Relation. Der Prüfer zählt die Automorphismen über alle Permutationen und kontrolliert zusätzlich alle Umbenennungen der Eltern bis drei Orte.

**Stärkerer Ausschluss im selben Raum.** Fordert man in jeder Grösse eine statische Klassenverteilung proportional zu 1/a und innerhalb einer Klasse gleiche Pfadgewichte, dann müsste bei drei Orten die Wahrscheinlichkeit für einen Kettenanfang gleich (1 + 1/2 + 1/3)/(19/6) = 11/19 sein. Zur Summe tragen die Dreierkette, die Gabel mit einem Minimum und ein Drittel der Pfade zu E bei. Bei zwei Orten verlangt das statische Mass 2/3. Die Randverteilungen sind also unverträglich. Der Beweis betrifft alle unmarkierten endlichen Ordnungen im angegebenen Wachstumsschema. Für ein eingeschränktes X6-Alphabet wäre eine eigene Prüfung nötig.

## N166 · Vorwärtsregel mit freien Parametern

Wir verwenden die klassische sequentielle Wachstumsfamilie (CSG) von [Rideout und Sorkin, Gl. 12 und 17, Abschnitte 4.4 und 5](https://arxiv.org/pdf/gr-qc/9904062#page=19). Die Kopplungen t₀ = 1 und tₖ > 0 sind vorab gesetzte reelle Zahlen, keine X6-Uhren. Unter allen Teilmengen S der n bisherigen Orte wähle jede mit Gewicht t für ihre Grösse k. Schliesse S nach unten ab und erhalte D. Sind v = |D| und b die Zahl der Maxima in D, so gilt

    λ(v,b) = Σ[k=b…v] binom(v−b,k−b) tₖ
    P(D | bisherige Ordnung) = λ(v,b)/λ(n,0).

Denn alle b Maxima müssen gewählt werden, die v−b übrigen Orte in D sind optional, alle fremden Orte ausgeschlossen. Diese Zerlegung beweist Normierung. Der Zähler des Pfadprodukts multipliziert feste Invarianten der Vergangenheiten jedes neuen Orts, der Nenner hängt nur von den Grössen ab. Daher bleibt das Produkt unter jeder zulässigen Vertauschung der Geburten gleich. Im Chancenverhältnis zweier konkreter Geburten entfallen alle Orte ausserhalb ihrer vereinigten Vergangenheiten. Die Berechnung als Ganzes verwendet die bisherige Ordnung und setzt einen Schritt voraus. Sie liefert keine physische lokale Uhr, die diesen Schritt auslöst.

Die Rohwahlen und alle Pfade vom leeren Anfang bis zu fünf Orten werden für drei Kopplungsfolgen exakt kontrolliert. Für tₖ = (p/(1−p))ᵏ und 0 < p < 1 erhält man die transitive Perkolation von N89.

### Die dritte Variante trennt Wachstumsregeln

Ausgangspunkt ist die feste Gabel mit 23 alten Orten. Wir zählen das Ereignis, dass nach den nächsten 18 Geburten genau eine der drei vorgegebenen Ordnungen vorliegt. Keine Feldwerte oder Uhrzeiten gehören zum Ereignis. Die alten Orte bleiben identifizierbar, weil genau die neuen Orte maximal sind. Der Armtausch lässt alle drei Matrizen invariant. Jede Folge von Elternpaaren erzeugt genau eine natürliche Nummerierung relativ zum festen Anfang. Die Zahl der Folgen ist daher W = 18! / ∏ Mᵢⱼ! mit den Zellhäufigkeiten M. Der zusätzliche Faktor zwei in der vollen Automorphismengruppe ist hier gemeinsam. Es ist kein weiterer Faktor 1/a zu multiplizieren.

| Variante | W | Anzahlen bei v = 17,18,19,20,21 |
|---|---:|---|
| I | 100 037 089 152 000 | 2,4,6,4,2 |
| II | 138 940 401 600 | 2,4,6,4,2 |
| III | 7 410 154 752 000 | 3,0,12,0,3 |

Jede Spitze hat b = 2 und v = 5+i+j. Setze Lᵥ = λ(v,2). Für die Folge der 18 Vergangenheitsgrössen vᵣ erhält man

    P(Variante | Start) = W ∏[r=1…18] L(vᵣ) / ∏[n=23…40] λ(n,0)
    I : II : III = 2160 : 3 : 160 f
    f = L₁₇ L₁₉⁶ L₂₁ / (L₁₈⁴ L₂₀⁴).

**I : II ist in der gesamten betrachteten Familie 720 : 1.** In N89 gilt f = 1. Jede Folge hat dort 36 direkte neue Kanten und 225 neue unvergleichbare Paare, davon 153 unter den Spitzen und 72 mit alten Orten.

Zur Identifizierbarkeitsprobe setze alle tₖ = 1 ausser t₂₀ = 1 + 2¹⁸ x und t₂₁ = 1 + 2¹⁹ y, mit x,y ≥ 0. Das sind feste Folgen für alle Schritte. Die Indizes wurden explorativ gewählt, um die Profile gezielt zu trennen. Einsetzen ergibt

    f = (1 + 19x/2 + y)/(1+x)⁴.

Bei x = 0 lässt sich jedes f ≥ 1 einstellen, für y = 0 erreicht man durch Stetigkeit auch alle Werte zwischen 0 und 1, ohne null. Bei (0,14) erhält man 2160 : 3 : 2400, also III vor I. Bei (0,0) und (1,11/2) bleibt sogar das ganze Verhältnis gleich. Trotzdem ist die Wahrscheinlichkeit für die Eltern (8,8) bei der unmittelbar nächsten Geburt, vor jeder Endauswahl, L₂₁/λ(23,0) = 1/16 bzw. 16/2293.

### Absolute Seltenheit ab dem 23er-Anfang

In N89 beträgt die Gesamtchance der drei Endordnungen (Σ W) p³⁶(1−p)²²⁵. Das Maximum liegt nach logarithmischer Differentiation bei p = 36/261 = 4/29 und ist kleiner als 3,6020 · 10⁻³².

Für beliebige betrachtete Kopplungen ist jede Wahrscheinlichkeit einer konkreten Geburt mit b = 2 ein gewichtetes Mittel der Verhältnisse

    binom(v−2,k−2)/binom(n,k),    0 ≤ k ≤ n,

mit Gewichten binom(n,k)tₖ/λ(n,0). Unmögliche Zähler sind null. Für jede Variante wählen wir die Reihenfolge mit aufsteigenden v, denn alle Spitzen sind unvergleichbar und jeder Pfad hat dieselbe Wahrscheinlichkeit. Multipliziert man die 18 jeweiligen Maxima über k, gewichtet mit W und summiert über die Varianten, ergibt sich mit exakter Bruchrechnung

    P(I oder II oder III | Start) < 3,91 · 10⁻²⁹.

Die Schranke erfordert keine gleichzeitige Erreichbarkeit aller Einzelmaxima. Sie betrifft genau das vorgegebene Fenster und diese drei konkreten Ordnungen, keine Wahrscheinlichkeit für ähnliche Strukturen in beliebigen Regionen. Ein gegebenes Präfix mit 18 weiteren Geburten ist auch keine Aussage über eine Wartezeit. Stillstand wird durch die Annahme einer Geburt je Schritt ausgeschlossen. Eine separate Haltebedingung, eine physische Dichte und räumliche Expansion folgen daraus nicht. Autonome Ableitung der Kopplungen aus X6 bleibt offen.
