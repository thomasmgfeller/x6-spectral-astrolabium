# N199–201 · Eine Verbindung für mehrere Paare

[Prüfer](test.py) · [Protokoll](Lauf.txt) · [Getrennte Rechnung](../kontrolle/Herleitung.md) · [Voraussetzungen](../Plan.md)

## N199 · Welcher Beitrag muss ersetzt werden?

Die vier Stammzeiten −5/4, 0, 1, 2 und die Gabelzeit 3 leiten zwei Arme mit je neun Uhren 4 bis 12 ein. Die Zeilen 00020, 02002, 00600, 20020, 02000 geben die Anzahlen der Ketten je Elternkombination mit Rängen 5 bis 9 an. Jede Kette besteht aus e, f, g mit Zeiten 13, 13+x, 13+y. Für x=1/64 wird y wie in N169 zwischen x und 1/4 durch Halbierung bestimmt. Bei Elternabständen a,b lauten die normierten Gewichte

    U = 69/2 − 2(a+b)
    V = 73/2 − a² − b² − 2(a+b)x − x²
    W = 73/2 + (y−x)² − 9y² + 8[(a+y−1)²+(b+y−1)²]
    B = 2U + xV − 9yW.

B fällt auf dem Intervall streng, da W und seine y-Ableitung positiv sind. Die Tests trennen die Vorzeichen an den Enden. B=0 entlastet e. Bei den sechs Ketten mit a=b=3 ergibt sich y≈0,04855757580528035.

Für n strikte Zwischenorte ist c(n) der entsprechende Eintrag von (1,−9,16,−8,0,…). Bei z=1062/137 und s=z²/4096 gilt für freie Gewichte und die hier variierten Zeiten

    Mⱼ = 137/2 + Σᵢ c(nᵢⱼ)(tⱼ−tᵢ)²,    wⱼ = z Mⱼ/4096
    S*/s = const. − Σⱼ Mⱼ²/4,         Rᵢ = ∂(S*/s)/∂tᵢ.

Die Summen laufen über die strikte Vergangenheit bzw. die freien Terme. Die vier Stammgewichte bleiben vorgegeben und berühren keine neue Differenz. Pro Relation trägt ein neuer Term j bei i den Betrag mit Vorzeichen c(nᵢⱼ)(tⱼ−tᵢ)Mⱼ und bei j dessen Negatives bei. Die Summenregel für die Änderungen inklusive der neuen Orte folgt paarweise. Das ist Translationsinvarianz, keine mechanische Energie- oder Impulsbilanz.

Stand 77 umfasst 23+3·18 Orte. Ein festes h mit Abstand t=1/4 ab 13 über beiden g eines Paars erzeugt Stand 78. Alle alten Zeiten, Gewichte und Relationen bleiben erhalten. Je Paar folgen k nur auf h und ℓ nur auf k, mit Zeiten 13+v und 13+w. Ein einziger Seitenort p mit Zeit 13+u folgt direkt auf r verschiedene e der sechs passenden Ketten. Die ausgewählten Paare sind vollständig enthalten. Zwischen p und jedem f,g,h,k,ℓ besteht keine Relation.

    H = 137/2 + 2[(t−y)²−9(t−x)²+16t²]
    Eₕ = 16tH, Fₕ = V(6+x)+W(y−x)−9(t−x)H, Gₕ = −W(32−x+8y)+(t−y)H
    K = 137/2+(v−t)²+2[−9(v−y)²+16(v−x)²−8v²]
    L = 137/2+(w−v)²−9(w−t)²+2[16(w−y)²−8(w−x)²]
    E = Eₕ−8vK+uMₚ,  F = Fₕ+16(v−x)K−8(w−x)L,  G = Gₕ−9(v−y)K+16(w−y)L.

Für E,F,G zählt je ein Zweig. Zwischen A₇ und p liegen genau r Ereignisse, zwischen A₆ und p genau r+1. Dasselbe gilt für B. Frühere Vorgänger haben noch grössere Intervalle. Ab r=4 verschwinden alle Armterme identisch, ebenso bei h,k,ℓ wegen mindestens sechs Zwischenorten ab A₇ bzw. B₇. Es bleibt Mₚ=137/2+r u². Für drei e wäre Mₚ=137/2+3u²−16(u+3)²<0. Bei zwei e ergibt sich 201/2+64u+18u² und die Armänderung von N192. Vier ist daher die kleinste Elternzahl **für p nur über solchen e mit beiden Ziel-e und unverändertem k,ℓ-Aufbau** bei geschützten Armen.

## N200 · Gemeinsame Nullstelle und Bilanz

Das Programm rechnet mit rationalen Intervallen. Die Mittelpunkte der v- und w-Intervalle sind 2,3796654451461650308722824 und 2,5305399618585841617343901, die Radien 10⁻¹⁹ und 5·10⁻¹⁹. Für jedes y in seiner Klammer gilt auf dem Rechteck L>0, L_w>0 und w>y. Der Prüfer belegt G<0 und G>0 auf den beiden w-Flächen. Wegen G_w>0 existiert eine eindeutige stetige Wurzel w(v). Auf den v-Flächen wechselt

    2F+G = 2Fₕ+Gₕ+(23v−32x+9y)K−16(y−x)L

gleichmässig von negativ zu positiv. Entlang w(v) liefert der Zwischenwertsatz somit F=G=0. Die absoluten Abstände der Intervallgrenzen von null sind grösser als 9,6·10⁻¹⁶ bzw. 4,7·10⁻¹⁷. Ein anfänglich breiteres w-Intervall mit Radius 3·10⁻¹⁸ gab bei der direkten Intervallauswertung kein klares Vorzeichen für 2F+G. Beim engeren Rechteck wurden alle vier Flächen erneut geprüft.

Nun liegt T=8vK−Eₕ strikt zwischen 929 und 930. Für r=4,6 wächst u(137/2+r u²) streng von einem Wert unter 929 bei 4 zu einem Wert über 930 bei 6. Also gibt es genau ein u in (4,6) mit uMₚ=T und E=0. Dabei bleibt Mₚ<284,5<4096/z. Der Test schliesst alle betroffenen Gewichte und Zeiten ein. Die Zahlen im Text sind gerundet. Das Vorzeichenargument sichert Existenz, nicht die kleine Grösse eines Rundungsrests.

| Paare | r | Orte | u | wₚ | Zielnullen | zusätzlich belastete e | unberührt ab 77 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 81 | 5,227916417603 | 0,336539040358 | 6 | 2 | 69 |
| 2 | 4 | 84 | 5,227916417603 | 0,336539040358 | 12 | 0 | 65 |
| 3 | 6 | 87 | 4,667115851000 | 0,376977566107 | 18 | 0 | 59 |

Unverändert bleiben A₆ und B₆ bei je +22324,012998 sowie A₇ und B₇ bei je +18043,641896. Die Nebenlasten im ersten Fall betragen je +T. Für jedes Paar sind die Endwerte h≈−2570,709006, k≈+160,881587 und ℓ≈−2213,013274. Das erste h war bereits an Stand 78 vorhanden und ändert sich. Am gemeinsamen p gilt −rT≈−3718,605243 oder −5577,907865. Nur die ausgewählten Tripel sind entlastet. Kein Mittel über Alternativen wurde verwendet.

Das Programm wiederholt den Ausschluss von höchstens zwei Anbauten aus [N193](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d319a3a19affafc011df8632141c55d3a6e710c6/research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/pruefung/ausgleich/Herleitung.md). Je Geburt ist der Schnitt mit e,f,g,h ein Anfangsstück. 25 unvergleichbare und 15 vergleichbare Paare solcher Stücke decken die Fälle ab. Für jedes Muster bleibt eine lineare Kombination der drei Reaktionen positiv. Pro Gewicht ist jeder Zusatz affin in der neuen Zeit. Geprüft werden unterer Rand und Steigung. Beim verketteten doppelten Anschluss nach g muss die erste Zeit für einen Ausgleich grösser als t sein, sonst reicht der erste positive Beitrag zu G nicht aus und der zweite ist negativ. Somit sind drei Anbauten ab 78 für die sechs Zielnullen plus vier unveränderte Armreaktionen minimal, wenn andere Lasten zulässig sind. Keine Minimalität für die 84er und 87er Konstruktion oder eine andere Dynamik.

## N201 · Ableitungen und Störung

Nur die 6, 12 oder 18 Zielzeiten werden variiert. Auf fester Ordnung folgen die freien Gewichte ihrer stationären Gleichung. Zu jeder Differenz q=tⱼ−tᵢ gehört deren Gradient d im Zielraum. Mit b=Σc q d ist der Beitrag zu dessen Hesse-Matrix −2bbᵀ−MⱼΣc ddᵀ. Rationale Intervall-Elimination mit nach aussen gerundeten Schurkomplementen schliesst null für jeden Pivot aus. Die Trägheiten (negativ, positiv) sind (4,2), (8,4), (12,6). Der Seitenort sieht kein f. Die Richtungen gleicher bzw. entgegengesetzter Verschiebung beider f im ersten Paar behalten die Krümmungen −13930,481276 und +789,042067 bei Richtungsnorm √2. Es sind lokal isolierte Sattelpunkte im jeweiligen Zielraum. Eine Kinetik ist nicht vorgegeben.

Bei u→u+δ ändern sich alle r betroffenen e um (137/2+3r u²)δ+3r uδ²+rδ³. Bei δ=0,001 ergeben sich +0,396536 bzw. +0,460659, p ändert sich um das negative r-Fache. Diese Störung setzt das Gewicht erneut stationär. Vorgegebene Gewichte bei derselben Variation wären eine andere Rechnung.
