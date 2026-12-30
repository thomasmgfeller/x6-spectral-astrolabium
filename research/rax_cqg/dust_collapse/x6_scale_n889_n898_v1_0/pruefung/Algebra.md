# N890–N891 · Differenz zweier bewegter Ausgänge

[Prüfplan](Pruefplan.md) · [Ausgangspunkt N881](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ede11a0331ef4ed4cf12a2391cbaf8dbcd655aae/research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/pruefung/Algebra.md) · [Frühere Fehlerprobe](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ede11a0331ef4ed4cf12a2391cbaf8dbcd655aae/research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/pruefung/Fehler.md)

## N890 · Was die Differenz unterdrückt

Der Signalarm S und der Vergleichsarm + stehen an jedem der beiden Abgriffe W und Y nebeneinander. Für eine der beiden Lagen q definiere die Änderung Δq(t) = q(t) − q(0) mit dem jeweiligen wirklichen Startwert. Die ideale Anzeige ist

    D_q(t) = Δq_S(t) − Δq_+(t).

Eine gemeinsame additive Störung der beiden Änderungen fällt exakt heraus. Eine gemeinsame zeitliche Verschiebung ersetzt t durch den verschobenen Wert in D und ist durch den Fensternachweis gedeckt, solange beide Messungen gleichzeitig im Fenster liegen. Diese beiden Beobachtungen begründen noch keine Unterdrückung von Fehlern der Mechanik.

Sei X der vollständige lokale Zustand einer Ausgangsgruppe mit Bewegungsgleichung X′ = f(X,z). Gleiche Anfangsdaten, gleicher Eingang z über den ganzen Zeitraum und dasselbe Feld einschliesslich aller Lasten genügen durch Eindeutigkeit für D = 0. Das gilt auch bei einem gemeinsamen Startfehler, wenn er diese drei Gleichheiten erhält. Für unterschiedliche Anfangsdaten oder Eingänge folgt mit ΔX = X_S − X_+ und Δz = z_S − z_+

    ΔX′ = A(t) ΔX + B(t) Δz.

A und B sind die Integrale von ∂_X f und ∂_z f über das gerade Verbindungssegment zwischen beiden Argumenten, mit Parameter von 0 bis 1. Diese Identität ist exakt. Eine gleiche Störung kann A und B verändern, auch wenn sie in den Differenzen wegfällt. Insbesondere folgt bei vorhandenem Nutzsignal aus Gleichtakt allein keine Aussage über dessen Mindesthöhe.

### Lokale Leseregel und notwendiger Abstand

Der Vergleich findet am jeweiligen Ausgang statt. Der Leser braucht zwei lokale Änderungen und deren Vorzeichen nach Subtraktion. Er liest weder den Unterbau noch einen Zeitstempel. Bei getrennten Abgriffen ist seine Anzeige

    L_q = D_q(t) − ∫[t,t+δ] q′_+(s) ds + e_S − e_+ − b_S + b_+ + r.

e steht für Anzeigefehler, b für den Fehler des gespeicherten Anfangswerts und r für den Fehler der Subtraktion. Die Vorzeichen von b gelten für Speicherung des Startwerts als zu subtrahierende Grösse. Liegen Fehler schon auf der gemessenen Änderung, entfällt damit kein gesondert angesetzter Speicherfehler. Die vollständige Zeitabhängigkeit des zweiten Abgriffs steht im Integral. Eine Schranke ist 3·10⁻⁷ mal der grösste Betrag der Geschwindigkeit des Plusarms im Fenster. Sie betrifft dessen absolute Bewegung, auch wenn D selbst klein ist.

Bezeichne mit g die Differenz einschliesslich des Zeitintegrals und mit E die Summe der unabhängigen zweiseitigen Fehlergrenzen ohne Zeitversatz. Für die Schwelle θ = 2·10⁻⁷ lauten die notwendigen und hinreichenden Bedingungen für **alle** diese Lesefehler bei fester Bewegung und festen Abgriffzeiten

    Null                    |g| + E ≤ θ
    Sollzeichen σ = ±1      σ g − E > θ.

Denn das Intervall [g−E,g+E] ist unter den unabhängigen Fehlern vollständig erreichbar. Auf den weiteren Stufen der Prüfung müssen die Bedingungen für alle zulässigen Starts und Versätze gelten. Ein gemeinsamer konstanter Fehler in beiden Anzeigen oder beiden Speichern würde sich aufheben. Eine solche Korrelation ist keine Voraussetzung des Prüfplans.

Im Hauptversuch beträgt E = 2·10⁻⁷ + 2·10⁻⁸ + 10⁻⁸ = 2,3·10⁻⁷. Schon bei exakt gleichen Bahnen und δ = 0 können daher die entgegengesetzten Fehler der beiden Anzeigen von je 10⁻⁷ und ein Rechenfehler von 10⁻⁸ bei fehlerfreien Speichern die Anzeige +2,1·10⁻⁷ erzeugen. Damit scheitert die vorgeschriebene Neutralität dieses Lesers in der unabhängigen Fehlerklasse. Bei einem direkten Differenzsensor mit nur einem Anzeigefehler und weiterhin zwei Startspeichern beträgt E dagegen 1,3·10⁻⁷. Selbst bei sämtlichen Lesefehlern null bleibt die mechanische Störung aus N885 zu prüfen. Die Sensoren beeinflussen in dieser Untersuchung die Bewegung nicht. Ein belasteter Messmechanismus ist eine zusätzliche offene Frage.

## N891 · Zwei Gegenkräfte ersetzen die Stütze

Der Signalarm übernimmt den vollständigen 216-Orte-Aufbau mit der N883-Dynamik. Die Vergleichseinheit erhält einen freien Eingangskörper und **zwei** identische Ausgangsgruppen + und −. Die zweite Gruppe ist der Reaktionspartner der ersten. Nur + wird ausgelesen. Beide Gruppen sind mechanische Zusatzeinrichtungen ausserhalb des Graphen. Es werden weder weitere graphische Stammorte noch eine zweite Repräsentation der drei Kontakte benötigt. Die Orientierung der beiden Achsen ist entgegengesetzt. Relativ zu T sind die Eingänge

    z_S = Z − T,       z_+ = 0,50 + d,       z_− = 0,50 − d.

d ist die Verschiebung des einzigen Eingangskörpers der Masse 1000. Die beiden z der Vergleichseinheit sind Ansichten derselben Koordinate. Der Wert 0,50 ist eine Wahl des lokalen Ursprungs. Er übt keine Kraft aus. Alle folgenden Abstände werden innerhalb der jeweiligen Gruppe gebildet.

### Vollständige lokale Mechanik ohne Gleichsetzung der drei Kopien

Jede Gruppe besitzt drei erste freie Ausgänge uᵢ, die Uhr w, drei Schieber sⱼ mit Masse 1000, drei freie Ausgänge rᵢ und die Uhr y. Für uᵢ, w, rᵢ und y gilt Masse eins. Die drei Schieber der ersten Eingangsspalte vᵢ des Signalarms wirken auf dessen Unterbau und Z zurück. Hinter einem gegebenen z treten sie nicht in die Gleichungen der Ausgangsgruppe ein. Die Vergleichseinheit braucht diese vᵢ deshalb nicht. Ihre Eingangslast wird durch den gemeinsamen Körper und die Gegenkräfte der zwei Gruppen erzeugt.

Setze A = 137/2, und summiere i und j jeweils von 1 bis 3. Der Gruppenindex S, + oder − ist unterdrückt.

    m_W = A + Σᵢ(w−uᵢ)² − 8(w−z)²
    mⱼ  = A + (sⱼ−w)² − 9Σᵢ(sⱼ−uᵢ)²
    m_Y = A + Σᵢ(y−rᵢ)² − 8(y−w)²
    V = (m_W² + Σⱼmⱼ² + m_Y²)/4.

Die additive Konstante des reduzierten Potentials ist weggelassen. Für die Graphspalten des Signalarms sind die Gewichte m geteilt durch 280576/531. In den Zusatzgruppen dienen die m als gleichartige mechanische Koeffizienten. Die negativen Gradienten von V ergeben mit den Wandlerkräften G

    uᵢ″      = m_W(w−uᵢ) − 9Σⱼmⱼ(sⱼ−uᵢ)
    w″       = −m_W[Σᵢ(w−uᵢ) − 8(w−z)] + Σⱼmⱼ(sⱼ−w) − 8m_Y(y−w) + G_W
    1000 sⱼ″ = −mⱼ[(sⱼ−w) − 9Σᵢ(sⱼ−uᵢ)]
    rᵢ″      = m_Y(y−rᵢ)
    y″       = −m_Y[Σᵢ(y−rᵢ) − 8(y−w)] + G_Y
    R        = −∂_z V = −8m_W(w−z).

R ist die Rückkraft am jeweiligen Eingang. Auf Z bleibt sie Teil der vollständigen Graphkraft. An der Vergleichseinheit folgt durch die Kettenregel

    1000 d″ = R_+ − R_−.

Jede Gruppe hat einen eigenen freien Gegenkörper mit Geschwindigkeit c, einen Rotor mit Trägheit eins und Drehgeschwindigkeit Ω sowie einen Wärmespeicher Q. Mit a = w′−c und b = y′−c lauten die Wandlergleichungen

    G_W = −a,      G_Y = −160 a Ω,      1000 c′ = −G_W − G_Y
    Ω′ = 160 a b,  Q′ = a².

Alle Gruppen starten nominell mit uᵢ = 0,53, w = 0,55, sⱼ = rᵢ = 0,58 und y = 0,60. Anfangs gelten d = 0, alle translatorischen Geschwindigkeiten null, Ω = 10 und Q = 0. Rotorwinkel und Wege der Gegenkörper können gleichartig bei null beginnen, ihre absoluten Werte wirken nicht zurück. Insgesamt stehen drei Rotoren mit je 50 Hilfsenergieeinheiten bereit. Die Nennpräparation ist für alle Unterbauten gleich. Keine gespeicherte Zeitkurve und keine Gebersignale aus dem Leser gehen in eine Kraft ein.

### Last, Impuls und Arbeit

Die innere Zusatzkraft auf die beiden Uhren und die Gegenmasse summiert sich zu null. Die Leistung dieser drei Kräfte ist −a² − 160abΩ. Die Gegenleistung ist (Q + Ω²/2)′. In lokaler Achsrichtung einer einzelnen Gruppe definiere

    P = Σᵢuᵢ′ + w′ + 1000Σⱼsⱼ′ + Σᵢrᵢ′ + y′ + 1000 c
    2K = Σᵢ(uᵢ′)² + (w′)² + 1000Σⱼ(sⱼ′)² + Σᵢ(rᵢ′)² + (y′)² + 1000 c²
    H = K + V + Ω²/2 + Q.

Die Abstände in V sind translationsinvariant. Folglich gilt P′ = −R. Aus dem verbleibenden Term ∂_z V z′ folgt H′ = −R z′. Für die gesamte Vergleichseinheit erhält man auch bei unsymmetrischer Bewegung

    (1000 d′ + P_+ − P_−)′ = 0
    (500 (d′)² + H_+ + H_−)′ = 0.

Am nominellen Start ist jede Einzelkraft R = −27,39248. Die resultierende Kraft am Eingang verschwindet wegen der entgegengesetzten Orientierung. Bei Abweichungen sind beide Einzellasten und die resultierende Last zu berücksichtigen. Der Körper darf sich bewegen und dabei Energie zwischen den Gruppen übertragen.

Im Signalarm halten die 198 Stammhalter die vorgegebenen Lagen fest. Ihre Kräfte sind die negativen jeweiligen inneren Reaktionen. Ihre Summe G_S überträgt Impuls bei Haltegeschwindigkeit null. Nur bei den Z-Vorgaben kommt G_Z = 2β − R_Z,innen hinzu. Im freien Versuch ist G_Z = 0. Mit allen Teilen des Unterbaus gilt für das Gesamtsystem P_gesamt′ = G_S + G_Z und H_gesamt′ = G_Z z_S′, wobei die Energie die gespeicherte Wärme umfasst. Die Vergleichseinheit erzeugt keine zusätzlichen Lasten an den Stammhaltern. Das folgt aus dem angenommenen idealen Abgriff. Hilfszeit, geteilte Anschlüsse, Wandler, mechanische Kopien und lokaler Zugang zu beiden Abgriffen sind Modellannahmen. Aus den eindimensionalen Bilanzgleichungen folgt keine räumliche Realisierung.

### Beweis der Gleichheit und Grenze der Symmetrie

Das Feld ist nach Auflösung der konstanten positiven Massen polynomial. Bei vorgegebenem z_S ist es stetig in der Zeit und lokal Lipschitz im Zustand. Eindeutigkeit gilt auf dem gemeinsamen Existenzintervall. Dessen Fortsetzung und die Lastgrenzen bis 0,010 sind gesonderte Einschlussfragen.

Die Vertauschung der beiden Vergleichsgruppen mit (d,d′) ↦ (−d,−d′) lässt ihre Gleichungen invariant. Bei d = d′ = 0 und gleichen lokalen Anfangsdaten beider Gruppen liegt die Lösung daher immer in der Fixpunktmenge der Vertauschung. Beide folgen exakt der Gleichung mit z = 0,50. Für d′(0) ≠ 0 oder unterschiedliche Gruppen gilt dieses Argument nicht. Insbesondere wird der Eingang weder aktiv auf null geregelt noch durch eine unendliche Trägheit festgehalten.

* **A.** Bei gleicher Z-Vorgabe und gleichen lokalen Starts enthalten die Ausgangsgleichungen keinen Unterbauparameter. Eindeutigkeit liefert exakt dieselben Bahnen für jeden Unterbau. Bei konstantem z_S = 0,50 stimmen S und + für identische lokale Starts ebenfalls überein. Dies gilt auch für den N885-Fehler in allen drei Gruppen gleichzeitig bei d = d′ = 0.
* **B und C.** Bei symmetrischem Nennstart der Vergleichseinheit ist ihre Plusbahn genau die bewegliche N883-Nullbahn. Der Signalarm behält die volle Rückwirkung. Damit gelten die mechanischen Nennkontraste von N883 auch hier, vor Fehlern der beiden Abgriffe.
* **Unabhängige Starts.** Tritt der N885-Fehler nur im Signalarm auf, bleibt + auf der Nennnullbahn. Deshalb ist der alte Störversuch bei konstantem Z ein zulässiger Teilversuch dieser vollständig beweglichen Konstruktion. Bereits am Start unterscheidet sich die Beschleunigung von Y um −160·10·(2·10⁻⁵) = −0,032. Die Aussage im Messfenster erfordert die vollständige Bewegung.

Der Schluss aus diesem Teilversuch gilt für die festgelegte Subtraktion mit der vorgeschriebenen Neutralzone. Er begründet keinen allgemeinen Ausschluss differentieller Mechanismen.
