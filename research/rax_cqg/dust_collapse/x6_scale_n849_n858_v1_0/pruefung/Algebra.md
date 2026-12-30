# N850 und N851 · Woher stammt das Signal?

[Prüfplan](Pruefplan.md) · [N841](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/pruefung/Algebra.md) · [N847](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/pruefung/Dynamik.md)

## N850 · Einheitliche Vorbereitung und unterschiedliche abgeleitete Gewichte

### Regel ohne Klassenangabe

Die feste 208er-Ordnung trägt die Stammpräparation aus N840. Sei I die Menge der drei angeschlossenen X. Die beiden zusätzlichen r liegen auf den C-Zweigen. Keines der gewählten X hat eines dieser r als Elternort. Die neuen direkten Eltern von Z bilden daher eine Antikette. Für jedes i ≺ j zählt n die verschiedenen Orte strikt zwischen i und j. Setze cᵢⱼ = Cₙ mit C = (1, −9, 16, −8) und danach null, für alle übrigen Paare ebenfalls null. Dann gelten mit A = 137/2 und L = 280576/531

    Bⱼ = Σᵢ cᵢⱼ(tⱼ−tᵢ)²
    Fⱼ = Σᵢ cᵢⱼ(tⱼ−tᵢ)
    Sⱼ = 1024(wⱼ−1/8)² − wⱼ[19 + (1062/137)Bⱼ]/2.

Die acht festgelegten Stammgewichte bleiben 1/8. Für alle übrigen Orte ist die Gleichung ∂Sⱼ/∂wⱼ = 0 linear mit Steigung 2048 und hat genau eine Lösung

    wⱼ = 1/8 + [19 + (1062/137)Bⱼ]/4096 = (A+Bⱼ)/L.

Diese Gleichung wird bei jeder Uhrkonfiguration neu ausgewertet. Innere Gewichte müssen geprüft werden. Es gibt keine Begrenzung auf einen Randwert bei unzulässiger Lösung. Immer bezeichne mⱼ = Lwⱼ den Reaktionskoeffizienten, bei festen Gewichten also L/8. Die Regel verwendet weder die Anzahl gemeinsamer Eltern noch eine Auswahl unter mehreren Wurzeln.

### Schichten des Empfängers

Schreibe r, q, ℓ und κ für die Uhrwerte der Zweigorte r, q, der beiden l und der beiden k. Die vier wirksamen Tiefen eines direkt gelesenen Zweigs haben Vielfachheiten 1, 1, 2, 2. Erreicht ein Zweig Z über n gewählte X, liegen n zusätzliche Orte in jedem dieser offenen Intervalle. Ein Zweig ohne Weg zu Z trägt nichts bei. Für die zwei direkten C-Enden gilt n = 0.

    Hₙ(t) = Cₙ(t−r)² + Cₙ₊₁(t−q)² + 2Cₙ₊₂(t−ℓ)² + 2Cₙ₊₃(t−κ)²
    T = (r−9q+32ℓ−16κ)/8,   H₀(t) = H₀(T)+8(t−T)²
    M = A+2H₀(T),   xᵢ = T+hᵢ,   tZ = T+D,   mᵢ = M+16hᵢ².

Hier bezeichnet i bei xᵢ und hᵢ einen der neun X. Auf jeder Stammseite verteilen sich drei gewählte X auf zwei mögliche r. Die positiven Belegungen sind (2,1) oder (3). Der zweite Fall entspricht einem gemeinsamen Elternort auf dieser Seite. Sei s die Anzahl solcher Seiten. Die Spaltensumme der Stammbeiträge an Z lautet daher

    P(t) = 2H₀(t) + (2−s)[H₁(t)+H₂(t)] + s H₃(t)
    a = 3 + P″(T)/2,   b = P′(T)/2,   c = A + P(T)
    mZ = c + 2bD + aD² − 2D Σᵢ∈I hᵢ + Σᵢ∈I hᵢ²
    FZ = b + aD − Σᵢ∈I hᵢ.

Die Striche an P sind Ableitungen nach dem Uhrargument. Die drei direkten X liefern die Quadrate (D−hᵢ)². Die Form mit s ist eine Identität zur Prüfung der Spaltensumme. Ein Rechner kann die Summe zuerst aus den Intervallen bilden und erst danach die Klasse bestimmen. Vertauschen von Kopien oder Umbenennen der Zweige mit den mitgeführten C-Enden lässt diese Rechnung unverändert.

### Was am Start schon bekannt ist

Für alle Fälle sind hᵢ(0) = 0, D(0) = 1/2 und sämtliche Geschwindigkeiten null. Die neuen Uhren werden damit unabhängig vom Elternmuster vorgegeben. Insbesondere entfällt die profilabhängige Anfangsvorgabe D(0) = −b/a aus N847. Für Z gilt jetzt

    mZ(0) = c + b + a/4
    mZ(0;s+1) − mZ(0;s) = H₃(z) − H₁(z) − H₂(z)
                           = −15(z−r)² − 8(z−q)² + 16(z−ℓ)²,   z = T+1/2.

Dieser Unterschied liegt zwischen −8,73 und −8,69. Dafür genügen 3,1707 < z < 3,1708, 1,6546 < ℓ < 1,6547, r = 1,8 und q = 1,7. Die Folgerung gilt schon vor jeder Bewegung.

| Gemeinsame Eltern s | a | mZ(0) ungefähr | wZ(0) ungefähr | RZ(0) ungefähr |
|---:|---:|---:|---:|---:|
| 0 | 17 | 35,30204 | 0,06681 | −130,910 |
| 1 | 10 | 26,58919 | 0,05032 | +115,969 |
| 2 | 3 | 17,87633 | 0,03383 | +222,226 |

Der scheinbare Gegensatz zum negativen Wert bei s = 2 in N843 löst sich durch den Unterschied der Argumente auf. Dort bezeichnet die Null eine Kontaktverschiebung h = 0 unter der Nebenbedingung FZ = 0, also D = −b/a. Hier bezeichnet sie die Startzeit λ = 0 mit D = 1/2. Das gibt eine andere Z-Spalte und lässt eine von null verschiedene Beschleunigung zu.

**Das Anfangsgewicht unterscheidet sogar alle drei Profile.** Der Unterschied stammt aus den Schichtzahlen der jeweiligen Eingabe bei identischer algebraischer Vorschrift. Es gibt keine externe Gewichtseinstellung nach der Antwort. Die vollständigen lokalen Anfangszustände sind verschieden. Eine Aussage, wonach erst die Bewegung die Information erzeugt, wäre falsch. Auch FZ ist anfangs bereits profilabhängig. Die Prüfung beschränkt den Zugriff auf die Änderung der Z-Uhr und setzt die algebraische Gewichtsbildung voraus. Ob sie sich durch einen kausalen Herstellungsprozess realisieren lässt, bleibt offen.

## N851 · Hilfsmechanik auf der vollständigen Ordnung

Die normierte Uhrreaktion folgt aus der Ableitung von S = Σⱼ Sⱼ. Die freien Gewichte liefern nach Einsetzen der Variationslösung keinen Kettenterm, weil ∂Sⱼ/∂wⱼ = 0 gilt. Bei festen Gewichten ist deren Ableitung null. Damit gilt für jeden Ort j

    Rⱼ = (L²/4096) ∂S/∂tⱼ = −mⱼ Fⱼ + Σₖ mₖ cⱼₖ(tₖ−tⱼ).

Jedes Paar tritt in der Summe der Reaktionen zweimal mit entgegengesetztem Vorzeichen auf. Es folgt Σⱼ Rⱼ = 0. Das ist eine algebraische Kontrolle. Das Bewegungsgesetz mit Einheitsträgheit in der Hilfszeit λ ist eine gesonderte Annahme nach [N590](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md#L91-L97). Anders als beim dort untersuchten freien Start aller Uhren halten hier wie in N847 ideale Stützen alle 198 Stammuhren fest. Für die übrigen zehn Uhren ergibt t″ = R, mit Strichen nun nach λ,

    hᵢ″ = −16(M+16hᵢ²)hᵢ + 1_{i∈I} mZ(D−hᵢ)
    D″  = −mZ(b+aD−Σᵢ∈I hᵢ).

Die erste Gleichung enthält die Rückwirkung des späteren Orts Z. Die zweite enthält alle verschobenen X. Eine retardierte Bewegung wird damit nicht voraussetzungslos gewonnen. Variante II mit vorgegebenem Λ = 0 bleibt erhalten.

### Gehaltene Orte und Schutz

Für jeden Stammort u bezeichne Rᵤ⁰ seine Reaktion in der 207er-Referenz mit allen X bei T. Alle Intervalle mit altem Endpunkt sind unverändert, weil Z maximal angefügt wird. Die früheren Stammgewichte bleiben gleich. Die erforderliche äussere Stützkraft Gᵤ ergibt sich aus

    Rᵤ = Rᵤ⁰ + Σᵢ₌₁⁹ cᵤᵢ[(M+16hᵢ²)(T+hᵢ−tᵤ) − M(T−tᵤ)]
              + cᵤZ mZ(T+D−tᵤ)
    Gᵤ = −Rᵤ,   tᵤ″ = Rᵤ+Gᵤ = 0.

Die 118 frühen Orte und die 36 Ziele liegen bei bestehender Relation bereits hinter mindestens vier Zwischenorten zu X oder Z. Beide p sind mit X und Z unvergleichbar. In all diesen Fällen ist die Änderung null. Die übrigen Stammreaktionen müssen mitsamt den neuen Reaktionen gegen die Lastgrenze geprüft werden. Die Summe der Stützkräfte ist Σᵢ hᵢ″ + D″, weil die inneren Paarbeiträge sich aufheben.

### Warum eine gemeinsame Kontaktverschiebung ausreicht

Die vollständige Differentialgleichung ist als System erster Ordnung in Uhren und Geschwindigkeiten polynomial, also lokal Lipschitz-stetig. Für feste Stammwerte besitzt das Anfangswertproblem eine eindeutige lokale Lösung. Die sechs ungelesenen X bleiben wegen ihrer entkoppelten Gleichung und ihrer Anfangsdaten bei hᵢ = 0. Die drei gewählten X haben identische Gleichungen mit symmetrischer Kopplung und identische Anfangsdaten. Jede Permutation dieser drei Lösungen löst dasselbe Anfangswertproblem. Eindeutigkeit erzwingt hᵢ = h auf dem gesamten Existenzintervall. Das benötigt keine globale Symmetrie der Matrix.

    mZ = c + 2bD + aD² − 6Dh + 3h²
    h″ = −16(M+16h²)h + mZ(D−h)
    D″ = −mZ(b+aD−3h).

Diese Reduktion gilt für die freien Uhren. Die Stützreaktionen bleiben ortsweise zu kontrollieren. Bleiben die Positionen bis zur vorgesehenen Endzeit in einem kompakten Bereich, so sind die Beschleunigungen dort beschränkt und die Geschwindigkeiten auf der endlichen Zeitspanne ebenfalls. Der Fortsetzungssatz schliesst dann einen früheren Abbruch aus. Die Prüfung des Zeitfensters erfordert einen solchen Einschluss und überdies die Schranken für die gesamte Bewegung. Die Anfangsvorzeichen allein genügen nicht.
