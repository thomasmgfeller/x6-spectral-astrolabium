# Anschlussvertrag: feste Blocknorm für die acht offenen Randantwortfälle

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 8. Dezember 2026, Europe/Zurich.

Dieser begrenzte Folgeauftrag ist vorbereitet und **nicht ausgeführt**. Es wurden dafür noch keine Hilfsinversen, Blocknormen oder neuen Rangentscheidungen berechnet. Eine Schließung der offenen Fälle wird nicht vorausgesetzt. Die abgeschlossene Randantwortrechnung und ihre Bilanz bleiben unverändert.

## 1. Gesicherter Ausgangspunkt

Die abgeschlossene Randantwortrechnung schließt den festgelegten 4×10-Block auf 32 stationären `archived_pairs`-Archivfällen ein. Der vorab festgelegte 4×4-Minor verwendet die vier frühen Uhrreaktionen und die vier späten Uhrargumente y7,y8,y9,y10. Der feste Leibniz-Test liefert **24 Fälle mit UNIFORM_RANK_FOUR und acht Fälle mit OPEN**. Ein nullhaltiges Determinantenintervall beweist weder einen Rangdefekt noch einen singulären Parameterpunkt.

Das verbindliche bisherige Zahlenregister lautet:

```text
audit_intervalle/Antwortregister.json
SHA-256: ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8
```

Dieses Register einschließlich sämtlicher 1.280 Antwortintervalle, 32 Determinanten, ursprünglicher Normen und Reste bleibt unverändert archiviert. Der Folgeauftrag betrifft ausschließlich folgende acht bereits benannte offene Fälle:

| Fall | Ordnung | Archivfamilie | m | Terminalgewicht |
| --- | --- | --- | ---: | --- |
| N25_heavy_20 | N25 | heavy | 20 | 2^(−20) |
| N25_heavy_21 | N25 | heavy | 21 | 2^(−21) |
| N25_light_20 | N25 | light | 20 | 2^(−20) |
| N25_light_21 | N25 | light | 21 | 2^(−21) |
| N26_heavy_20 | N26 | heavy | 20 | 2^(−20) |
| N26_heavy_21 | N26 | heavy | 21 | 2^(−21) |
| N26_light_20 | N26 | light | 20 | 2^(−20) |
| N26_light_21 | N26 | light | 21 | 2^(−21) |

Die begrenzte Frage lautet: **Lässt sich die uniforme Regularität genau desselben bereits eingeschlossenen 4×4-Antwortblocks durch einen einzigen festen Normtest je Fall nachweisen?**

## 2. Warum dieser Folgeauftrag gewählt wird

Eine gesonderte deskriptive Auswertung hat ausschließlich die bereits archivierten **128 Eintragsbreiten** der acht offenen 4×4-Blöcke betrachtet. Sei w_K die vorhandene Breite eines Kerneintrags und eps die zugehörige vorhandene symmetrische Neumann-Restschranke. Die fertige Breite ist w_K+2 eps. Die Auswertung dieser vorhandenen Größen ergibt

```text
max [2 eps / (w_K+2 eps)] ≈ 2.0470154 × 10^(−7)
                            = 0.000020470154 Prozent,
w_K / (2 eps) ≥ 4.885 × 10^6.
```

Der angesetzte Neumann-Rest ist bei diesen 128 Einträgen somit nicht die hauptsächliche Breitenquelle. Eine ausschließlich kleinere Restschranke ist deshalb nicht der vorrangige nächste Ansatz. Der vorliegende Vertrag prüft stattdessen eine andere, feste Regularitätsbedingung auf **denselben endgültigen Antwortintervallen**.

Diese Methodenwahl erfolgt ausdrücklich **nach Sichtung der vorhandenen Ergebnisse und ihrer Breiten**. Sie ist eine post-hoc-deskriptiv begründete Folgestudie, keine rückwirkende Präregistrierung und keine Änderung des abgeschlossenen Versuchs. Der vorher vorbereitete Entwurf einer reinen q_M-Reständerung wurde vor Veröffentlichung ersetzt; eine solche Folgerechnung wurde nicht ausgeführt. Aus den Breitenzahlen folgt keine Erfolgszusage für den neuen Normtest.

## 3. Exakt festgelegte Matrix und Hilfsmittelpunkt

Für jeden der acht Fälle ist B genau die 4×4-Intervallmatrix aus den ersten vier Spalten der vorhandenen `response_bounds`. Die Zeilen und Spalten sind fest:

```text
Zeilen:  p_y0,p_y1,p_y2,p_y3,
Spalten: y7,y8,y9,y10.
```

Die vollständigen rationalen Endpunkte werden unverändert aus dem hashgepinnten Register übernommen. Die Fallzuordnung, Argumentreihenfolge und der ursprüngliche Status OPEN sind Eingangsgates. Die extrahierte Matrix wird zusätzlich durch einen kanonischen Inhaltshash dokumentiert und gegen die entsprechenden Ausgangseinträge geprüft. Es wird weder ein anderer Minor gewählt noch irgendein Antwortintervall neu berechnet oder verengt.

Aus B wird ausschließlich die **exakte rationale eintragsweise Mittelpunktmatrix** gebildet:

\[
(B_0)_{ij}=\frac{\underline B_{ij}+\overline B_{ij}}{2}.
\]

B0 bezeichnet hier ausschließlich die Mittelpunktmatrix dieses 4×4-Blocks; es ist nicht die in der ursprünglichen Antwortrechnung gleichnamig bezeichnete 4×10-Hessianmatrix H_IB. Dieser Matrixmittelpunkt ist ein algebraisches Hilfsmittel. Er muss keinem tatsächlichen stationären Zustand und keinem gemeinsamen Parameter-Tupel entsprechen. Seine Verwendung ersetzt die Intervallmatrix B nicht durch einen Punkt und führt keinen neuen physikalischen Parameterpunkt ein.

Die feste Regel lautet:

- **Falls det(B0)=0 exakt:** Der Fall erhält **OPEN_MIDPOINT_SINGULAR**. Keine alternative Mittelpunktwahl, Skalierung oder Hilfsmatrix wird versucht.
- **Falls det(B0)≠0 exakt:** Setze **P4=B0^(-1)** mit exakter rationaler Arithmetik.

Zur eindeutigen Reproduktion wird die Inverse mittels Adjunkte und exakter Determinante berechnet. Die dabei benötigten Cofaktordeterminanten sind ausschließlich Hilfsrechenschritte zur einen festgelegten Inverse. Sie sind keine zusätzlichen wissenschaftlichen Minortests. Es gibt keine Pivot-, Skalierungs- oder Vorkonditionierersuche. Exakt zu prüfen sind `P4 B0 = B0 P4 = I4`.

P4 ist allein der feste Hilfsvorkonditionierer dieses vorhandenen 4×4-Antwortblocks. Er ersetzt weder den ursprünglichen Vorkonditionierer A der freien Gleichungen noch die ursprünglichen Radien D oder deren Normvertrag.

## 4. Ein fester Normtest und sein Beweis

Für einen Fall mit invertierbarem B0 wird ausschließlich

\[
Z=I_4-P_4B
\]

mit exakter rationaler Intervallarithmetik eingeschlossen. Jedes Matrixproduktelement verwendet die vollständige exakte Dot-Summe; es wird kein neues Rundungsgitter, keine zusätzliche Skalierung und keine Optimierung eingeführt. Anschließend wird exakt berechnet

\[
r_4=\max_i\sum_j\max\{|\underline Z_{ij}|,|\overline Z_{ij}|\}.
\]

Die vorab feste Entscheidung lautet:

- **Falls r4<1:** **UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM**.
- **Falls r4≥1:** **OPEN_NORM_BOUND**.

Ein negatives r4 wäre ein Implementationsfehler, da es eine Normhülle ist. Auch die beiden offenen Status beweisen keinen Rangdefekt.

Der Regularitätsnachweis ist unmittelbar: Für jede tatsächliche Matrix B_true∈B gilt `||I4−P4 B_true||_infinity <= r4<1`. Daher ist P4 B_true invertierbar. Da P4 invertierbar ist, ist B_true invertierbar. Das gilt insbesondere für jeden tatsächlichen stationären Antwortblock auf der ursprünglichen gehaltenen Parameterbox. Der 4×10-Zielblock besitzt damit Rang genau vier.

Auch das Vorzeichen der Determinante folgt ohne neue Determinanteneinschließung. Für jede solche B_true und t∈[0,1] setze

\[
B_t=B_0+t(B_{\rm true}-B_0).
\]

Dann gilt

\[
P_4B_t=I_4-t(I_4-P_4B_{\rm true}),
\qquad
\|t(I_4-P_4B_{\rm true})\|_\infty<1.
\]

Die gesamte Strecke ist invertierbar. Die reelle Determinante kann ihr Vorzeichen deshalb nicht wechseln, und es folgt

\[
\operatorname{sign}\det(B_{\rm true})
=\operatorname{sign}\det(B_0).
\]

Die Matrixstrecke ist nur Teil dieses algebraischen Beweises und keine behauptete Familie physikalisch zulässiger Präparationen. Dieser Vertrag zertifiziert gegebenenfalls **Regularität und Determinantenvorzeichen**. Neue quantitative Determinantenschranken gehören nicht zum vereinbarten Ergebnisumfang.

## 5. Endliches Budget und ausgeschlossene Anpassungen

Das Budget umfasst genau **acht diagnostische Fallregister**, höchstens **acht exakte 4×4-Mittelpunktinversen** und höchstens **acht Normzertifikate**. Exakte Determinanten der Mittelpunktmatrizen und benötigte Cofaktoren sind ausschließlich die zugehörigen Hilfsrechenschritte. Ein Fall mit singulärem B0 endet nach seiner exakten Singularitätsfeststellung im Status OPEN_MIDPOINT_SINGULAR.

Unverändert bleiben:

- alle ursprünglichen Zentren, A, D, Parameterboxen und vollständigen Lösungsboxen;
- die vorhandenen fünf Bildschnitt-Schritte, ohne zusätzliche Iteration;
- alle neun Neumann-Terme, der Kern K und sämtliche bisherigen Reste;
- alle 1.280 bisherigen Antwortintervalle und 32 bisherigen Leibniz-Determinantenintervalle;
- die ursprüngliche wissenschaftliche Fallmenge und die festgelegten vier Minorzeilen und -spalten.

Es werden **keine neuen Antwortintervalle**, kein Neumann-Update, keine neue Nullstelle, kein weiterer Parameterpunkt, kein anderer Minor, keine Skalierungs- oder Pivotoptimierung und keine alternative P4-Wahl ausgeführt. Ein offener Normtest wird nicht durch nachträgliche Suche erweitert.

## 6. Getrennte Kontrolle, Reproduktion und Bericht

Theorie, numerische Rechnung und unabhängiger Audit prüfen die Eingabegates, rationale Mittelpunktbildung, exakte Inversenidentitäten, Intervallprodukte, Normentscheidungen und den Homotopiebeweis getrennt. Der unabhängige Rechenweg übernimmt ausschließlich die gepinnten ursprünglichen Intervallendpunkte als Eingaben und verwendet die neuen Hauptresultate nicht als Berechnungsgrundlage.

Alle acht Fälle werden vollständig mit B, B0, gegebenenfalls P4, Z, r4, Hilfsdeterminante und Status dokumentiert. Die ursprüngliche Bilanz **24 zertifiziert / acht offen** bleibt sichtbar. Neue Zertifikate werden als gesonderte Folgeresultate ausgewiesen und überschreiben die ursprünglichen offenen Leibniz-Intervalle nicht.

Ein lesender Gesamtlauf und eine frisch entpackte Paketkopie müssen Eingaben, Ergebnisregister und Prüfsummen reproduzieren. Vollständige rationale Werte bleiben die Primärdaten; kurze Dezimalanzeigen werden als gerichtete Darstellungen gekennzeichnet. Gezielte Implementationskontrollen dürfen die wissenschaftlichen Eingaben oder den festen Acht-Fälle-Vertrag nicht verändern.

## 7. Mathematische und physikalische Grenzen

Die untersuchten Ableitungen gehören zur formalen lokalen offenen Fortsetzung des stationären Wirkungsproblems. Einelementige gehaltene Parameterintervalle erhalten durch den Ableitungs- oder Rangnachweis keinen zusätzlichen zulässigen Wertebereich. Auch ein erfolgreicher Normtest liefert allein keine physikalische Präparation, keine sechsdimensionale physikalische Lösungsfamilie, keine retardierte Entwicklung und keine physikalische Rückwärtswirkung.

Die sechs alten Änderungen von `archived_pairs` bleiben ausdrücklich benannte Modellannahmen. Die früheren reinen BD-Ausschlüsse werden durch den Folgetest nicht verändert. Andere Ordnungen, Gewichte, Zwischenwerte und Grenzübergänge gehören nicht zum Auftrag. Eine numerische Wahl der nativen Skala findet nicht statt.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation NOT_PROVED.**
