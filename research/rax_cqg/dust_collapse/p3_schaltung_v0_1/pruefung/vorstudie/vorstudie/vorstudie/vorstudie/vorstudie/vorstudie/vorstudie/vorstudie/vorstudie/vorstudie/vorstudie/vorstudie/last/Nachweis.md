# Wie empfindlich ist der Unterschied der Takte?

## Versuch und Entscheidung

Wir setzen D = w₉ − w₈ und A = (t₉ − t₈) − (t₈ − t₇). Positives A bedeutet einen längeren zweiten Takt. Ein gemeinsamer Zeitnullpunkt fällt heraus. Die Einheit ist durch t₁ − t₀ = 1 gegeben. Die drei Zeitmarken sind im Modell eigene Variablen. Für die Auslese von A werden weder die Gewichte noch die Feldwerte verwendet. Dies ist eine Trennung der Eingaben. Statistische Unabhängigkeit, eine externe Uhr oder eine physikalische Interpretation als Eigenzeit folgen daraus nicht.

In jeder der 51 Geschichten aus [#543](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/543) ändern wir ausschliesslich W an Ereignis 3. Wir verfolgen den um W = 2051 eingeschlossenen stationären Zweig für W von 2050 bis 2052, einschliesslich beider Enden. Die Ordnung, die festen Randdaten und die fünf Präparations- und Materialparameter bleiben je Geschichte konstant. Alle 41 bzw. 43 freien Komponenten reagieren. Die 20 konstruierten und 31 weiteren Fälle sind keine unabhängige Stichprobe. Ein Lastpfad parametrisiert Gleichgewichte. Aus der Rechnung folgt keine kausale Entwicklung in W.

Für jeden Pfad und das ganze Intervall gilt in Modelleinheiten

    2,157 · 10⁻¹¹ < dD/dW < 4,456 · 10⁻¹¹,
    1,000 · 10⁻⁹ < dA/dW < 2,043 · 10⁻⁹,
    44,62 < (dA/dW)/(dD/dW) < 46,36.

Da D streng monoton ist, liefert der Mittelwertsatz für zwei verschiedene Lasten derselben Geschichte

    44,62 |ΔD| < |ΔA| < 46,36 |ΔD|,    sign(ΔD) = sign(ΔA).

Insbesondere gibt es auf diesen Pfaden keine positive Mindeständerung von D, bevor A überhaupt reagiert. Die Rechnung beweist eine gemeinsame Abhängigkeit von W. Ein eigenständiger Eingriff in D oder ein kausaler Einfluss der Gewichte auf die Zeiten ist damit nicht gezeigt.

Bei W = 2051 stimmt das Vorzeichen von A nur in 29 Fällen mit dem von D überein. In den anderen 22 Fällen ist A positiv und D negativ. Bei genau 20 Geschichten läuft D innerhalb des geprüften Lastintervalls einmal durch null. A bleibt auf jedem der 51 Pfade von null getrennt. Die Lage des Gleichstands ist daher eine zusätzliche, von der Präparation abhängige Information.

## Rationale Einschliessung

Das Modell ist in vorstudie/basis/old/Nachweis.md definiert. Die Gradienten F werden aus vorstudie/basis/old/modell.py mit den in vorstudie/basis/cells.py eingeführten Koordinaten z = (κ,H,Ha,Hb,Hc), H = κm, berechnet. Der Index x steht für die freien Komponenten. Der bekannte Grundpunkt hat Fehlerradius 10⁻⁷⁰ bei festem Material und festen Quellen in 35 Fällen. In den vier F- und zwölf T/U/V-Fällen betragen der Radius der Zustände und der Radius ε der transformierten Parameter je 10⁻³⁸. Für die 35 festen Fälle ist ε = 0. In den Einschliessungen wird der gleiche tatsächliche Parametersatz für jede Last verwendet.

Wir verwenden die Maximumsnorm und die maximale absolute Zeilensumme. Sei x₀ das gespeicherte Zentrum, M₀ = Fₓ(x₀,z₀,2051), R eine dezimal vorgeschlagene Inverse, e der Einheitsvektor der Zeile t₃. Die Defektschranke ‖I−RM₀‖ < 10⁻⁸⁰ wird mit rationalen Zahlen geprüft. Für u = W − 2051, |u| ≤ 1 wählen wir

    v = −Re,   ΔM(y) = Fₓ(x₀+y,z₀,2051) − M₀,
    b = −R ΔM(v)v / 2,   y(u) = x₀ + uv + u²b.

Im Zustand ist F höchstens quadratisch und die Last additiv. Die fünf Koeffizienten des Residuums entlang y für z₀ sind

    g₀ = F(x₀,z₀,2051),
    g₁ = M₀v + e,
    g₂ = M₀b + ΔM(v)v/2,
    g₃ = ΔM(v)b,
    g₄ = ΔM(b)b/2.

Die Koeffizientenentwicklung wird an beiden Enden mit der direkten Auswertung verglichen. Im Zustand gilt Lₓ < 640 wie in #541. Der gemischte Anteil Lₓ𝓏 kann durch 10⁶ beschränkt werden. Je Feldstufe haben die Differenz-, Zeit- und Gewichtsterme lineare Formen mit Einsnormen bis 2, 3 und 256. Für die vier Stufen genügt 640 + 2 · 4 · (2² + 3² + 256²) < 10⁶. Die drei Quellen erscheinen in den transformierten Koordinaten linear.

Mit ρ = 1,1 · 10⁻¹⁷, a = ‖v‖ + ‖b‖ + ρ, B₀ = F𝓏 am Ausgangszentrum und rᵢ = ‖Rgᵢ‖ verwenden wir

    β = Σ rᵢ + ‖R‖ ε (‖B₀‖ + Lₓ𝓏 a),
    h = ‖R‖ (Lₓρ + Lₓ𝓏 ε),
    c = ‖I−RM₀‖ + ‖RΔM(v)‖ + ‖RΔM(b)‖ + h.

Geprüft werden a < 0,01, β < 9,171 · 10⁻¹⁸, c < 0,000323 und β + cρ < ρ. Damit kontrahiert x ↦ x − RF(x,z,W) für jedes u auf dem geschlossenen Würfel vom Radius ρ um y(u). R ist invertierbar. In jedem dieser Würfel liegt genau eine Lösung, im Inneren und mit invertierbarem Fₓ. Am Ausgangspunkt ist sie die bereits eingeschlossene Lösung. Die strikten Schranken und lokale implizite Fortsetzung verbinden diese Lösungen zu einem glatten Zweig. Andere Zweige ausserhalb der Würfel werden nicht ausgeschlossen.

Die Zeitordnung und die positiven Gewichte werden komponentenweise mit |v| + |b| + ρ geprüft. Über alle Pfade ist der kleinste kausale Zeitabstand grösser als 0,09279 und jedes positive Gewicht grösser als 9,287 · 10⁻⁸ und kleiner als eins. Jede der vier Stellkräfte bleibt im Betrag unter 6,822 · 10⁻⁸. Hierzu werden die Beträge der konstanten, linearen und quadratischen Teile der Kräfte addiert, einschliesslich höchstens 2Kρ für die Unsicherheit.

## Ableitungen, Vorzeichen und Nullstelle

Die Ableitung des tatsächlichen Zustands erfüllt Fₓ x′ + e = 0. Dagegen ist R(Fₓ(y,z₀,W)y′ + e) die Ableitung des oben angegebenen Residualpolynoms nach Multiplikation mit R. Am tatsächlichen Zustand und bei den tatsächlichen Parametern kommt höchstens h‖y′‖ hinzu. Aus ‖I − RFₓ‖ ≤ c folgt

    ‖x′ − y′‖ ≤ η = [Σ i rᵢ + h(‖v‖ + 2‖b‖)] / (1−c).

Das Maximum der 51 berechneten Schranken liegt unter 1,122 · 10⁻¹⁵. D und A sind lineare Funktionale mit Einsnormen 2 und 4. Daher betragen die Radien um D(v) und A(v) höchstens 2|D(b)| + 2η und 2|A(b)| + 4η. Beide unteren Grenzen sind positiv. Der Quotient wird durch Division dieser positiven Intervalle nach aussen eingeschlossen. In antwort.json sind die Grenzen pro Pfad angegeben.

Für den Abstand W₀ − 2051 eines möglichen Gleichstands gilt nach dem Mittelwertsatz das Intervall −D(2051)/[D′ₘᵢₙ,D′ₘₐₓ]. Die Unsicherheit des Ausgangszustands geht in den Zähler ein. Für die 20 Fälle aus N, F, T, U und V liegt das Intervall strikt innerhalb von (−1,1), und die Randzeichen sind entgegengesetzt. Bei den 31 übrigen liegt das Intervall ganz ausserhalb. Die untere und obere Grenze für |A(2051)−A(W₀)| folgen aus den individuellen Quotientenschranken mal |D(2051)|. So lassen sich selbst sehr kleine Abstände absichern, ohne zwei fast gleiche Näherungswerte voneinander abzuziehen.

## Welche Auflösung wäre nötig?

Angenommen, jede der drei Zeitmarken kann unabhängig um bis zu ε nach oben oder unten abweichen. Dann kann der Fehler in A jeden Wert von −4ε bis +4ε annehmen. Bei zwei Ablesungen sind die beiden möglichen Anzeigenbereiche von A genau dann disjunkt, wenn |ΔA| > 8ε. Diese Aussage verwendet das vollständige Intervallmodell für Fehler. Eine feste Rundung auf einem bekannten Raster kann im Einzelfall auch kleinere Unterschiede trennen.

- Bei |ΔD| > 8ε/44,62 sind die Bereiche auf demselben Pfad sicher getrennt.
- Bei |ΔD| ≤ 8ε/46,36 können sich die Bereiche überlappen. Bei frei wählbaren Fehlern im genannten Intervall gibt es dann eine gemeinsame Anzeige.
- Dazwischen kommt es auf den einzelnen Pfad an. Ein aus zwei konkreten Messungen gebildetes Differenzintervall hat die Halbbreite 8ε. Soll dieses Intervall für **jede** mögliche Störung null ausschliessen, genügt |ΔD| > 16ε/44,62.

Bei ε = 5 · 10⁻¹⁸, der halben Schrittweite bei 17 Nachkommastellen, genügt damit |ΔD| > 8,965 · 10⁻¹⁹ für getrennte Bereiche. Bis 8,628 · 10⁻¹⁹ ist Überlappung möglich. Dies gilt für Änderungen bei fester Präparation. Um daraus eine absolute Grenze für |D| zu erhalten, muss ein unabhängig bekannter Gleichstand derselben Geschichte als Referenz verfügbar sein. Die 20 im Modell bestimmten Gleichstände sind rechnerische Vergleichswerte. Die Rechnung liefert keine unabhängige physische Eichung dieser Punkte.

## Kontrollen zwischen verschiedenen Geschichten

Für jedes der zehn Paare aus #543 werden die Änderungen zwischen den beiden Mitgliedern bei W = 2051 ermittelt. In den Gruppen N und F hat ΔA dasselbe Vorzeichen wie ΔD. In den Gruppen T, U und V haben sie entgegengesetzte Vorzeichen. Das widerspricht der Lastrechnung nicht, da die Parameter beim Wechsel der Geschichte variieren. Die Datei antwort.json nennt ausserdem alle Stellenzahlen von 1 bis 25, bei denen der Kontrast aus den drei einzeln gerundeten Zeitmarken verschieden ist. Die Abstände zu Rundungsgrenzen werden geprüft.

Die zwei zusätzlichen C-Paare unter gegenprobe beweisen sogar ΔA = 0 bei ΔD ≠ 0, gleicher Ordnung und gleichen Materialkonstanten. Die drei Quellen variieren. Diese Fälle sind gesondert konstruiert und in den 51 Lastpfaden nicht enthalten.

## Nachrechnung

    python3 -I -B -S last/antwort.py --jobs 4

Die angegebenen Intervallgrenzen in antwort.json sind nach aussen gerundet. Das Feld correction ist der gerundete Zusatz zu A aus der Gleichung in rekonstruktion/Nachweis.md. Es dient dem Abgleich und enthält die Gewichte. Die Uhrenauswertung selbst liest diesen Wert nicht.
