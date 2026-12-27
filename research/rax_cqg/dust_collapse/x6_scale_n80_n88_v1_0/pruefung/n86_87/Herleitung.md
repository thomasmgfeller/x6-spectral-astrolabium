# N86–87 · Die mittlere Breite und die mittlere Uhr

**Frage.** Kann in der vorhandenen Wirkung derselbe mittlere Zuwachs bei verschiedener Streuung unterschiedliche Ergebnisse liefern? Wir wählen als Testgrösse die Verschiebung einer freien inneren Uhr relativ zu zwei festen Rändern. Die Uhrwerte sind dimensionslose Felder. Das ist ein Vergleich stationärer Lösungen, keine zeitliche Entwicklung eines Universums.

## Ein Ensemble mit gemeinsamer Präparation

Wir verwenden den Stamm aus N68 mit der Wirkung aus [N80](../n80_82/Herleitung.md). Hier ist genau eine Zeit frei. Die vier alten Zeiten sind −5/4, 0, 1, 2. An F mit t_F = 3+u schliessen m disjunkte, unverzweigte Arme mit den Randzeiten 4, 5, 6, 7 an. Ihre terminalen Lasten sind offen. Wir variieren alle Gewichte ab F, einschliesslich der Enden. Dieser Test lockert die feste Gabelzeit von N76. Er enthält keine Zwischenorte oder Querrelationen aus N83 und keine Einbettung in die Staubgeometrie aus N79.

Eine am Verzweigungsort gezogene positive ganze Zahl M legt die Anzahl gleichartiger Tochterketten fest. Der Zug kann vor jeder Linearisierung der Arme erfolgen. M, die erzwungene Kettenform und der Stopp nach vier Orten sind zusätzliche Regeln. Innerhalb jedes Ensembles mit E M = 2 werden an jedem der vier Armniveaus im Mittel zwei Orte angefügt. Die vier Anzahlen sind perfekt korreliert. Dies ist ein Vergleich pro **vorgegebenem Niveau**. Die Zahl der Geburten pro physikalischer Eigenzeit ist offen. Eine zufällige Breite ist nicht das gleiche Experiment wie unabhängiges Streuen im Vierervolumen.

## Reaktion auf die Armzahl

In Einheiten k = (1062/137)/4096 gelten mit c = (1,−9,16,−8) und j = 1,…,4

    w_F/k = 33 − 6u
    w_j/k = 99/2 + c_j (u² − 2ju)
    R_F/k = 3(33−6u) + m Σ_j c_j (j−u) w_j/k
          = 99 − 18u − m B(u)
    B(u)  = 99/2 + 7306u − 3561u² + 402u³.

Die erste Gleichung folgt durch Summieren der vier Abstandsquadrate am Stamm. Im Arm ändert nur das Paar mit F seinen Abstand. Die Ordnung bleibt fest. Bei u = 0 liefert die Gleichung genau (2−m)W mit W = 99k/2. Das Prüfprogramm rekonstruiert für 16 Armzahlen aus allen offenen Intervallen die Gewichte und Ableitungen an jeweils vier rationalen Argumenten. Vier Werte bestimmen ein Polynom bis Grad drei. Es prüft die Summe und das Zeitmoment aller Reaktionen aus den Spalten ab F einschliesslich der Lasten auf den vier früheren Uhren. Stamm-interne konstante Beiträge vor F sind abgezogen.

Für −1 < u < 1 ist B′ ≥ 7306−7122 > 0. Bei ±0,01 sind die Werte von B rund −23,92 und 122,20. Für jedes reelle m ≥ 1 liegt die einzige Nullstelle von R_F im zulässigen Zeitintervall somit in |u| < 0,01. Dort sind alle U = w/k positiv und kleiner als 52, denn die Änderung am Arm ist höchstens 16·(0,0001+0,08). Der streng negative reduzierte Anstieg liefert ein stationäres Maximum in u bei eliminierten Gewichten. Die positive Gewichtskrümmung lässt es in der vollen Wirkung zum Sattel werden. Für m = 0 ergäbe sich u = 5,5 ausserhalb des Fensters. Ein unverschobenes Poisson-Gesetz mit Mittel zwei enthält diesen Fall mit Wahrscheinlichkeit exp(−2). Wir verwerfen ihn nicht stillschweigend.

## Warum der Effekt ein festes Vorzeichen hat

Mit D = 18 + mB′ an der Lösung gilt B = (99−18u)/m > 0. Implizites Differenzieren gibt

    u′ = −B/D < 0
    D u″ = −2 B′ u′ − m B″ (u′)² > 0.

Hier ist B″ = −7122+2412u negativ. Die reelle Fortsetzung ist streng konvex. Daher ist für **jede** nicht konstante positive ganzzahlige Breite mit E M = 2 die mittlere Verschiebung E u(M) > u(2) = 0. Die Beschränktheit sichert die Existenz des Mittels. Eine gemeinsame Uhr aus E R_F = 0 ergäbe dagegen u = 0. Erst lösen und dann mitteln ist physikalisch eine andere Vorgabe als eine gemeinsame Extremalbedingung. Diese Wahl folgt nicht aus einem quantenmechanischen Mass.

## N87 · Dimensionslose interne Aussage

Definiere X = [2t_F − (t_2+t_4)]/(t_4−t_2). Dabei ist t_4 der erste Armwert. X ist invariant unter einer gemeinsamen affinen Umrechnung mit positivem Zeitmassstab. In der obigen Eichung gilt X = u. Die folgenden rational eingeklammerten **Modellwerte** hängen von der Vorschrift für M ab.

| M | Var M | Intervall für E X |
|---|---:|---:|
| genau 2 | 0 | 0 |
| 1, 2, 3 mit 1/4, 1/2, 1/4 | 1/2 | (0,0011317129, 0,0011317130) |
| 1 oder 3 gleich häufig | 1 | (0,0022634258, 0,0022634259) |
| 1 + Poisson(1) | 1 | (0,0017938557, 0,0017938558) |

Die letzten beiden Zeilen zeigen, dass sogar gleiche Mittelwerte und Varianzen die Antwort nicht bestimmen. Die Wurzeln werden 65-mal halbiert. Für den verschobenen Poisson-Fall summieren wir u(n+1)/n! für n = 0,…,21 und teilen durch e. Die Restsumme von 1/n! ist höchstens 23/(22·22!), diejenige des Zählers im Betrag höchstens ein Hundertstel davon. Die Verschiebung um eins sichert mindestens eine Tochter. Sie ist eine Modellwahl.

**Korrelationen.** Zwei getrennte Gabeln tragen je die symmetrische Wahl (eine oder drei Töchter mit gleicher Wahrscheinlichkeit). Bei perfekter Gleichläufigkeit, Unabhängigkeit bzw. Gegenläufigkeit hat die Summe ihrer Breiten Varianz 4, 2 bzw. 0. Die lokalen Mittel der Verschiebung bleiben identisch. Der Programmtest enumeriert die vollständigen Kopplungen dieser drei Fälle. Für vier Orte je Arm beträgt die Varianz der gesamten hinzukommenden Ereigniszahl jeweils das 16-Fache.

## Physikalische Grenze

Eine spätere F-Uhr verlängert den linken und verkürzt den rechten Abstand um denselben Betrag. Die festen Endpunkte entfernen sich nicht. Eine gravitative Beschleunigung lässt sich weder am Vorzeichen dieser Verschiebung noch an der Krümmung bezüglich m ablesen. Die geometrischen Gegenproben in [N84–85](../n84_85/Herleitung.md) prüfen Expansion getrennt. Ohne intern bestimmte Eigenzeit, Historienmass und Abstandsgesetz bleibt N87 als astronomische Prognose offen.
