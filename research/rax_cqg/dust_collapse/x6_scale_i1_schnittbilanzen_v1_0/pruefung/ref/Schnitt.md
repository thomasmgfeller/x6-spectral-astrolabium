# Kann ein Schnitt die beiden geschützten Felder erkennen?

**Ja, als mathematische Kontrolle an einer vollständigen Lösung.** Bei vorgegebenem Eingang liefern zwei Summen über denselben Schnitt exakt die Information über $t_3,w_{19}$, auch wenn $w_{16}$ unbekannt ist. Der folgende Beweis ersetzt keine Herleitung der Eingaben, des geforderten Referenzwerts oder der physikalischen Kopplung eines Messapparats.

## 1. Identität für jede endliche Ordnung

Verwendet werden alle vergleichbaren Paare und die [Definitionen aus I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md). Für $d_{ij}=t_j-t_i$ sei $f_{ij}=w_jc_{ij}d_{ij}$. Der Ort j hat $J_j=\sum_{j\prec k}f_{jk}-\sum_{i\prec j}f_{ij}$ und $F_j=19+\sum_{i\prec j}c_{ij}d_{ij}^2$. Das Zeichen in der ersten Summe von J folgt der Konvention von S1. Die Zeilen verschwinden nur dort, wo es die Variation verlangt.

Sei U ein Ordnungsideal. Mit jedem Ort enthält U alle seine Vorgänger. Für eine reelle Funktion p definieren wir

$$
 L_p(U)=\sum_{i\in U,\ j\notin U,\ i\prec j}p(t_i) f_{ij},\qquad
 A_j(p)=\sum_{i\prec j}c_{ij}d_{ij}\,[p(t_j)-p(t_i)].
$$

Dann gilt ohne Feldgleichung

$$
 L_p(U)=\sum_{j\in U}[p(t_j)J_j+w_j A_j(p)].
$$

**Beweis.** Ein inneres Paar hinterlässt in der gewichteten J-Summe den Beitrag $[p(t_i)-p(t_j)]f_{ij}$. Der zweite Term hebt ihn genau auf. Niemand kreuzt die Grenze nach innen, da U ein Ideal ist. Die übrigen Terme sind die behauptete Aussensumme. Entscheidend ist die Zeit am Ausgangsort jedes Pfeils.

Für $p=1$ folgt $L_1=\sum J$. Für $p(x)=x$ ist $A_j=F_j-19$. Schiebt man den Schnitt von U nach V mit $U\subset V$ und gelten auf $V\setminus U$ beide Nullgleichungen, folgt

$$
 L_1(V)-L_1(U)=0,\qquad
 L_x(V)-L_x(U)=-19\sum_{j\in V\setminus U}w_j.
$$

Die Änderung des ersten zeitlichen Moments bestimmt also die Summe der durchquerten Gewichte. Bei einem einzelnen freien Ort mit positivem Gewicht fällt dieses Moment streng. Das ist keine Zeitentwicklung des Systems. Bei Quellen, Stellern und offenen Zeilen müssen die jeweiligen Extrabeiträge mitgeführt werden.

## 2. Zwei Auslesen auf genau einem Schnitt

Für die Gebiete N25 und N26 betrachten wir denselben inneren Abschnitt

$$
 U=\,\downarrow 3\ \cup\ \downarrow 19=\{0,1,2,3,15,16,19\}.
$$

Die Pfeile $\downarrow$ schliessen den Ort selbst ein. Die Nummern sind die benannten X6-Rollen. Die Ordnung auf U bleibt im gesamten [Endvergleich von I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md) gleich. Eine Umbenennung, die die Rollen mitführt, ändert die Rechnung nicht. Ob die Rollen aus unmarkierten Daten ausgewählt werden, ist eine eigene Frage.

Vorausgesetzt sind identische Eingaben $m,D,a,s,W$, die unveränderten inneren Daten und Kopplungen der offenen Variante A und zunächst exakte Stationarität. Die Felder in U dürfen sich dabei im zulässigen Umfang anpassen. Die frühen Uhren und $t_{15}$ sind vorgegeben. $F_{16}=F_{19}=0$ legt danach $t_{16},t_{19}$ eindeutig fest. Der Eintrag bei 15 nach 16 enthält die Korrektur $-10^{-11}$. Die erste Gleichung fällt für $t_{16}>t_{15}$ streng. Die zweite ist in der gesuchten Uhr affin mit negativer Steigung. Der [Prüfer](schnitt.py) schliesst die beiden Nullstellen durch entgegengesetzte Vorzeichen mit rationalen Zahlen ein. Die frühen Gewichte an 0 bis 3 betragen je $1/8$, bei 15 ist das Gewicht null.

Die erste Auslese $Q=L_1(U)$ ergibt mit $J_{15}=J_{16}=J_{19}=0$ und $S=2^{21}$

$$
 Q=J_0+J_1+J_2+S(t_3-19/6)-(W-2048).
$$

Daher bestimmt Q bei gegebenen Eingaben $t_3$. Für die zweite Auslese setzen wir $B_j=A_j(x^2)$, $\gamma=-B_{16}/19$, $\tau=19/6$ sowie

$$
 g(x)=(x-\tau)(x+\tau-\gamma),\qquad K=L_g(U).
$$

Da $A_j(x)=-19$ für j = 16 und 19 gilt, erhalten wir $A_{16}(g)=0$ und $A_{19}(g)=B_{19}-B_{16}=\beta$. Die Zentrierung um $\tau$ reduziert den Einfluss kleiner Ablesefehler bei der Uhr. Rationale Schranken sind

$$
 0.052456483687<\gamma<0.052456483688,\qquad
 -38.011227476155<\beta<-38.011227476154.
$$

Die Faktoren stammen ausschliesslich aus den inneren F-Gleichungen und den frühen Daten. Die Zahlen im Text sind keine Ersatzwerte für die exakten Koeffizienten. Unter Polynomen mit quadratischem Leitkoeffizienten eins ist der lineare Koeffizient durch die Eliminierung von $w_{16}$ eindeutig bestimmt. Durch den konstanten Anteil addiert man nur ein Vielfaches von Q.

Schreibe $H(v)=g(v)[S(v-\tau)-(W-2048)]+A_3(g)|_{t_3=v}/8$ sowie $C_0=\sum_{j=0}^2[g(t_j)J_j+A_j(g)/8]$. Die zweite Auslese ist

$$
 K=C_0+H(t_3)+\beta w_{19}.
$$

Damit gilt für jede Differenz zwischen zwei solchen Lösungen

$$
 \Delta t_3=\Delta Q/S,\qquad
 \Delta w_{19}=(\Delta K-\Delta H)/\beta.
$$

Insbesondere gilt die Äquivalenz $\Delta Q=\Delta K=0\iff\Delta t_3=\Delta w_{19}=0$. Weder das Gewicht 16 noch die beiden Endzeiten mussten dabei festgehalten werden. Für den Vergleich mit der exakten I1.6-Referenz folgt aus I1.9 im dort geprüften Fall zweier unvergleichbarer Enden zu je $2^{-21}$ die ursprüngliche Vorgängermenge an beiden Enden, Gleichheit aller Stammfelder und die ursprüngliche mittlere Endzeit. Umgekehrt reichen genau diese Kopien mit erhaltener mittlerer Endzeit aus. Die relative Endzeit bleibt innerhalb der Ordnungsgrenzen frei. Das Ergebnis behauptet weder ein Minimum für beliebige Kodierungen noch die Gültigkeit des Umkehrsatzes für beliebig viele Ausgänge.

## 3. Kontrollen und Grenzen

Der [Prüfer](schnitt.py) kontrolliert die Identität für drei Basisfunktionen auf allen 470 bzw. 498 Idealen der beiden Einzelordnungen an rationalen, absichtlich nichtstationären Feldern. Der algebraische Beweis gilt für alle Felder. Für die eigentliche stationäre Probe verwendet er ausserdem die exakte Referenz N26, L, $D=1941$, $a=0$, $s=+1$, $W=2049$ und den [Fall mit gleicher Uhr 3 aus I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/fluss.md). Die beiden Summen werden direkt über die kreuzenden Relationen gebildet, bevor die Innenwerte rekonstruiert werden.

- Q bleibt exakt gleich. Die Gleichheit folgt aus der Bindung von Uhr 3.
- $1.5417356700\cdot10^{-10}<\Delta K<1.5417356701\cdot10^{-10}$.
- $-4.05600075\cdot10^{-12}<\Delta w_{19}<-4.05600074\cdot10^{-12}$.

Alle Eingaben und die frühe Bezugslösung bleiben gleich. Die Gleichheit der ungewichteten Summe allein schliesst den geänderten Anschluss somit nicht aus.

Die gebildeten Summen setzen die Uhren der Ausgangsorte und alle ausgehenden Beiträge voraus. Letztere enthalten auch die Gewichte und Uhren ihrer **späteren Ziele**. Sie sind daher keine vorab bekannten Geburtsdaten. Mehr noch, die [Zeugen von I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/zeugen.md) haben identische strikte Vergangenheiten bei 3 und 19 und denselben Wert von $w_{16}$, aber verschiedene Werte von $t_3$ und $w_{19}$. Eine eindeutige lokale Vorhersage für alle diese Fortsetzungen ist damit ausgeschlossen. Das Erkennen einer erhaltenen Lösung und die Auswahl einer solchen Lösung bei der Geburt sind verschiedene Aufgaben.

**Die identische Teilung erhält keine beliebige Grösse.** In D1 mit $t_A=T+u, t_B=T-u$ und altem Gewicht $w_*=2^{-20}$ bleiben die Stammreaktionen gleich. Für den Staubanteil der Enden allein ändert sich die Wirkung dagegen um $-w_* u^2\sum_i c_{iT}/2$. Die Summe ist −27 oder −4. Beim zulässigen $u=1/128$ sind das exakt $27/2^{35}$ bzw. $4/2^{35}$. Das folgt aus dem quadratischen Term, während die Stammreaktionen linear in den Endzeiten sind. Diese Aussage bezieht sich auf den Staubterm und setzt ihn nicht mit einer Energie gleich.

## 4. Fehlerschranken

Ein Stern bezeichnet die exakte Referenz. Die Differenzen müssen gegen diesen Wert samt aller Rechen- oder Messfehler eingeschlossen sein. In exakten Lösungen genügen $|\Delta Q|\le 2\cdot10^{-16}$ und $|\Delta K|\le 3.8\cdot10^{-16}$ für $|\Delta t_3|<10^{-22}$ und $|\Delta w_{19}|<10^{-17}$. Die Referenzuhr liegt sicher im geprüften Intervall $[3.16666,3.16667]$, das nach der ersten Schranke auch die neue Uhr enthält. Dort prüft das Skript $|H'|<400$. Es benutzt den zentrierten Leser g.

Für die erweiterte Restfassung von I1.9 werden **alle übrigen Bedingungen** beibehalten, insbesondere die exakten Präparationsdaten, zulässigen Gewichte und Uhren, die Untergrenze $10^{-20}$ für die gemeinsamen Kinder, die Reste $r=7\cdot10^{-21}$ je geschlossener Zeile und $|R_{20}-R_{17}|\le10^{-11}r$ mit $R_j=J_j-J_j^{\rm soll}$. Wir ersetzen lediglich die beiden Feldtoleranzen durch $|\Delta Q|\le2\cdot10^{-16}$, $|\Delta K|\le3\cdot10^{-16}$. Es wird das exakte g der Referenz verwendet.

1. Sieben J-Reste geben $|\Delta t_3|\le(2\cdot10^{-16}+7r)/S<10^{-22}$.
2. Die Steigung von $F_{16}$ ist kleiner als −1,98. Damit gilt $|\Delta t_{16}|<4\cdot10^{-21}$. Der Abstandsfehler in der Gleichung bei 19 kostet wegen $0<t_{19}^*-t_{16}^*<1$ höchstens $2.1|\Delta t_{16}|$. Die Steigung in $t_{19}$ ist kleiner als −1,98. Somit gilt $|\Delta t_{19}|<8\cdot10^{-21}$.
3. Die beiden partiellen Ableitungen von $(y-x)^2(x+y-\gamma)$ sind auf dem Quadrat $[0,5]^2$ betragsmässig höchstens 125. Die absoluten Kopplungssummen bei 16 und 19 sind höchstens 34. Nur der Vorgänger 16 ist dort beweglich. Der Beitrag der beiden veränderten Faktoren zu K ist daher höchstens $125(34(4+8)+4)\cdot10^{-21}=5.15\cdot10^{-17}$.
4. Auf diesem Intervall ist $|g|<16$. Mit der Ableitung von H und allen Resten folgt $|\Delta w_{19}|\le(3\cdot10^{-16}+400|\Delta t_3|+7\cdot16r+5.15\cdot10^{-17})/|\beta|<9.269\cdot10^{-18}$. Nach I1.9 sind die ursprünglichen Vorgängermengen erzwungen. Die Restfassung ergibt keine exakte Gleichheit der Stammfelder.

Die Toleranzen beschreiben mathematisch hinreichende Prüfgenauigkeiten. Es wurde kein physisches Messgerät mit dieser Genauigkeit angenommen oder gebaut.
