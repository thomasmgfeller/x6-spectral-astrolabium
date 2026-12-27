# N101–N103 · Was kostet eine Messung an der Gabel?

Zwei Schwinger können ein Bit austauschen, die Quelle belasten und jede abgegebene Energie wiederfinden. Im folgenden Versuch ist die dafür nötige Wirkung **eine Ergänzung**. Selbst bei vollständig bilanzierter Geräteenergie bleiben die Haltereaktionen der X6-Stationen bestehen. Ein zusätzlicher gewichtsgesteuerter Kontakt verändert sogar die am früheren Sender erforderliche Last.

## N101 · Ein materieller Takt mit vorgegebener Zeit

Wir übernehmen [N93 und N96](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4b9115af4a137a57ae143f28a32446009a4e6823/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/pruefung/signal/Herleitung.md) mit zwei Armen, X = 0, A und B bei n = 0,…,14, tₙ = 7+(n+1)/16 und beiden Querwegen der Länge d = 3. Die Referenzzeiten werden gehalten. Ein lokaler Weg erreicht die gleiche Station bei n+1, ein Querweg die Gegenstation bei n+3. Die Wege benutzen bestehende Vergleiche. Wir fügen keine Orte zur X6-Ordnung hinzu.

Auf jedem Weg trägt ein klassischer Oszillator den Zustand (q,p) mit H = ω(q²+p²)/2, ω = 8πh, h = 1 oder 3. Alle Einheiten sind Modellkonventionen. Die Bewegung erfüllt q̇ = ωp und ṗ = −ωq. Eine freie lokale Phase durchläuft also pro Schritt h Vierteldrehungen im Uhrzeigersinn. Beide Frequenzen sind mit denselben X6-Daten verträglich. Die Phase ist periodisch, ein Zähler für volle Umläufe wäre zusätzlich nötig. Im gekoppelten Betrieb kann auch die Mischung an der Station den Phasenwinkel ändern. Die Zuordnung der Schwingungsdauer zur vorgegebenen Feldzeit ersetzt keine Herleitung der Eigenzeit.

Die erweiterte Wirkung ist die [Einzelwirkung aus N80](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md) plus die Summe der folgenden Beiträge für jeden Weg von q nach Q in der Zeit T mit θ = ωT.

    L(q,Q,T) = [(q²+Q²) cos θ − 2qQ] / (2 sin θ)

Das ist die klassische Endpunktwirkung mit Masse 1/ω, siehe [UCLA, Abschnitt 15.1, Gl. 15.1–15.5](https://www.pa.ucla.edu/faculty-websites/dhoker-lecture-notes/graduate-courses/quantum-mechanics.pdf#page=193). Sie folgt auch direkt aus der Bewegung, da die Lagrangefunktion auf der Bahn gleich d(qp/2)/dt ist. Für die gewählten Wege ist sin θ = ±1. Es gilt ∂q L = −p, ∂Q L = P und ∂T L = −H. Dabei sind (Q,P) die um θ vorwärts gedrehten Anfangsdaten. Die Wahl des Vorwärtslaufs benutzt vorbereitete Anfangsdaten. Eine stationäre Gleichung für beide Enden allein legt die Ausbreitungsrichtung nicht fest.

## N102 · Senden, Lesen und Rücklauf

An jeder Station treffen lokaler Zustand a und Kanalzustand b ein. Der neue lokale Zustand x und der ausgehende Kanalzustand y folgen aus

    x = C a − S r b,   y = S a + C r b,    C = 3/5, S = 4/5.

Das Vorzeichen r ist für A immer +1 und für B pro Versuch fest +1 oder −1. Wir geben diese orthogonale Mischung O für die Ortskoordinaten vor. Die Variation der eingehenden Ortskoordinaten ergibt p⁻ = Oᵀ p⁺ aus den Endpunktableitungen. Somit gilt dieselbe Mischung für die Impulse. Der ideale Kontakt ist augenblicklich und speichert keine Energie. Die Mischparameter, der isolierte Signalkanal und seine Laufzeit sind Zusatzannahmen.

A startet mit (σ,0), σ = ±1. B startet mit (0,1). Alle von aussen eintretenden Kanalzustände sind null. Am ersten Schritt gibt A den Anteil S² = 16/25 seiner Energie ab. Bis einschliesslich n = 2 sieht B keinen Unterschied zwischen den beiden Eingaben. Bei h = 1 hat B nach dem Kontakt bei n = 3

    x_B(3) = (−C⁴, −σ r S²).

Bei bekanntem r genügt das Vorzeichen des lokalen Impulses zum Unterscheiden der Bits. Der Abgriff ist hier die Auswertung des Zustands. Ein zusätzliches Gerät zur dauerhaften Aufzeichnung ist nicht enthalten. Für h = 3 kehrt sich dieses Vorzeichen um. Vergleicht man bei festem Bit beide Einstellungen von B, unterscheiden sich die lokalen Zustände in A erstmals bei n = 6. Die Differenz q_A(r=+1)−q_A(r=−1) ist dann 2σCS² = 96σ/125. Vorher trifft aus B nur Eigenemission ein, die von r unabhängig ist. Der Versuch zeigt eine Rückwirkung auf den Sender im Zusatzsystem. Die drei Pulse von N93 werden durch einen einzelnen Phasentest ersetzt. Weder Licht noch eine kosmologische Rotverschiebung werden simuliert.

## N103 · Wohin fliesst die Energie?

In Einheiten ω/2 hat ein Weg die Energie q²+p². Orthogonalität ergibt an jedem Kontakt

    |x|² + |y|² = |a|² + |b|².

Nach jedem vollständigen Schritt tragen die lokalen Wege und alle noch fliegenden Zustände zusammen exakt 2. Am letzten Schnitt verlassen zwei lokale und sechs quer laufende Wege den Versuch. Ihre Energie bleibt im Protokoll. Die einlaufenden Randwege starten einen Schritt (lokal) bzw. drei Schritte (quer) vor dem Empfang mit entsprechend zurückgedrehten Zuständen. Die auslaufenden Randwege haben dieselben Laufzeiten wie im Inneren. Für die Variation fixieren wir die äusseren Zeiten und die dortigen Ortskoordinaten der jeweiligen Vorwärtslösung. Damit ändern sich die äusseren Ausgabedaten zwischen Versuchen. Sie gehören nur zum Gerät. Damit umfasst die Zeitvariation an **jeder** Station einschliesslich Anfang und Ende alle vier Wege. Der Beitrag zur Ableitung nach der Stationszeit ist Σ H_aus − Σ H_ein = 0. Diese Identität gilt für beliebige orthogonale Mischungen ohne explizite Zeitabhängigkeit. Selbst bei Rücklauf liefert das Gerät so keine Kraft zum Freistellen alter Uhren.

Beispielsweise sieht A₁₄ in der letzten Spalte die eigenen Abstände 1,2,3,4 mit Koeffizienten 1,−9,16,−8 und die Gegenabstände 3,4 mit 1,16. Die anderen Koeffizienten verschwinden. Für z = 1062/137, k = z/4096 und R = (∂S/∂t)/z folgt

    w_A₁₄/k = 137/2 + 246/256,    R_A₁₄/k = −(w_A₁₄/k)·66/16 = −293403/1024.

Das gilt auch für B₁₄. Die Reaktion ist ein Ableitungswert der Wirkung. Über die Energie physischer Stützen sagt sie allein nichts aus.

### Eine zusätzliche Kopplung an genau einem Ort

Nun sei r = +1. Nur in B₃ wählen wir den Mischwinkel α = α₀ + w − w*, mit cos α₀ = C, sin α₀ = S und w* = k·17654/256. Dies ist der vorab bekannte Arbeitspunkt aus N93. Die Wahl des Ortes, des Arbeitspunktes und der Steigung eins ist explorativ. In dieser Spalte liegen drei eigene Vorgänger im Abstand 1,2,3 sowie A₀ im Abstand 3. Von jedem Armende aus liegen bereits A₀, B₀, B₁ und B₂ strikt dazwischen. Somit ist D = (1−36+144+9)/256 und w* = k(137/2+D).

Bei Variation von w ändert sich die Ausgangskoordinate O(α)q⁻. Der zusätzliche Ableitungsterm ist

    −(p⁺)ᵀ O′(α)q⁻ = −det(x,y) = −det(a,b) = σ S C³ = σ·108/625.

Hier bedeutet det(a,b) = q_a p_b − p_a q_b. Beide eingehenden Zustände erfuhren denselben Drehwinkel von 3h Vierteldrehungen, der lokale B-Zustand ausserdem den Faktor C³ und der A-Kanal den Faktor S. Die Determinante ist deshalb vom Winkel am Kontakt unabhängig. Die Rechnung gilt auch nach der Verschiebung des Arbeitspunktes. Bei gehaltenen Stationszeiten, je Versuch vorwärts berechneten und in der Variation festgehaltenen Ausgangsranddaten und denselben vorbereiteten Eingängen ergibt die Gewichtsvariation exakt

    2048 (w−w*) + σ·108/625 = 0,     Δw = −σ·27/320000.

Das korrigierte Gewicht bleibt in (0,1). Alle anderen Gewichtsgleichungen bleiben unverändert. Der Gerätebeitrag zur Zeitvariation ist bei partieller Ableitung nach t weiterhin null. Der geänderte X6-Spaltenwert bewirkt dagegen

    ΔR_A₀ = (3/16) Δw,     ΔR_B₃ = −(34/16) Δw.

Die Änderungen an allen fünf Orten summieren sich zu null. Insbesondere müsste die Stütze des früheren A₀ für die geänderte gemeinsame Lösung eine andere Last tragen. Hier werden abgeschlossene Randwertprobleme verglichen. Aus dieser Rechnung ergibt sich kein in die Vergangenheit übermitteltes Signal. Für ein geschlossenes Modell fehlen die physikalische Begründung der Zusatzwirkung, die Dynamik der Stützen und ihre Energiebilanz. Die X6-Zeitdaten wurden nicht frei entwickelt.

## Rechenumfang

[test.py](test.py) prüft acht Kombinationen von Frequenz, Bit und Empfängereinstellung mit rationalen Zahlen. Es kontrolliert die stationären Übergänge, den ersten Unterschied und die Energie jeder Ebene. Für die gewichtsabhängige Erweiterung prüft es die Spalten, die winkelunabhängige Ableitung und die geänderten Reaktionen exakt. Die fortgesetzte Bewegung bei beliebigem Winkel in B₃ lässt sich ohne Rundung prüfen. Der Kontakt wird nur einmal durchlaufen. Alle späteren Koordinaten und Impulse sind daher affin in cos α und sin α. Die Energiereste an den Schnitten sind trigonometrische Polynome vom Grad höchstens zwei. Nach Multiplikation mit exp(2iα) sind sie gewöhnliche Polynome vom Grad höchstens vier in exp(iα). Fünf verschiedene Nullstellen genügen. Für jedes Paar aus Bit und Frequenz rechnet das Programm den gesamten Lauf mit den vier Achsenpunkten des Einheitskreises und (3/5,4/5) nach. Das ergibt 300 Schnittprüfungen einschliesslich der wiederholten Grundeinstellung. So ist die Bilanz auch beim korrigierten Winkel exakt gesichert. Die fünf Winkel dienen der Interpolation. Nur der berechnete Winkel α₀ + Δw erfüllt hier die gekoppelte Vorschrift. [Laufprotokoll](Lauf.txt)
