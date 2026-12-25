# N5 · Wann verändert Materie die gewählte Ordnung?

**Eine Änderung der Ordnung kann die Uhr und das innere Gewicht verändern. Im Sieben-Orte-Versuch kann auch das Randgewicht die bevorzugte Ordnung wechseln lassen. Dazu braucht es ein zusätzliches Auswahlgesetz.** Die Rechnung isoliert, woher die Empfindlichkeit kommt.

## Feste und veränderliche Ordnung

Bei festem C ist D(C) in [S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5409fff1758a3cc0a5fc31907f1779421f7a6949/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) konstant. Wir verwenden wie I1.39 nur den unveränderten Schichtkern und den Staubterm, hier ergänzt um die Geometriesumme. Keine Steller, Markierungen oder Skalarsonden. Der Ansatz übernimmt die Schichtzahlen von [Benincasa und Dowker](https://arxiv.org/abs/1001.2725). Das endliche Beispiel liefert keinen Kontinuumsgrenzwert.

Für b = (1, −9, 16, −8, 0, …) und rᵢⱼ Ereignisse im offenen Intervall setze cᵢⱼ = b[rᵢⱼ]. Es gilt D = 7 − Σ cᵢⱼ und Fⱼ = 19 + Σᵢ cᵢⱼ(tⱼ − tᵢ)² über alle strikten Vorgänger. Wir vergleichen I = gD − Σ wⱼFⱼ/2. Bei Ordnungstausch und unveränderten Feldern kann der Staubterm variieren. Nach erneutem Lösen trägt jeder frei variierte innere Gewichtsterm wegen Fⱼ = 0 zum Wert genau null bei. Das gilt erst nach der Variation. Es lässt weder die Uhrreaktionen verschwinden noch erlaubt es, den Staub aus den Gleichungen zu streichen.

## Sieben Ereignisse und sieben Elternmengen

Der Ursprung hat Uhr 0. Drei unvergleichbare Geschwister folgen mit Uhr 1. Der innere Ort 4 folgt einer nichtleeren Teilmenge von k dieser Geschwister mit Uhr 1+x. Ort 5 folgt 4 mit Uhr 2. Ort 6 folgt 5 und allen Geschwistern mit Uhr 3. Die transitive Hülle legt die Ordnung fest. Bis auf w₄ und t₄ sind alle Felder fest. Das Endgewicht w₆ = m ist dimensionslos, alle anderen Randgewichte sind u = 1/8. m ist keine gemessene Masse.

Direkte Intervallzählung mit bₖ = b[k] ergibt

* D = 8 − 7k − bₖ − bₖ₊₁
* F₄ = 19 + kx² + bₖ(1+x)²
* F₅ = 19 + (1−x)² − 9k + 4bₖ₊₁
* F₆ = 32 − 9(2−x)² + 60k

Bei x = 1/2 ändert sich die Ableitung nach w₄ von k = 1 zu k = 3 um −11/8. Für die neue stationäre Lösung brauchen wir F₄ = 0 und die Uhrbilanz

**w₄ = [u(1−x) − 9m(2−x)] / [bₖ + (k+bₖ)x].**

Für k = 2 bleibt F₄ positiv. Für k = 1,3 fällt F₄ streng und wechselt zwischen 0 und 1 das Vorzeichen. Die 110 rationalen Halbierungen ergeben folgende Werte.

| Eltern | Beschriftete Fälle | D | x gerundet | Determinante der inneren Hesse-Matrix |
|---|---:|---:|---:|---:|
| 1 | 3 | −6 | 0,461072193 | −161 |
| 2 | 3 | – | keine Lösung | – |
| 3 | 1 | −5 | 0,581742423 | −119 |

Die Gewichtsformel ist für festes x affin in m und für festes m gebrochen linear in x ohne Pol im Wurzelintervall. Die geprüften Endpunkte sichern 0 < w₄ < 1 auf dem gesamten Band [0,01, 0,25]. Die Determinante ist −[bₖ + (k+bₖ)x]². Damit sind beide inneren Lösungen Sattelpunkte.

## Neues Postulat und seine Grenze

Wir wählen unter den **stationären Werten verschiedener Ordnungen** den kleinsten. Dies ist ein zusätzliches Vergleichsgesetz. Es folgt weder aus stationärer Variation noch aus einer Quantensumme. Schreibe Δ als Differenz der jeweiligen Lösungen mit drei und einem Elternort. Dann ist ΔD = 1 und

**ΔI = g − (u ΔF₅ + m ΔF₆)/2.**

Die Differenz fällt wegen ΔF₆ > 0 streng mit m. Bei g = 1 liegt der Wechsel zwischen 0,099539638754 und 0,099539638755. Bei g = 2 liegt er zwischen 0,115771876868 und 0,115771876869. Darunter gewinnen die drei gleichwertigen Varianten mit einem Elternort, darüber die volle Elternmenge. An der Schwelle herrscht Gleichstand. Das Raster ergibt 9 zu 16 bzw. 11 zu 14 Entscheidungen für eine bzw. drei Eltern. Die zweite Rechnung verwendet die geschlossene Wurzel, zentrierte Differenzen und eine Sekante. Sie bestätigt alle 50 Vergleiche.

Ohne die beiden Randbeiträge im abschliessenden Vergleich bliebe stets ΔI = g. Das ist eine Diagnose der Auswahl nach der Feldlösung. Eine Variation unter Weglassen dieser Beiträge wäre ein anderes Modell. Der Wechsel beruht vollständig auf der Randbewertung und ist bei unbekanntem m keine frühe Wachstumsregel. Eine autonome Reaktion der Geometrie auf eine unabhängig erhaltene Materieportion ist damit weiter offen. N6 prüft daher den klassischen Grenzfall getrennt.
