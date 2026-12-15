# Ein dynamischer Rand für die X6-Gewichts- und Zeitgleichungen

X6 · CST-DUST · 15. Dezember 2026 · Herleitung und Prüfbericht v0.1

## 1 · Welche Frage jetzt beantwortet ist

**Ein skalares Randfeld kann in beiden untersuchten Ordnungen alle sieben offenen Ausgangsgleichungen gleichzeitig erfüllen.** Wir lösen dabei auch die bisherigen inneren Gleichungen mit der Rückwirkung auf Uhr 7 und die vier neuen Feldgleichungen. Die Lösung liegt in beiden Fällen im Bereich positiver Gewichte ausserhalb der vorgegebenen Nullstellen, streng geordneter Zeiten und zulässiger Stellerkräfte. Bei Ereignis 10 lässt sich sogar beweisen, warum die trägheitslose Variante des gewählten Gesetzes scheitert.

Die Rechnung beantwortet eine Existenzfrage. Wir führen ein elastisches Materialgesetz als neue Hypothese ein. Dieselben Materialkonstanten funktionieren bei N25 und N26. Drei Randdaten werden je Ordnung getrennt aus Stellerbedingungen bestimmt. Ein Vertauschen dieser Daten verletzt die Stellergrenze auf den gefundenen Lösungszweigen. Damit fehlt weiterhin eine eigenständige Herleitung der Präparation aus X6.

| Neu berechnete Grösse bei W = 2048 | N25 | N26 |
|---|---:|---:|
| Zahl freier Variablen und Gleichungen | 41 | 43 |
| w₈ | 0,0038722835 | 0,0038737983 |
| w₉ | 0,0039143039 | 0,0039133021 |
| w₁₀ | 0,0040677105 | 0,0040641859 |
| Mehrgewicht von 9 gegenüber 8 | 1,0852 % | 1,0198 % |
| Tauschsteigung der bisherigen Wirkung | +430,022076 | +430,079123 |
| Tauschsteigung des Felds | −430,022076 | −430,079123 |
| Impulsunterschied P₁₁−P₁₀ | 1,600354 | 1,599468 |

Die früheren Referenzwerte für das Mehrgewicht betrugen 21,68 % und 24,78 %. Dort waren die sieben Ausgangsgleichungen offen. Die neue Lösung verändert die Geschichte erheblich. Sie erklärt die früheren Zahlen daher nicht nachträglich. Sämtliche Werte sind dimensionslose Modellgrössen. Eine Messung am physikalischen Staubball und die Identifikation mit Ruhemasse stehen aus.

## 2 · Vom elastischen Ansatz zur Wirkung

In der markierten Kausalordnung bilden 7, 8, 9 und 10 eine unverzweigte Folge von Links. Der zweite Ausgang T = N−1 ist mit diesen vier Stellen kausal unvergleichbar. Die längste Kette von 0 bis T hat acht Links. Das Prüfprogramm kontrolliert dies aus beiden Ordnungen. Wir koppeln die Zweige über ihre gemeinsame Vorgeschichte. Ein direkter Kraftterm zwischen 10 und T würde eine zusätzliche Verbindung erfordern.

Für jede Stelle i = 8, 9, 10 beschreibt qᵢ eine dimensionslose Deformation. Die Zeiteinheit ist t₁−t₀ = 1 und das Vergleichsgewicht ist s = w₇ ≈ 0,003931808594. Beide sind bei der Variation der freien Variablen fest. Die Uhr liefert die relative Änderung des Linktaktes e, das Gewicht die relative Abweichung r. Die beiden Angaben dürfen voneinander abweichen.

    eᵢ = tᵢ−tᵢ₋₁−1                 rᵢ = wᵢ/s−1
    Eᵢ = κ/2 [(qᵢ−eᵢ)² + (qᵢ−rᵢ)²]
    Kᵢ = κm/2 (qᵢ−qᵢ₋₁)²          Lᵢ = Kᵢ−Eᵢ

**Physikalische Annahmen.** Im entspannten Zustand stimmen die drei Abweichungen überein. Für zwei unabhängige elastische Beiträge mit Minimum bei null verschwinden die linearen Terme ihrer Taylorentwicklung. Die ersten nichttrivialen Terme sind bei positiver zweiter Ableitung quadratisch. Wir setzen gleiche Steifigkeit κ an, vernachlässigen eine Kreuzkopplung und verwenden diese quadratische Form im Modell exakt. Eine positive Trägheit mit Änderung pro Link liefert Kᵢ. Der Entwicklungsschritt ist hier der Linkindex. Die Ersetzung durch eine variable Eigenzeit im Nenner ergäbe zusätzliche Zeitkräfte. Der Ansatz leitet sich aus diesen Annahmen ab. Die bisherige X6-Wirkung allein bestimmt sie nicht.

Am Nebenast gibt es eine einzige zusammengefasste Stufe. Sie sieht den mittleren Takt entlang der Höhe acht. Das vorgegebene Endgewicht w_T = 2⁻²⁰ ist sein eigener Bezug. Dort gilt e_T = (t_T−t₀)/8−1 und r_T = 0. Wir übernehmen das gleiche Glied mit q_T und dem vorbereiteten Wert c als Vorgänger. Das ist eine zusätzliche Modellwahl für diesen Ast. Es gibt insgesamt einen Feldtyp mit vier freien Werten. Nur auf der Dreierkette lässt sich seine Fortpflanzung über mehrere Stufen prüfen.

    q₇ = a                         P₁₁ = κm b
    S_R = L₈ + L₉ + L₁₀ − κm b q₁₀ + L_T
    S = I − V + S_R

a legt den Eingangswert fest. Der lineare Endterm verrichtet die Arbeit einer vorgegebenen Impulsbelastung. b bezeichnet die zugehörige Endsteigung. Der Index 11 an P₁₁ ist ein formaler Ausgang der Kette und hat keine Verbindung zum früheren X6-Ereignis 11. a, b und c bleiben bei der Variation fest. Die Hauptrechnung verwendet κ = 128 und m = 4. Die Wahl erfolgte explorativ. Als Gegenprobe untersuchen wir κ = 64.

### Übernommene Volumenwirkung und Steller

Die Kopplung Cᵢⱼ folgt für i ≺ j aus der Zahl der strikt dazwischenliegenden Ereignisse mit den Werten 1, −9, 16, −8 und ab vier mit null. Die sechs Korrekturen aus #533 bleiben erhalten. Auf (15,16), (16,18), (17,18) und (18,7) werden je 10⁻¹¹ abgezogen, auf (22,7) wird 89/8 abgezogen und auf (22,21) wird 19969/256 addiert. Ihre mikroskopische Herkunft bleibt offen. Bei fester Ordnung hat der rein geometrische Anteil keine Variation in t oder w.

    Fⱼ = 19 + Σᵢ Cᵢⱼ (tⱼ−tᵢ)²
    I = −½ Σⱼ wⱼ Fⱼ               Aⱼ = ∂I/∂wⱼ = −Fⱼ/2
    Jᵢ = ∂(I−V)/∂tᵢ

J enthält hier bereits die bisherigen Stellerkräfte. Die Rechnung verwendet die Reihe H mit Index 32, t₀ = 0, t₁ = 1, t₂ = 2+32/K und K = 2²¹. Die Gewichte von 0 bis 3 sind 1/8. Auf Z = {15,17,20,22} sind sie null. Mit den archivierten Sollzeiten τ, zᵢ = tᵢ−τᵢ und u = Σᵢ∈Z zᵢ/5 gilt

    V = K/2 [(t₃−19/6)² + (t₇−7)² + u² + Σᵢ∈Z (zᵢ−u)²]
        − (W−2048)(t₃−19/6)
    pᵢ = K(zᵢ−u)                  |pᵢ| ≤ 10⁻⁷

W beeinflusst die Kraft an 3. Alle drei Anfangszeiten bleiben vorgegeben. Ihre Reaktionen dürfen sich ändern. Die Gleichung bei 7 erhält die Rückwirkung des ersten Randglieds. Auch die bisher frei gewählten Ausgangszeiten und Gewichte werden neu bestimmt. Der Nebenast hat nur eine freie Zeit und einen freien Feldwert. Sein Gewicht bleibt wie bisher vorgegeben.

## 3 · Drei Gleichungen aus derselben Variation

Die Ableitung eines einzigen Glieds hat drei Beiträge. Pᵢ ist der Impuls des Felds. fᵢ und gᵢ sind seine Kopplungskräfte an Takt und Gewicht.

    Pᵢ = κm(qᵢ−qᵢ₋₁)     fᵢ = κ(qᵢ−eᵢ)     gᵢ = κ(qᵢ−rᵢ)
    δLᵢ = Pᵢ(δqᵢ−δqᵢ₋₁) − fᵢ(δqᵢ−δeᵢ) − gᵢ(δqᵢ−δrᵢ)

Nach Summation und Gruppierung nach unabhängigen Variationen folgen für i = 8, 9, 10 die Gleichungen

    Zeit       Jᵢ + fᵢ − fᵢ₊₁ = 0       mit f₁₁ = 0
    Gewicht    Aᵢ + gᵢ/s = 0
    Feld       Pᵢ − Pᵢ₊₁ = fᵢ + gᵢ
    Eingang    J₇ − f₈ = 0

Insbesondere ist f₈ = −(J₈+J₉+J₁₀). Ohne die Änderung bei 7 bliebe eine Kraft von rund 0,2214 unberücksichtigt. Die gesamte Tauschsteigung für w₈ → w₈+λ und w₉ → w₉−λ verschwindet, weil beide Einzelgleichungen gelten. Die Kompensation wird am stationären Zustand erreicht. Eine Identität über ein frei gewähltes Tauschintervall, wie sie der Satz aus #535 untersucht, ist damit nicht vorausgesetzt.

    J_T + f_T/8 = 0                κm(q_T−c) = f_T + g_T
    m = 4  ⇒  q_T = e_T−8J_T/κ,   κ(3e_T−4c) = 16J_T

An 0 tritt die entgegengesetzte Reaktion −f_T/8 auf. Der Nebenast erhält keine Kopplung an eine spätere Zeit der Hauptkette. Seine zwei Gleichungen bestimmen bei festen Vorgängerzeiten und den geprüften Koeffizienten die beiden Endwerte eindeutig.

| Hauptrechnung | N25 | N26 |
|---|---:|---:|
| t₈, t₉, t₁₀ | 7,982108 · 8,985612 · 10,015144 | 7,982492 · 8,985739 · 10,014373 |
| t_T | 10,910515 | 8,389573 |
| q₈, q₉, q₁₀ | −0,019622 · 0,004274 · 0,025797 | −0,019238 · 0,004020 · 0,024903 |
| q_T | 0,363802 | 0,048710 |
| J₇ = f₈ | −0,221442 | −0,221372 |
| J₈, J₉, J₁₀ | 0,320031 · −0,576628 · 0,478040 | 0,320340 · −0,576505 · 0,477537 |
| J_T | 0,000192316 | −0,000208169 |
| A₈, A₉, A₁₀ | 145,929956 · −284,092120 · 285,444730 | 145,968640 · −284,110483 · 285,347243 |
| Reaktionen an 0, 1, 2 einschliesslich Rand | 0,047223 · 3,109766 · 0,497651 | 0,061557 · 3,088529 · 0,504856 |

### In welchem Sinn ist das Feld dynamisch?

Für m > 0 bestimmt das innere Glied den nächsten Wert aus zwei aufeinanderfolgenden Feldwerten und der gegenwärtigen Anregung.

    qᵢ₊₁ = 2qᵢ−qᵢ₋₁ + (eᵢ+rᵢ−2qᵢ)/m

Für die Differenz zweier Bahnen bei identisch vorgegebenen e und r bleibt E(x,y) = m(y−x)²+2xy erhalten. Es gilt mE = [my−(m−1)x]²+(2m−1)x². Für m > 1/2 sind solche Abweichungen gleichmässig beschränkt. Bei 0 < m ≤ 1/2 gibt es eine freie Lösung mit mindestens linearem Wachstum. Diese Aussage betrifft vorgegebene Anregungen. In der gekoppelten Rechnung sind die Zeiten und Gewichte selbst unbekannt. Sie ist eine stationäre Randwertaufgabe. Die Stabilität ihrer vollständigen zeitlichen Entwicklung bleibt offen.

## 4 · Warum Trägheit in diesem Modell nötig ist

Bei 10 endet die Kette. Für dⱼ = t₁₀−tⱼ und H = {14,18,19,22} liefern die tatsächlichen Kopplungen der Spalte 10

    G₁₀ = d₉ − 9d₈ + 16d₇ − 8 Σⱼ∈H dⱼ
    F₁₀ = 19 + d₉² − 9d₈² + 16d₇² − 8 Σⱼ∈H dⱼ².

Es genügen die kausale Reihenfolge und t₇−t₁₉ ≥ 8/5. Drei der vier Abstände in der Summe sind mindestens d₇ und der vierte mindestens d₇+8/5. Mit 0 < d₉ < d₈ < d₇ folgt G₁₀ < −12,8 und F₁₀ < −1,48. Deshalb haben die beiden alten Reaktionen dasselbe positive Vorzeichen.

    J₁₀ = −w₁₀ G₁₀ > 12,8 w₁₀     A₁₀ = −F₁₀/2 > 0,74
    P₁₁−P₁₀ = J₁₀ + s A₁₀ > 12,8 w₁₀ + 0,74 s > 0

Für m = 0 verschwinden beide Impulse bei beliebigen endlichen a, b und c. In der letzten Feldgleichung müssten die beiden negativen Kräfte dann zusammen null ergeben. Das ist unmöglich. Selbst wenn man bei gleichen Impulsen einen gemeinsamen absoluten Restfehler ε in den drei Endgleichungen zulässt, muss ε grösser als (12,8 w₁₀ + 0,74 s)/(2+s) sein.

Der Ausschluss setzt die angegebene Kraftbilanz und die Orientierung der beiden Kopplungen voraus. Andere statische Potentiale oder ein vom Trägheitsparameter unabhängiger äusserer Endimpuls fallen ausserhalb dieses Satzes.

## 5 · Was die Kalibrierung leistet

Die ersten Versuche mit a = b = c = 0 lösen die Gleichungen lokal, verletzen jedoch die Stellergrenze. Wir behandeln die drei Randdaten daher als unbekannte Präparation. Bei W = 2048 verlangen wir zusätzlich p₁₅ = p₂₂ = p₁₇+p₂₀ = 0. Wegen des Stellergesetzes fixiert dies t₁₅, t₂₂ und die Summe t₁₇+t₂₀. Alle vier Stellerzeilen bleiben Teil der Rechnung. Die verbleibende Differenz der Stellerkräfte wird gelöst. Diese drei Bedingungen sind eine bewusste Wahl. Sie setzen weder die Zielgewichte noch die alten Restkräfte an 8, 9 und 10 als Eingaben ein.

Wir runden das Ergebnis auf elf Nachkommastellen. Mit diesen drei jetzt festen Zahlen lösen wir sämtliche Gleichungen erneut, einschliesslich aller Stellerzeiten. Es gibt keine Nachführung der Randdaten im Transfer mit verändertem W.

| Präparation und Prüfung | N25 | N26 |
|---|---:|---:|
| a | −0,04196517983 | −0,04094261177 |
| b | 0,02464789002 | 0,02400695882 |
| c | 0,27285477547 | 0,03652893343 |
| Grösster Betrag von pᵢ bei W = 2048 | 1,58 · 10⁻¹² | 2,58 · 10⁻¹² |
| Obergrenze für 2035 bis 2061 | 9,791 · 10⁻⁸ | 9,789 · 10⁻⁸ |
| Untergrenze für den Betrag von p₂₂ bei 2034 und 2062 | 1,0471 · 10⁻⁷ | 1,0468 · 10⁻⁷ |
| Grösster Betrag von pᵢ bei drei Nullen | 0,01167 | 0,01121 |
| Grösster Betrag von pᵢ bei vertauschten Daten | 0,00164 | 0,00524 |

**Stetiger Transfer.** Für jedes reelle W zwischen 2034 und 2062 existiert in einer schmalen Umgebung der berechneten Lösungskurve genau eine stationäre Lösung. Das gilt auch, wenn sich a, b und c unabhängig um bis zu 10⁻¹² von den gerundeten Werten unterscheiden. Auf dem gesamten Intervall beträgt der kleinste kausale Zeitabstand mehr als 0,09279. Alle variablen Gewichte liegen zwischen 0 und 1. Die Grenze für die vier Stellerkräfte ist auf [2035, 2061] garantiert. Die zwei benachbarten ganzzahligen Werte verletzen sie jeweils auf diesem Zweig. Die genauen reellen Übergangspunkte und andere Lösungszweige bleiben offen.

**Abhängigkeit vom Materialgesetz.** Mit κ = 64, m = 4 und erneut aus den drei Stellerbedingungen bestimmten Randdaten erhält man ebenfalls zulässige Zustände. Der Kontrast (w₈−w₉)/(w₈+w₉) wechselt von −0,005397 auf +0,019654 bei N25 und von −0,005073 auf +0,020007 bei N26. Schon das Vorzeichen ist also durch die bisherigen Bedingungen allein unbestimmt. Die Gegenprobe ändert gleichzeitig die Steifigkeit und die Präparation. Sie isoliert keinen partiellen Effekt von κ.

## 6 · Eine überprüfbare Folgerung für die Uhren

Wenn beide Gleichungen gelten, lassen sich die Gewichte und das Feld aus Zeitdaten zurückrechnen. Bei einem Schnitt vor i heben sich die inneren Kräfte des Kettenrests i bis 10 auf. An diesem Rest gibt es keine ausgehenden Kopplungen zu anderen Stellen. Für i ≤ j ≤ 10 gilt daher mit einer Summe über alle Vorgänger ausser den schon im Kettenrest liegenden

    Dᵢⱼ = Σ_{l ≺ j, l ∉ {i,…,j−1}} C_lj (tⱼ−t_l)
    fᵢ = −Σ_{h=i}¹⁰ J_h = Σ_{j=i}¹⁰ Dᵢⱼ wⱼ.

Die Differenz der beiden Kopplungskräfte eliminiert qᵢ. Damit folgen drei Gleichungen, die sich in der Reihenfolge 10, 9, 8 lösen lassen.

    (κ/s − Dᵢᵢ) wᵢ = κ(tᵢ−tᵢ₋₁) + s Aᵢ + Σ_{j>i}¹⁰ Dᵢⱼ wⱼ
    qᵢ = wᵢ/s − 1 − s Aᵢ/κ
    m = [2q₉ − e₉ − r₉] / [2q₉ − q₈ − q₁₀]

Die mittlere Feldgleichung benötigt weder die Eingangsdeformation noch den Endimpuls. Ist ihr Nenner null, muss auch der Zähler verschwinden und diese Gleichung identifiziert m nicht. In beiden Hauptfällen sind die drei Diagonalen grösser als 30 000 und der letzte Nenner ist grösser als 0,00237.

**Test ohne Eingabe von m.** Verwendet werden nur die 14 Uhren an 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20 und 22 sowie die Kopplungen, κ und s. Eine gemeinsame Verschiebung der Uhren hat keinen Einfluss. Bei einem unabhängigen absoluten Fehler von höchstens 10⁻⁸ pro Uhr liegen die folgenden konservativen Schranken für die zwei Hauptfälle vor.

| Ergebnis der Intervallrechnung | Gemeinsame Grenze |
|---|---:|
| Absoluter Fehler je rekonstruiertem Gewicht | < 8,05 · 10⁻¹¹ |
| Absoluter Fehler je Feldwert der Dreierkette | < 2,07 · 10⁻⁸ |
| Absoluter Fehler des Kontrasts | < 2,08 · 10⁻⁸ |
| Rekonstruierter Trägheitsparameter | 3,999827 bis 4,000173 |

Die Zeiten stammen aus Lösungen des neuen Modells. Dies ist eine interne Konsistenzprüfung und liefert einen Test für künftige unabhängige Uhrdaten. Er setzt bekannte Steifigkeit und Gewichtsnormalisierung voraus. Er benötigt die Zeit bei 10 und ist damit eine rückblickende Auswertung.

### Was sich an der früheren Messung ändert

Das geometrische Schichtgesetz aus #535 ergibt weiterhin exakt A₈−A₉. Auch der Leser bei 8 mit fünf früheren Gewichten rekonstruiert den Kontrast, weil die Zeilen 11, 12 und 13 unverändert bleiben. Der alte Leser bei 7 müsste die zusätzliche Kraft f₈ kennen. Für die aktive Vierpunktmessung aus #534 liefert das neue Potential bei festgehaltenem q auf jedem der zwei Links einen Beitrag +κ. Die gemischte Differenz geteilt durch 4h² misst daher wᵢ+κ. Vor der Bestimmung der Widerstandslänge ist κ abzuziehen. Bei N25 ergäbe die unkorrigierte Messung einen Kontrast von nur etwa −1,64 · 10⁻⁷ anstelle von −0,005397. Bei einem während der Messung mitbewegten Feld wäre die Antwort neu herzuleiten.

## 7 · Wie die Lösungen abgesichert sind

Die unbekannten inneren Zeiten sind 3, 7, die vier Stellerzeiten und die Zeiten an 4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23 sowie zusätzlich 24 bei N26. Zu dieser letzten Liste kommen die zugehörigen Gewichte hinzu. Damit ergeben sich 30 beziehungsweise 32 innere Unbekannte. Die vier Ausgangszeiten, drei neuen freien Gewichte und vier Feldwerte ergänzen sie zu 41 beziehungsweise 43. Bei der Kalibrierung treten a, b und c an die Stelle der drei festgehaltenen Zeitkombinationen. Die Jacobi-Matrix ist dann im Allgemeinen unsymmetrisch.

**Punktweise Kontrolle.** Python schlägt mit gerundeten Newton-Schritten einen Mittelpunkt x und eine Näherungsinverse M vor. Alle abschliessenden Ungleichungen werden mit exakten Brüchen geprüft. Für das Gleichungssystem G, die Jacobi-Matrix H, die Maximumsnorm und den Radius ρ = 10⁻⁴⁰ sind dies

    q = ‖1−M H(x)‖ + ‖M‖ L ρ < 10⁻¹⁸
    ‖M G(x)‖ + qρ < ρ.

Die quadratischen Randglieder haben konstante zweite Ableitungen. Die Lipschitzgrenze L der Jacobi-Matrix folgt aus dem kubischen Volumenterm. Pro betroffener Zeile und Kante genügt 4 mal der Betrag des Kopplungskoeffizienten. Es ergeben sich 40481/64 und 40737/64. Auch bei der inversen Kalibrierung vergrössert die Ersetzung δt₂₀ = −δt₁₇ die Maximumsnorm nicht. Die übrigen neuen Spalten sind konstant. Zentrale Differenzen prüfen alle Koordinaten der Wirkung, des Gradienten und die Spalten des inversen Problems. Die Reihenfolge und die Vorzeichen werden mit dem Einschlussradius kontrolliert.

**Stetige Kontrolle.** Für die gerundete feste Präparation und λ = (W−2048)/14 verwenden wir Mittelpunkte x+λv, wobei v das −14-Fache der Spalte von M zur Gleichung an 3 ist. Die Röhre hat Radius 10⁻⁹. H ist affin und M G entlang der Geraden höchstens quadratisch in λ. Die Auswertungen bei −1, 0 und 1 bestimmen alle Koeffizienten. Die Summe ihrer Beträge begrenzt jede Komponente des Schritts. Hinzu kommt der lineare Einfluss der drei Präparationsfehler. Für jede Zeile i wird die Summe der Absolutwerte des Defekts am Zentrum zur entsprechenden Summe der linearen Änderung entlang v und zum Beitrag ‖Mᵢ‖₁ L · 10⁻⁹ addiert.

In beiden Fällen ist die Kontraktionszahl kleiner als 0,036 und der Schritt kleiner als 5,14 · 10⁻¹⁰. Damit bildet die Iteration die Röhre bei festem λ in sich ab. Ein weiterer komponentenweiser Einschluss am Fixpunkt begrenzt den Fehler an jeder Stellerzeit. Für pᵢ wird der zugehörige Fehler plus ein Fünftel der Summe der vier Fehler mit K multipliziert. An den vier Werten 2034, 2035, 2061, 2062 wird die Lösung zusätzlich in einem engen Einzelwürfel vom alten Referenzzustand aus neu bestimmt und der Röhre zugeordnet. Insgesamt sind 18 lokale Lösungen eingeschlossen. Acht davon verletzen die Stellergrenze und sind als Gegenproben gekennzeichnet.

**Lean und Mathlib.** Lean 4.24.0 prüft 69 neue Sätze in acht Modulen. Glied und Kette behandeln die erste Variation. Seite prüft den zweiten Ausgang und die Mischantwort. Impuls untersucht die Rekursion. Ende liefert den Ausschluss bei 10. Auslese beweist die Rückwärtsformeln. Einschluss beweist das allgemeine lokale Existenz- und Eindeutigkeitskriterium mit dem Banachschen Fixpunktsatz. Zertifikat summiert im Lean-Kernel für zwei gerundete Zeugen alle 41 und 43 Gleichungsreste in ganzzahliger Skalierung erneut. Jeder absolute Rest ist kleiner als 10⁻³⁰. Diese beiden Rechnungen kommen ohne Axiome aus.

Die konkrete Übertragung aus den Archiven, die Matrixabschätzungen und die Fehlerintervalle erfolgen separat in Python. Die allgemeine Schlussregel und die gerundeten Residuen sind formal geprüft. Die vollständige numerische Beweiskette ist damit noch keine durchgehende Lean-Formalisierung. Eine stationäre Lösung liefert auch keinen Nachweis eines Wirkungsminimums.

## 8 · Konsequenz für die weitere Forschung

**P3 bleibt auf HOLD.** Nachgewiesen ist ein möglicher dynamischer Ausgleich auf zwei endlichen, markierten Ordnungen. Die Randdaten hängen von der betrachteten Ordnung ab. Die Ausgangsbelastung b und die zusammengefasste Stufe bei T stammen aus dem Modellansatz. Die Gleichsetzung dieses Randes mit der räumlichen Staubballoberfläche, eine globale Raumzeitmetrik und ein Grenzübergang sind offen.

Der nächste aussagekräftige Test wäre eine Vorschrift für a, b und c allein aus zugänglichen früheren Daten, mit unabhängig festgelegter Steifigkeit. Die Vorschrift müsste vor der Auswertung der neuen Geschichte feststehen. Entscheidend sind die Vorhersage des Gewichtsvorzeichens, die Schranke an den vier Stellern und die Übereinstimmung der aus Uhren bestimmten Trägheit. Ein direktes Übertragen der drei Zahlen auf die andere Ordnung scheitert bereits in dieser Studie.

- [Autonomie 5 und zulässige Stellerkräfte, #527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527)
- [Endliche Randwirkung und X6-Variation, #533](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533)
- [Uhrenkontrast und Widerstandsmetrik, #534](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/534)
- [Kausale Randmessung, eingefrorener Eingabestand #535](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/8d8df8edcf9b0b9aba93345da6bcf0f04e617166/research/rax_cqg/dust_collapse/p3_kausale_randmessung_v0_1)
