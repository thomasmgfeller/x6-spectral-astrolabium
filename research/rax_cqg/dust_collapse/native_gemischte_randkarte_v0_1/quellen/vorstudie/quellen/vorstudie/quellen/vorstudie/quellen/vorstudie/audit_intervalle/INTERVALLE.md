# Exakte Intervallbilanz der 64 reduzierten Archivfälle

## 1. Gegenstand und Ergebnis

Dieser Prüfer führt den endlichen Intervallteil des Anschlussvertrags zur
reduzierten nativen Verklebung aus. Aus den 32 ursprünglichen N25-/N26-Boxen
werden durch die ausdrücklich getrennte Behandlung von `pure_BD` und
`archived_pairs` genau **64 Fälle**. Alle Eingangsintervalle und die Terminalwerte
`tau_y=2`, `W=2^(-m)`, `m=20,...,27`, bleiben unverändert.

| Alte Kernfassung | Fälle | Durch eine nullfreie Restgleichung ausgeschlossen | Durch Restgleichungen nicht ausgeschlossen |
| --- | ---: | ---: | ---: |
| `pure_BD` | 32 | **32** | 0 |
| `archived_pairs` | 32 | 0 | **32** |

Die zweite Zeile ist allein ein Residuenbefund. Sie behauptet weder Existenz
noch Eindeutigkeit. Frühere vollständige Einschließungszertifikate werden in
einem getrennten Herkunftsaudit zugeordnet; ihre Schlussfolgerungen werden
nicht aus Null enthaltenden Restintervallen ersetzt.

Für jeden Fall enthält `Intervallregister.json` sämtliche **26** reduzierten
Gradientenkomponenten und sämtliche **26×26** Jacobi-Einträge. Insgesamt sind
das **1.664 Gradientenintervalle und 43.264 Jacobi-Intervalle**.
`SUMMARY.json` enthält alle 64 Fallbezeichnungen, die vollständige
Variablenreihenfolge, Klassifikationen und kompakte Ausschlusszeugnisse.

## 2. Unveränderte Quelle und Variationsmaske

Die einzige wissenschaftliche Eingabedatei ist der gepinnte Snapshot
`quellen/Stationaritaetsdaten.json.gz` mit SHA-256

```text
d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f
```

Die ursprünglichen vollständigen Ordnungen und die archivierten Koeffizienten
werden daraus geladen. Die reinen geometrischen Koeffizienten werden direkt
aus den Kardinalitäten der offenen Ordnungsintervalle rekonstruiert:
`(1,-9,16,-8)` für Kardinalitäten `0,1,2,3`, danach Null. Kein anderer neuer
Prüfer wird importiert. Beide vollständigen alten Koeffizientenfamilien werden
im Ergebnisregister erhalten. Der Prüfer kontrolliert zusätzlich, dass ihre
alten Restriktionen in N25 und N26 mit N23 übereinstimmen und dass sämtliche
neuen Koeffizienten zwischen beiden Familien identisch sind.

Die freien Variablen sind in dieser Reihenfolge angeordnet:

```text
y4,y5,y6,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,
w4,w5,w6,w11,w12,w13,w14,w16,w18,w19,w21
```

Die vier alten Nullgewichte `w15,w17,w20,w22` bleiben exakt Null und werden
nicht frei variiert. Ihre alten Uhren `y15,y17,y20,y22` bleiben dagegen frei.
Die gehaltene Uhr `y3` bleibt ein Parameter und wird nicht als zusätzliche
freie Gleichung eingeführt.

## 3. Einheitliche Normierung und Gleichungen

Es gilt mit festem `a>0`

\[
T=s\,y,\qquad s^2=\frac{2}{19a},\qquad
\Phi=-38S.
\]

Die ursprüngliche alte Wirkung wird somit zu

\[
\Phi_{O,v}
=19\sum_{j<23}w_j
+\sum_{i\prec j<23}\kappa^{(v)}_{ij}w_j(y_j-y_i)^2.
\]

Dieser gemeinsame konstante Wirkungsfaktor und die invertierbare
Uhrkoordinatenänderung erhalten die stationären Gleichungen. Alle ausgegebenen
Restwerte sind Komponenten von **`F=d Phi_eff`**, und alle Jacobi-Einträge sind
Komponenten der symmetrischen Hesse-Matrix **`J=d² Phi_eff`**. Insbesondere
werden die Uhrgleichungen nicht stillschweigend um einen anderen Faktor
skaliert als die Gewichtszeilen.

Für die eindeutige neue Lösung seien

\[
B=\sum_k c_k y_k,\quad C=\sum_k c_k y_k^2,\quad
D=B^2-18(C+19),\quad q=\sqrt D,
\]

\[
r=\frac{B+q}{18},\qquad u=\frac{W(\tau-r)}q.
\]

Mit `nu=1` für N25 und `nu=2` für N26 lautet die reduzierte Wirkung

\[
\Phi_{\mathrm{eff},N,v}
=\Phi_{O,v}+19W
+W\left[\sum_k d^{(N)}_k(\tau-y_k)^2+\nu(\tau-r)^2\right].
\]

Die freien Uhrzeilen werden als

\[
F_{y_i}
=2w_i\sum_{h\prec i}\kappa^{(v)}_{hi}(y_i-y_h)
+2\sum_{i\prec j<23}\kappa^{(v)}_{ij}w_j(y_i-y_j)
+2\nu u c_i(y_i-r)+2Wd^{(N)}_i(y_i-\tau)
\]

ausgewertet. Für jede freie alte Gewichtszeile gilt unverändert

\[
F_{w_i}=19+\sum_{h\prec i}\kappa^{(v)}_{hi}(y_i-y_h)^2.
\]

Die reduzierte neue Wirkung hängt von keinem alten Gewicht ab. Alle alten
gehaltenen Koordinaten werden bei diesen Ableitungen als Parameter behandelt.
Dass `y7` und das neue Terminal denselben Zahlenwert 2 haben, verbindet ihre
Variationsrollen nicht.

## 4. Vollständige Jacobi-Matrix

Jeder alte Summand
`kappa_ij*w_j*(y_j-y_i)^2` trägt im Uhrblock

\[
2\kappa_{ij}w_j
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
\]

an den Positionen `(i,j)` bei. Seine Uhr-Gewicht-Ableitungen sind
`-2*kappa_ij*(y_j-y_i)` bei `(y_i,w_j)` und
`+2*kappa_ij*(y_j-y_i)` bei `(y_j,w_j)`; der Gewichts-Gewichts-Block ist Null.
Anschließend wird genau auf die oben genannten 26 freien Variablen
eingeschränkt.

Die vollständige Ableitung der impliziten neuen Uhr wird mitgeführt:

\[
r_i=\frac{c_i(r-y_i)}q,
\]

\[
r_{ij}
=\frac{c_ic_j\bigl[(r-y_i)+(r-y_j)\bigr]}{q^2}
-\frac{18c_ic_j(r-y_i)(r-y_j)}{q^3}
-\frac{c_i\delta_{ij}}q.
\]

Der neue Beitrag zum freien Uhr-Uhr-Block ist daher

\[
J^{\mathrm{new}}_{ij}
=2\nu W\left[r_i r_j-(\tau-r)r_{ij}\right]
+2Wd^{(N)}_i\delta_{ij}.
\]

Diese symmetrische Formel berücksichtigt die Abhängigkeit der eliminierten
Variablen von allen alten freien Uhren. Das Ergebnis ist somit nicht bloß
der alte Hauptblock der unreduzierten Hesse-Matrix. Die exakte
Schur-Komplement-Identität wird im getrennten Theorieprüfer hergeleitet.
Der Intervallprüfer kontrolliert die Symmetrie aller 64 ausgegebenen
26×26-Matrizen.

## 5. Intervallverfahren und uniforme Domäne

Sämtliche Eingabekanten sind die exakten rationalen Zahlen des Snapshots.
Addition, Subtraktion, Multiplikation, Division und Quadrate werden mit
`fractions.Fraction` nach außen eingeschlossen. Eine Division durch ein
Intervall mit Null wird zurückgewiesen. Quadratwurzeln werden durch
ganzzahlige Wurzelrechnung auf einem dyadischen Gitter mit 100 Nachkommabits
eingeschlossen; die beiden Quadrat-Ungleichungen werden exakt kontrolliert.

Erst die endgültigen Gradienten- und Jacobi-Ausgaben werden gegebenenfalls
auf ein dyadisches Gitter mit 96 Nachkommabits **nach außen** gerundet.
Punktintervalle bleiben exakt. Es gibt keine Rundung nach innen und keine
Ersetzung von Eingabeboxen durch Mittelwerte. Gemeinsame Abhängigkeiten
werden nicht als Unabhängigkeit der zugrunde liegenden Daten behauptet:
die natürliche Intervallauswertung liefert konservative äußere Schranken.

Vor der reduzierten Auswertung werden für jede der 32 ursprünglichen Boxen
die bereits bekannten Domänenbedingungen erneut aus der Quelle bestätigt:
`D>0`, sämtliche 161 alten strikten Uhrabstände, alle neuen
Vorgängerabstände, `tau-r>0` und `u>0`. Die beiden inneren N26-Ereignisse sind
unvergleichbar. Alle 32 alten Uhrboxen sind vollständig zugelassen; es werden
5.152 alte Ordnungsbedingungen geprüft.

Für jedes feste zulässige gehaltene Parameter-Tupel in den Eingangseinschließungen
und jede freie alte Belegung in der jeweiligen Box liegt der tatsächliche
Gradient in den ausgegebenen Intervallen. Deshalb schließt bereits eine
Komponente, deren Intervall Null nicht enthält, eine stationäre Lösung auf
dieser ganzen Box aus. Umgekehrt ist Nullinhalt aller 26 Komponenten nur eine
notwendige Bedingung und beweist keine gemeinsame Nullstelle.

## 6. Ein gemeinsames striktes Zeugnis für sämtliche reinen BD-Fälle

Die alte Kante `22 -> 21` besitzt in `archived_pairs` den Koeffizienten 101,
im reinen geometrischen Kernel dagegen 1. Es ist die einzige abweichende
eingehende Kante des freien Gewichts `w21`. Deshalb gilt identisch

\[
\boxed{
F^{\mathrm{pure}}_{w_{21}}
-F^{\mathrm{archived}}_{w_{21}}
=-100(y_{21}-y_{22})^2.
}
\]

Der neue Geburtsblock trägt zu dieser Gewichtszeile nichts bei. Die
vollständige direkte Intervallauswertung liefert folgende äußeren Schranken;
alle angegebenen Dezimalzahlen sind exakt nach außen gewählte rationale
Zahlen auf dem Gitter `10^(-8)`:

| Ursprüngliche Boxfamilie | Einschließung von `F_w21` unter `pure_BD` |
| --- | --- |
| N25 heavy, m=20,...,27 | `[-0.83574281, -0.83370837]` |
| N25 light, m=20,...,27 | `[-0.73319998, -0.66489095]` |
| N26 heavy, m=20,...,27 | `[-0.83783563, -0.83577462]` |
| N26 light, m=20,...,27 | `[-0.78208689, -0.73402975]` |

Über allen 32 Boxen zusammen folgt

\[
-0.83783563\le F^{\mathrm{pure}}_{w_{21}}
\le-0.66489095<0.
\]

Der globale Abstand von Null beträgt damit mindestens die exakte rationale
Zahl `13297819/20000000 = 0.66489095` in der dokumentierten Normierung
`Phi=-38S`. Dies ist ein strikt überprüfbares Ausschlusszeugnis für diese
Archivboxen, keine physikalisch kalibrierte Fehlergröße und kein
Nicht-Existenzsatz für andere Boxen des reinen BD-Modells.

Auch die Uhrzeilen `y21` und `y22` schließen in allen 32 reinen BD-Fällen
Null aus. In neun Fällen erscheinen weitere nullfreie Komponenten an
`y15,y16,y17,y18,w16,w18`. Sämtliche genauen Intervalle und Vorzeichen bleiben
im Register erhalten. Das gemeinsame `w21`-Zeugnis genügt bereits für den
Ausschluss sämtlicher 32 Fälle; die kleinen zusätzlichen Unterschiede
erhalten keine unbelegte physikalische Deutung.

## 7. Gehaltene Werte und Grenzen früherer Zertifikate

In den 16 `heavy`-Quellboxen sind die gehaltenen Uhrintervalle an `y2,y7`
einelementig und an `y0,y1,y3,y8,y9,y10` nicht einelementig. In den 16
`light`-Quellboxen sind zusätzlich `y0,y1` einelementig; nur
`y3,y8,y9,y10` bleiben nicht einelementig. In allen 32 Fällen sind die
gehaltenen Gewichtsintervalle an `w0,w1,w2,w3,w10,w15,w17,w20,w22`
einelementig und an `w7,w8,w9` nicht einelementig. Diese Feststellung
beschreibt nur die Form der übergebenen Intervalle. Insbesondere beweist ein
einelementiger archivierter Zahlenwert für sich allein noch keine physische
Präparationsherkunft. Die ausführliche Herkunftsklassifikation ist Gegenstand
des getrennten Zertifikatsaudits.

Dieser Prüfer quantifiziert konservativ über alle genannten gehaltenen
Intervalle. Er wählt weder deren Mittelpunkte noch neue Terminalzahlen und
führt keine Nullstellensuche, Unterteilung oder Verbreiterung der ursprünglichen
Boxen aus. Die Abbildung der alten Box unter der eindeutigen neuen Lösung
ist ein berechnetes Ergebnisintervall und keine Änderung der Eingabebox.

Ein früheres Existenzzertifikat für eine vollständige alte und neue Box
kann nach geprüfter Quellenzuordnung durch Elimination eine reduzierte
Existenz liefern. Seine Eindeutigkeit in der vollständigen Box darf aber
nicht ohne weiteren Nachweis als Eindeutigkeit auf der gesamten alten
Projektionsbox ausgegeben werden: Eine reduzierte Lösung müsste dafür mit
ihren rekonstruierten neuen Variablen in die ursprüngliche neue Box fallen.
Bloße komponentenweise Überlappung der entsprechenden Intervalle genügt nicht.

## 8. Reproduktion

Der Prüfer benötigt nur die Python-Standardbibliothek. Sein gewöhnlicher
Aufruf und `--check` sind lesend:

```sh
python3 -B intervall_pruefen.py --check
```

Mit `--source` kann ein anderer lokaler Pfad zur selben gepinnten
Snapshotdatei angegeben werden; der Quellenhash bleibt zwingend. Nur
`--write` schreibt die beiden eigenen Ergebnisdateien neu.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und eine gemeinsame Anfangspräparation werden
durch diesen Intervallteil nicht hergeleitet.
