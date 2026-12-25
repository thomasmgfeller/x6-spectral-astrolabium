# N16 · Wächst oder schrumpft die Zahl der Orte?

**Die neue Regel reagiert auf veränderte Anfangsvernetzung. Die Zahl der Orte je Höhe wächst bei den Defektsaaten beschleunigt. Der in N15 eingeführte Strukturwert ist keine erhaltene Ladung.**

## Ein Satz für beliebige Schrittlänge

Im [Modell von N15](../n15/Herleitung.md) sei nₜ die Zahl der Orte in Höhe t, dᵥ der Grad eines Knotens im einfachen Graphen Gₜ und Dₜ = Σᵥ(dᵥ − 2)²/2. Die Anzahl der Kanten von Gₜ ist nₜ₊₁. Jedes Paar inzidenter Kanten hat genau einen gemeinsamen Endpunkt. Das Zählen an allen Endpunkten liefert

    nₜ₊₂ = Σᵥ dᵥ(dᵥ − 1)/2
    Σᵥ dᵥ = 2 nₜ₊₁
    nₜ₊₂ = Dₜ + 3 nₜ₊₁ − 2 nₜ.

Für die erste Differenz bₜ = nₜ₊₁ − nₜ folgt

    bₜ₊₁ = 2 bₜ + Dₜ
    bₜ₊₁ − bₜ = bₜ + Dₜ.

Ist n₁ = n₀ = m und D₀ > 0, gilt b₀ = 0 und b₁ = D₀. Da Dₜ ≥ 0 ist, folgt bₜ ≥ 2^(t−1) D₀ für alle t ≥ 1. Die zweite Differenz ist schon ab t = 0 strikt positiv. Damit wächst nₜ ab dem Übergang von Höhe 1 nach 2 strikt. Jeder endliche Schritt ist für endliche Saaten wohldefiniert. Für die Kreisprobe bleibt der Kantengraph ein Kreis derselben Länge.

Diese Aussage betrifft die Schichtgrösse. Sie beschränkt keine beliebigen Flächenleser. Auch ein im Kreis gezählter Umfang oder eine Fläche mit physikalischer Einheit ist damit noch nicht bestimmt.

## Exakte Reichweite der Variation

Hänge an einen Kreis mit m−d Knoten einen Weg aus d Kanten an einem einzigen Knoten an. Die getesteten m sind 12, 24, 48 und 96. Für jedes m läuft d von 1 bis m−4. Alle 164 Defektfälle besitzen identische Anfangsdaten (n₀, n₁, D₀) = (m, m, 1) für dasselbe m und sogar dieselbe anfängliche Gradverteilung. Der Ort des Ansatzes ist wegen der Kreissymmetrie unerheblich. Die Grösse m−d des Kreises bleibt in der vollen Inzidenzordnung ablesbar.

| Überschuss nₜ − m für t = 0 bis 5 | m = 12 | m = 24 | m = 48 | m = 96 |
|---|---:|---:|---:|---:|
| 0, 0, 1, 4, 14, 59 | 1 | 1 | 1 | 1 |
| 0, 0, 1, 5, 20, 97 | 1 | 1 | 1 | 1 |
| 0, 0, 1, 5, 21, 105 | 1 | 1 | 1 | 1 |
| 0, 0, 1, 5, 21, 106 | 5 | 17 | 41 | 89 |

Die Einträge zählen Weglängen. Es gibt kein Zufallsmass und keine Stichprobenunsicherheit. Das Variationsintervall für n₅ ist je Grösse [m+59, m+106]. Wer nur n₀, n₁, n₂ und D₀ kennt, macht bei einem gemeinsamen reellen Schätzwert mindestens einmal einen absoluten Fehler von 47/2 oder mehr. Der Mittelpunkt erreicht diese Schranke. Der Ausschluss gilt für die verdichteten Eingaben. Eine Rechnung mit der vollständigen Anfangsordnung kann hier jeden späteren Wert bestimmen.

Für das kurze Blatt ist die relative Änderung an Höhe 5 gleich 59/m. Sie beträgt 491,67 %, 245,83 %, 122,92 % und 61,46 % in aufsteigender Grössenfolge. Das Ziel gleicher relativer Reaktion verfehlt die Regel. Die Variation hält die Zahl der anfänglichen Defekte fest. Hieraus folgt kein Kontinuumsgrenzwert bei fester Massendichte. Dₜ entwickelt sich beim Blatt über 1, 1, 4, 25, 225 bis 3208. Beim Weg aus drei Kanten erreicht der Wert 9275. Eine direkte Gleichsetzung mit einer auf jeder Höhe erhaltenen Gesamtmasse scheitert.

## Gegenrechnung und Abgrenzung

Für alle 168 Entwicklungen werden Umbenennungen auf die Kantengraphen fortgesetzt. Ein Verfahren gruppiert Kanten an Knoten, das andere prüft alle Paare auf Schnitt. Der Test vergleicht die Nachbarschaften vollständig. Der Grad einer zur Kante xy gehörenden Geburt beträgt dₓ + dᵧ − 2, da die Kante selbst an beiden Enden abgezogen wird. Der Prüfer vergleicht die Verteilung dieser Grade und die obige Rekursion mit den direkt erzeugten Schichten. Für d = 0, 1, 3 bestätigt zusätzlich der Ordnungsleser aus N15 die Ergebnisse.

Die frühere Perkolationsdiagnose betrachtete die mittlere Zahl der direkten Eltern einer einzelnen Geburt. Dort konnte die zweite Differenz negativ sein, während der Mittelwert noch zunahm. Hier sind die erste und zweite Differenz der neuen Grösse nₜ getrennt festgelegt. Beide Modelle haben unterschiedliche Wachstumsregeln und Messgrössen. Keines liefert schon die mitbewegte Flächenmessung oder Eigenzeit von N17.

[Plan](Plan.md) · [Programm](test.py) · [Lauf](Lauf.txt) · [N15](../n15/Herleitung.md)
