# N91 und N93 · Was zählt als Uhrenschritt?

**Interne Gegenrechnung für d = 3.** Zwei gleich gebaute Stationen registrieren dasselbe Pulspaar. Je nach Ableseregel ist die empfangene Periode länger, gleich oder kürzer als die gesendete. Die Ordnung und alle Gewichte bleiben dabei gleich.

## Gewichte aus Abständen

Wir übernehmen die Anordnung der [Signalprobe](../signal/Herleitung.md) und die [Gewichtsvariation N80](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md). Auf beiden Stationen hat Ereignis n die Zeit 7+(n+1)/16. Die erste erreichbare Gegenstation liegt drei Schritte später. Der Weg über mehrere Seitenwechsel kann die Laufzeit nicht verkürzen. Die folgenden Formeln verwenden die Symmetrie der Stationen und zählen die Intervalle direkt.

Ein Vorgänger trägt zu Vₙ = 256 Uₙ seinen quadrierten Abstand in Sechzehnteln bei, multipliziert mit dem Koeffizienten für h Zwischenereignisse. Er beträgt 1, −9, 16, −8 bei h = 0, 1, 2, 3 und sonst null. Der Grundwert ist 17536.

| Vorgänger | Abstand | h |
|---|---:|---:|
| Gleiche Station, Rückstand ℓ ≥ 1 | ℓ | ℓ−1 + max(ℓ−5,0) |
| Andere Station, Rückstand ℓ ≥ 3 | ℓ | 2(ℓ−3) |
| Je Arm, r = 0, 1, 2, 3 Orte vor seinem Ende | 16r+n+1 | r+n+max(n−2,0) |

Bei gleicher Station müssen Zwischenorte der Gegenseite auf beiden Seiten drei Schritte Abstand einhalten. Bei verschiedenen Stationen genügt je Seite ein solcher Mindestabstand zum gegenüberliegenden Endpunkt. Vom Arm aus sind alle n früheren Ereignisse der Zielstation und auf der Gegenseite die Nummern 0 bis n−3 eingeschlossen. Zwischen der Gabel F und jeder Station liegen mindestens vier Ereignisse. Ihr Uhrwert hat daher keinen direkten Beitrag. Summieren ergibt

    V₀ = 17536 − 4384m
    V₁ = 17537 − 4100m
    V₂ = 17501 − 2744m
    V₃ = 17654
    Vₙ = 17782 für n ≥ 4.

Für n ≥ 4 bleiben nur die vier letzten eigenen Abstände und die beiden fremden Abstände 3 und 4 übrig. Dies gilt unter Fortsetzung derselben Regeln. Für positive ganze m sind alle Stationsgewichte genau bei m = 1, 2, 3 strikt positiv. Bei vier Armen verschwindet V₀. Ab fünf Armen ist bereits V₁ negativ.

## Ein Pulspaar, drei Ablesungen

Beide Uhren starten mit Anzeige null. Beim Schritt von i−1 zu i addieren sie denselben Typ von Zuwachs f(Uᵢ), jeweils mit dem Gewicht am rechten Ende. Die Sendepunkte A₀ und A₂ sind vorgegeben. B empfängt an B₃ und B₅. Wir vergleichen den Abstand der Empfänge mit dem Abstand der Sendungen. P bezeichnet deren Quotienten, Fᵣ = 1/P das entsprechende Frequenzverhältnis über dieses Paar.

    P = (f(U₄)+f(U₅)) / (f(U₁)+f(U₂)).

* Für f = 1 folgt P = 1.
* Für f(U) = U folgt P = 17782/(17519−3422m) > 1. Bei m = 2 ist P bereits 17782/10675. Diese Verschiebung besteht schon ohne Streuung.
* Für f(U) = 1/U folgt P = 2V₁V₂/[17782(V₁+V₂)] < 1. Eine gemeinsame Normierung auf denselben späten Takt ändert keinen Quotienten.

Im Ensemble mit Wahrscheinlichkeiten p/2, 1−p, p/2 für m = 1, 2, 3 ist p die Varianz der Armzahl. Für jede Messgrösse Y ist der Unterschied zum Wert bei m = 2 genau p mal [(Y₁+Y₃)/2 − Y₂]. Bei f(U) = U bleibt deshalb das mittlere Frequenzverhältnis 10675/17782 konstant. Das mittlere Periodenverhältnis steigt wegen strikter Konvexität mit p. Bei f(U) = 1/U sinkt das mittlere Periodenverhältnis und das mittlere Frequenzverhältnis steigt, wie die exakten Differenzen im [Protokoll](Lauf.txt) zeigen. Ein Mittel über Frequenzverhältnisse und der Kehrwert des mittleren Periodenverhältnisses geben verschiedene Antworten.

Schon beim ersten Sendeindex n ≥ 3 verwenden beide Intervallmessungen ausschliesslich konstante Gewichte. Alle drei Quotienten werden exakt eins. Die frühe Abweichung entsteht beim Vergleich verschiedener Abschnitte desselben Anlaufs. Beide Stationen zeigen bei gleichem Index stets dasselbe an. Die Sender werden durch Ereignisnummern ausgelöst. Eine Quelle mit vorgegebener physikalischer Frequenz, die Kopplung des Gewichts an einen Oszillator und die Energie der Übertragung fehlen. Der Zusammenhang mit m kann somit über die Armenden entstehen, ohne dass die Verschiebung X der inneren Gabeluhr auf die Stationen wirkt.

[test.py](test.py) prüft die Formeln mit ganzen Zahlen und Brüchen bis Index 100, die beiden Randfälle m = 4 und 5 und die späten Pulspaare für alle Startindizes 3 bis 95. Die analytische Fortsetzung setzt die angegebenen Stationszeiten und Kontaktregeln voraus.
