# Anschlussvertrag für die stationäre Differenz y5−y6

**NEXT_CONTRACT_NOT_RUN** · 10. Dezember 2026 · Europe/Zurich

Die vorliegende Faktorenstudie hat keine der nachfolgenden Dichteoperationen ausgeführt. Die Quellenwahl beruht auf dem nachgewiesenen Vorzeichen der beiden festen Zeugen und den bereits archivierten Zeilenlabels.

## 1. Fragestellung und Auswahl

Auf jeder der 32 zugehörigen stationären Lösungsmengen S_c gilt punktweise sgn D_N = sgn(y5−y6). Die übrigen Faktoren samt Vorfaktor ergeben einen strikt positiven Multiplikator. Die erste zu untersuchende Frage ist deshalb, was die **ursprüngliche Differenz der Dichtegleichungen zu den Indizes 5 und 6** über y5−y6 auf S_c erzwingt. Die Wahl knüpft an den erfolgreichen Dichtetest bei y4 und y5 an. Ob dieser Schluss auch hier möglich ist, bleibt offen.

## 2. Bindungen

Die Pfade sind relativ zur Wurzel der vorliegenden Faktorenstudie. Vor dem ersten Rechenschritt sind zusätzlich deren vollständiges endgültiges Manifest, alle enthaltenen Quell- und Prüfdateien sowie der gesonderte tatsächliche Abschlussnachweis für Original und frische ZIP-Entpackung zu binden. Der historische Inhalt einschliesslich Statusfeldern bleibt unverändert.

| Datei | SHA-256 |
| --- | --- |
| eingang/Daten.json | f832194bd62f2fa0d8697294918750336f2dbf686ace4d0604ca77e0ae6c5665 |
| Arbeit/Faktor_N25.json | 93b248dcfe177e22a431b2637ca9acad849b20435453028b3307069994ebf6e5 |
| Arbeit/Faktor_N26.json | 91b7e00543ea36c255dac786ef97a6ee99065d78e38329ea76b34e4420a6f905 |
| Arbeit/Vergleich_symbol.json | 3cdc471015e25865f9e372b8c47e927dd04aa1f7791c714c89a651b45f9c2ebd |
| Arbeit/Vergleich_interval.json | f8f8b6d12fbca422a2de0e1ac6e468e579cc02b66bd069debbb7fcbd466d4066 |
| Siegel/07_Vergleich_interval.json | be4990e1e7f6718c683611ee855745934acdc758d5f36ae645ef1a237445d03f |
| quellen/gewicht/Integrationsregister.json | 9ba45b422832c604fb82f73408353ecfe87024983dd8cc386a19b57ddf46191d |
| quellen/gewicht/quellen/c_rang/quellen/dichte/Integrationsregister.json | 6ba1d8d3922a694aea9617939f42bbc8151e46bbb4ac1c6f7839e633b95949af |
| quellen/gewicht/quellen/c_rang/quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json | 7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5 |
| quellen/gewicht/quellen/c_rang/quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json | 56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881 |

Die alten Zeugenreferenzen, Auswahlschritte, Quellen der Gleichungen, vollständigen Variablenabbildungen und alle Zustands- und Boxhashes sind gegeneinander zu prüfen. Stationäre Existenz, M-Regularität, y4=y5, w4=w5 sowie die feste Vorzeichenäquivalenz müssen jeweils zum selben Originalzustand gehören. Die mathematischen Aussagen beziehen sich ausschliesslich auf diese Zustände des modifizierten endlichen Modells archived_pairs.

## 3. Exakt zwei feste Differenzen

Für N25, danach N26, ist aus Gemischte_Karte_Register.json die jeweilige Familie unter families.N25 bzw. families.N26 zu lesen. Im Feld polynomials.G.entries sind unverändert die beiden Zeilen [1][0] und [2][0] zu verwenden. Die nullbasierten Positionen 1 und 2 müssen in den Zeilenlabels der Familie, von G und von F den Namen density_w5 und density_w6 entsprechen. Die betreffenden G- und F-Quellzeilen sind auf Gleichheit zu prüfen. Die vollständigen 46 bzw. 48 Exponentenpositionen der gebundenen Variablenfolgen bleiben erhalten. Keine künstliche pbar-Koordinate.

Mit R5 und R6 für diese ursprünglichen Zeilen und δ für y5−y6 ist genau folgende Rechnung über den rationalen Zahlen festgelegt.

    H_N = R5 − R6
    T_N = H_N nach y4 ↦ y5, danach w4 ↦ w5
    T_N = A_N δ + E_N,    E_N frei von y5

Die letzte Zeile ist die eindeutige monische Division als Polynom in y5 durch y5−y6. Alle anderen Variablen sind Koeffizientenvariablen. Insbesondere darf A_N von y5 abhängen. Die Hauptrechnung verwendet absteigende monische Langdivision. Die getrennte Gegenrechnung bildet je Potenz d ≥ 1 den Quotienten von y5^d−y6^d über die endliche Summe der d Monome y5^(d−1−i) y6^i für i von 0 bis d−1 und bestimmt den Rest durch y5 ↦ y6. Für d=0 ist der Quotientenbeitrag null. Beide Rechnungen prüfen die gespeicherten Quellzeilen, die Differenz, die beiden einzelnen Substitutionen, die Produktidentität und E_N = T_N bei y5 ↦ y6. Vollständige Koeffizientengleichheit auf der Vereinigung aller Träger ist erforderlich. Ein von null verschiedener Rest ist ein zulässiger Befund.

## 4. Genau 64 Bewertungen je Implementierung

Erst nach bestandenem, getrennt versiegeltem Symbolvergleich folgen N25, N26, darin heavy, light, darin m20 bis m27. Für jede unveränderte Originalbox sind ausschliesslich A_N und E_N in dieser Reihenfolge als vollständig expandierte Monomsummen zu bewerten. Das Nullpolynom erhält eine eigene leere Termspur und [0,0]. Die Termreihenfolge ist aufsteigend lexikographisch nach den vollständigen Exponentenvektoren. Multiplikation beginnt beim rationalen Koeffizienten, positive Potenzen folgen in der originalen Variablenfolge. Bei gerader positiver Potenz mit nullhaltiger Basis ist die untere Grenze null. Alle Potenzen, Produkte, Terme, kumulierten Summen und rationalen Endpunkte sind vollständig zu registrieren und beidseitig zu vergleichen.

Die bisherigen Einschliessungen von δ und D_N bleiben reine Quellen. Es gibt keine zusätzliche Auswertung eines Minors, einer Matrix, einer anderen Gleichung oder eines anderen Faktors. Keine neue Nullstellensuche, kein Mittelpunkt, keine Veränderung der Parameter oder Boxen, keine Teilboxen und keine zusätzlichen Gleichungstests.

## 5. Schlussregeln je Fall

Auf S_c gilt 0 = A_N δ + E_N. Mit I_A und I_E für die neuen Einschliessungen gelten die folgenden Regeln in der angegebenen Priorität.

1. Quellen-, Siegel-, Identitäts-, Vergleichs- und Budgetfehler sowie jeder Widerspruch zur gebundenen Existenz ergeben NOT_CERTIFIED. Insbesondere sind I_A = [0,0] und nullfreies I_E gemeinsam unverträglich mit stationärer Existenz.
2. Nullfreies I_E schliesst δ = 0 an allen stationären Lösungen aus, auch wenn I_A null enthält. Damit ist D_N dort ungleich null, der C-Rang sechs und unter derselben M-Regularität auch Rang(D_q u) sechs. Nur bei zusätzlicher Nullfreiheit von I_A wird das eindeutige Vorzeichen von δ und D_N als −sgn(E_N) sgn(A_N) angegeben.
3. Bei I_E = [0,0] und nullfreiem I_A gilt δ = 0 auf S_c. Der feste Zeuge verschwindet dort. Der genaue C-Rang bleibt OPEN. Ein identisch verschwindender Rest als Polynom ist separat von einem punktförmigen Intervall zu kennzeichnen.
4. In allen verbleibenden Fällen bleiben δ, der Zeuge und der genaue stationäre C-Rang OPEN. Auch ein formal von null verschiedener Rest kann auf S_c verschwinden. Blosse Nullhaltigkeit ist kein Existenzbeleg.

## 6. Ausführung und Abschluss

Vor dem ersten Symbolprozess werden sämtliche Quellen, Plan, Regeln, Programme, Versionen und Serialisierung versiegelt. Je neuem symbolischem Familienprozess gelten 240 Sekunden als harte Grenze und nach jedem Beitrag höchstens 200000 Monome je eigener expliziter Polynomtabelle. Beide Ordnungen werden je Implementierung in der festgelegten Folge je einmal versucht. Keine Ersatzrechnung. Teilbelege bleiben erhalten. Getrennte Symbolbindungen gehen dem Vollvergleich voraus, dessen bestätigtes Ergebnis die Intervallphase freigibt. Getrennte Intervallbindungen gehen dem vollständigen Schlussvergleich voraus. Exklusive Start- und Abschlussbelege sowie die tatsächlichen lesenden Schlussläufe am endgültigen Original und an einer frischen ZIP-Entpackung werden dokumentiert.

**NEXT_CONTRACT_NOT_RUN.** P3 bleibt HOLD. Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED. Die gemeinsame vollständige physikalische Anfangspräparation und die gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED.
