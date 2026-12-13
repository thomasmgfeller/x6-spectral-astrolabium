# Eine positive Summe von Uhrgleichungen

Die Aussagen gelten auf der in README.md angegebenen Ordnung, im alten Positiv-/Nullsektor und im angegebenen Fenster für die neue Uhr. Die alten inneren Uhren und positiven Gewichte dürfen sich frei einstellen. Alle Zahlen in den Schranken beziehen sich auf die rohen Archiveinheiten, einschliesslich der verschiedenen Gewichte der beiden Randpräparationen.

## 1. Der einzelne Materielink

Für den Basiskern bezeichne Gᵢ den ausgehenden gewichteten Uhrstrom abzüglich des eingehenden. Auf einem Link i→j lautet der ausgehende Beitrag kᵢⱼwⱼ(Yⱼ−Yᵢ). Derselbe Beitrag geht mit umgekehrtem Vorzeichen in Gⱼ ein. Betrachte

    R = G₁₇ + G₂₀ + G₂₁ + G₂₂ + 3G₁₉.

Ein zusätzlicher Wirkungskoeffizient auf 22→21 ändert R um exakt null. Dies gilt für jedes λ. Schreibe t=Y₂₂, a=Y₁₆, u=Y₁₅, b=Y₁₉, ε=10⁻¹¹. Im folgenden Ausdruck sind alle Gewichte die ursprünglichen unskalierten w.

    B(z) = 16w₇(Y₇−z) − 8w₈(Y₈−z)
    F(z) = w₇(Y₇−z) − 9w₈(Y₈−z) + 16w₉(Y₉−z) − 8w₁₀(Y₁₀−z)
    h = −8Y₁ + 16Y₂ − 9u + a
    H = −8Y₂ + 16u − 9a + b

Nach Aufsummieren aller Schichtterme gilt exakt

    R = B(Y₁₇) + B(Y₂₀) + F(t) + 3F(b)
        + w₁₈ [(1−ε)(Y₁₈−Y₁₇) + (Y₁₈−Y₂₀)]
        + 3w₁₉ h + w₂₁ [H + 3(Y₂₁−b)].

Der Prüfer vergleicht die Koeffizienten aller 28 verbleibenden Monome wⱼYᵢ mit der direkt aus der Transitivrelation erzeugten Summe. Für die w₁₈-Terme genügt die strikte Ordnung. Die frühen Dichtezeilen liefern die übrigen Vorzeichen.

## 2. Frühe Dichtezeilen und Randbeitrag

Die Vorgängerzeile von 16 hat auf (0,1,2,15) die Gewichte (−8,16,−9,1−ε). Bei vorgegebenem a im vollständigen Intervall von Y₀ bis Y₇ bestimmt D₁₆=0 die kausale Wurzel

    u = a − sqrt(−[19−8(a−Y₀)²+16(a−Y₁)²−9(a−Y₂)²]/(1−ε)).

Für U=(Y₁,Y₂,u,a) und c=(−8,16,−9,1) ist D₁₉ linear in b, weil Σcᵢ=0. Es gilt 2hb=19+ΣcᵢUᵢ². Bei unentschiedenem Nenner wird mit der undividierten Gleichung geprüft oder die ganze verbleibende Uhrhülle behalten. Weitere notwendige Bedingungen sind Y₂<u<a und a<b<Y₇. Auf allen verbleibenden Teilintervallen belegen zwei Überdeckungen b>−1, h>1/4 und H+3 max(0,t−b)>1/4. Wegen 19≺21 und 22≺21 ist H+3(Y₂₁−b) mindestens so gross. Die erste Rechnung verwendet dyadische Intervalle auf dem Gitter 2⁻⁶⁴ und Zweierteilung. Die zweite rechnet mit Brüchen, um −1 verschobenem Ursprung, Drittelteilung und separat nach aussen eingeschlossenen Quadratwurzeln.

Im ganzen Kragenbereich fällt B, während F steigt. Aus Y₁₇,Y₂₀<t und b>−1 folgt eine gemeinsame Untergrenze für die vier Randterme,

    B(Y₁₇)+B(Y₂₀)+F(t)+3F(b) ≥ 2B(t_max)+F(t_min)+3F(−1).

Die Komponenten werden über die Kragenboxen nach aussen eingeschlossen. Der Ausdruck ist grösser als 1/256 bei schwerer und 1/4096 bei leichter Präparation. Der Rest von R ist positiv. Stationarität aller beteiligten Uhren verlangt R=0. Das widerspricht der Schranke für jedes reelle λ auf 22→21. Dasselbe Argument gilt für einen anderen Zusatzterm, soweit er D₁₆ und D₁₉ intakt lässt und sein Gesamtbeitrag zur gewichteten Uhrzeilensumme verschwindet.

## 3. Zweiter direkter Link

Unter den fünf direkten Links an der Sonde kann im festen Sektor nur 22→7 die Summe R über einen solchen Zusatzkoeffizienten ändern. Die drei eingehenden Terme sind proportional zu w₂₂=0. Die Gleichung D₂₂ wird im festgehaltenen leeren Sektor nicht variiert. Auf 22→21 heben sich die beiden Beiträge auf. Bei 22→7 trägt der Zukunftskragen keine frei zu variierende Uhrzeile, daher ist der Beitrag zur Summe +η w₇(Y₇−t). Für ein Gleichgewicht gilt η=−R/[w₇(Y₇−t)]. Setzt man die untere Schranke des Kragenbeitrags und die obere Schranke des positiven Nenners ein, folgt für beide Präparationen η<−0,548. Die beiden exakten rationalen Schranken stehen im Register. Die ältere notwendige Schranke λ>68/13 überlebt den Zusatz auf 22→7, da dieses Glied weder D₁₆,D₁₉ noch D₂₁,G₂₁ ändert. Für η allein ist damit jede Lösung im Zielfenster ausgeschlossen.

## 4. Existenz auf dem gemeinsamen Kopplungsrechteck

Wir wählen λ=100 und η=−89/8. Zu jeder Präparation werden alle 26 freien Variablen als Vektor z geführt. Für die elf positiven Empfänger gelten die Dichtezeilen D, für alle 15 freien Uhren die Uhrzeilen G. Für die Funktion f(z)=(D,G) enthält der Prüfer die vollständige Jacobi-Matrix. Als unabhängige Kontrolle werden am Mittelpunkt der Kragen und des Nennpunkts die 26×26 Ableitungen aus direkten Gleichungswerten bei entgegengesetzten Verschiebungen einer Variablen bestimmt. Die Gleichungen sind in jeder einzelnen Variablen höchstens quadratisch. Hier liefert der zentrale Differenzenquotient die Ableitung exakt.

Für die Box z₀±r verwendet die Rechnung eine rationale Näherung A an die inverse Jacobi-Matrix. Mit der Intervallmatrix J über der vollständigen Box und allen erlaubten Kragen- und Kopplungswerten prüft sie für jede Zeile

    qᵢ = Σⱼ sup |(I−AJ)ᵢⱼ| rⱼ/rᵢ
    eᵢ = qᵢ + sup |(A f(z₀))ᵢ|/rᵢ.

max qᵢ<1 und max eᵢ<1 machen z↦z−Af(z) zu einer Kontraktion in der gewichteten Maximumsnorm, deren Bild in der Box liegt. A ist regulär, da für jeden punktweisen Jacobi-Wert AJ innerhalb der Einheitsdistanz zur Identität liegt. Jeder Fixpunkt ist somit eine Nullstelle von f. Der Beweis gilt einzeln für jedes feste Parameter- und Kragentupel der geprüften Box. Die Eigenwerte eines physikalischen Zeitentwicklungsoperators kommen in diesem Nachweis nicht vor.

Zwei enge Zertifikate liefern die Nennpunktuhren. Zwei weitere decken |λ−100|≤10⁻⁷ und |η+89/8|≤10⁻⁷ gemeinsam ab. Die oberen Schranken für die Kontraktionsnorm im Rechteck sind 0,093 (schwer) und 0,224 (leicht). Für die Bildnorm genügen 0,116 bzw. 0,275. Auf den eingeschlossenen Lösungsboxen kontrolliert der Prüfer die 26 direkten Feldgleichungen, alle 161 strikten Zeitrelationen, die Positiv-/Nullbedingungen und die Fensterzugehörigkeit. Für die alten 22 Ereignisse wird zusätzlich die flache Kegelrelation aus Ortskoordinaten und normierten Uhren Paar für Paar verglichen. Das prüft die Übertragbarkeit der ursprünglichen Geometriekontrolle und ist keine zusätzliche Bedingung der abstrakten Feldgleichungen.
