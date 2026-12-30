# N830–N832 · Warum beide minimalen Schaltungen scheitern

**Satz.** Bei der Stammpräparation aus [#686](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/0c13c10eab4a9b863689522af3cc6ce1678b412e/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung) und positiven Empfängergewichten gibt es in keiner der beiden Schaltungen des [Prüfplans](Pruefplan.md) eine strikt zeitgeordnete Lösung der beiden freien Empfängergleichungen. Das gilt sogar für beliebige festgehaltene Kontaktzeiten oberhalb ihrer Eltern. Für das simultane Problem mit Rückwirkung folgt der Ausschluss unmittelbar.

## N830 · Vollständigkeit unter den Eingangsvorgaben

Zwei der neun maximalen Kontakte heissen X₁ und X₂. Beide haben je zwei Eltern an Zweigenden. Sie teilen s ∈ {0,1,2} dieser Orte. Die neuen Orte sind U ≺ V. Der erste Ort U muss mindestens ein X sehen. Sieht er beide, so kann keines der beiden X direkter Vorgänger von V sein, da U dazwischen liegt. Sieht er nur X₁, so muss X₂ direkt in V eingehen. Dasselbe gilt nach Rollenwechsel. Ohne weitere Eingänge bleiben damit genau die folgenden Mengen direkter Eltern.

| Schaltung | Eltern von U | Eltern von V |
|---|---|---|
| A | X₁, X₂ | U |
| B | X₁ | U, X₂ |

Auch bei identischen Eltern bleiben zwei verschiedene X zwei verschiedene Orte. Die Nummerierung in B bezeichnet die Wege der Kontakte. Sie wird bei Vertauschung mitgeführt. Weder eine parallele Anordnung noch ein Anschluss an weitere Stammorte ist hier erfasst.

## N831 · Schichten und stationäre Gleichungen

Die Zeiten xᵢ, u und v sind Uhrwerte im Zeitbezug des Kerns, keine Verschiebungen gegenüber T. Schreibe xᵢ, u, v für die Uhren an Xᵢ, U, V. Die Uhr des früheren Stammortes k heisse κ. Auf jedem beteiligten Zweig folgen auf die beiden k die beiden Orte mit Uhr ℓ, dann q und r. Es gilt ℓ < q < r. Im Kern ([kern.py](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0c13c10eab4a9b863689522af3cc6ce1678b412e/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/kern.py)) ist ℓ im Intervall (1,6546  ,  1,6547) eingeschlossen, q = 17/10 und r = 18/10. Für einen späteren Ort mit Uhr t und n Zwischenorten oberhalb von r definiere

    C = (1, −9, 16, −8),    Cⱼ = 0 für j ≥ 4
    Hₙ(t) = Cₙ(t−r)² + Cₙ₊₁(t−q)²
            + 2Cₙ₊₂(t−ℓ)² + 2Cₙ₊₃(t−κ)².

Denn im offenen Intervall kommen bei q ein, bei jedem ℓ zwei und bei jedem k drei weitere Orte hinzu. Noch frühere Stammorte tragen null bei. Verschiedene Wege zwischen denselben Endpunkten erhöhen die Zahl der Zwischenorte nur um die tatsächlich verschiedenen Orte. Für die beiden neuen Spalten ergibt sich damit folgender Stammanteil P, jeweils an der eigenen Uhr ausgewertet.

| Schaltung | P_U | P_V |
|---|---|---|
| A | (4−2s)H₁ + sH₂ | (4−2s)H₂ + sH₃ |
| B | 2H₁ | (2−s)(H₂+H₁) + sH₃ |

In A fügt U vor V jedem erreichten Zweig genau einen Zwischenort hinzu. In B liegen über den nur von X₁ genutzten Zweigen X₁ und U, über den nur von X₂ genutzten Zweigen allein X₂ und über den geteilten Zweigen X₁, X₂ und U. X₂ liegt in B ausserhalb der Vergangenheit von U.

Sei dᵢ der Schichtkoeffizient von Xᵢ in der U-Spalte und eᵢ derjenige in der V-Spalte. Unvergleichbarkeit ergibt null. In beiden Schaltungen ist der Koeffizient von U bei V gleich eins.

| Schaltung | (d₁,d₂) | (e₁,e₂) |
|---|---|---|
| A | (1,1) | (−9,−9) |
| B | (1,0) | (−9,1) |

Die Konstante A₀ = 137/2 wird hier zur Unterscheidung von der Schaltung A mit Index geschrieben. Mit L = 280576/531 und der unveränderten X6-Spaltenwirkung gilt für die vier freien Orte

    Sⱼ = 1024(wⱼ−1/8)² − wⱼ[19+(1062/137)(mⱼ−A₀)]/2
    wⱼ = mⱼ/L,    0 < mⱼ < L
    T = (r−9q+32ℓ−16κ)/8,    M = A₀ + 2H₀(T)
    mᵢ = A₀ + 2H₀(xᵢ) = M + 16(xᵢ−T)²
    mU = A₀ + P_U(u) + Σᵢ dᵢ(u−xᵢ)²
    mV = A₀ + P_V(v) + (v−u)² + Σᵢ eᵢ(v−xᵢ)².

Nach der Gewichtsvariation trägt jede Relation a ≺ b zur Reaktion am früheren Ort +Lw_b Cₙ(t_b−t_a) und am späteren Ort den Gegenbeitrag bei. Definiere die halben partiellen Zeitableitungen der eigenen Spalten

    F_U = P_U′(u)/2 + Σᵢ dᵢ(u−xᵢ)
    F_V = P_V′(v)/2 + (v−u) + Σᵢ eᵢ(v−xᵢ).

Die vier freien Zeitgleichungen einschliesslich der Rückwirkung lauten

    0 = R_Xᵢ = −16mᵢ(xᵢ−T) + dᵢ mU(u−xᵢ) + eᵢ mV(v−xᵢ)    (i=1,2)
    0 = R_U  = −mU F_U + mV(v−u)
    0 = R_V  = −mV F_V.

Für jeden alten Stammort a mit Uhr t_a sei c_ab der jeweils zugehörige Schichtkoeffizient, null bei fehlender Relation. Alte Intervalle ändern sich nicht. Alle Änderungen der Stammreaktionen gegenüber der 207er-Ordnung sind daher

    ΔR_a = Σᵢ c_aXᵢ [mᵢ(xᵢ−t_a) − M(T−t_a)]
           + c_aU mU(u−t_a) + c_aV mV(v−t_a).

Schon in der X-Spalte liegen zwischen h und dem Kontakt die beiden k, die beiden ℓ, q und r. Die Schichtkoeffizienten für h und sämtliche früheren Orte verschwinden also in jeder der vier Spalten. Das betrifft insbesondere die 118 Schutzorte und 36 Zielorte, soweit sie überhaupt Vorfahren sind. Beide p sind unvergleichbar mit den vier Orten. Ihre Reaktionen bleiben ebenso unverändert wie diejenigen der sieben übrigen Kontakte. Diese Gleichungen setzen keine Gleichheit von x₁ und x₂ voraus.

## N832 · Exakter Widerspruch ohne Wurzelwahl

Wegen mU,mV > 0 und v > u verlangt die Stationarität zwingend **F_U > 0 und F_V = 0**. Um dies zu prüfen, reichen drei Identitäten.

    H₁′(t)/2 = −9(t−r) + 16(ℓ−q)
    H₂′(t)/2 =  8(t−r) −  8(r−q)
    H₃′(t)/2 = −8(t−r).

Setze D = u−r > 0. Jeder direkte Kontaktbeitrag u−xᵢ in F_U ist strikt kleiner als D, da xᵢ > r. In B braucht x₂ überhaupt nicht mit u zeitlich verglichen zu werden.

* **A, s = 0 oder 1.** Wegen ℓ < q < r folgt F_U < [2 − 9(4−2s) + 8s]D = (−34 + 26s)D. Beide oberen Schranken sind negativ.
* **B, alle s.** U erhält zwei einfach genutzte Zweige und einen Kontakt. Also F_U < (1−18)D = −17D < 0. Die weitere Verschaltung bei V ändert daran nichts, da ihr Beitrag zu R_U strikt positiv ist.
* **A, s = 2.** Beide Zweige liegen bei V in Schicht 3. Mit E = v−r > 0 gilt F_V = −16E + (v−u) − 9[(v−x₁)+(v−x₂)] < −15E < 0. Hier nutzt man u > r und v > u > xᵢ.

Damit ist in jedem Fall eine freie Empfängerreaktion strikt positiv. Eine zusätzliche Haltekraft würde die Prüfbedingung ändern. Eine numerische Spitzenlastprüfung an einem stationären Kandidaten entfällt. Der Ausschluss gilt bereits ohne Obergrenze für die Last und unabhängig von der Wahl der übrigen sieben Kontakte. Er betrifft genau die beiden festgelegten Schaltungen und erlaubt keine allgemeine Folgerung über Systeme mit weiteren Eingängen oder andere Messverfahren.
