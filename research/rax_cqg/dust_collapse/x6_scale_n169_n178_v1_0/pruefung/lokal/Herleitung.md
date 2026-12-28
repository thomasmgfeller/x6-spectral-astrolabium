# N169 und N170 · Welche Uhr lässt sich vor der Geburt berechnen?

[Prüfer](test.py) · [44 rationale Einschliessungen](Lauf.txt) · [Grundgleichungen N159/160](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d11444de98324a612299c38a67e45fc31792ce2c/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/reaktion/Herleitung.md)

## Versuchsraum

Eine Spitze e mit Zeit 13 hat zwei direkte Eltern im Abstand a und b aus {1,2,3,4,5}. Auf beiden Armen beträgt der Zeitschritt eins. Die alten Zeiten bleiben fest. Für jede Spitze wird eine eigene Kette e ≺ f ≺ g ohne weitere direkte Eltern vorausgesetzt. Gesucht sind die Verschiebungen x und y gegenüber e mit 0 < x < y. Die freie Gewichtsgleichung lautet w = (531+zD)/4096 mit z = 1062/137 und D der über die Vorgänger summierten quadratischen Zeitdifferenz mit Schichtkoeffizienten 1, −9, 16, −8, danach null. Alle Gewichte müssen zwischen null und eins liegen.

Setze s = a+b, q = a²+b², d = 16(s−2), C = 73/2+8(q−2s+2). In Einheiten z/4096 sind die Gewichte von e, f, g nach N160

    U = 69/2−2s,
    V = V₀−2sx−x²,    V₀ = 73/2−q,
    W = C+x²+(d−2x)y+8y².

Für q ≥ 37 ist V negativ. Das schliesst (4,5), (5,4), (5,5) aus. Der weitere Test umfasst alle 22 übrigen geordneten Paare und damit auch die drei 18er-Belegungen der Vorserie. In Einheiten z²/4096 ist die Reaktion an e

    B(x,y) = 2U+xV−9yW.

## N169 · Was muss vorliegen?

Kennt e die beiden Elternzeiten und die eigene Zeit, kann es s und q lokal berechnen. Bei bekanntem x liefert B = 0 den zweiten Abstand eindeutig im unten bewiesenen Bereich. Alternativ kann f aus mitgebrachtem U und dem eigenen stationären V die Werte s = (69/2−U)/2 und q = 73/2−V−2sx−x² zurückgewinnen. Diese zweite Lesart setzt voraus, dass V verfügbar ist. Es wäre zirkulär, V allein aus U und x bestimmen zu wollen.

Das Gewicht U allein reicht selbst bei bekanntem x nicht aus. Bei gleichem s ist die Änderung von B pro Einheit q gleich −x−72y < 0. Da B in y streng fällt, führt grösseres q zu kleinerem y. Für (3,3), (2,4), (1,5) gilt stets s = 6. Die drei Werte q = 18, 20, 26 liefern bei x = 1/64 der Reihe nach y ≈ 0,048558, 0,042179 und 0,030149. Alle drei Paare kommen schon in Variante III vor.

Für festes s gibt es in der Testklasse höchstens drei ungeordnete Paare. Bei bekanntem U und x sind daher **zwei zusätzliche Bits** im schlechtesten Fall notwendig und hinreichend, wenn eine Nachricht fester Länge ohne weitere Seiteninformation die richtige Wurzel identifizieren soll. Ein Index in der aufsteigenden Liste der möglichen q genügt. Diese Aussage betrifft die Wahl der Wurzel. Endliche Präzision der Uhr, Berechnung, Signallaufzeit, Entstehung der Kette und tatsächliche Übertragung müssen separat behandelt werden.

## N170 · Wie frei ist der erste Abstand?

Für y ≥ x > 0 gilt W ≥ C ≥ 73/2 und Wᵧ = d−2x+16y > 0. Damit fällt B streng bis −∞. Eine Lösung y > x existiert genau dann, wenn der Grenzwert bei y = x positiv ist. Zusätzlich sind die Gewichtsschranken zu beachten. Der Grenzwert ist

    G(x) = 2U+(V₀−9C)x−(2s+9d)x²−64x³.

G fällt für x ≥ 0 streng. Der Prüfer trennt die Nullstellen aller 22 Polynome durch rationale Vorzeichenproben vom kleinsten Wert ab, mit Ausnahme des symmetrischen Gleichstands. Die Paare (3,5) und (5,3) setzen die gemeinsame Grenze x★ als positive Lösung von

    37−1766x−880x²−64x³ = 0,
    0,020736704256 < x★ < 0,020736704257.

Bei Gleichheit wäre für das kritische Paar y = x erforderlich. Das verletzt die strikte Ordnung. Grössere gemeinsame x scheitern ebenfalls. Für einen beliebigen kleineren positiven Wert gilt mit X = 21/1000 und Y = 1/4

    0 < U < 31,   2 < V(X) ≤ V < 35,
    B(x,Y) ≤ 2U+XV₀−9YC < 0,
    C ≤ W(x,y) ≤ C+X²+dY+8Y² < 222   für x ≤ y ≤ Y.

Wegen 222z/4096 < 1 ist die Lösung zulässig. Damit ist **0 < x < x★** der scharfe Bereich eines gemeinsamen ersten Abstands für alle 22 Paare. Für eine kleinere Auswahl kann der Bereich grösser sein. Keines der drei ausgeschlossenen Paare lässt sich durch noch kleineres positives x retten.

### Empfindlichkeit

Implizite Ableitung von B = 0 gibt bei festem Paar

    y′ = [V−2x(s+x)+18y(y−x)] / [9(W+yWᵧ)].

Der Zähler ist mindestens V₀−4sX−3X² > 0 und höchstens V₀+18Y² < C. Also gilt **0 < y′ < 1/9**. Eine Änderung von x im erlaubten Intervall verschiebt die neu berechnete zweite Uhr um weniger als ein Neuntel ihres Betrags. Die verfügbare Differenz y−x nimmt ab. Für 0 < x ≤ 1/64 bleibt sie nach dem exakten Vergleich am rechten Ende grösser als 1/200. Das ist eine Schranke in den Modellzeiten. Sie garantiert keine physische Signalgeschwindigkeit. Der Test rechnet ausserdem x = 1/128 als zweite freie Wahl durch.

### Könnte die Wirkung auf der Entlastungskurve x auswählen?

Mit K = Wᵧ und H = W+yK sind die Reaktionen an f und g in den gleichen Einheiten wie B

    R_f = V(s+x)+W(y−x) > 0,
    R_g = −WK/2 < 0.

Beide neuen Uhren gleichzeitig freizugeben ist somit unmöglich. Auch ein Extremum entlang der Nebenbedingung B = 0 gibt es im gemeinsamen offenen Intervall nicht. Die Gewichtsableitungen verschwinden durch Stationarität. Für die im selben Massstab normierte Wirkung S entlang der Kurve ergibt sich

    S′ = R_f+R_g y′
       = V[(s+x)−WK/(18H)] + WKx(s+x)/(9H) + W²(y−x)/H > 0.

Denn H > W und K ≤ d+16Y < 18s. Bei einem gemeinsamen x addieren sich die positiven Ableitungen der getrennten Ketten. An den Endpunkten des gemeinsamen Bereichs würden für mindestens ein Paar zwei vergleichbare Zeiten zusammenfallen. Ein vorgeschriebener erster Abstand, ein zusätzlicher Takt oder ein neuer Wirkungsterm wäre eine eigenständige Modellannahme.

**Entscheid.** Die lokale Berechenbarkeit ist bedingt bewiesen. Eine autonome Auswahl des ersten Abstands durch die geprüften stationären Bedingungen scheitert. Eine physische Erzeugung beider Uhren folgt daraus nicht. Alle Grenzen gelten für die isolierten Ketten bei festgehaltenen alten Zeiten. Eine andere Vernetzung oder bewegliche alte Zeiten erfordern eine neue Rechnung.
