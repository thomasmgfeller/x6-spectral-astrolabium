# N877 · Wo der Impuls bleibt

[Anschluss und Kräfte](Algebra.md) · [Rechnung](bilanz.py) · [Einschliessungen](bilanz.json)

**PARTIAL.** Die erste Stufe mit geteiltem Anschluss hat im festen Hilfsmodell eine mechanische Bilanz. Sie benötigt weiter äussere Kräfte an den 198 Stammorten. Für einen vollständigen physikalischen Zyklus fehlen Komponenten und deren Wechselwirkungen.

## Mechanik auf fester Ordnung

In der N873-Präparation haben die drei gewählten X dieselbe Verschiebung h. Die sechs übrigen X bleiben in Ruhe. Jeder der drei Schieber v hat Trägheit M = 1000. Jede Ausgangsuhr u hat Trägheit eins. Mit y als W-Uhr, G_S als Summe der von aussen auf die Stammorte wirkenden Kräfte und G_Z als äusserer Z-Kraft gilt

    P = 3h′ + z′ + 3M v′ + 3u′ + y′
    P′ = G_S + G_Z
    K = (3h′² + z′² + 3M v′² + 3u′² + y′²)/2
    ΔV = [3Δ(m_X²) + Δ(m_Z²) + 3Δ(mᵥ²) + Δ(m_W²)]/4
    K + ΔV = ∫ G_Z z′ dλ.

Die Änderungen und Integrale beginnen beim Start aus Ruhe. Alle internen Wechselwirkungen hängen nur von Differenzen ab. Ihre Kräfte heben sich in der Summe auf. Für die Arbeit folgt die Identität durch Multiplikation jeder Bewegungsgleichung mit ihrer Geschwindigkeit und Anwendung der Kettenregel auf das reduzierte Potential. Die 198 Stützen wirken bei Geschwindigkeit null. Sie tauschen Impuls aus und leisten idealisiert keine mechanische Arbeit. Eine Steuerung von Z kann Energie zuführen oder entnehmen. Bei konstantem Z und bei freiem Z verschwindet diese Arbeit.

Der Schieber erhält je Anschluss die Kraft −mᵥ Fᵥ. Die Summe ihrer Gegenkräfte wirkt auf die Eingänge einschliesslich X und Z. Die W-Spalte wirkt auf jede Ausgangsuhr mit m_W · (y−u) und auf Z mit −8 m_W · (y−z). In den Gleichungen sind diese Rückwirkungen enthalten. Für die Schieber und Ausgänge ist die äussere Kraft jeweils null. Ihre Impulse sind Anteile von P und dürfen nicht noch einmal als äussere Impulse addiert werden.

## Rechnung

Alle drei Profile, je vier vorgegebene Z-Bahnen und die freie Bahn C wurden auf 80 gleichen Schritten bis 0,010 gerechnet. Die Profile folgen aus den Multiplizitäten (1,1,2,2), (1,2,3) und (3,3) der sechs Elternanschlüsse der drei X. Hinzu kommen jeweils die beiden direkten Stammleitungen zu Z. Die Zuordnung zu den Eingaben steht in der Hauptrechnung N872.

Für jeden Schritt mit Länge δ wird die N872-Kraft auf einer erweiterten Ortsbox eingeschlossen. Die Bedingung |Geschwindigkeit am Schrittanfang| δ + sup|Beschleunigung| δ²/2 kleiner als der jeweilige Erweiterungsradius sichert den Verbleib darin. Zweimaliges Einsetzen der integrierten Schranke verengt die Bahnintervalle. Für die Arbeit wird die ganze Geschwindigkeitsmenge des Schrittes mit dem Kraftintervall und δ multipliziert. Für die Impulse genügt das jeweilige Kraftintervall mal δ. Die Summe der Stammkräfte wird aus den Stammanteilen der X-, Z- und Schieberspalten berechnet und mit der Summe der inneren Reaktionen auf den beweglichen Teil verglichen. Die Rechnung prüft an jedem Schrittende, dass die Differenzen beider Bilanzseiten sowie der gesonderten Schieber- und Ausgangsimpulse null einschliessen. Die exakten Gleichheiten folgen aus den Gleichungen. Intervallüberlappung allein wäre kein Beweis.

Die Tabelle gibt nach aussen vergröberte Intervalle für C bei 0,010 in Hilfseinheiten. Die letzte Spalte betrifft gesondert die Z-Vorgabe b = −50.

| Gemeinsame Eltern | K gesamt | K der Schieber | Impuls aller Schieber | Impuls der Stammstützen auf das System | Z-Arbeit bei b = −50 |
|---:|---:|---:|---:|---:|---:|
| 0 | [8,367 / 8,385] | [0,0736 / 0,0737] | [21,018 / 21,026] | [13,240 / 13,248] | [−0,292 / −0,283] |
| 1 | [10,181 / 10,204] | [0,0922 / 0,0924] | [23,525 / 23,535] | [17,077 / 17,086] | [0,933 / 0,958] |
| 2 | [14,796 / 14,828] | [0,1120 / 0,1121] | [25,923 / 25,934] | [19,407 / 19,417] | [1,461 / 1,499] |

Ein Schieber kann bei grosser Trägheit mit kleiner Geschwindigkeit erheblichen Impuls aufnehmen. Die restlichen beweglichen Teile haben in C am Ende zusammen negativen Impuls. So kann der Schieberimpuls grösser sein als der Gesamtimpuls. Die gespeicherte Bewegungsenergie bleibt positiv.

## Grenzen des Zyklus

* **Aufbau.** Beim formalen Übergang von 208 auf 212 Orte ab Ruhe ändern die vier neuen Spalten das reduzierte Potential um (3mᵥ² + m_W²)/4 − 4L²/256. In der Reihenfolge der Tabelle ergibt dies gerundet −2984,865, −2923,237 und −2853,527. Eine additive Konstante je Ort ändert diesen Vergleich. Für den reinen Wechsel eines bereits ruhenden Anschlusses von u zu v = u bei gleicher Ordnung ist die modellierte Energiedifferenz null. Herstellung der drei zusätzlichen Massen, Montage und Präparation sind dadurch nicht erfasst.
* **Halten und Vergleich.** Kosten der Halteeinrichtungen und der Präzision ihrer Regelung sind unbestimmt. Die Rechnung für b = 0 beschreibt den mechanisch wiederholten Vergleich im Grundversuch. Eine gespeicherte Referenz erfordert Bereitstellung, Speicherung und zeitliche Zuordnung. Deren physikalischer Aufwand ist unbekannt.
* **Information.** Der binäre Leser gibt für 232 Eingaben Nein und für 64 Ja aus. Bei Ja-Wahrscheinlichkeit p ist die Entropie des fehlerfrei gelesenen Bits −p log₂ p − (1−p) log₂(1−p), höchstens ein Bit. Die Fallzahlen begründen kein physikalisches Wahrscheinlichkeitsmass. Der Schieberimpuls enthält zusätzliche Profilinformation, wie die getrennten Intervalle zeigen. Der Leser nutzt sie nicht. Die Trennung am Ausgang löscht diese Information nicht.
* **Auslesen.** Die Modellrechnung wertet die W-Bahn ohne Messlast aus. Ein realer Abgriff würde eine weitere Kopplung mit möglicher Rückwirkung auf W, Z und U erfordern. Seine Kräfte, sein Verbrauch und der Erhalt der Trennschranke unter Messlast sind offen.
* **Rücksetzen.** Beim sofortigen Abbremsen an der Endposition muss der Impuls P ausgeglichen und K abgeführt oder gespeichert werden. Rückführung zum Ausgangspunkt ändert das Potential um −ΔV. Eine physikalische Vorschrift für die Rückführung unter den Lastgrenzen, Verluste, Energierückgewinnung und das Rücksetzen der Informationsspeicher fehlt. Die Bilanz belegt keinen wiederholbaren Betriebszyklus.
