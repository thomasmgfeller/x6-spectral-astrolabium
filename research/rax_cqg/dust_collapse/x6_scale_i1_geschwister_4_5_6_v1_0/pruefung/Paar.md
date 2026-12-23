# I1.17 · Zwei gleich schwere Enden und dieselbe Geschwistersumme

## 1. Kann man die Summe aus der frühen Präparation bestimmen?

Im Stamm N26 der offenen Variante A nehmen wir den Modus L mit $D=1941$, $a=0$, $s=+1$, $W=2049$ und den drei zugehörigen Sollreaktionen. Zwei Enden haben die Gewichte $H/2=2^{-21}$. Setze $M=w_4+w_5+w_6$ und $f=t_4=t_5=t_6$. In allen hier betrachteten Fällen enthalten beide Enden die beiden Hauptkinder 23 und 24. Die Gleichung bei 0 legt [einen gemeinsamen Betrag](Lokal.md) für die Geschwister und Ereignis 16 fest.

$$ fM+t_{16}w_{16}=\frac{(1-9t_2+16t_3)/8-j_0}{8}. $$

Die [erneute Berechnung](summe.py) der Fälle V0 und V1 aus [I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Sechs.md) bindet die gleiche exakte Referenzuhr bei 3. In V0 sind die direkten Eltern von A die Ereignisse 12, 23, 24, in V1 kommt 13 hinzu. B hat jeweils die Eltern 14, 23, 24. Beide Summenterme ändern sich.

$$
\begin{aligned}
2{,}34420290238\cdot10^{-10}&< M(\mathrm{V1})-M(\mathrm{V0}) < 2{,}34420290239\cdot10^{-10},\\
2{,}26744054157\cdot10^{-10}&< w_{16}(\mathrm{V0})-w_{16}(\mathrm{V1}) < 2{,}26744054158\cdot10^{-10}.
\end{aligned}
$$

Schon die Summe ist daher aus der Präparation und den gemeinsamen Vorgängern im Allgemeinen nicht bestimmbar. Ihre Variation ist in diesem Beispiel klein. Die nächste Probe beseitigt sie exakt.

## 2. Zwei Fortsetzungen mit identischer Summe

Im neuen System P und Q fordern wir lediglich $t_3(P)=t_3(Q)$ und $w_{16}(P)=w_{16}(Q)$ zusätzlich zu zweimal 35 stationären Gleichungen. Wir geben keinen der beiden gemeinsamen Zahlenwerte vor. Insbesondere ist die gemeinsame Uhr bei 3 hier eine andere als in V0 und V1.

| Lösung | Eltern von A | Eltern von B | $w_4=w_5$ | $w_6$ |
|---|---|---|---:|---:|
| P | 11, 23, 24 | 11, 13, 23, 24 | 0,034261357476 | 0,031131698946 |
| Q | 12, 23, 24 | 14, 23, 24 | 0,034243618856 | 0,031167176186 |

Tabellenwerte gerundet. Q hat dieselben Endeltern wie V0 und andere stationäre Felder. In beiden Lösungen gilt $M\approx0{,}0996544138979271$. Die vier Vorgänger 0, 1, 2 und 3 sind samt aller Felder, Kopplungen und Vorgaben identisch. Der Unterschied betrifft den **Betrag** der Aufteilung auch bei bekannter Rolle von 6.

$$3{,}547723975732\cdot10^{-5}<w_6(Q)-w_6(P)<3{,}547723975733\cdot10^{-5}.$$

Der Abstand der auf eins normierten Anteile $p_6=w_6/M$ übersteigt 0,000356. Das entspricht mehr als 0,0356 Prozentpunkten. Jede gemeinsame Vorhersage verfehlt in mindestens einer der Lösungen das Gewicht bei 6 um mehr als $1{,}773861987866\cdot10^{-5}$. Das folgt aus der Dreiecksungleichung. Die Mitte der beiden Werte erreicht für dieses Paar genau den halben Abstand. Für $w_4$ und $w_5$ beträgt der Abstand je die Hälfte des Abstands bei 6.

## 3. Welche weiteren Grössen sind beweisbar gleich?

Die folgende Herleitung trennt die exakten Gleichheiten von der rundungsbedingten Übereinstimmung der Dezimalstellen. Schreibe $\delta$ für Q minus P.

**Zeiten und Summe.** Die anfänglichen Uhren einschliesslich $t_3$ stimmen überein. Für jede vorgeschriebene Zeitgleichung $F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2=0$ liefert die Differenz bei schon gleichen Vorgängeruhren

$$0=\delta t_j\sum_{i\prec j}c_{ij}\big(t_j(Q)+t_j(P)-2t_i\big).$$

In der Reihenfolge 4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23, 24 hat der zweite Faktor jeweils Betrag über 0,007. Damit sind alle diese Uhren gleich. Die Hauptkinder verwenden denselben Ast und haben dieselbe Uhr $u$. Das folgt auch aus den in beiden Fällen identischen Eingangsspalten und positivem $G_{23},G_{24}$ auf diesem Ast. Wegen $\delta w_{16}=0$ folgt aus Zeile 0 sofort $\delta M=0$. Gleiche Ausgangsspalten von 4 und 5 und $B=16-9t_2+t_3>1{,}16$ ergeben $w_4=w_5$ innerhalb jeder Lösung.

**Der Seitenzweig.** Die Zeilen 1, 16, 17, 20 haben in P und Q dieselben Ausgangskoeffizienten. Wie in [I1.16, Zusatzvergleich](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Sechs.md) setze $M_{17}=\sum_{j\succ17}c_{17,j}w_j$ und $\alpha=(t_{20}-t_{17})/10^{-11}$. Die drei Differenzen aus Zeile 1, dem Vergleich 20 mit 17 und dem Vergleich 16 mit 17 lauten

$$
\begin{aligned}
0&=(t_{18}-1)\delta w_{18}+(t_{19}-1)\delta w_{19},\\
0&=(t_{18}-t_{20})\delta w_{18}-\alpha\delta M_{17},\\
0&=(t_{17}-t_{16})\delta M_{17}+(t_{19}-t_{16})\delta w_{19}.
\end{aligned}
$$

Bei der Elimination entsteht der Faktor $(t_{17}-t_{16})(t_{18}-t_{20})(t_{19}-1)-\alpha(t_{19}-t_{16})(t_{18}-1)>0{,}50$. Somit verschwinden alle drei Differenzen.

**Mittlere Enduhr und Uhr bei 7.** Setze $v=t_{21}$, $T=(t_A+t_B)/2$, $q=w_{21}$, $r=w_{23}+w_{24}$, $a_0=G_{21}>0$, $g=G_{23}>0$. Zeilen 23, 24, 21 und 15 liefern nacheinander

$$
\begin{aligned}
2H\delta T&=g\delta r,\\
a_0\delta q&=(u-v+8g)\delta r=h\delta r,\\
a_0 w_7\delta t_7&=[2(v-t_{15})h-(u-t_{15})a_0]\delta r=y\delta r.
\end{aligned}
$$

Es bleibt zu zeigen, dass $\delta r=0$ gilt. Die Beiträge der Ausgänge 8 bis 10 sind in den Zeilen 18, 19 und 22 dieselbe affine Funktion $C(x)=-9w_8(t_8-x)+16w_9(t_9-x)-8w_{10}(t_{10}-x)$ an drei verschiedenen Uhren. Nach Multiplikation mit $a_0$ lauten die drei Differenzen $a_0\delta C(t_i)+D_i\delta r=0$ mit

$$
D_i=c_{i7}y+c_{i,21}(v-t_i)h+c_{i,23}(u-t_i)a_0+c_{i,A}a_0g/2.
$$

Dabei stimmen für jede dieser drei Zeilen die Koeffizienten zu beiden Kindern untereinander und die Koeffizienten zu beiden Enden untereinander überein. Bildet man eine Kombination, die jede affine Funktion annulliert, bleibt der Faktor

$$-139<(t_{19}-t_{22})D_{18}+(t_{22}-t_{18})D_{19}+(t_{18}-t_{19})D_{22}<-138.$$

Es folgen $\delta r=\delta q=\delta T=\delta t_7=0$. Auch die einzelnen Kindergewichte stimmen wegen ihrer jeweiligen Reaktionszeile überein. Mit $\delta M_{17}=0$ folgt $\delta w_8=0$ und aus Zeile 17 dann $\delta t_8=0$. Zeile 2 legt bei schon gleichen übrigen Beiträgen $w_{11}$ fest, Zeile 3 danach $w_{13}$. Die beiden Enduhren einzeln und einzelne weitere innere Felder unterscheiden sich. Für die Unmöglichkeit einer gemeinsamen Vorhersage sind die zusätzlichen Gleichheiten keine erforderlichen Annahmen.

## 4. Zertifikat

[paar.py](paar.py) baut die Kopplungen aus beiden transitiven Ordnungen auf. Die Koordinaten an 8, 9 und 10 sind $X_j=w_jt_j$. Die linearen Bindungen werden dem Gesamtsystem angefügt. Der Mittelpunkt stammt aus einer rational gerundeten Iteration. Über die tatsächliche Lösung entscheidet ausschliesslich der exakte Einschluss.

Für den quadratischen Gleichungsvektor $F$ wird $U(v)=v-PF(x+v)$ mit rationalem P gebildet. Die Koeffizientensummen der konstanten, linearen und quadratischen Terme mit Radius $10^{-30}$ liefern eine relative Bildschranke unter $1{,}1\cdot10^{-14}$ und eine Kontraktionszahl unter $2{,}2\cdot10^{-14}$. Der Fixpunkt ist in der Box eindeutig und wegen der Invertierbarkeit von $I-DU=P\,DF$ eine Nullstelle des vollständigen Systems. Alle Gewichte, die vier Nullgewichte und die Zeitordnung werden mit rationalen Schranken kontrolliert. Die gedruckten ganzen Zahlen in [Lauf.txt](Lauf.txt) sind strikte untere Grenzen in Einheiten von $10^{-18}$. Die jeweilige obere Grenze ist um eine Einheit grösser.
