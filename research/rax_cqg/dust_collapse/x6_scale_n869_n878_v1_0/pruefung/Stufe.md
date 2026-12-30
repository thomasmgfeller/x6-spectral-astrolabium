# N876 · Ein zweiter Empfänger

Nach [N873](N873.md) · [Rechnung](stufe.py) · [Schranken](stufe.json)

**NEGATIVE für die Wiederholung mit unveränderter Lesegenauigkeit.** Ein zweites Signal ist mathematisch vorhanden. Selbst mit fehlerfreiem Vergleich fällt es bei sämtlichen Eingaben im ganzen ursprünglichen Fenster in den unentschiedenen Bereich.

## Aufbau und Rückwirkung

Wir fügen an W drei weitere parallele geteilte Zwischenorte und ihren gemeinsamen Empfänger Y an. Die Ordnung hat 216 Orte und sechs zusätzliche mechanische Eingangskoordinaten. Wir schreiben jetzt w für die Uhr W und y für Y. Erste Ausgänge und Eingänge heissen u und v, zweite Ausgänge und Eingänge r und s. Gleichartige Anschlüsse einer Stufe bleiben durch Symmetrie und Eindeutigkeit gleich. Aus Ruhe starten r,s bei w(0)+0,03 und y bei w(0)+0,05. Beide Schiebertypen haben die Trägheit 1000. Alle übrigen Starts bleiben erhalten.

Jeder neue Zwischenort hat W als einzigen direkten Elternort. Von jedem alten U bis zum neuen Zwischenort liegt nur W dazwischen, von Z bereits alle drei U und W. Damit gehören nur W mit +1 und alle drei alten U mit je −9 zur neuen Eingangsspalte. An Y wirken W mit −8 und die drei neuen Ausgänge mit je +1. Die Rechnung zählt die offenen Intervalle nochmals aus der Ordnung. Setze

    mₛ = 137/2 + (s−w)² − 27(s−u)²,    Fₛ = (s−w) − 27(s−u),
    mᵧ = 137/2 + 3(y−r)² − 8(y−w)²,   Fᵧ = 3(y−r) − 8(y−w).

In der Notation der [ersten Stufe](Algebra.md) ergibt die Variation

    w″ = −m_W F_W + 3mₛ(s−w) − 8mᵧ(y−w),
    u″ = m_W(w−u) − 27mₛ(s−u),
    1000 s″ = −mₛ Fₛ,
    r″ = mᵧ(y−r),
    y″ = −mᵧ Fᵧ.

Bei u ist −27 die Summe dreier Beiträge −9. Die Gleichungen für v, Z und X behalten ihre Form und verwenden die mitbewegten Koordinaten. Die neuen Kräfte heben sich einschliesslich der Vielfachheiten paarweise auf. Die ursprüngliche W-Bahn kann wegen der Rückwirkung nicht als Vorgabe verwendet werden.

## Einschluss und gemeinsamer Vergleich

Die [Gegenrechnung](Kontrolle.md) liefert die Graphen und Bruchintervalle. Der erweiterte Rechner baut alle wirksamen Spalten mit den neuen Verschiebungsintervallen auf. Die 16 Häufigkeitsvektoren genügen weiter, da die zusätzlichen Spalten weder X noch Z oder ältere Orte direkt erreichen. Alle 55 Matrizen und alle 296 anwendbaren Masken werden zugeordnet. Für X und Z bleiben die Radien 0,025 und 0,015. Für u, w, r und y gelten 0,007, 0,004, 0,0002 und 0,002. Beide Schieber dürfen je 0,0001 abweichen. Der Rechner kontrolliert die Diagnosegewichte auf dem Ausgangsintervall und berechnet die wirkenden Eingangskräfte auf dem Schieberintervall.

Für jede freie Koordinate liegt die Betragsgrenze ihrer Beschleunigung mal 0,010²/2 strikt unter ihrem Radius. Auch alle vier vorgeschriebenen Z-Bahnen bleiben innen. Damit gelten eindeutige Fortsetzung, strikte Ordnung, Gewichte zwischen 0,008 und 0,381, Schutz 118/36/2 und Lasten unter 22 325 ab dem Start bis 0,010. Insbesondere erfährt jedes erste u nun eine negative Kraft zwischen −105 und −77.

Referenz ist die Bahn des **erweiterten** Systems mit konstantem Z. Das System der fünf obigen Gleichungen schliesst bei jeder Z-Vorgabe, startet für alle Unterbauten gleich und erzwingt damit exakte Gleichheit bei identischen Vorgaben. Der Vergleich setzt sogar eine perfekte Referenz und perfekte Ablesung voraus. So lässt sich ein Scheitern unabhängig von der Bereitstellung der Referenz prüfen.

## Warum die zweite Antwort so klein ist

Wir betrachten die Differenzen gegenüber dieser Referenz. H = 0,010. Auf den Quadern der drei letzten Spaltentypen W, s, Y sind 68 < m < 69, |F| < 2 und alle einzelnen Abstände kleiner als 0,1. Die Summe der Beträge der Schichtkoeffizienten beträgt höchstens 28. In der Maximumsnorm hat m daher Ableitungsnorm unter 4 · 0,1 · 28 < 12. Für m mal einen Abstand genügt 2 · 69 + 12 · 0,1. Für m F genügt 2 · 69 mal die Koeffizientensumme plus 12 · 2. Damit ist D = 4500 eine obere Schranke aller absoluten Zeilensummen nach den fünf Koordinaten, auch für das letzte Paar nach (y,r). Insbesondere hat die Zeile von u insgesamt 28 Abstandsterme mit Vielfachheit.

Bei festgehaltenen übrigen Argumenten liegen −∂w″/∂z und −∂y″/∂w zwischen n = 540 und N = 560. Es gilt die Formel 8m + 16 Abstand · F der ersten Stufe. Die jeweiligen anderen Anteile ∂u″/∂z und ∂r″/∂w sind betragsmässig kleiner als N. Weitere direkte Z-Terme im Fünfersystem fehlen. Das letzte Paar hat ausschliesslich w als zusätzlichen Eingang.

Sei 0 < a ≤ |z″| ≤ b mit festem Vorzeichen der Beschleunigung. Dies gilt für die drei Signalvorgaben und in C auf dem ganzen Quader. Dann ist a t²/2 ≤ |Δz| ≤ b t²/2. Das Doppelintegral von tᵏ ist tᵏ⁺²/((k+1)(k+2)). Wie in der Gegenrechnung gibt der Supremumsvergleich auf [0,t] mit q = D H²/2 < 1 für den gesamten Differenzvektor die obere Schranke P t⁴. Die erste Komponente hat entgegengesetztes Vorzeichen zu Δz und mindestens den Betrag p t⁴. Die Konstanten sind

    P = N b / (24(1−q)),     p = n a/24 − D P H²/30.

Denn der integrierte Beitrag der fünf Koordinaten zur W-Differenz beträgt höchstens D P t⁶/30. Jetzt liefert die gleiche Rechnung für das letzte Paar höchstens Q t⁶ und für die Y-Differenz mindestens d t⁶ mit

    Q = N P / (30(1−q)),     d = n p/30 − D Q H²/56.

Beide unteren Konstanten sind positiv. Damit kehrt sich das Zeichen bei Y nochmals um. Die Gleichheit der Nullbahnen folgt separat aus Eindeutigkeit.

| Signal | W in Millionsteln | Y in Millionsteln |
|---|---:|---:|
| Vorgabe −50 | [1,3780 / 30,1076] | [−0,0726 / −0,0006] |
| Vorgabe +50 | [−30,1076 / −1,3780] | [0,0006 / 0,0726] |
| Vorgabe +100 | [−60,2151 / −2,7560] | [0,0012 / 0,1451] |
| C · 232 Nein | [1,8228 / 54,3290] | [−0,1309 / −0,0008] |
| C · 48 Ja mit einem Elternort | [−32,6963 / −0,9833] | [0,0004 / 0,0788] |
| C · 16 Ja mit zwei Elternorten | [−65,0446 / −2,4366] | [0,0010 / 0,1567] |

Die Tabelle zeigt äussere Schranken über [0,005, 0,010]. Der Y-Betrag bleibt unter 0,2 Millionsteln, verlangt waren mehr als 0,4. Schon bei zulässigem Messfehler null erhält der vereinbarte Leser keine Entscheidung. Auch ein blosser Wechsel des Vorzeichens der Leseregel hilft nicht. Dies entscheidet über die geprüfte Wiederholung ohne Verstärkung im festgelegten Fenster. Es ist kein Ausschluss anderer Stufen oder anderer Genauigkeiten.
