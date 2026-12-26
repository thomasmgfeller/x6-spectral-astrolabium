# N41 · Welche Instabilität folgt aus welcher Annahme?

**Befund.** Die offene Kette aus N37 verstärkt kleine Abstandsfehler. Das gilt quantitativ schon für die nichtlineare Gleichung. Die kanonische Zweiform allein erzwingt dieses Verhalten nicht. Ein anderer Kopplungskern lässt sogar einen exakt periodischen Zustand bis auf Zeitverschiebung zu. Beide Vergleichskerne ändern das Modell.

## Randableitungen im vollständigen Übergang

Wir rechnen auf der vorgegebenen Kette mit dem reduzierten Staubterm aus N37. Die vier Zeiten t sind aufsteigend. Ihre Randableitungen p sind die Steigungen der eingehenden Randfunktion. Der lokale Schritt fügt −wF/2 zur Wirkung hinzu, wobei

    dᵢ = y−tᵢ,     F = 19+Σ cᵢ dᵢ²,     gᵢ = cᵢ dᵢ,     G = Σ gᵢ.

Stationarität in w und t₀ gibt F=0 und p₀+w g₀=0. Wir benutzen einen regulären Zweig mit G g₀ ≠ 0, y>t₃ und 0<w<1. Für die Ausgangswerte gilt

    u = φ(t) = (t₁,t₂,t₃,y),     q = (p₁+w g₁,p₂+w g₂,p₃+w g₃,−w G).
    Σq = Σp,                    u·q−t·p = −w Σ cᵢ dᵢ² = 19w.

Alle drei unten geprüften Kerne erfüllen diese Bilanzen. Die zweite ist eine Momentbilanz in Modellgrössen. Aus ihr folgt keine physikalische Energiemessung.

Die Ableitung D von φ verschiebt die ersten drei Ausgabekoordinaten und hat als letzte Zeile a=g/G. Implizites zweimaliges Differenzieren von F=0 liefert mit den Koordinatenvektoren eᵢ die Hesse-Matrix H der neuen Uhr

    H = −Σ cᵢ (a−eᵢ)(a−eᵢ)ᵀ/G,     det D = −a₀.

Hier sind a und eᵢ im äusseren Produkt als Spalten geschrieben. Direkt nach Einsetzen ist Dᵀq=p. Die Zeitabbildung transportiert also die Randableitungen mit der inversen transponierten Ableitung. Für beliebige Änderungen h der Zeiten und r der Steigungen folgt

    δu = D h,      Dᵀ δq = r−q₃ H h.

Der zweite Term koppelt Zeitfehler in die Steigungen zurück. Aus der Symmetrie von H folgt Erhalt von δt·δ'p−δ't·δp. Die beiden Diagonalblöcke sind D und D⁻ᵀ. An einem Fixpunkt im mitbewegten Rahmen treten deshalb Eigenwerte zusammen mit ihren Kehrwerten auf. Eine strikte lineare Kontraktion aller freien Richtungen wäre unmöglich. Eigenwerte auf dem Einheitskreis und auch nichttriviale Jordanblöcke bleiben möglich. Auf einer fest vorgegebenen Randfunktion könnten r und h voneinander abhängen. Der Test aller acht Koordinatenrichtungen variiert die Präparation, er behauptet keine acht unabhängigen physikalischen Freiheitsgrade.

## K · Ursprünglicher Kern (−8,16,−9,1)

Am Einheitsraster t=(0,1,2,3) gilt y=4 und p=q=b(32,−16,2,1) für 0<b<1. Dabei sind w=b und a=(32,−48,18,−1). Ziehen wir nach jedem Schritt eine gemeinsame Zeiteinheit ab, wird der Zustand zum Fixpunkt. Die Ableitung bleibt dieselbe. Die beiden Determinanten sind −32 und −1/32. Der Uhrblock hat das charakteristische Polynom

    (λ−1)(λ³+2λ²−16λ+32).

Die gemeinsame Zeitverschiebung ist neutral, da Σa=1 und H·1=0. Ebenso ist die Änderung von b entlang der festen Familie neutral. Sie ändert die erhaltene Summe P um 19 δb. Bei festem P und nach Herausnahme der gemeinsamen Verschiebung verbleiben drei Abstandsrichtungen und ihre dualen Richtungen. Die lineare Umkehrung der Abstände aus N40 kontrahiert nach je drei Schritten um höchstens 19/32 in der Maximumsnorm. Damit liegen alle drei Vorwärtseigenwerte der Abstände ausserhalb des Einheitskreises. Für die dualen Eigenwerte gilt der umgekehrte Befund. Bei gestörten Zeiten kann der Term −q₃ H h die Steigungen trotzdem antreiben.

### Endlicher Bereich ohne Linearisierung

Seien x,v,z,s die vier aufeinanderfolgenden Abstände abzüglich eins. Die vier Abweichungen der Distanzen zur neuen Uhr sind

    E = (x+v+z+s, v+z+s, z+s, s).
    64x = 32v−4z−2s + Σ cᵢ Eᵢ².

Die zweite Zeile folgt durch Ausmultiplizieren von F=0. Für m=max(|x|,|v|,|z|,|s|) ist der letzte Term betragsmässig höchstens (8·16+16·9+9·4+1)m²=309m². Solange m≤1/32 gilt damit

    |x| ≤ ρ m,     ρ = (38+309/32)/64 = 1525/2048 < 3/4.

Im selben Bereich ist −G=1+8x−8v+z mindestens 15/32. Wegen ρ<1 kann bei m>0 der Betrag von x kein Maximum sein. Das Maximum M der jeweils drei jüngsten Abstandsfehler nimmt vorwärts also nicht ab. In drei Schritten scheiden alle drei alten Fehler aus. Für jeden von ihnen gilt die Schranke mit dem jeweils nachfolgenden Maximum, das höchstens das letzte Maximum ist. Damit

    Mₙ ≤ ρ Mₙ₊₃.

Ein von null verschiedener Anfangsfehler verlässt folglich in endlicher Zeit den Bereich oder ein Schritt wird zuvor unzulässig. Ein anschliessender Verstoss gegen die Zeitordnung ist daraus allein nicht ableitbar. Das Argument gilt für alle regulären Folgen in diesem Bereich, unabhängig von der Anfangssteigung. Die acht rationalen Kurzläufe und 81 Koeffizientenkontrollen überprüfen die Umsetzung.

## L · Beschränkte lineare Uhrabweichungen reichen nicht

Als Gegenkontrolle erhalten wir Σc=0 sowie den Einheitsabstand und wählen c=(−1,−1/2,0,3/2). Dies ist eine andere Wirkung. Bei b=1/8 ist p=q=(8,11,11,8)/16. Die letzte Zeile a=(1,3/8,0,−3/8) ergibt

    (λ²−1)(λ²+3λ/8+1).

Alle vier Nullstellen sind verschieden und haben Betrag eins. Die Potenzen des linearen Uhrblocks bleiben beschränkt. Für V=(1,−1,1,−1) ist DV=−V und VᵀHV=1. Mit h₀=V, r₀=0 und q₃=1/2 erhalten wir aus der vollständigen Tangente

    (−1)ⁿ V·rₙ = −n/2.

Die Projektion erreicht nach 32 Schritten −16. Dies belegt die unbeschränkte lineare Antwort der Randableitungen. Aus dieser Rechnung ziehen wir keinen nichtlinearen Stabilitätsschluss für L.

## R · Exakte Kontrolle gegen eine allgemeine Instabilitätsbehauptung

Der Kern (−19/16,0,0,0) gibt die Koeffizientensumme null auf. Der Zweig mit positiver Distanz erfüllt

    y = t₀+4,     w = 4p₀/19,     q = (p₁,p₂,p₃,p₀).

Voraussetzungen sind aufsteigende Zeiten mit t₃−t₀<4 und Steigungen in (0,19/4). Die drei Abstände und die vierte Lücke 4−(t₃−t₀) werden zyklisch vertauscht. Sie bleiben positiv. Alle vier Zeiten kehren nach vier Schritten bis auf +4 zurück, alle vier Steigungen exakt. Relativ zur mitbewegten Referenz mit konstanten Steigungen permutieren sich die Fehler. In der Maximumsnorm bleiben sie unverändert. Die 256 Eckproben liegen vollständig in diesem Bereich.

R bewahrt beide Bilanzen und die Zweiform, besitzt aber eine andere Wechselwirkung nur mit dem ältesten Ort. Diese mathematische Kontrolle erklärt weder die Auswahl eines Kerns noch eine autonome Geometrie. Sie stabilisiert die unveränderte N37-Gleichung nicht. Der Befund gilt ausschliesslich auf der vorgegebenen Kette. P3 bleibt gesperrt.
