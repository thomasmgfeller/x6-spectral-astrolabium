# Reagiert die frühere Verteilung auf eine spätere Last?

Wir verwenden die veröffentlichte V25−-Präparation bei W = 2042, einschliesslich beider Anfangsfedern. Das unbelastete Messpaket wird mit dem gespeicherten Kandidaten verglichen. Als einzige Änderung kommt zur Wirkung λ(t₁₀−t₇) mit |λ| ≤ 10⁻⁵ hinzu. Der Zusatz zum Gradienten ist an 10 gleich λ, an 7 gleich −λ und sonst null. Die Eingriffe liegen beide strikt in der Zukunft von 16, 18 und 19. Die Summe der beiden Lasten ist null.

In jeder Rechnung gelten dieselben fünf materiellen und präparativen Parameter und dieselben Federstärken. Die freien Werte des gesamten stationären Feldes dürfen sich neu einstellen. Betrachtet wird neben t₁₆ und w₁₆ auch der positive Anteil R₁₈ = J₁₆,₁₈/(J₁₆,₁₈ + J₁₆,₁₉) dieser beiden ausgehenden Terme. Dieser Quotient ist eine mögliche Normierung, ohne Annahme eines Wahrscheinlichkeitsgesetzes.

Beim Wechsel von −10⁻⁵ auf +10⁻⁵ fällt w₁₆ um mehr als 2,88·10⁻⁸ und t₁₆ um mehr als 2,08·10⁻¹⁵. Der signierte Eingang J₂,₁₆ steigt um mehr als 5,19·10⁻⁷, der normierte Anteil R₁₈ um mehr als 5,93·10⁻⁹. Die Zahlen stammen von zwei zulässigen Gleichgewichten desselben durchgehend eingeschlossenen Asts.

Wer für dieselben Anfangsvorgaben verlangt, dass eine isoliert veränderte spätere Last die vorher festgelegte Ausgabe an 16 unverändert lässt, erhält mit dieser Gleichgewichtsregel einen Widerspruch. Das Ergebnis betrifft einen Vergleich stationärer Randwertprobleme. Die früheren Feldwerte sind hier selbst Lösungsvariablen. Der Versuch beweist weder eine physische Nachricht in die Vergangenheit noch eine Aussage über eine Dynamik mit festgehaltener Vergangenheit.

## Einschluss über das ganze Lastintervall

Die Rechnung verwendet die freie Hesse-Matrix aus dem Modell einschliesslich der beiden diagonalen Beiträge der Federn in den Zeilen 1 und 2. Im Folgenden gelten die Maximumsnorm und die zugehörige maximale absolute Zeilensumme. Für den unbelasteten Zustand x sei F der Gradient der Wirkung und A seine Ableitung. Eine rationalisierte Näherungsinverse R von A(x) erfüllt ‖I−RA(x)‖ < 10⁻⁹⁰ und ‖R‖ < 55 000. Für u = λ/10⁻⁵ setzen wir

    e = 10⁻⁵(e₁₀−e₇),      v = −Re,
    H(z) = A(x+z)−A(x),    Q(z) = H(z)z/2,
    b = −RQ(v),            y(u) = x+uv+u²b.

Nur freie Komponenten werden verschoben. Der Gradient ist im Zustand quadratisch. Die fünf Koeffizienten von F(y(u))+ue sind F(x), A(x)v+e, A(x)b+Q(v), H(v)b und Q(b). Nach Multiplikation mit R wird die Summe ihrer Normen verwendet. Für z = (κ,κm,κma,κmb,κmc) gehen zusätzlich die Unsicherheit ε = 10⁻⁶² der festen Parameter und die Schranke Lxz = 10⁶ aus der Vorstudie ein. In diesen Koordinaten ist F bei festem Zustand affin. Der Zuschlag beträgt ‖R‖ ε (‖∂zF(x)‖ + 10⁻⁵ Lxz), da die Zustandsänderung kleiner als 10⁻⁵ ist. Einschliesslich des Zuschlags liegt die Residualschranke β unter 1,54·10⁻²⁴.

Auf dem Würfel um y(u) vom Radius ρ = 10⁻¹⁵ wird mit dem Zustandswert Lx < 640 geprüft

    α = ‖I−RA(x)‖ + ‖RH(v)‖ + ‖RH(b)‖ + ‖R‖ (Lxρ + Lxz ε) < 1,14·10⁻⁵,
    β + αρ < ρ.

Die zugehörige Fixpunktabbildung ist dort kontrahierend und selbstabbildend. Dies liefert lokale Eindeutigkeit je u und durch Stetigkeit einen zusammenhängenden Ast. Die bekannte Lösung bei u = 0 liegt in diesem Würfel. Entlang des gesamten Asts bleiben die Zeitabstände über 0,0927, alle positiven Gewichte über 2,14·10⁻⁷ und unter 1, alle Stellerbeträge unter 9,68·10⁻⁸. Die Stellergrenze folgt aus der Dreiecksungleichung für die linearen Änderungen auf v und b mit Zuschlag 2Kρ.

An beiden Endpunkten liegen neu bestimmte Würfel vom Radius 10⁻⁴⁷ im jeweiligen grösseren Würfel und erfüllen dieselbe Kontraktionsprüfung mit neuem Zentrum. Die Endintervalle der Stromwerte werden direkt aus den Zeit- und Gewichtsintervallen gebildet. Für positive a und b ist a/(a+b) monoton steigend in a und fallend in b. Die JSON-Datei speichert die nach aussen gerundeten Werte und Änderungen als ganze Vielfache von 10⁻²⁴. Der Nenner des Quotienten bezieht sich nur auf die beiden ausdrücklich betrachteten Äste.

Mit Python 3.12 und der Standardbibliothek überprüft `python3 -I -B -S gegenversuch.py` im Ordner dieser Datei die Rechnung und die bytegleiche Wiedergabe der JSON-Datei.
