# N67 · Unendliche Ketten mit wachsenden Abständen existieren bei freier Präparation

**Satz.** Für jede feste Reaktionssumme P > 0 erlaubt N61 bei geeigneten vier festen linken Zeiten und vier vorbereiteten Folgeorten mindestens zwei Klassen unendlicher reiner Ketten. Das Verhältnis aufeinanderfolgender Lücken strebt gegen ungefähr 1,390927 oder 7,406050. Die Gewichte bleiben positiv und gehen gegen null. Der Beweis konstruiert keine solche Fortsetzung des synchronen Fünferstarts.

## Karte am Rand sehr grosser Lücken

Verwende die Skalenzeit von N61, H = 19/3528, die letzten drei Lücken (c,b,1)/t von alt nach neu und die nächste Lücke q/t. Im Inneren gilt t > 0. Schreibe R = q+1+b+c, L = 1−8b+8c und

    f = −q²+9(q+1)²−16(q+1+b)²+8R².

Jetzt ist D aus N61 gleich −f/t². Mit h = p₁/(8R) verlangt die Freigabe w = th. Die Gewichtsgleichung wird

    f − (531−4096th)t²/H = 0.

Die vollständige Fortsetzung mit p₄ = P−p₁−p₂−p₃ lautet

    (t',b',c') = (t/q,1/q,b/q)
    p' = (p₂+16(q+1+b)h, p₃−9(q+1)h, p₄+qh, Lh).

Die Summe bleibt P. Das erste Moment folgt aus derselben Spaltenregel. Es wird kein Gewicht nachgestellt.

Bei t = 0 setze b = 1/q, c = 1/q². Die Bedingung f = 0 lautet nach Multiplikation mit q⁴

    2q⁵−15q⁴+8q²+16q+8 = 0.

Vorzeichenwechsel in (1,2) und (7,8) sichern die beiden Wurzeln. Die zwei Vorzeichenwechsel der Koeffizienten erlauben höchstens zwei positive Wurzeln mit Vielfachheiten. An jedem dieser Punkte setze

    h = P/(q+2−16b+32c),   p₁ = 8Rh,  p₂ = p₁−16(q+1+b)h,
    p₃ = p₂+9(q+1)h,       p₄ = p₃−qh = Lh.

Der Nenner ist positiv. Das sind Fixpunkte der glatt ergänzten Karte. Sie selbst sind keine Modellzustände. Die partielle Ableitung f_q bei festem b,c ist 2−16b+16c und von null getrennt. Der implizite Funktionensatz gibt daher lokal einen eindeutigen glatten Ast q(t,b,c,p). Seine partiellen Ableitungen nach t und p verschwinden am Fixpunkt. Der Prüfer sichert die Vorzeichen mit rationalen Schranken.

## Warum ein echter positiver Anfang existiert

Für die Ableitung A dieser sechsdimensionalen Karte bei festem P ist der Einheitsvektor der t-Achse ein Eigenvektor mit Eigenwert 1/q < 1. Die t-Zeile besitzt ausser dem Diagonaleintrag nur Nullen. Wir geben das lokale Existenzargument explizit an, um keine Hyperbolizität der gesamten Karte vorauszusetzen.

Verschiebe den Fixpunkt nach null, schreibe die Abbildung als Az + N(z) mit N(0) = 0, DN(0) = 0. Wähle 1/q < ρ < 1 abseits aller Eigenwertbeträge. Zerlege in die verallgemeinerten Eigenräume mit Betrag unter bzw. über ρ, mit Projektionen Πs, Πu und Einschränkungen As, Au. Nur Au muss invertierbar sein. Für kleine positive ε wähle ξ = ε e_t. Im Folgenraum mit Norm supₙ ρ^(−n) ‖zₙ‖ betrachte

    (Tz)ₙ = Asⁿ ξ
          + Σ_{j=0}^{n−1} As^(n−1−j) Πs N(zⱼ)
          − Σ_{j=n}^∞ Au^(n−1−j) Πu N(zⱼ).

Die Lipschitzkonstante der Summen ist höchstens die lokale Lipschitzkonstante von N mal

    Σ_{k≥0} [ ‖As^k Πs‖ / ρ^(k+1) + ρ^k ‖Au^(−k−1) Πu‖ ].

Beide Reihen konvergieren durch die strikte spektrale Trennung, auch bei Polynomfaktoren aus Jordanblöcken. Auf einer hinreichend kleinen abgeschlossenen Kugel ist das Produkt kleiner als 1/2. Wähle ε so klein, dass der erste Term höchstens den halben Radius in Folgennorm hat. Damit bildet T die Kugel kontrahierend in sich ab. Der Fixpunkt erfüllt durch Subtraktion aufeinanderfolgender Gleichungen zₙ₊₁ = Azₙ + N(zₙ) und konvergiert gegen null.

Seine t-Komponente zu Beginn ist exakt ε. Denn die t-Zeile ist ein linker Eigenvektor zu 1/q und verschwindet auf dem zweiten Unterraum. Auf der kleinen Kugel gelten q > 1 und p₁ > 0 gleichmässig. Folglich bleibt t positiv, 0 < th < 1 und t → 0. Damit existiert eine tatsächliche Folge mit allen Freigaben. Der Quotient der Lücken konvergiert zum gewählten q. Dies passt zur notwendigen Untergrenze aus N66.

## Endliche Präparation, Wahl und Stabilität

Die zunächst angesetzten vier Reaktionen sind Hilfswerte. Fixiere die vier linken Zeiten dieser Bahn mit Eingangsgewichten 1/8 wie in N61. Präpariere die ersten vier weiteren Zeiten der Bahn und berechne deren Gewichte aus den Spalten. Die vier linken Reaktionen dürfen beliebige Randlasten tragen. Nach vier Schritten stimmen die rechten Reaktionen exakt mit der Bahn überein, denn sie bestehen nur aus den vier neuen Spalten. Ihre Summe ist P, links bleibt −P. Danach wird jede nach innen rückende Uhr mit null freigegeben. Die Zeitverschiebung ist beliebig.

Der Ast ist im kleinen Gebiet durch die Wurzel nahe dem jeweiligen Grenzquotienten lokal wählbar. Die passende Präparation ist durch ein unendliches Existenzargument bestimmt. Deren autonome Erzeugung ist offen. Das Setzen der Grenzverhältnisse als exakte endliche Anfangsdaten wäre unzulässig.

Im (b,c)-Block der Grenzableitung beträgt die Determinante −16R/(q³ f_q), da q_c = −16R/f_q. Andere Variablen beeinflussen die beiden Zeilen linear nicht. Ihr Betrag übersteigt jeweils zwei. Mindestens eine Richtung expandiert somit am ergänzten Randfixpunkt. Das beweist keine allgemeine Instabilität jedes endlichen Anlaufs und keine robuste Attraktion. Eine zusätzlich geforderte positive Untergrenze für w würde diese Beispiele ausschliessen. Sie gehört nicht zu N61.

[Rechenkontrolle](test.py) · [Ergebnis](Lauf.txt). Die rationale Rechnung prüft die Fixpunktformeln, Wurzelklammern, Vorzeichen und Determinantenschranken. Das Folgenargument ist ein analytischer Beweis.
