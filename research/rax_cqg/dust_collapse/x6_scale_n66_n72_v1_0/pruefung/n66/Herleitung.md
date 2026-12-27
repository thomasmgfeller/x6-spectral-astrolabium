# N66 · Welche Abstände lassen dauerhaftes Wachstum zu?

27. Dezember 2026 · Interne mathematische Prüfung im Modell von N61

**Ergebnis.** Die Kettenschranke der [Ausgangsnotiz](X6_Kettenschranke.pdf) hält der Nachrechnung stand. Bei einer erhaltenen rechten Reaktionssumme P oberhalb von Pmax scheiden alle unendlichen Folgen mit nach oben beschränkten Lücken aus. Das umfasst jede schliesslich periodische Lückenfolge. Die Notiz lässt die Existenz einer unendlichen Lösung mit unbeschränkten Lücken offen.

**Neue Ergänzung zum Grenzfall.** Bei P = Pmax konvergiert jede beschränkte unendliche Lückenfolge zum optimalen Abstand ℓ. Jede periodische Folge bei diesem Wert muss somit gleichförmig sein. Für unbeschränkte Folgen bei Gleichheit gilt dieselbe notwendige Wachstumsschranke wie oberhalb des Maximums. Die Unterscheidung bezieht sich auf die Lücken zwischen Uhren, nicht auf die absoluten Uhrzeiten.

## 1 · Annahmen und Variation

Die Ausgangsfassung ist [N61](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/pruefung/n61/Herleitung.md). Es gilt die reine Kette mit streng steigenden dimensionslosen Zeiten. Der nächste Ort koppelt genau an die vier letzten. Ältere Zeiten und Gewichte bleiben fest. Eine Uhr scheidet mit Reaktion null aus. Zusätzliche Eingriffe oder Querbeiträge auf diesem Abschnitt sind ausgeschlossen. Die Zusatzwirkung von N44 ist eine Annahme. Alle Wurzelwahlen, auch Wechsel, sind zugelassen, sofern sämtliche Gleichungen gelten.

Sei v der Vektor der vier offenen Zeiten, älteste zuerst. Der neue Ort x > v₄ trägt mit H = 19/3528 und c = (−8,16,−9,1) den Term

    D = Σᵢ cᵢ(x−vᵢ)²
    L = −w(19+HD)/2 + 1024(w−1/8)².

Aus 2∂L/∂w = 0 folgt 4096w = 531+HD. Erforderlich ist 0 < w < 1. Die Reaktionen sind die Zeitableitungen von L geteilt durch H. Die älteren Orte erhalten rᵢ = cᵢ w(x−vᵢ). Der neue Ort erhält −Σᵢ rᵢ = w Σᵢ cᵢvᵢ, da die Koeffizienten zu null summieren. Die Freigabe p₁ + r₁ = 0 ergibt 8w(x−v₁) = p₁. Damit gilt

    v′ = (v₂, v₃, v₄, x)
    p′ = (p₂+r₂, p₃+r₃, p₄+r₄, −Σᵢ rᵢ)
    P′ = Σᵢ p′ᵢ = Σᵢ pᵢ = P
    v′·p′ − v·p = Σᵢ (vᵢ−x) rᵢ = −wD.

Die Reaktionssumme am rechten Rand ist eine Modellgrösse. Eine Bilanz des gesamten Systems umfasst auch den linken Rand.

## 2 · Normierung und Zertifikat

Bei Abstand s ist D = −19s². Die stationäre rechte Reaktion der gleichförmigen Familie aus N61 ist s w (32,−16,2,1). Deshalb ist P(s) = 19s(531−19Hs²)/4096. Das Vorzeichen der Ableitung wechselt beim einzigen positiven Maximum von positiv zu negativ.

    ℓ² = 531/(57H)
    C = 531ℓ²/(57·4096)
    Pmax = P(ℓ) = 722C/ℓ = √(2445447753/524288) ≈ 68,29583756.

Der optimale Punkt erfüllt 0 < w = 354/4096 < 1. Der mit konstantem Abstand ℓ vorbereitete N61-Rand erreicht die Schranke. Für den synchronen Fünferstart mit Einzelstrang und gelungener Freigabe genügt laut [N63](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/x6_scale_n61_n65_v1_0/pruefung/n63/Herleitung.md) schon r+s ≥ 57/200 für P > Pmax. Dort bezeichnen r und s die beiden anfänglichen Lückenfaktoren. Die Bedingung ist hinreichend, ihre Umkehrung gilt hier nicht als vorausgesetzt.

Sei uₙ die jüngste Zeit nach Schritt n. Setze gₙ = (uₙ−uₙ₋₁)/ℓ, (a,b,c,d) = (gₙ,gₙ₋₁,gₙ₋₂,gₙ₋₃). Für ein Dreierpolynom J sei ΔJ = J(a,b,c)−J(b,c,d). Die vier Rückwärtsabstände ergeben

    f = −D/ℓ² = −a² + 9(a+b)² − 16(a+b+c)² + 8(a+b+c+d)²
    w = 531(57−f)/(57·4096)
    −wD = C(57f−f²).

S bezeichnet die Summe der 33 Terme k·m·q² aus Seite 3 der Notiz, geteilt durch 114829656. Alle k sind strikt positiv und jedes m ist ein Monom der nichtnegativen Abstände. Daher gilt S ≥ 0 auch auf dem abgeschlossenen Orthanten. Die vollständige [Maschinenfassung](X6_Kettenschranke.py) bestimmt S ohne gerundete Koeffizienten.

Für F = f²−57f+722a und R = F−S gilt exakt

    G(a,b,c) = R(a,b,c,0)+R(b,c,0,0)+R(c,0,0,0)
    F = ΔG + S.

Der Originalprüfer bestätigt die Differenzidentität auf dem kartesischen Produkt von fünf Stützstellen in vier Richtungen. Grad höchstens vier pro Variable genügt für exakte Interpolation. Unser [Gegenprüfer](test.py) liest die Terme von S als Syntaxbaum, kontrolliert Faktorvorzeichen, Monome, Quadrate und Grad und operiert separat auf rationalen Koeffizienten. Er rekonstruiert G von der anderen Seite. Bei G(0,0,0) = 0 muss auch G(a,b,c) = −R(0,a,b,c)−R(0,0,a,b)−R(0,0,0,a) gelten. Die Rückverschiebung der Monome liefert 34 von null verschiedene Koeffizienten und ein exakt verschwindendes Residuum. Beide Wege verwenden dasselbe Zertifikat. Dies ist eine unabhängige Rechenmethode innerhalb des Projekts.

## 3 · Endliche Bilanz und Übergang zur unendlichen Folge

Schreibe Bₙ = v·p−uₙP für das zentrierte Moment nach Schritt n. Dieses B entspricht der Notiz. Die gleichnamige lineare Koeffizientensumme in N61 wurde oben ausgeschrieben. Es gilt

    ΔB = C(57f−f²) − Pℓa
    Eₙ = Bₙ + C G(gₙ,gₙ₋₁,gₙ₋₂)
    Eₙ − Eₙ₋₁ = −(P−Pmax)(uₙ−uₙ₋₁) − C Sₙ.

Für beliebige n > j im reinen Kettenabschnitt folgt damit

    Eₙ = Eⱼ − (P−Pmax)(uₙ−uⱼ) − C Σ_{i=j+1..n} Sᵢ.

Diese Identität benötigt keine obere Schranke an Abstände und keine Periodizität.

Nach dem Anlauf entstehen die vier Reaktionen aus den letzten sieben Lücken. Die älteste noch offene Uhr wurde drei Schritte zuvor aus vier Vorgängern gebildet. Bei ihrer Geburt betrug die Reaktion minus die Summe der vier damaligen Änderungen. Danach kamen höchstens drei weitere Beiträge hinzu. Analoges gilt für die übrigen offenen Uhren. Die Formeln sind stetige Polynome in den sieben Lücken, auch wenn man für Grenzargumente einzelne Lücken gegen null gehen lässt.

**Für P > Pmax.** In einer unendlichen Lösung müsste uₙ gegen unendlich wachsen. Andernfalls ginge jede Lücke gegen null und damit jede offene Reaktion gegen null, im Widerspruch zu P > 0. Die Bilanz erzwingt also Eₙ → −∞. Eine unendliche Teilfolge von nach oben beschränkten Siebenerfenstern würde dort alle Reaktionen, die relativen Zeiten vᵢ−uₙ und G beschränken. Dies widerspricht dem Grenzwert von Eₙ. Somit geht das Maximum der letzten sieben Lücken gegen unendlich.

**Für P = Pmax und unbeschränkte Lücken.** Zeile 33 enthält ein positives Vielfaches von d(a+d−2)². Entlang einer Teilfolge mit d → ∞ gehen diese Beiträge gegen unendlich. Die Summe der nichtnegativen Sᵢ divergiert. Daher gilt auch hier Eₙ → −∞ und der gleiche Schluss für Siebenerfenster.

## 4 · Untergrenze für die kumulierte Quadratsumme

Zähle ab einer festen Stelle des reinen Abschnitts und setze Aₙ = Σ_{i=1..n} gᵢ². Geht das Maximum der letzten sieben Lücken gegen unendlich, enthält für jede Zahl M > 0 jeder hinreichend späte disjunkte Siebenerblock mindestens ein Quadrat grösser als 7M. Damit folgt Aₙ/n → ∞. Für die zweite geprüfte Polynomidentität gilt

    K(a,b,c) = −a²−8c²−16ac−16bc
    f = a²+2ab+16ad+ΔK
    24(a²+b²+c²)+K = 15a²+16b²+8(a−c)²+8(b−c)² ≥ 0.

Da f < 57 aus w > 0 folgt, erhält man nach Summation und Fortlassen von 2ab und 16ad

    Aₙ ≤ 57n + O(1) + 24(Aₙ−Aₙ₋₃).

Der feste Anfangsterm ist unabhängig von n. Schliesslich gilt 57n + O(1) ≤ Aₙ/2. Daher gilt für alle hinreichend grossen n

    Aₙ ≥ (48/47) Aₙ₋₃.

Dies ist eine notwendige exponentielle Untergrenze der kumulierten Summe. Sie gibt keine Einzellückenrate an. Weder die Ausführung einer lokalen Zweigwahl noch die Existenz eines solchen entweichenden Pfades folgt daraus.

## 5 · Grenzfall mit beschränkten Lücken

Bei P = Pmax und beschränkten Lücken ist Eₙ nach unten beschränkt. Die Bilanz liefert Σ Sᵢ < ∞ und damit Sₙ → 0. Die nichtnegativen Nullstellen von S lassen sich anhand weniger Tabellenzeilen bestimmen.

- Für d > 0 erzwingen die Zeilen 31 bis 33 die Gleichungen 2a+b+d = 4, a+b+c+2d = 5 und a+d = 2. Daraus folgt b = d und c = 3−2d. Der Fall a = 0 würde d = 2 und c = −1 verlangen. Also ist a > 0. Zeile 15 erzwingt d = 1 und damit a = b = c = 1.
- Für d = 0 ergibt Zeile 15 zunächst a = 0. Zeile 12 ergibt dann −c² = 0 und Zeile 1 ergibt b² = 0.

Direktes Einsetzen bestätigt beide Nullstellen. Jedes konvergente Teilstück im Sinn einer Teilfolge von Siebenerfenstern hat im Grenzwert vier überlappende Viererfenster mit S = 0. Wegen der Überlappung bestehen die sieben Werte vollständig aus Nullen oder vollständig aus Einsen. Das Nullfenster würde P = 0 ergeben. Da die Fenster beschränkt sind und somit jede Teilfolge eine konvergente Teilfolge besitzt, bleibt allein der Grenzwert aus sieben Einsen. Folglich konvergiert der wirkliche Abstand uₙ−uₙ₋₁ gegen ℓ. Dies beweist weder Stabilität unter Störungen noch die Erreichbarkeit dieses Grenzwerts aus dem Fünferstart.

## Nachrechnung und Grenze

Im Ordner n66 mit Python 3.12 und Standardbibliothek ausführen.

    python -IBS test.py

[Protokoll](Lauf.txt) · Keine Zufallsziehung. Der Prüfer deckt die Algebra inklusive der aus der Wirkung differenzierten Übergangsregel und die zitierten Tabellenzeilen ab. Der Grenzübergang ist ein mathematisches Argument im Text. Keine externe Replikation, physikalische Eichung oder P3-Freigabe. Die kosmische Expansion folgt aus keiner der obigen Wachstumsschranken.
