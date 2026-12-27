# N109–N111 · Welche Last muss eine Stütze im Voraus kennen?

Die 43 Orte des gewählten Versuchs benötigen 28 von null verschiedene Zeitlasten. Zwei davon betrachten wir genauer. Für die Last am Anfang genügt eine spätere Wahl der Kopplung, für jene am Ende schon eine spätere Verlängerung, um den benötigten Wert zu ändern. Die Aussagen betreffen die **sofortige, endgültige Festlegung** der Last für das stationäre Problem bei vorgegebenen Zeiten.

## N109 · Inventar und Vorzeichen

Wir benutzen die [Einzelwirkung N80](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md), die [Ordnung N93](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/pruefung/signal/Herleitung.md) mit m = 2, d = 3 und das [Zusatzgerät N103](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/pruefung/bilanz/Herleitung.md). Vier Stammorte L₀…L₃ liegen bei −5/4, 0, 1, 2. Auf F bei 3 + X mit X = 0 folgen die getrennten Arme U und V bei 4 bis 7. Beide Enden sind Eltern von A₀ und B₀. A und B laufen jeweils von 0 bis 14 bei tₙ = 7 + (n+1)/16. Querbeziehungen führen zum Gegenort drei Schritte später. Weitere Vergleiche folgen transitiv.

    z = 1062/137,  k = z/4096,  Δᵢⱼ = tⱼ − tᵢ
    Dⱼ = Σᵢ cᵢⱼ Δᵢⱼ²
    Sⱼ = −wⱼ(19 + zDⱼ)/2 + 1024(wⱼ − 1/8)²
    Hᵢ = −∂S/∂tᵢ = −z Rᵢ,     Gⱼ = −∂S/∂wⱼ

H und G sind die **hinzuzufügenden** Ableitungen, damit die gesamte Variation verschwindet. Sie haben die entgegengesetzten Vorzeichen der inneren Ableitungen. Für 0 bis 3 strikte Zwischenorte gilt c = 1, −9, 16, −8, sonst 0. Daher trägt jedes Paar −wⱼ cᵢⱼ Δᵢⱼ zu Hᵢ/z und das Gegenteil zu Hⱼ/z bei. Im Grundfall gilt w = k(137/2 + D) ausser am Stamm mit w = 1/8. Wir zählen auch die stamminternen Beiträge. Bei ausschliesslicher Betrachtung ab F entfallen die internen Stammterme. Die früheren Zeitlasten wären dann entsprechend anders definiert.

| Orte in Indexreihenfolge | H/(zk) je Ort im Grundfall |
|---|---|
| L₀…L₃ | −187198/177, 1481168/531, −137322/59, 1315135/531 |
| F | 0 |
| U₁…U₄ und ebenso V₁…V₄ | 377/4, −29239/128, 34459/256, −259351/1024 |
| A₀…A₃ und ebenso B₀…B₃ | −1543057/4096, −599079/2048, −3876409/4096, −8959/64 |
| A₄…A₁₀ und B₄…B₁₀ | je 0 |
| A₁₁…A₁₄ und ebenso B₁₁…B₁₄ | 8891/64, 737953/2048, 577915/2048, 293403/1024 |

Die Summe H/(zk) über Stamm, F und beide alten Arme beträgt 704157/512, die der Stationen das Negative davon. Am Stamm sind G = 19/2, 34099/2192, −357779/2192, 144911/274 erforderlich, falls man auch dort die Gewichtsgleichungen stellen will. Sonst gilt G = 0. [Lauf.txt](Lauf.txt) weist alle Gewichte und Lasten einzeln aus.

## N110 · Zwei Entscheidungen nach dem gemeinsamen Anfang

**Kopplung.** Wir erweitern N103 um einen als äussere Eingabe erst bei B₃ gewählten Schalter λ = 0 oder 1. Dort gilt α = α₀ + λ(w − w*), mit cos α₀ = C = 3/5, sin α₀ = S₀ = 4/5 und w* = k·8827/128. Alle Spiegel stehen auf +1. Das Eingabebit σ ist in beiden Fortsetzungen gleich. Die gemischten lokalen und quer auslaufenden Phasenraumzustände x,y erfüllen −det(x,y) = σ S₀ C³ unabhängig vom Winkel. Nach der Kontaktvariation von N103 lautet der Beitrag zur Gewichtsableitung λσ·108/625. Somit

    Δw_B₃ = −λσ·27/320000,
    ΔH/z = Δw_B₃ · (−3, −48, 18, −1, 34)/16
    in der Reihenfolge A₀, B₀, B₁, B₂, B₃.

Alle anderen Lasten bleiben gleich. Die Zeitbeiträge des Geräts selbst gleichen sich an den Stationen aus. Bei σ = +1 ändert sich H_A₀/z um 81/5120000. Ein einziger Wert aus den Eingängen bis A₀ hat daher im schlechteren Fall mindestens **81/10240000** absoluten Fehler in dieser Normierung. Der Mittelpunkt erreicht die Schranke. Sie gilt auch für den grösseren der beiden erwarteten absoluten Fehler bei identischer Hilfszufälligkeit, durch die Dreiecksungleichung.

**Stopp.** Ohne Schalteränderung lassen wir das Ende des Stationspaars unangekündigt bei n ≥ 14 zu. Die Ordnung, Zeiten, Gewichte und einlaufenden Gerätezustände bis 14 stimmen überein. Die Last H_A₁₄/(zk) ist für n = 14, 15, 16, 17, ≥18 der Reihe nach

    293403/1024, 577915/2048, 737953/2048, 8891/64, 0.

Ab Abstand fünf haben sämtliche späteren direkten Beiträge mindestens vier Zwischenorte. Die bereits vorhandenen Spalten ändern sich nicht. Der kleinste mögliche maximale absolute Fehler ist die halbe Spannweite **737953/4096**. Ein echter Stoppmarker bei 14 könnte zwischen Ende und Weiterlauf unterscheiden. Selbst unter den Weiterläufen bleiben das Maximum bei 16 und das Minimum ab 18 erreichbar.

Bei vorab bekanntem Horizont und festgelegtem Kontakt erlauben dieselben Formeln eine vorberechnete Tabelle. Der Ausschluss betrifft die beiden beschriebenen offenen Eingabeklassen. Er trifft weder verzögerte Anpassungen noch eine andere Wirkung mit frei entwickelten Zeiten. In den Vergleichen sind die späteren äusseren Ausgabedaten jeweils jene der gewählten Lösung. Ein Signal in die Vergangenheit ist damit nicht gezeigt.

## N111 · Was die Bilanz erfasst

Das ideale Gerät verwendet die N103-Oszillatoren mit ω = 8πh für h = 1, 3. Pro Weg ist E = ω(q²+p²)/2. Die zwei lokalen Eingänge sind (σ,0) und (0,1), die sechs Quereingänge leer. Alle Zustände sind am Empfang angegeben. Rückdrehung um h bzw. 3h Viertelperioden gibt die Daten am äusseren Anfang. Die lokale Mischung (x,y) = (ca−sb, sa+cb) aus den Eingängen a,b mit (c,s) = (cos α,sin α) wirkt auf Ort und Impuls. Sie und die anschliessenden Drehungen erhalten die Summe der Quadrate.

Die Ableitungen einer Wegwirkung an Anfang und Ende sind für die Zeiten +E und −E, für die Ortskoordinaten −p und +P. P ist der Endimpuls. An jeder inneren Station verschwindet der Zeitbeitrag durch Energieerhaltung, der Ortsbeitrag durch die gemeinsame orthogonale Mischung. An den äusseren Eingängen sind die kompensierenden Ableitungen somit −E und +p, an den Ausgängen +E und −P je Weg. Die Summe der äusseren Zeitlasten beträgt eingangs −ω, ausgangs +ω. Nach Schritt 14 liegen zwei lokale und sechs Querwege ausserhalb. Die Summe der acht Energien ist auf jedem Schnitt ω. Die numerische Zerlegung des Grundfalls steht in [Lauf.txt](Lauf.txt).

[test.py](test.py) prüft 300 Schnitte mit beiden Frequenzen, beiden Bits und fünf verschiedenen rationalen Drehungen an B₃. Der besondere Kontakt kommt nur einmal vor. Jeder spätere Zustand ist affin in c,s. Quadratische Bilanzreste haben daher trigonometrischen Grad höchstens zwei. Fünf unterschiedliche Nullstellen genügen auf dem Kreis, da Multiplikation mit exp(2iα) ein Polynom vom Grad höchstens vier in exp(iα) ergibt. Damit deckt die Identität auch den korrigierten Winkel ab.

Die exakte Summe der X6-Zeitlasten folgt aus gemeinsamer Zeitverschiebung. Für physikalische Arbeit fehlen Bewegung und Energiespeicher der Stützen, die Modellierung des Schaltvorgangs und die physikalische Eichung der Zeitfelder. Ein diskreter Schalter ist hier nur ein Parameter. Seine Kosten als null einzusetzen wäre unbegründet. Die physikalische Gesamtbilanz bleibt offen.
