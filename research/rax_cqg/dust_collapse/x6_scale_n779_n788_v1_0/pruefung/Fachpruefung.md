# Fachliche Gegenprüfung vor N783

29.12.2026 · Variante II · Λ = 0 gesetzt · [Plan](Pruefplan.md)

## Gemeinsames Experiment

Ausgangspunkt ist die fest eingebettete Ordnung I mit 201 Orten. Wir betrachten als äussere Einschränkung sechs weitere Geburten ausschliesslich aus den neun Kontaktarten, am Ende je zwei neue Einsätze pro Zweig. Diese Bedingung B lässt Wiederholungen zu. Gemessen wird auf der gesamten Paarmatrix einschliesslich I. Weder eine Zwischenbalance noch der Zielwert J gehört zur Auswahl.

Nach [N750–751](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n749_n758_v1_0/pruefung/Herleitung.md) haben die 198 Stammorte höchstens 31 Vorfahren. Die neun Kontakte erkennt man an je 64 Vorfahren. Jeder hat zwei unmittelbare Eltern. In diesem Versuch ist J genau dann erreicht, wenn die neun so gefundenen Elternmengen alle verschieden sind. Dazu braucht man weder Geburtsnummern noch die Unterscheidung alter und neuer Kontakte.

Das Anfangsbild wird bei der Probenziehung festgehalten. Die Endauswertung kann es vergessen. Eine erneute Auswahl unter allen möglichen Anfangsbildern eines fertigen Ergebnisses könnte die Gewichte verändern. Die Auswahl des Geburtsfensters bleibt extern. Die Invarianz des Endmerkmals konstruiert noch keine kovariante Frage über einen unbegrenzt wachsenden Kosmos. Siehe [Brightwell et al., §§2–3 und 7, besonders S. 17–18](https://arxiv.org/pdf/gr-qc/0210061#page=17).

## Warum sind die Runden bzw. Pfade gleich wahrscheinlich?

**N616.** Nach [N610 und N616–617](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/86f6638b43e9e4c2306277b1280b9bc206317405/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md) liest der Filter nur die Einsatzstände und den frischen Vorschlag. Die ältere Paarung I ist bei Gleichstand für diese Regel irrelevant. Genau das erlaubt unabhängige Umbenennungen links und rechts für das Gesetz der nächsten Ergänzung. Die Symmetrien von I allein würden dafür nicht ausreichen.

Jede angenommene Teilpaarung verbraucht nur verbliebene Minimalzweige. Kein Bündel überschreitet die Grenze bis zum nächsten Gleichstand. In jeder Lage davor gibt es mindestens einen zulässigen Einzelvorschlag mit Wahrscheinlichkeit 256/19683 pro Versuch, auch an den Endpunkten von 0 ≤ t ≤ 2/7. Die Wahrscheinlichkeit, auf Dauer stecken zu bleiben, verschwindet. Die sechs vollständigen Paarungen bilden unter den unabhängigen Umbenennungen eine Bahn. Daher hat jede Masse 1/6. Nach der fast sicher endlichen Abschlusszeit sind die künftigen unabhängigen Vorschläge frisch. Bei erneutem Gleichstand gilt dieselbe Regel, die Grenze 37 greift hier nicht. B hat Wahrscheinlichkeit eins. Zwei der 36 Rundenfolgen ergeben J, weil sich die sechs ausserdiagonalen Felder nur in die beiden Dreierzyklen zerlegen lassen und deren Reihenfolge frei ist.

**Klassisches sequentielles Wachstum.** [Rideout und Sorkin, Gl. (12), S. 18 und §4.4](https://arxiv.org/pdf/gr-qc/9904062#page=18) geben für einen konkreten Vorgängersatz bei n bisherigen Orten das Gewicht

    α_n = (Σ_{l=2}^{64} binom(62,l−2) t_l) / (Σ_{l=0}^{n} binom(n,l) t_l).

Hier sind t_l die CSG-Kopplungen. Die 64 Vorfahren und zwei maximalen Vorfahren bleiben auch bei wiederholter Wahl derselben Eltern erhalten. Frühere Kontakte sind keine Vorfahren neuer Kontakte. Die Gleichheit der Gewichte **zwischen verschiedenen Enden** folgt aus der Übergangsformel. Pfadkovarianz allein würde nur verschiedene Nummerierungen desselben Endes erfassen.

Bei fester natürlicher Beschriftung von I bestimmt jedes Wort genau einen Pfad mit konkreten Vorgängermengen. Eine Wiederholung derselben Zelle hat keinen zusätzlichen Auswahlfaktor. Verschiedene Zellen haben verschiedene Elternmengen. Wir summieren die einzelnen Gewichte einschliesslich aller Einbettungsalternativen, die zum gleichen unbeschrifteten Kind führen. Eine weitere Multiplikation mit deren Anzahl wäre doppelt. Siehe [Varadarajan und Rideout, §II A–B und Fn. 3](https://arxiv.org/pdf/gr-qc/0504066#page=4).

Jede Seite hat 6!/(2!)³ = 90 mögliche Zweigfolgen. Alle 90² Kombinationen tragen dasselbe Produkt der sechs α_n. Für J sind die sechs ausserdiagonalen Paare in beliebiger Reihenfolge einzufügen. Damit ergibt sich nach Normierung 6!/90² = 4/45. Unabhängig davon erlauben sechs unterscheidbare Anschlüsse je Seite 6! Bijektionen. Für J kann jeder Zweig seine beiden Anschlüsse an seine zwei verschiedenen Partner in zwei Weisen vergeben. Das liefert 2⁶/6! = 4/45. Die Anschlusszählung kontrolliert die Rechnung, die CSG-Begründung liefert Gl. (12).

## Nullfälle und Epochen

Mit allen t_l = 1 ist jedes endliche natürliche Präfix positiv. Der einzelne Kontakt hat Gewicht 2^(62−n). Für n von 201 bis 206 ergibt sich P(B | I) = 8100 · 2^(−849) > 0. Die extrem seltene Bedingung macht die bedingte Verteilung zu keiner Häufigkeitsprognose für freie Läufe. Ein unerreichbares I oder eine Bedingung mit Masse null gestattet keine Division.

Nach [Varadarajan und Rideout, Gl. (3.3)–(3.4) und S. 17–18](https://arxiv.org/pdf/gr-qc/0504066#page=17) läge nach einem Epochenwechsel jeder spätere Ort über der gesamten abgeschlossenen früheren Ordnung. Das würde den Graphen der Unvergleichbarkeit in mindestens zwei getrennte Teile zerlegen. Hier sind die beiden Stämme quer vollständig unvergleichbar. Jeder maximale Kontakt ist mit mindestens einem Stammort unvergleichbar, da nur 64 der 198 Stammorte Vorfahren sind. Der Graph ist zusammenhängend. Ein Wechsel innerhalb dieses 207er-Präfixes ist daher mit einem positiven Verlauf dieser Form unvereinbar. Über spätere Epochen wird nichts ausgesagt.

**Empfehlung für N783.** PASS für diesen bedingten endlichen Vergleich, sofern die getrennten Rechenkontrollen die Werte bestätigen. N773 STOP gilt weiter. Die Ergebnisse betreffen weder eine physische Uhr noch sämtliche kovarianten Modelle.
