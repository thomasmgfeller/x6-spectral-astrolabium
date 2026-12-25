# N4 · Liefert die Bewegung eine frühe Unterscheidung?

**Ergebnis.** Bei Ereignis 15 ist die erste Uhrreaktion in den verglichenen Fällen gleich. Die zweite partielle Ableitung der vollständigen Staubwirkung an derselben Stelle trennt die Fälle streng monoton. Sie braucht aber Felder jenseits des Schnitts. Eine Geschwindigkeit aus den verfügbaren Uhrdifferenzen hilft ebenso wenig wie die vollständigen ersten Reaktionssummen der Vorgänger.

## Gleiche Eingaben

Wir halten innerhalb von N25 und N26 jeweils die Ordnung mit den beiden Hilfsenden, den Schalter s, W = 2049, D und den Quellenanteil a fest. Es gelten die zertifizierten Zeitäste von I1.36 für 1941 ≤ D ≤ 1942,75 und |a| ≤ 1,5 × 10⁻⁹. Nur der normierte Versatz η läuft von −1 bis 1. Die Hilfsuhren zeigen 8 ± δ mit δ = (896 + η) × 10⁻¹⁴ in N25 und (505 + η) × 10⁻¹⁴ in N26.

Die strikte Vergangenheit P von 16 ist die Kette 0, 1, 2, 15. Alle vier Uhr- und Gewichtsfelder sind konstant. Auch t₁₆ ist wegen der eindeutig gewählten Nullstelle der nur von Vorgängeruhren abhängigen Normgleichung gleich. Damit sind sämtliche endlichen Differenzen dieser Uhren gleich. Einen räumlichen Abstand oder ein mitbewegtes Volumen würde die Berechnung einer Geschwindigkeit oder Expansion zusätzlich benötigen. Jede ausschliesslich aus den identischen Daten gebildete solche Grösse ist ebenfalls gleich.

## Erste Antworten an jedem frühen Schnitt

Schreibe fᵢⱼ = cᵢⱼ wⱼ (tⱼ − tᵢ). Für jede nach unten abgeschlossene Teilmenge A von P und jedes i in A ist die Summe der Beiträge von i zum Komplement genau

$$
\sum_{j\notin A,\ i\prec j} f_{ij}=J_i-J_i^{A}.
$$

Dabei bezeichnet Jᵢᴬ die Bilanz mit beiden Enden in A. Kein Paar tritt von aussen nach A ein. Die Intervallzahlen interner Paare bleiben unverändert. Für i = 0, 1, 2 sind die vollen Reaktionen die durch D und s festgelegten Sollreaktionen. Für 15 ist J₁₅ = 0. Die internen Antworten sind aus bekannten Feldern bestimmt. Somit bleiben sogar alle ausgehenden Summen je Ausgangsort konstant, obwohl sich einzelne Paarbeiträge ändern.

Der Test rekonstruiert genau fünf Teilmengen einschliesslich der leeren. Er vergleicht die zehn Komponenten je Stamm als Polynome modulo der jeweiligen Originalgleichung. Für die offenen Orte 8, 9, 10 berücksichtigt er die im Code verwendete Variable wⱼ tⱼ. Dies ist eine Aussage über die angegebenen Reaktionssummen, keine Identifikation als mechanischer Materiestrom.

## Ein Unterschied in der zweiten Ableitung

Für H₁₅ = ∂²I_d/∂t₁₅² des Staubterms bei unabhängigen Feldern verschwindet wegen w₁₅ = 0 der gesamte eingehende Anteil. Auf der Vergangenheit allein ist H₁₅ daher null. In der vollständigen Ordnung folgt

$$
H_{15}=8w_7-(1-10^{-11})w_{16}+9w_{18}+9w_{19}-16w_{21}
+8\sum_{j=23}^{e-1}w_j,
$$

mit e = 24 bzw. 25. Erst nach der partiellen Ableitung wird die Lösung eingesetzt. Dann differenzieren wir diese Zahl längs der stationären Familie nach η. w₇ ist konstant. Für jede andere Komponente nutzen wir die rationalen Ableitungsschranken aus der Fixpunktgleichung von I1.36. Bei Radiusvektor r, Kontraktionsschranke q und komponentenweisen oberen Grenzen hᵢ für die expliziten Parameterableitungen der Korrekturabbildung genügt als Fehler der affinen Steigung die Grösse hᵢ + q rᵢ maxⱼ(hⱼ/rⱼ)/(1−q). Die gewichtete Intervallsumme berücksichtigt jedes Vorzeichen.

| Stamm | Untere und obere Schranke für ∂H₁₅/∂η | Spätere Gewichtsterme |
|---|---|---|
| N25 | −2,2649439 × 10⁻⁷ bis −2,2649106 × 10⁻⁷ | 6 |
| N26 | −2,2923119 × 10⁻⁷ bis −2,2922775 × 10⁻⁷ | 7 |

Beim Wechsel zwischen den beiden Extremen ändert sich H₁₅ damit um mehr als 4,4 × 10⁻⁷ im Betrag. Diese Krümmung im Raum der Uhrwerte ist keine Raumzeitkrümmung. Sie ist auch keine gemessene Antwort eines Geräts, das die anderen Felder frei reagieren lässt. Gerade das Festhalten der späteren Felder macht den Unterschied aus. Eine Messung dieser Ableitung vor 16 ist nicht aus den bisherigen Eingaben konstruiert.

## Impuls am Eingang von 16

Wir bilden den Beitrag der eingehenden Paare zur Uhrvariation am Ziel. Mit F₁₆(z) = Az² − 2Bz + C aus der Normgleichung und dem Ast negativer Ableitung gilt

$$
P_{16}=-w_{16} F'_{16}(t_{16})/2=w_{16}\sqrt{B^2-AC}.
$$

Die Koeffizienten folgen aus den Paarwerten und den vier Vorgängerzeiten. Die exakte Kontrolle durch Quadrieren liefert 0,99987 < P₁₆/w₁₆ < 0,99988 in beiden Stämmen. Ein bereits gemessener Impuls dieser Art würde das Gewicht bestimmen. Seine Berechnung aus der stationären Lösung setzt dasselbe Gewicht voraus. Als frühe zusätzliche Eingabe müsste seine Vorbereitung unabhängig erklärt werden.

## Schlussfolgerung und Grenzen

Die Prüfung ergibt keinen frühen Ersatz für den fehlenden Versatz. Ein unabhängig präpariertes Geschwindigkeitsfeld oder eine Dynamik mit veränderlicher Geometrie bleibt möglich. Die Untersuchung verändert keine spätere Einstellung an einer bereits beobachteten frühen Messung und verwirft keine Fälle nach dem Ausgang. Alle verglichenen Lösungen erfüllen ihre jeweiligen Randbedingungen. P3 bleibt auf HOLD.

[Projektgleichungen S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5409fff1758a3cc0a5fc31907f1779421f7a6949/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) · [I1.36 bis I1.40](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5409fff1758a3cc0a5fc31907f1779421f7a6949/research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/pruefung). Die Unterscheidung zwischen Randwertvariationen und einem Anfangswertproblem erläutert [Galley, 2013](https://arxiv.org/abs/1210.2745) in einem anderen mechanischen Kontext. Die X6-Schranken folgen allein aus den hier geprüften Modellgleichungen. test.py verwendet ref/a36/test.py und ref/a37rank/test.py. Interne Nachrechnung mit Python 3.12.
