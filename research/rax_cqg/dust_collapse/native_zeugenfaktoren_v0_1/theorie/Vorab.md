# Theorieprüfung vor der Zerlegung der beiden festen Zeugen

Stand 10. Dezember 2026, Europe/Zurich. **Die Schlussregeln sind mathematisch tragfähig.** Diese Vorprüfung betrifft den Versuchsplan. Sie enthält keine neue Faktorisierung, Rückexpansion, Boxbewertung oder Rangrechnung. Massgeblich ist der [Anschlussvertrag der Gewichtsstudie](../quellen/gewicht/Anschlussvertrag.md), insbesondere dessen Abschnitte 3 bis 7.

## 1. Welche Matrix wird geprüft?

Für eine Ordnung N und einen Archivfall c bezeichne X_c die ursprüngliche kartesische Box und S_c die zugehörige stationäre Lösungsmenge in X_c. Stationäre Existenz, M-Regularität und die beiden Gleichheiten y4=y5 und w4=w5 sind an die übernommenen Zustandsdaten gebunden. Der [Vorgängerbefund](../quellen/gewicht/audit_theorie/ERGEBNISAUDIT.md) rechtfertigt diese Beziehungen auf S_c. Ihre Gültigkeit auf der ganzen Box folgt daraus nicht.

Die [C-Studie](../quellen/gewicht/quellen/c_rang/README.md) bezieht sich auf die bereits nach q differenzierte Matrix C mit sechs Spalten. Bezeichne mit C* die Matrix nach Anwendung von y4 ↦ y5 auf ihre Einträge. Dann stimmen C und C* an jedem Punkt von S_c überein. Der festgelegte Zeuge D_N ist die gespeicherte Determinante eines 6×6-Teils von C*. Damit genügt es, diesen einen gespeicherten Zeugen auszuwerten. Seine Zeilenfolge bleibt die Auswahlfolge des ursprünglichen Zertifikats. Ein nachträgliches Sortieren kann das Vorzeichen ändern.

| Ordnung | Originalzeilen in Auswahlfolge | Exponentenpositionen | Variablenfolge der Spalten |
| --- | --- | ---: | --- |
| N25 | 14, 15, 16, 18, 12, 17 | 46 | w7, w8, w9, w10, tau, W |
| N26 | 15, 16, 17, 19, 13, 18 | 48 | w7, w8, w9, w10, tau, W |

Die Spaltenindizes sind jeweils 0 bis 5. Beide Zeugen haben im Quellregister 48 Terme. Die Zahl ihrer Terme bestimmt weder die Länge des Exponentenvektors noch die Anzahl der Faktoren. Die alte Determinantenidentifikation wird übernommen. Neue Differentiation, Elimination oder Minorauswahl sind hier ausgeschlossen.

## 2. Warum die Produktidentität genügt

Für einen rohen rationalen Faktor g mit positiver Vielfachheit m sei L das positive kleinste gemeinsame Vielfache der Koeffizientennenner und h der positive grösste gemeinsame Teiler der ganzzahligen Koeffizienten von Lg. Sei s das Vorzeichen des Koeffizienten am lexikographisch grössten vollständigen Exponentenvektor. Dann ist f = sLg/h primitiv, der bezeichnete Koeffizient positiv und g = (sh/L)f. Der Skalar trägt mit (sh/L)^m zum Gesamtfaktor γ bei. Die Normierung erfolgt vor dem Zusammenfassen gleicher Faktoren. Die Reihenfolge verwendet die vollständigen Termlisten und numerische Vergleiche.

In jeder Ordnung ist die Gleichheit

    D_N = γ ∏ f_j^m_j

im rationalen Polynomring durch vollständige Rückexpansion zu belegen. Der Vergleich umfasst die Vereinigung beider Monomträger. So würden auch zusätzliche Monome und fehlende Koeffizienten erkannt. Die interne Gegenrechnung benutzt dieselbe versiegelte Faktorquelle und eigene rationale Arithmetik. Sie prüft die Normierung und die Zwischenprodukte. Eine weitere Faktorsuche ist für diesen Nachweis entbehrlich. Die Aussage erhebt keinen Anspruch auf einen gesonderten Irreduzibilitätsbeweis.

## 3. Einschliessung und Entscheidung

Für jedes X_c wird jedes f_j als geordnete Summe rationaler Monome eingeschlossen. Bei intervallweiser Multiplikation zweier geschlossener reeller Intervalle bestimmen Minimum und Maximum der vier Endpunktprodukte die neuen Grenzen. Die Potenz mit positivem ungeradem Exponenten ist monoton. Bei positivem geradem Exponenten entscheidet die Lage zum Nullpunkt über die untere Grenze. Enthält das Basisintervall null, beträgt diese untere Grenze null. Für eine Konstante gilt die punktförmige Einschliessung. Ein Exponent null steuert unabhängig von der Variablen den Faktor eins bei.

Bezeichne I_j die so erhaltenen Faktorenintervalle. Für jeden einzelnen Punkt x in X_c gilt f_j(x) ∈ I_j. Durch Induktion über die feste Produktfolge folgt

    D_N(x) ∈ J_c = [γ,γ] ∏ I_j^m_j .

Die Argumentation verlangt keine Unabhängigkeit der Faktoren. Abhängigkeiten können den Bereich vergrössern. Das alte expandierte Intervall bleibt getrennt und wird nicht neu ausgewertet. Für nichtleere endliche I_j, positives m_j und γ ≠ 0 gilt als Plausibilitätskriterium für die **berechneten Intervalle**, dass J_c genau dann null enthält, wenn mindestens ein I_j null enthält. Ferner ist J_c genau dann [0,0], wenn mindestens ein I_j genau [0,0] ist. Beide Aussagen folgen unmittelbar aus der Multiplikation geschlossener Intervalle. Eine Intervallnull liefert für sich allein keine stationäre Nullstelle.

| Gültig geprüfte Einschliessung | Schluss auf S_c |
| --- | --- |
| J_c strikt positiv oder strikt negativ | D_N ist überall ungleich null. Der Minor liefert die Untergrenze sechs und die sechs Spalten die Obergrenze sechs. |
| J_c enthält null und mindestens einen weiteren Wert | Der Zeuge bleibt offen, auch bei blosser Berührung eines Randpunkts mit null. |
| J_c = [0,0] | D_N verschwindet auf X_c und damit auf S_c. Der genaue Rang bleibt offen, weil ein einzelner verschwindender Minor keine obere Rangschranke unter sechs belegt. |
| Eine vorgeschriebene Bindung, Identität oder Budgetprüfung scheitert | NOT_CERTIFIED hat Vorrang. Ein Kontrollfehler ist kein Rangbefund. |

Soweit die vorausgesetzte M-Regularität am selben Zustand gesichert ist, erhält die Linksmultiplikation mit −M⁻¹ den Rang in der Identität D_q u = −M⁻¹C. Weder diese Identität noch ein Rangzertifikat entscheidet über eine physikalische Eichreduktion.

## 4. Abgrenzung des Versuchs

Die Sequenz beginnt mit versiegelten Quellen, Codes, Umgebung und Ablauf. Die beiden einzigen Faktorisierungsaufrufe erfolgen in der Reihenfolge N25, N26 mit explizitem QQ und vollständigen Variablen. Jeder neue symbolische Familienprozess erhält die 240-Sekunden-Grenze. Die Grenze von 200000 Monomen gilt nach jedem Beitrag zu jeder eigenen expliziten Polynomtabelle. Interne Arbeitstabellen des externen Faktorisierers und der gesamte Speicherverbrauch sind davon nicht erfasst.

Die vollständige Faktorquelle muss vor der unabhängigen Rückprüfung gebunden sein. Erst die getrennten symbolischen Bindungen und ihr erfolgreicher Vollvergleich geben die Intervallphase frei. Sie umfasst je Implementierung 16(k25+k26) Faktorbewertungen und 32 geordnete Produktfolgen. Getrennte Intervallbindungen gehen dem Endvergleich voraus. Die tatsächlichen Erstprozesse und die beiden späteren lesenden Prüfungen des endgültigen Pakets sind zeitlich getrennte Nachweise.

Sollten nullhaltige Faktoren übrig bleiben, ist für einen **späteren** Versuch zu unterscheiden, ob sich die Unsicherheit bereits auf der ganzen Box beseitigen lässt oder ob sie eine Beziehung aus den stationären Gleichungen erfordert. Der aktuelle Vertrag gestattet keinen nachgeschobenen Gleichungs- oder Teilboxtest. Bei vollständiger Nullfreiheit wäre stattdessen die Reichweite der Rangübertragung auf die festgelegte mathematische Antwort zu prüfen. Diese Alternativen sind Überlegungen für eine spätere Festlegung.

P3 bleibt HOLD. Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED. Die gemeinsame vollständige physikalische Anfangspräparation und die gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED.
