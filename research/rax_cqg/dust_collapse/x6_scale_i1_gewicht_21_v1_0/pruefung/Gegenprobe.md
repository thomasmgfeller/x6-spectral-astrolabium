# I1.14 · Gleiche Vergangenheit von 21 bei verschiedenen Endeltern

**Ohne die Bindung der späteren Anschlüsse kann das stationäre Gewicht bei 21 mehrdeutig sein.** Zwei vollständige Lösungen mit hälftiger Teilung des Endgewichts liefern bei identischer früher Information einen Abstand von mehr als $5{,}34115428294\cdot10^{-8}$. Ein zweites Beispiel hält sogar die exakten Referenzgewichte bei 16 und 19 fest. Dort ist das gemeinsame Teilungsverhältnis ungleich eins zu eins.

## Was in beiden Vergleichen feststeht

Es gilt die offene Variante A für N26 im Modus L mit $D=1941$, $a=0$, $s=+1$, $W=2049$. Der Stamm vor dem Ende bleibt unverändert. An die Stelle des bisherigen einzelnen Endes treten zwei unvergleichbare maximale Ausgänge A und B, im Rechenprogramm 25 und 26. Wie in [I1.8](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/starre.md) beträgt ihr Gesamtgewicht $H=2^{-20}$. Ihre Zeiten dürfen verschieden sein. Eine Wahl direkter Eltern schliesst sämtliche Vorgänger dieser Eltern mit ein. Der Prüfer gewinnt daraus die direkten Eltern zurück und berechnet die Kopplungen aus der transitiven Ordnung neu.

Wir verlangen alle 13 Zeitgleichungen und 22 Reaktionsgleichungen je Lösung, einschliesslich der beiden ursprünglichen Zeilen 17 und 20. Die Ausgänge 8, 9, 10, A, B bleiben offen. Die vier vorgegebenen Nullgewichte sind 15, 17, 20 und 22. Alle übrigen Gewichte liegen strikt zwischen null und eins. Alle vergleichbaren Ereignisse sind zeitlich strikt geordnet.

Der Beobachter kennt die Präparation, die Ordnung, die Uhren, die Gewichte und die Reaktionsvorgaben auf
$$P_{21}=\{0,1,2,15,16,17,19,20,22\}.$$
Auch die Uhr bei 21 selbst und das Teilungsverhältnis der Endgewichte dürfen bekannt sein. Vorausgesetzt ist, dass keine zusätzliche Nachricht bereits die spätere Anschlusswahl verrät. Insbesondere ist Uhr 3 ausserhalb dieser Vergangenheit. Die [früheren Zeugen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/grenzen/grenzen.md) allein genügten für diese Aussage bei 21 noch nicht, weil ihr Gewicht bei 19 variierte.

## Vergleich 1 · Gleich grosse Endgewichte

Jeder Ausgang trägt in beiden Lösungen $2^{-21}$. Bei den Endzeiten nennt die Tabelle jeweils die untere Grenze eines offenen Intervalls der Breite $10^{-12}$.

| Lösung | Direkte Eltern von A | Direkte Eltern von B | Uhr A ab | Uhr B ab |
|---|---|---|---:|---:|
| X | 14, 23, 24 | 12, 23, 24 | 7,663162786907 | 9,157056929122 |
| Y | 13, 23, 24 | 13, 15, 17, 20 | 11,583553916109 | 10,376420917774 |

Der Prüfer stellt beide Systeme gleichzeitig auf. Die jeweils 36 freien Variablen erfüllen je 35 stationäre Gleichungen. Die zusätzlichen Gleichungen $w_{16}(X)=w_{16}(Y)$ und $w_{19}(X)=w_{19}(Y)$ schliessen das System mit 72 Variablen. Die Gleichheiten folgen damit direkt aus der Existenz der Nullstelle. Die zwei gemeinsamen Gewichte sind kleiner als die jeweiligen Referenzwerte.

| Gewicht | Strikte Untergrenze | Strikte Obergrenze |
|---|---:|---:|
| $w_{16}$ gemeinsam | 0,04095346602300 | 0,04095346602301 |
| $w_{19}$ gemeinsam | 0,00653591078522 | 0,00653591078523 |
| $w_{21}(X)$ | 0,012492056437206 | 0,012492056437207 |
| $w_{21}(Y)$ | 0,012492003025664 | 0,012492003025665 |

Die gemeinsame Intervallrechnung liefert
$$5{,}34115428294\cdot10^{-8}<w_{21}(X)-w_{21}(Y)<5{,}34115428295\cdot10^{-8}.$$
Für jede gemeinsame Vorhersage ist der grössere Absolutfehler mindestens der halbe Abstand, also grösser als $2{,}67057714147\cdot10^{-8}$. Die Dreiecksungleichung gilt auch nach Mittelung für eine zufällige Vorhersage mit derselben Verteilung in beiden Fällen. Die beiden Lösungen treffen keine Aussage darüber, mit welcher Häufigkeit die Modellfortsetzungen auftreten.

## Vergleich 2 · Exakte frühe Referenzgewichte

Im zweiten Vergleich verwenden **beide** Lösungen exakt dasselbe Paar von Endgewichten $H\lambda$ und $H(1-\lambda)$. Es existiert ein gemeinsames
$$0{,}97627219007179<\lambda<0{,}97627219007180.$$
Auf der Referenzseite haben beide Ausgänge die direkten Eltern 11, 13, 23, 24 und zeigen dieselbe Uhr wie das ursprüngliche Ende. Daher summieren sich ihre beiden Beiträge für jedes $\lambda$ exakt zum ursprünglichen Beitrag. Der Prüfer kontrolliert diese Gleichheit als Polynomidentität. Auf der anderen Seite hat A die Eltern 13, 23, 24 und B die Eltern 19, 22. Für die Uhren gelten
$$8{,}487228488232<t_A<8{,}487228488233,\qquad 7{,}371599993664<t_B<7{,}371599993665.$$

Für die zweite Lösung gibt es 37 freie Variablen. Neben den 35 stationären Gleichungen gelten $w_{16}=w_{16}^*$ und $w_{19}=w_{19}^*$ mit den exakten Referenzwerten. Mittelpunkte $b_j$ und der Fehler $\rho=10^{-76}$ stammen aus der [I1.9-Referenzrechnung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.py). Der Prüfer deckt mit zwei unabhängigen Parametern $|\xi_j|\le1$ die ganzen Intervalle $b_j+\rho\xi_j$ dieser Gewichte ab. Für die tatsächlichen beiden Referenzwerte ergibt sich damit insbesondere eine gemeinsame Aufteilung. Ein im Voraus festgelegter Dezimalwert von $\lambda$ ist damit nicht bewiesen.

Die beiden Endkoordinaten sind $X_A=\lambda t_A$ und $X_B=(1-\lambda)t_B$. Mit $\lambda_A=\lambda$, $\lambda_B=1-\lambda$ lautet der Beitrag von i nach j für die beiden Enden $H c_{ij}(X_j-\lambda_j t_i)$. So bleibt das System quadratisch. Der direkte Neuaufbau wird zusätzlich mit dem Austausch der Endspalte im ursprünglichen System verglichen. Einschliesslich des Referenzfehlers gilt
$$4{,}22678865453\cdot10^{-8}<w_{21}^*-w_{21}<4{,}22678865455\cdot10^{-8}.$$

## Warum die Vergangenheiten exakt gleich sind

Die Zeiten und Gewichte an 0, 1, 2, 15, 17, 20 und 22 folgen aus der gemeinsamen Präparation. Für $j=16,19,21$ in dieser Reihenfolge sind damit, jeweils nach dem vorherigen Schritt, alle Vorgängerzeiten gleich. Aus der Differenz von $F_j=0$ für die jeweilige Lösung und die ursprüngliche Referenz folgt
$$(t_j-t_j^*)\sum_{i\prec j} c_{ij}(t_j+t_j^*-2t_i)=0.$$
Der zweite Faktor hat in jeder geprüften Box einen Betrag über $0{,}007$. Der Prüfer berücksichtigt beim Einsetzen des Referenzmittelpunkts den zusätzlichen Fehler $\rho|\sum_i c_{ij}|$. Damit ist $t_j=t_j^*$ exakt. Zusammen mit den beiden Gewichtsbindungen und der gemeinsamen Präparation stehen alle Felder der strikten Vergangenheit fest.

## Rationale Zertifikate und Geltungsgrenze

[gegenprobe.py](gegenprobe.py) verwendet die Rechenfunktionen von [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.py) und die dort enthaltene Konstruktion des ursprünglichen Systems. Für jedes der beiden quadratischen Systeme $f=0$ wird ein Mittelpunkt $x$ vorgeschlagen. Auf dem Würfel $\|v\|_\infty\le r$ mit $r=10^{-30}$ wird die Abbildung $T(v)=v-Pf(x+v)$ als exaktes rationales Polynom gebildet. Die Matrix P approximiert eine inverse Ableitung. Für jede Zeile bezeichnen $a,b,c$ die Summen der Beträge der konstanten, linearen und quadratischen Beiträge, die beiden letzten mit $r$ und $r^2$ skaliert. Die zusätzlichen Parameter des zweiten Vergleichs haben Radius eins und zählen bei der Gradeinteilung in v als Konstanten.

| System | $\max(a+b+c)/r$ kleiner als | $\max(b+2c)/r$ kleiner als |
|---|---:|---:|
| 72 Gleichungen | $4\cdot10^{-19}$ | $8\cdot10^{-19}$ |
| 37 Gleichungen | $4\cdot10^{-20}$ | $7\cdot10^{-20}$ |

Die erste Schranke beweist die Selbstabbildung, die zweite die Kontraktion. Aus der Invertierbarkeit von $I-DT=P Df$ folgt die Invertierbarkeit des quadratischen Matrixfaktors P. Ein Fixpunkt löst daher die ursprünglichen Gleichungen. Eindeutigkeit gilt jeweils in der geprüften Box. Für die offenen Rollen 8, 9, 10 ist die Rechenkoordinate $X_i=w_i t_i$. Alle Zeitvergleiche verwenden die positiven Nenner der jeweiligen Koordinaten durch Kreuzmultiplikation.

Die Gegenproben erlauben, dass ein Ausgang keine Hauptkinder empfängt. Die feste Paarregel schliesst diese Ordnungen aus. Die Ergebnisse belegen die Mehrdeutigkeit bei freier Anschlusswahl. Sie beweisen weder die Notwendigkeit jedes einzelnen Links der Paarregel noch eine Rückwirkung aus der Zukunft.

Nachrechnung im Hauptverzeichnis mit Python 3.12 und der Standardbibliothek über `python3 -IBS gegenprobe.py`.
