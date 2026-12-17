# Was zeigt die Uhr an Ereignis 3 bei freier Umgebung?

X6 · CST-DUST · 17. Dezember 2026 · Stationäres Modell nach #542

## 1. Versuch und Abgrenzung

Die Zeit t₃ ist die Koordinate des veröffentlichten stationären Modells. Der Anfang ist festgelegt durch t₀ = 0, t₁ = 1, t₂ = 2 + 32/K und K = 2²¹. Wir vergleichen neu eingestellte Gleichgewichte. Der Parameter eines Lastpfads ist keine Entwicklungszeit. Die Rechnung sagt nichts über eine Relaxationsdauer, eine dynamische Stabilität oder die Realisierbarkeit einer rückwärts gerichteten Nachricht aus.

Wir behalten die 41 bzw. 43 freien Komponenten von N25 und N26, die Wirkung S, die Stellgrenze 10⁻⁷, die festen Anfangs- und Randdaten sowie die fünf Material- und Präparationsparameter je Geschichte bei. Die Definitionen stehen in basis/old/Nachweis.md und basis/old/modell.py. Für eine Last L an 4 wird der Wirkung der Term +L t₄ hinzugefügt. Bei W = 2042 und d = 1/128 werden getrennt zwei Pfade geprüft.

- Referenz mit W = 2042 + u d, L = 0.
- Messung mit W = 2042, L = u d.

Dabei durchläuft u das ganze Intervall von −1 bis 1. In beiden Fällen bleiben auch t₃, t₄ und w₄ frei. Das Vorzeichen der Kraft bezeichnet den Zusatz zum Gradienten der Wirkung. Die Last in der zweiten Zeile ist eine neue, ausdrücklich gewählte Sonde. Der ursprüngliche Versuch mit vorgegebener Zeitänderung an 4 wird gesondert geprüft.

Die 39 Geschichten von #542 umfassen 31 Archivfälle und acht konstruierte Fälle der Gruppen N und F. Dazu kommen zwölf neue Fälle T, U und V, die gezielt auf kleine Zielkontraste ausgelegt sind. In N, F, T, U und V gibt es je ein Paar für jede Ordnung. Die vier Fälle V dienen einer abschliessenden Gegenprobe zur feinsten geprüften Meldung. Alle Angaben gelten in Modelleinheiten. Ziel ist das Vorzeichen von D = w₉ − w₈ bei W = 2051. Für D > 0 ist w₉ grösser, für D < 0 ist w₈ grösser.

## 2. Warum die starre Eichung verloren geht

Bleibt allein t₃ beweglich, gilt mit Λ = −∂ₜ₃F₃ > 2·10⁶ und F = ∂ₓS

    δt₃ = (w₄ δt₄ + δW) / Λ.

Bei den getrennten Eingriffen ±h an t₄ und ±d an W ergibt der Quotient der Zeitdifferenzen, multipliziert mit d/h, genau w₄. Die Ausgangsrechnung für h = 1/16 kontrolliert t3/path.py. Der Nenner ist die Reaktion bei unveränderten Nachbarn.

Sobald w₄ frei ist, gilt auch seine Gleichgewichtsbedingung. Schreibe a₀ = t₂, x = t₃, B(x) = 16−9a₀+x. Die Zeilen 4, 5 und 6 erzwingen

    t₄ = t₅ = t₆ = f(x) = (35−9a₀²+x²)/(2B(x)),
    f′(x) = −(f(x)−x)/B(x).

Für jede zulässige Lösung bei |W−2048| ≤ 7 und unveränderter Zeitgleichung an 3 ist 3,869227 < t₄ < 3,869375. Damit ist der vorgeschriebene Hub 1/16 unmöglich. Bei unverändert festgehaltenem t₄ wäre auch die Variation von t₃ unter der Referenzlast null. Die globalen, rein algebraischen Schranken stehen in t3hold/Nachweis.md. Sie benötigen keine Hypothese über die 66 Suchbereiche.

## 3. Freie Antwort und exakte Rückführung

Sei A die Hesse-Matrix der Wirkung in den freien Variablen. Auf einem regulären Zweig gilt für die zugehörigen Einheitsvektoren e₃ und e₄

    ∂W x = −A⁻¹e₃,       ∂L x = −A⁻¹e₄.

Die Symmetrie liefert ∂L t₃ = ∂W t₄. Folglich ist für ∂W t₃ ≠ 0

    (∂L t₃)/(∂W t₃) = f′(t₃).

Die Ableitung ist negativ. Sie ist durch t₃ und das feste t₂ bestimmt. Sie kann über den Hintergrund von der konkreten Geschichte abhängen. Die Gleichung identifiziert weder w₄ noch eine neue unabhängige lokale Materialantwort.

Auch endliche Lasten lassen sich im Modell zurückführen. Für eine Lösung mit L wird allein w₄ um L/B erhöht und W durch W′ = W + L f′(t₃) ersetzt. Der ursprüngliche Gradient ohne L ändert sich dann an 4 um B·L/B = L und an 3 um W′−W+(t₄−t₃)L/B = 0. Alle anderen Zeilen bleiben gleich. Das ergibt eine unbelastete Lösung bei W′. Die Umkehrung verringert w₄ um L/B.

Für die hier geprüften Äste existiert diese Zuordnung über den gesamten Lastbereich. Die W-Zweige erfüllen |dt₃/dW| < 4·10⁻⁶, 0,00681 < w₄ < 0,126 sowie B > 1,16. Auf der geometrischen Kurve ist |f″| = |1−2f′|/B < 2. Der Ausdruck

    W′ ↦ 2042 + L f′(t₃(W′))

bildet [2042−d,2042+d] kontraktiv in sich ab. Die Änderung von w₄ hat Betrag unter 0,00674. Die übrigen Nebenbedingungen bleiben unverändert. Der so erhaltene stetige Ast stimmt bei L = 0 mit dem direkt eingeschlossenen Ast überein. Die Menge der Übereinstimmungspunkte ist abgeschlossen und dank lokaler Invertierbarkeit auch relativ offen. Damit stimmen beide auf dem ganzen Lastintervall überein.

Eine weitere Gegenprobe belastet 4 und 5 gegensinnig. Es genügt, w₄ um L/B zu verringern und w₅ um L/B zu erhöhen. Ihre Beiträge an 3 kompensieren sich für t₄ = t₅ exakt. Sämtliche Zeiten bleiben gleich und die Gewichte zulässig. Die geänderten äusseren Lasten sind dabei bekannt. Es handelt sich um eine Kontrolle des Antwortmechanismus.

## 4. Einschluss des ganzen Pfads

Alle Zahlen für die Einschlussprüfungen werden als Brüche verwendet. Dezimalarithmetik liefert Vorschläge. Die Norm ist die Maximumsnorm oder die zugehörige maximale absolute Zeilensumme. Für die 35 festen Parametersätze ist der Parameterfehler ε gleich null. Für die vier F- und zwölf T/U/V-Geschichten ist ε = 10⁻³⁸ in z = (κ,H,Ha,Hb,Hc), H = κm, aus den gemeinsamen Einschlüssen. Der Radius der Ausgangszustände beträgt 10⁻⁷⁰ bzw. 10⁻³⁸. Wir halten beim Lastwechsel denselben realen Parametersatz fest.

Sei x₀ das Ausgangszentrum, A₀ die Jacobi-Matrix des Gradienten dort und R eine numerisch vorgeschlagene Inverse. Für j = 3 bzw. 4 setzen wir

    v = −d R eⱼ,    b = −R Q(v),    y(u) = x₀ + uv + u²b.

Q ist der homogene quadratische Rest der Zustandsentwicklung. Mit ΔA(v) = A(x₀+v)−A₀ gilt 2Q(v) = ΔA(v)v. Die fünf Residualkoeffizienten entlang y(u) sind

    F₀, A₀v + d eⱼ, A₀b + Q(v), ΔA(v)b, Q(b).

Die Summe der Normen nach Multiplikation mit R begrenzt den Rest gleichmässig. Für die Parameterunsicherheit kommt ‖R‖ ε (‖∂zF₀‖ + 0,01 Lxz) hinzu. Die Zustandsänderung ist kleiner als 0,01. Die in #542 hergeleiteten Schranken Lx < 640 und Lxz = 10⁶ gelten unverändert, weil die Zusatzlasten konstant in den Gleichungen sind. Mit ρ = 10⁻¹⁵ gilt für die Kontraktion

    c = ‖I−RA₀‖ + ‖RΔA(v)‖ + ‖RΔA(b)‖ + ‖R‖(Lxρ + Lxz ε).

Das Programm prüft c < 0,01 und β + cρ < ρ, wobei β den beschriebenen Rest einschliesst. Damit liegt für jeden Lastwert genau eine Lösung im mitbewegten Würfel vom Radius ρ. Die Eindeutigkeit gilt innerhalb dieses Würfels. Die bekannten Ausgangslösungen liegen bei u = 0 darin. Durch Stetigkeit und die strikten Schranken bilden die Lösungen einen regulären Zweig. Für das Vorzeichen folgt aus A⁻¹e₃ = (RA)⁻¹R e₃ die Schranke c‖R e₃‖/(1−c) für die Abweichung von R e₃. Die W-Antwort an 3 ist positiv und die L-Antwort negativ.

Die Ordnung und die Gewichte werden mit |v|+|b|+ρ geprüft. Für die Kräfte gilt eine Schranke aus dem Ausgangswert, den Beträgen der linearen Kraftfunktionale auf v und b sowie 2Kρ. Entlang aller 102 Pfade liegen die kausalen Zeitabstände über 0,0927 und die positiven Gewichte über 9,28·10⁻⁸. Der Betrag jeder Stellkraft bleibt unter 9,18·10⁻⁸.

## 5. Vier Endablesungen je Geschichte

An den Enden wird ein neues Zentrum bestimmt. Der Würfel vom Radius η = 10⁻²⁴ liegt im bewiesenen Pfadwürfel und ist unter der gleichen Fixpunktabbildung invariant. Für die Zeit an 3 ergibt eine neue angenäherte Inverse Rᵧ mit erster Zeile r die schärfere Schranke

    |Fehler| ≤ |r Fᵧ| + ‖I−Rᵧ Aᵧ‖ η + ‖r ∂zFᵧ‖ ε
              + ‖r‖₁ (Lx η² + Lxz ε η) < 10⁻⁴⁴.

Die Ablesungen in t3/antwort.json sind die Zentren. Diese Fehlerschranke ist rein rechnerisch. Der endliche Quotient verwendet die Differenzen zwischen positiver und negativer Last in jedem Versuch. Seine Abweichung von f′ am jeweiligen Ausgangspunkt bleibt unter 5·10⁻¹⁷. Das folgt aus der rationalen Kontrolle des Quotienten einschliesslich beider Zeitfehler und der Unsicherheit des Ausgangspunktes. Die beiden Lastamplituden sind gleich. Die Sekante ist nicht als exakt gleiche Ableitung vorausgesetzt.

t3/clocks.py prüft bei jedem Paar für alle vier Endablesungen den Abstand zu den Rundungsgrenzen von einer bis 34 Nachkommastellen. Der grösste Zeitabstand m eines Paars bestimmt eine notwendige Auflösung bei beschränkten unabhängigen additiven Fehlern. Für einen pro Ablesung zulässigen Absolutfehler ab m/2 können sich die beiden vierdimensionalen Fehlerbereiche schneiden. Unterhalb m/2 sind sie disjunkt. Das betrifft die Unterscheidung zweier bereits bekannter Kandidaten. Es begründet keine allgemeine Vorhersage. Eine gemeinsame unbekannte Zeitverschiebung fällt aus Differenzen heraus, kann aber einzelne absolute Zeitablesungen unbrauchbar machen.

Die ersten unterschiedlichen Rundungen der vier Endablesungen treten bei N und F mit 15, bei T mit 32 und bei U mit 34 Nachkommastellen auf, jeweils für beide Ordnungen. In den abschliessenden V-Paaren stimmen alle vier Endablesungen auf jedem der 34 einzeln geprüften Raster innerhalb des Paars überein. Die maximalen ungerundeten Abstände liegen bei rund 3,808·10⁻³⁸ und 5,523·10⁻³⁸. Die aktiven Endwerte sind also verschieden. Die beiden Zeiten ohne Zusatzlast bei W = 2042 und 2054 sind dagegen innerhalb jedes dieser Paare exakt gleich. Der Zusatzbeweis in t3pair/Nachweis.md trennt die beiden Aussagen.

## 6. Eine Zeitablesung als Zusatz zu den Kräften

Wir untersuchen getrennt von den neuen Lastpfaden einen passiven Messversuch. Bei W⁻ = 2042 und W⁺ = 2054 werden je P₁₅, P₁₇, P₂₀ und P₂₂ abgelesen. Dazu kommt je nach Stufe die absolute Zeit t₃⁻. Die gemeinsame Zeitskala samt Nullpunkt gilt als bekannt. Alle Rundungszellen sind geschlossene Intervalle mit einem halben Rasterschritt in beide Richtungen. Zusätzliche Störungen sind nicht eingerechnet. Bei der Erzeugung aus den Referenzlösungen werden die Fehler der Zentren berücksichtigt. Keine benutzte Anzeige liegt auf einer Rundungsgrenze.

Als Vorwissen dient exakt die Vereinigung G der 66 Quader aus basis/Nachweis.md, Abschnitte 3 und 4. Die Zentren wurden im Vorversuch unter Verwendung von Gewichtsdaten gewählt. Die aktuelle Auswertung erhält keine neue Ablesung von w₄. Sie ist damit bedingt auf dieses Vorwissen. In den freien Zustandskomponenten von x⁻, x⁺−x⁻ und x bei 2051 minus x⁻ gelten Radien von 10⁻⁵. Für κ gilt 0,1 und für H, Ha, Hb, Hc je 2. Die Materialgrenzen 50 < κ < 160 und 2 < m < 6 schliessen 16 Quader vollständig aus. Die Quader können überlappen, beide Ordnungen werden durchsucht. Kein Schluss auf die Abdeckung aller möglichen Geschichten ist zulässig.

Das quadratische System für die drei Zustände wird unverändert aus basis/cells.py übernommen. Die fünf linearen Beobachtungszeilen lesen P₁₅⁻, P₁₇⁻, P₂₂⁻, P₂₂⁺ und t₃⁻. Beim Vergleich ohne Zeitmessung ist die fünfte Zeile P₁₇⁺. Die vier Kontrollzeilen sind P₂₀⁻, P₁₅⁺, P₁₇⁺ und P₂₀⁺. Eine Kontrollzeile kann daher redundant sein. Ihre erneute Kontrolle liefert keine zusätzliche Messinformation. Die fünfte Zeile ist in beiden Fällen linear, daher bleibt der quadratische Rest unverändert.

Um das Zentrum eines Quaders schreiben wir mit A als Jacobi-Matrix und B als Koeffizienten des Restterms

    g + A v + Σ Bᵢⱼ vᵢ vⱼ = E(δ + e).

E setzt die fünf Beobachtungskomponenten ans Ende. Die fünf entsprechenden Einträge in g sind null. δ bezeichnet die Abweichung der gemeldeten Mittelpunkte von den ungerundeten Zentrumswerten, e den Rundungsfehler mit |e| ≤ b. Mit der angenäherten Inversen R und den Radien t gilt für jede Koordinatenzeile, jede Kontrollzeile und die Zielzeile ℓ

    |ℓv − ℓREδ| ≤ |ℓRE| b + 10⁻³⁴ + Σ |ℓRBᵢⱼ| tᵢ tⱼ.

Der Zuschlag deckt die geprüften Grenzen ‖I−RA‖ < 10⁻⁵⁰, |ℓRg| < 10⁻⁴⁰, ‖ℓ‖₁ < 10⁷ und ‖v‖∞ ≤ 2. Die Werte werden mit ganzen Zahlen nach aussen gerundet. Für die absoluten quadratischen Koeffizienten wird das Raster 10⁻²⁶ benutzt, für die Grenzen 10⁻³⁴. Bei disjunkten Intervallen kann ein Quader ausgeschlossen werden. Sonst darf jeder Radius auf die maximal verbleibende absolute Abweichung verkleinert werden.

Für jede Stufe wird allein aus ihrer eigenen Meldung eine gröbere Hülle berechnet. Die fünf Werte werden dafür auf 13 Nachkommastellen bei Kräften und 16 bei der Zeit gerundet. Ein voller Schritt in beide Richtungen überdeckt jeweils die Eingabezelle, was das Programm prüft. Nach bis zu zehn Schritten folgen bis zu elf mit der eigentlichen Zelle und den Kontrollen. Die Zwischenspeicherung setzt identische grobe Hüllen im selben Quader mit denselben Zeilen voraus. Es gibt keine Verengung durch Daten aus einer feineren Stufe. Identische Meldungen jeder Stufe müssen identische Endintervalle ergeben.

Die Hülle der verbleibenden D-Intervalle liefert nur dann ein Vorzeichen, wenn sie null ausschliesst. Enthält sie null, kann das an der Breite der Schranke oder an wirklich verschiedenen Lösungen liegen. Die Referenzziele werden erst zum Kontrollieren der Hüllen und der Entscheidungen benutzt. Die unabhängige Existenzprüfung der V-Paare beweist die Mehrdeutigkeit der betreffenden Meldungen auch bei bekannter Ordnung und bei exakten zusätzlichen Werten für t₃⁺, t₃⁻, P₂₂⁺ und P₂₂⁻. Die vier aktiven Zeitablesungen mit bis zu 34 Nachkommastellen heben sie ebenfalls nicht auf.

## 7. Auflösung und Reichweite

In der Tabelle stehen Nachkommastellen. Die jeweils fünf übrigen Kraftwerte erhalten 13 Stellen. Die erste Ergebniszahl zählt die 39 bisherigen Fälle, die zweite die zwölf zusätzlichen Grenzfälle. Die Messstufen sind alternative Versuche. Sie werden nicht zu einer gemeinsamen Beobachtung kombiniert.

| Stufe | t₃⁻ | P₁₅⁻ | P₂₂⁻ und P₂₂⁺ | Bisherige entschieden | Neue entschieden |
|---|---|---|---|---|---|
| p | entfällt | 16 | 14 | 19 | 0 |
| q | entfällt | 17 | 14 | 19 | 0 |
| a | 16 | 13 | 13 | 35 | 0 |
| b | 16 | 16 | 13 | 35 | 0 |
| c | 16 | 16 | 14 | 36 | 0 |
| d | 17 | 17 | 14 | 39 | 0 |

In d betreffen 19 Entscheidungen w₉ > w₈ und 20 Entscheidungen w₈ > w₉. Der geringste Abstand eines entschiedenen Intervalls zur Null liegt über 2,311·10⁻¹². Bei 51 Geschichten gibt es auf Stufe d insgesamt 49 verschiedene Meldungen. Für T und U fallen die Meldungen der beiden Partner dabei verschieden aus. Für V fallen sie innerhalb jedes Paars zusammen. Der Unterschied der beiden exakten P₁₅⁻-Werte beträgt bei V nur 8·10⁻¹⁸, bei U dagegen 3·10⁻¹⁴. Das illustriert, warum die Aussage einer offenen Intervallprüfung von der eines expliziten Gegenpaars zu trennen ist.

Die Vergleiche p/c und q/d halten die Kraftauflösungen gleich. Mit der Zeitmessung wächst die Zahl zertifizierter Entscheidungen im verwendeten Verfahren. Mit der fünften Zeile wechselt aber auch die numerische Inverse. Die Vergleichszahlen beweisen weder die Notwendigkeit der Uhr noch die bestmögliche Auflösung. Die Stufen wurden anhand bereits bekannter Fälle untersucht. Es handelt sich um eine interne Rechenkontrolle, ohne verblindete Prognose, reale Zeitmessung oder statistische Extrapolation.

Als Anschlussfrage bietet sich die Grösse der verbleibenden Unsicherheit für D an. Für eine Entscheidung mit vorgegebener Toleranz τ darf nur oberhalb von +τ oder unterhalb von −τ eine eindeutige Reihenfolge ausgegeben werden. Liegt das ganze Intervall in [−τ,τ], genügt ein Gleichstand im Rahmen der Toleranz. Bei einer Überlappung der Grenzen bleibt das Ergebnis offen. τ muss unabhängig vom Ergebnis physikalisch begründet sein. Es wird hier kein neuer Schwellenwert festgesetzt.
