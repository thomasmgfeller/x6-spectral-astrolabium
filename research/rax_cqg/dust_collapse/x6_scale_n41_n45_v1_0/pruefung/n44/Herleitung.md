# N44 · Wann wirkt das Gewicht auf die Uhr zurück?

## Gesetz und lokaler Lösungsbereich

In N37 ändert eine andere Anfangssteigung nur das Gewicht und die Reaktionen. Wir testen eine neue konstitutive Annahme. Die direkte Abweichung eines frei variierten Gewichts vom Referenzwert b trägt quadratisch zur Wirkung bei. Das ist die einfachste glatte Korrektur mit verschwindender erster Ableitung am Sollpunkt und endlicher, konstanter zweiter Ableitung. Der Beitrag +k(w−b)²/2 zu −wF/2 hebt die reine Multiplikatorrolle auf. Das Vorzeichen ist eine Modellwahl. Für k≠0 erhält man nach Elimination −bF/2−F²/(8k). Weder eine positive physikalische Energie noch eine Materiegleichung aus S1 ist damit hergeleitet. Die neue Konstante k, das Sollgewicht und die Zweigwahl sind Eingaben. Es gibt kein neues fortgeschriebenes Feld. Gewicht, Ladung und geeichte Masse sind zu unterscheiden.

Mit aᵢ=tᵢ−t₀, d=y−t₀, B=Σcᵢaᵢ, C=(19+Σcᵢaᵢ²)/2 lauten die zwei Stationaritätsbedingungen und ihre gemeinsame Konsequenz

    F=2(C−Bd)=2k(w−b),    p₀=8dw,
    Bd²−(C+kb)d+kp₀/8=0.

Wir verlangen d>a₃, 0<w<1 und eine einfache Wurzel. Lokal bei B=1, p₀=4 und b=1/8 sind die Wurzeln 4 und kb. Bei k=2048 sind beide zulässig. Der zweite Zweig mit d=256 und w=1/512 ist durch Stationarität allein ebenso möglich. Die kleinere Lösung lässt sich aus den vier Zeiten und vier Steigungen ohne spätere Daten berechnen. Nur sie wird im Dauertest fortgesetzt. Bei kb=4 kollidieren die Wurzeln. Keine Aussage für den singulären Übergang.

Die bisherigen Randreaktionen rᵢ=cᵢw(y−tᵢ) ändern ihre Form nicht. p₀+r₀=0, q=(p₁+r₁,p₂+r₂,p₃+r₃,−Σrᵢ). Der letzte Term ist Bw. Die Summe P bleibt erhalten. Das Moment wird

    u·q−t·p=−Σ rᵢ(y−tᵢ)=19w−2kw(w−b).

Damit ist die Gegenreaktion enthalten. Die zusätzliche Momentänderung wäre im physikalischen Modell zu erklären. Die neue Wirkung liefert q·du−p·dt als exaktes Differential des stationären Schrittbeitrags und erhält deshalb die Zweiform. Für k≠0 gibt es eine echte Rückkopplung. Am Referenzpunkt ist ∂y/∂p₀=−k/(32−8kb), im unveränderten Modell null.

## Herleitung und unabhängige Kontrolle des Spektrums

Am Einheitsraster mit p=(32,−16,2,1)b sei g=kb. Die linearisierten Gleichungen lauten für D=(4,3,2,1)

    Y=−ΣcᵢDᵢ δtᵢ,  δy=Y−kδw,
    (32−8g)δw=δp₀−8b(Y−δt₀),
    δrᵢ=cᵢ[Dᵢδw+b(δy−δtᵢ)].

Zur Herleitung über die innere Gleichung nummeriere die Koeffizienten nach Abstand j=1…4 als l=(1,−9,16,−8). Bei Moden δtₙ=Tzⁿ, δwₙ=Wzⁿ ist A(z)=Σ lⱼ j(1−z⁻ʲ). Die Gewichtsvariation gibt kW=A(z)T. Die Uhrvariation an einem inneren Ort summiert die Beiträge beider Richtungen. Sie ergibt bΣlⱼ(2−zʲ−z⁻ʲ)T+A(1/z)W=0. Somit verschwindet gΣlⱼ(2−zʲ−z⁻ʲ)+A(1/z)A(z). Für x=(z+1/z)/2 führt Ausmultiplizieren auf 2(x−1)H(x) mit

    H(x)=g(64x³−46x+1)−(256x³+192x²−1276x+1189).

Der Test bildet davon getrennt den achtzeiligen Randübergang J und prüft det(zI−J)=(z−1)²z³H(x)/(8g−32) an neun Stellen je Parameter. Beide Seiten sind Polynome vom Grad acht, die Prüfung ist exakt und enthält g=0. Die Zweiform wird auf allen Basispaaren kontrolliert.

Bei g=256 hat H drei einfache Wurzeln in (−0,76;−0,75), (−0,10;−0,09), (0,85;0,86), jeweils durch Vorzeichenwechsel. Die sechs zugehörigen verschiedenen z haben Betrag eins. Die Einheitsmode umfasst die Translation und eine Drift. Die gleichförmige Familie mit Lücke s erfüllt w(s)=b+19(1−s²)/(2k), P(s)=19sw(s). Ihre Ableitung erzeugt pro Schritt eine weitere gemeinsame Verschiebung. P′(1)=19(b−19/k)≠0. Fixieren von P entfernt die Driftrichtung, der Quotient die Translation. Der reduzierte lineare Übergang hat daher beschränkte Potenzen. Dämpfung folgt daraus nicht. Bei g=8 und 64 weist die negative Diskriminante ein nichtreelles x-Paar nach, also auch wachsende Moden. Der Vorversuch beeinflusste die Parameterwahl. Die Aussage betrifft nur die Umgebung dieser gleichförmigen Kette und keine unendliche nichtlineare Stabilität.

## Ein hinreichender Bereich statt eines Einzelwerts

Der nachträgliche Test wertet die vier affinen Funktionen exakt aus. Es gilt

    H(−1)=−17g−2401,   H(−1/2)=16g−1843,
    H(1/2)=−14g−631,   H(1)=19g−361.

Für jedes g>1843/16 sind die Vorzeichen −,+,−,+. Somit gibt es in jedem der drei offenen Teilintervalle genau eine einfache Wurzel. Da g>19, ist auch P′(1) ungleich null. Für festes b=1/8 genügt also k>1843/2 für beschränkte lineare Potenzen im reduzierten System auf dem Zweig d=4 am Raster. Dies ist eine hinreichende Schranke. Der nichtlineare Belastungstest betrifft ausschliesslich k=2048.
