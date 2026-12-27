# N69 · Welche räumliche Interpretation verträgt der wachsende Rand?

**Ergebnis.** Unbegrenztes Wachstum der Uhrfolge genügt für keine Bestimmung der Raumdimension. In zwei expandierenden Staubgeometrien sind sowohl dauerhaft getrennte Arme als auch vollständige Schichten mit beschränkten Zeitschritten unter den unten genannten Bedingungen ausgeschlossen. Eine feste Breite scheitert ausserdem an einem quantitativen vierdimensionalen Poisson-Test.

## 1 · Kausalordnung unter zusätzlicher Eichung

Wir testen die homogenen FLRW-Hintergründe aus [N15, Abschnitt 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/n15_kosmologische_expansion_v0_1/README.md). Wir setzen sie für die Rechnung als ganze expandierende Staubräume ohne Ausschnitt in die Zukunft fort. Das ist eine Hilfsannahme. Der isolierte Prüfball mit Schwarzschild-Aussenraum und seinem endlichen Prüfintervall ist davon getrennt.

Sei b der normierte Skalenfaktor, x = H₀(t−t₀) ≥ 0 und Ω gleich 1 oder 64/125. Wir setzen c = 1. Mit b(0) = 1 ergibt sich für den expandierenden Ast

    (db/dx)² = Ω/b + 1−Ω,
    b^(-1/2) ≤ db/dx ≤ 1,
    (1+3x/2)^(2/3) ≤ b(x) ≤ 1+x.

Die untere Abschätzung folgt durch Integration der Ableitung von b^(3/2). Im konformen Bild ist der räumliche Abstand in der zeitunabhängigen komovierenden Metrik in Einheiten 1/H₀ zu messen. Zwei Ereignisse mit x < y stehen genau dann in kausaler Beziehung, wenn ihr Abstand höchstens

    L(x,y) = ∫[x,y] ds / b(s)

ist. Die Notwendigkeit folgt aus der lokalen Lichtgeschwindigkeit. Die hinreichende Richtung verwendet eine kürzeste Raumgeodäte, die in der verfügbaren konformen Zeit durchlaufen wird. Beide vollständigen Raumgeometrien erlauben das. Wir verlangen, dass auch die Unvergleichbarkeit der diskreten Ereignisse erhalten bleibt.

* **Einzelne Kette.** Auf einer komovierenden Weltlinie passt jede streng geordnete Folge von Eigenzeiten zu jedem positiven Skalenfaktor, auch bei anderer Raumdimension. Werden die Zeiten und die Ordnung beibehalten, bleiben auch die daraus abgeleiteten N61-Koeffizienten, Gewichte und Reaktionen unverändert. Sie unterscheiden diese Einbettungen der Linie nicht. Eine solche Linie ist keine typische Stichprobe aus einem ausgedehnten Raum.
* **Getrennte Arme nach N68.** Wähle ein Ereignis bei x auf dem ersten Arm. Der zweite Arm verlaufe auf einer Weltlinie mit endlichem Abstand δ zum ersten Ereignis zur Zeit x und lokaler Relativgeschwindigkeit zum mitbewegten Bezugssystem höchstens v < 1 in Lichteinheiten. Bei einem Ereignis auf dem zweiten Arm zur Zeit y liegt der Abstand zum ersten Ort höchstens bei δ + v L(x,y). Da L(x,y) ≥ ln[(1+y)/(1+x)] unbeschränkt wächst, entsteht spätestens für (1−v)L(x,y) > δ ein Quervergleich. Dies widerspricht dauerhaft getrennten Armen mit beliebig späteren Ereignissen. Der Fall v = 0 erfasst ortsfeste Staubteilchen. Für x = 0, δ = 1/4 und v ≤ 3/4 genügen schon drei Verdoppelungen von 1+x. Die untere Integralschranke liefert auf jeder Verdoppelung mindestens 1/2.
* **Vollständige Schichten nach N64.** Jede Schicht enthalte mindestens zwei feste, verschiedene mitbewegte Orte im Abstand δ > 0. Alle benachbarten Schichten sollen vollständig zueinander geordnet sein. Für y−x ≤ h gilt L(x,y) ≤ h/b(x) → 0. Bei zeitlich unbeschränktem Wachstum scheitert damit ein erforderlicher Quervergleich. Bei δ = 1/4 und h = 1 gelingt er von 0 nach 1, da L ≥ 1/2. Ab x = 6 ist b³ ≥ 100 > 4³ und selbst der ganze Schritt reicht nicht mehr. Allgemein müsste y−x ≥ δ b(x) gelten.

Diese Ausschlüsse benötigen eine Zuordnung der Modellzeiten zu den angegebenen kosmischen Zeiten. Die Annahme einer gemeinsamen konstanten Umrechnung ist ein möglicher Test. X6 hat diese Umrechnung nicht geliefert. Dynamisch wechselnde Positionen ohne die betrachteten Schranken, andere Hintergrundgesetze, hinzukommende Relationen oder eine reine Transportstruktur innerhalb eines grösseren Kausalsets sind gesonderte Fälle. Die Ordnungsbeispiele sind keine Lösungen der gekoppelten vierdimensionalen Feldgleichungen.

## 2 · Wann passen zwei getrennte Arme doch in einen Raum?

Für die Gabel aus N68 betrachten wir einen Stamm am selben Raumort bis zur Zeit x₀, zwei gleichzeitige erste Nachfolger bei x₁ und danach zwei verschiedene, jeweils ortsfeste Arme mit beliebig späteren Ereignissen. In den räumlich vollständigen, einfach zusammenhängenden flachen oder offenen FLRW-Geometrien ist die Einbettung dieser Ordnung bei frei wählbarem Abstand genau dann möglich, wenn

    L(x₁,∞) ≤ 2 L(x₀,x₁).

Denn der Abstand δ der beiden Orte darf nach der Dreiecksungleichung höchstens 2 L(x₀,x₁) betragen. Andernfalls könnte der letzte Stammort nicht beide ersten Nachfolger erreichen. Er muss zugleich mindestens L(x₁,∞) betragen, damit selbst vom ersten Ereignis eines Arms aus kein Ereignis des anderen Arms erreichbar wird. Der Grenzwert wird erst im Unendlichen erreicht. Umgekehrt genügen zwei Punkte im Abstand δ/2 in entgegengesetzten Richtungen auf einer Raumgeodäte durch den Stammort. Wir zählen Nullbeziehungen zur Kausalordnung. Die Konstruktion bildet die Ereignisse ab, ohne einen Transport des Staubs vom Stamm auf beide Arme vorzugeben.

**Gegenprobe mit Horizont.** Wähle im räumlich flachen Fall x₀ = 0, x₁ = 1 und δ = 1/2. Setze jede weitere Schicht im Zeitabstand eins. Die Modellzeit wird dafür einmalig affin geeicht. Die beiden folgenden glatten Skalenfaktoren erfüllen die Bedingungen und haben b(0) = b′(0) = 1.

    b₁(x) = exp(x),     b₂(x) = (1+exp(2x))/2.

Für x ≥ 0 gilt exp(x) ≤ bᵢ(x) ≤ exp(2x). Daher L(0,1) ≥ (1−exp(−2))/2 > 3/8 und L(1,∞) ≤ exp(−1) < 1/2. Hier genügt exp(1) > 2. Beide Geometrien tragen dieselbe Gabelordnung mit denselben Modellzeiten, Gewichten und Reaktionen, sogar mit gleichem H₀. Diese kinematischen Zusatzmodelle sind keine dynamischen Staublösungen mit Λ = 0. Sie zeigen die Rolle der endlichen konformen Zukunft. N70 vergleicht ihre radialen Formzahlen.

## 3 · Breite als notwendiger Verfeinerungstest

Die Breite W ist die grösste Anzahl paarweise unvergleichbarer Ereignisse. Ein endlicher Stamm und eine feste Anzahl Ketten haben beschränkte Breite. Bei vollständig verbundenen Schichten ist W durch die maximale Schichtgrösse gegeben. Die Zahl der insgesamt erzeugten Ereignisse kann in beiden Fällen beliebig gross sein.

Betrachte als Kalibriergebiet einen Minkowski-Einheitswürfel in 3+1 Dimensionen mit der umgebenden Kausalordnung. Zerlege den Raum in J³ gleich grosse Zellen. Nutze in jeder Zelle den Teilwürfel der Seitenlänge 1/(2J) an der Ecke mit den kleinsten Koordinaten. Alle erhalten dasselbe Zeitfenster der Länge 1/(4J). Zwei verschiedene Boxen haben mindestens 1/(2J) räumlichen Abstand. Je ein Ereignis pro besetzter Box bildet daher eine Antikette.

Unter unabhängigem homogenem Poisson-Sprinkling der Dichte ρ = 32 J⁴ hat jede Box genau ein erwartetes Ereignis. Die Zahl X der besetzten Boxen ist binomialverteilt mit n = J³ und p = 1−exp(−1) > 1/2. Für 0 ≤ m < n gilt

    Pr(W ≤ m) ≤ Pr(X ≤ m) < 2^(−n) Σ_{j=0..m} binom(n,j).

Die letzte Abschätzung folgt durch monotone Kopplung mit p = 1/2. Bei J = 4 und m = 4 liegt die obere Schranke bei 679121 / 2⁶⁴, rund 3,68 · 10⁻¹⁴. Mit Var(X) ≤ n/4 ergibt Tschebyscheff ausserdem Pr(W ≤ n/4) ≤ 4/n. Entlang dieser Dichtefolge erfordert der Referenztest somit mit gegen eins gehender Wahrscheinlichkeit mindestens Breite der Grössenordnung ρ^(3/4). Das ist eine untere Schranke für den gewählten Test. Es ist kein hinreichendes Dimensionskriterium und keine Ausschlusswahrscheinlichkeit für X6 anhand von Messdaten.

## 4 · Entscheidung

Für die vorliegenden Ordnungen fehlen ein räumlich mitbewegtes Gebiet, eine eigenständige Uhrkalibrierung und eine Volumenauslese. Die Poisson-Deutung von N/ρ betrifft ein Raumzeitvolumen. Selbst in einem homogenen mitbewegten Gebiet setzt H = (dV/dt)/(3V) mit drei Raumdimensionen ein räumliches Eigenvolumen V(t) voraus. Die Modellkonstante 19/3528 aus N61 hat hier keine Rolle als Hubbleparameter. Ein nächster geometrischer Kandidat müsste eine mit der Auflösung zunehmende Breite und physikalisch begründete Quervergleiche liefern. Beides allein bestimmt das Expansionsgesetz noch nicht.

[Prüfvertrag CST-DUST-MC-001, Abschnitte 2–4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d9e5373e73af1662c691275ababfe6ee69ca74a9/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) · [Surya, Überblick zur Kausalsettheorie](https://arxiv.org/abs/1903.11544)

[Prüfer](test.py) und [Protokoll](Lauf.txt) verwenden rationale Rechnungen für die Kontrollbeispiele. Die räumlichen Minimalabstände werden für jedes Boxenpaar separat geprüft. Es werden weder Zufallsstichproben noch astronomische Beobachtungen eingesetzt.
