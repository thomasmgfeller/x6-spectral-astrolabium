# I1.16 · Was Ereignis 6 bei seiner Geburt bestimmen kann

**Die Uhr bei 6 folgt aus vier Vorgängeruhren. Für das Gewicht und den zugehörigen Fluss reichen selbst die vollständige Präparation und alle Felder der strikten Vergangenheit im Modell mit freier Wahl der Endeltern nicht aus.** Zwei zulässige stationäre Fortsetzungen mit je zwei gleich schweren Enden unterscheiden sich in der Ordnung nur durch die Verbindung von 13 zu A. Der Abstand der Gewichte bei 6 übersteigt $1{,}85561925826\cdot10^{-5}$.

## 1. Welche Daten bei 6 vorliegen

Wir verwenden die offene Variante A, Stamm N26, Modus L, $D=1941$, $a=0$, $s=+1$ und $W=2049$. Die strikte Vergangenheit von 6 ist die Kette $0\prec1\prec2\prec3$. Der einzige direkte Elternknoten ist 3. Alle vier Vorgänger haben das Gewicht $1/8$. Ihre Uhren sind $0,1,2+32/S,t_3$ mit $S=2^{21}$. Die Sollreaktionen bei 0, 1 und 2 folgen aus dem Schalter. Diejenige bei 3 lautet $S(t_3-19/6)-(W-2048)$.

Im [Vorwärtslauf I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/wachstum.py) leitet 3 die von 2 empfangenen Angaben $(m,D,a,s,W)$ an 6 weiter. Die Uhr bei 3 und die Felder bei 6 stammen dort aus Polynomen, die mit der ursprünglichen Endregel berechnet wurden. Der [Löser I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md) kann die Uhr bei 3 und das Gewicht bei 6 auch direkt aus den vollständigen Gleichungen dieser festgelegten Ordnung berechnen. Das setzt Kenntnis der vorgeschriebenen Fortsetzung voraus. Im folgenden Vergleich dürfen alle frühen Angaben und sogar die exakte stationäre Referenzuhr bei 3 vorliegen. Eine zusätzliche Nachricht über die tatsächliche spätere Wahl der Endeltern gibt es nicht.

Die Kopplungen aus der Kette zu 6 sind $c=(-8,16,-9,1)$. Setze $B=\sum_{i=0}^3 c_i t_i=16-9t_2+t_3$. Wegen $\sum_i c_i=0$ ist die Zeitgleichung linear. Es gilt

$$
0=19+\sum_i c_i(t_6-t_i)^2,\qquad
t_6=\frac{19+\sum_i c_i t_i^2}{2B},\qquad
G_6=\sum_i c_i(t_6-t_i)=-B.
$$

Der Prüfer zeigt $1{,}16652<B<1{,}16654$ und $3{,}86926<t_6<3{,}86928$. Die gleichen Eingänge erzwingen auch $t_4=t_5=t_6$. In den Zeilen der vier Vorgänger treten die Gewichte dieser drei Geschwister daher nur über ihre Summe auf.

Für den gerichteten Beitrag $f_{ij}=c_{ij}w_j(t_j-t_i)$ lautet die vorgeschriebene Reaktion $J_6=0$. Damit sind die beiden **vorzeichenbehafteten Summen** gleich.

$$
\Phi_6=\sum_{i\prec6} f_{i6}=-B w_6=\sum_{6\prec j} f_{6j}.
$$

Eine unabhängig bekannte Summe würde $w_6=-\Phi_6/B$ liefern. Der eingehende Fluss enthält bereits das gesuchte Gewicht. Die ausgehenden Einzelbeiträge sind bei der Geburt noch keine Messwerte.

## 2. Zwei gleich schwere Enden und nur eine geänderte Verbindung

Wir übernehmen die beiden Ordnungen aus [I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/zeugen.md). Diesmal halten wir $t_3$ fest. Die unvergleichbaren maximalen Ausgänge A und B tragen je $2^{-21}$. Ihre Vergangenheiten enthalten neben den angegebenen direkten Eltern alle deren Vorgänger.

| Ordnung | Direkte Eltern von A | Direkte Eltern von B | $t_A$ ab | $t_B$ ab | $w_6$ ab |
|---|---|---|---:|---:|---:|
| V0 | 12, 23, 24 | 14, 23, 24 | 9,221220252876 | 7,598999446513 | 0,0311612286679263 |
| V1 | 12, 13, 23, 24 | 14, 23, 24 | 9,238776549399 | 7,581443152452 | 0,0311426724753436 |

Jede Zahl ist die strikte Untergrenze eines Intervalls. Die Obergrenze liegt um eine Einheit der letzten angegebenen Stelle höher. Die Tabelle gilt für zwei getrennte Vergleiche.

1. V0 und V1 erfüllen beide $t_3=t_3^*$, die exakte stationäre Referenzuhr.
2. V0 und V1 erfüllen beide $t_3=\widehat t_3$, den rationalen Wert des I1.6-Polynoms. Er liegt um weniger als $2\cdot10^{-28}$ unter $t_3^*$.

In jedem Vergleich sind Ordnung, Felder, Kopplungen und Sollreaktionen auf der ganzen strikten Vergangenheit von 6 identisch. Die Zeitgleichung ergibt exakt dieselbe Uhr bei 6. Alle 13 Zeitgleichungen und 22 Reaktionsgleichungen gelten jeweils exakt, auch die beiden getrennten Zeilen bei 17 und 20. Beide Gewichte bei 16 und 19 bleiben innerhalb der I1.6-Toleranzen $2{,}2\cdot10^{-9}$ und $5{,}3\cdot10^{-11}$ gegenüber den Polynomwerten. Sie liegen jeweils unter den exakten Referenzgewichten.

Die einzige zusätzliche Relation in V1 ist $13\prec A$. Die Relation $6\prec A$ besteht schon in V0. Die Zwischenmenge wächst von $\{12,23,24\}$ auf $\{12,13,23,24\}$. Der Koeffizient $c_{6A}$ wechselt dadurch von $-8$ auf null. In beiden Ordnungen ist $c_{6B}=0$. Die übrigen nichtverschwindenden Ausgangskoeffizienten von 6 lauten $-8$ nach 7, $16$ nach 14 und jeweils $1$ nach 12, 13, 23 und 24. Die stationären Felder dürfen sich gemeinsam anpassen.

Für beide Vergleiche ergibt die rationale Rechnung

$$
1{,}85561925826\cdot10^{-5}
<w_6(\mathrm{V0})-w_6(\mathrm{V1})
<1{,}85561925827\cdot10^{-5},
$$

$$
2{,}16463173938\cdot10^{-5}
<\Phi_6(\mathrm{V1})-\Phi_6(\mathrm{V0})
<2{,}16463173939\cdot10^{-5}.
$$

Jede gemeinsame Schätzung verfehlt mindestens einen der beiden Werte um wenigstens den halben Abstand. Der grössere Absolutfehler übersteigt somit $9{,}2780962913\cdot10^{-6}$ beim Gewicht und $1{,}08231586969\cdot10^{-5}$ bei der jeweiligen Flusssumme. Die Reaktion $J_6$ selbst bleibt in beiden Fällen null.

## 3. Zusatzvergleich mit gleichen Referenzwerten bei 3, 16, 18 und 19

Für zwei gleich schwere Enden erzwingen nach [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md) bereits $t_3=t_3^*$ und $w_{19}=w_{19}^*$ die Referenzanschlüsse. Wir prüfen die Reichweite dieses Satzes bei ungleichen Anteilen. In beiden Lösungen erhalten A und B **dieselben** Gewichte $H\lambda$ und $H(1-\lambda)$ mit $H=2^{-20}$ und einem gemeinsamen

$$
0{,}87501364586502<\lambda<0{,}87501364586503.
$$

In der Referenz haben beide Enden die Eltern 11, 13, 23, 24 und zeigen die ursprüngliche Enduhr. Ihre Beiträge ergeben für jedes $\lambda$ exakt den alten Endbeitrag. In der zweiten Lösung hat A die Eltern 11, 13, 18, 23, 24 und B die Eltern 11, 23. Die Enduhren liegen in offenen Intervallen der Breite $10^{-12}$ mit den Untergrenzen $9{,}047880511289$ und $7{,}548353587869$.

Wir binden $t_3=t_3^*$ und $w_{16}=w_{16}^*$ in der zweiten Lösung. Die 13 Zeitgleichungen erzwingen auf dem geprüften Ast dieselben Uhren wie in der Referenz. Für bereits gleiche Vorgängerzeiten lautet die Differenz der beiden Feldgleichungen

$$
0=(t_j-t_j^*)\sum_{i\prec j} c_{ij}(t_j+t_j^*-2t_i).
$$

Der Prüfer schliesst null im zweiten Faktor jeweils aus. Dies betrifft die 13 Zeitgleichungen, während die Uhren bei 7, 8, 9, 10 und beiden Enden frei bleiben.

**Warum auch zwei weitere Gewichte exakt übereinstimmen.** Im Folgenden bezeichnet $\Delta$ die zweite Lösung minus Referenz. Die Zeilen bei 0 und 1 haben in beiden Ordnungen dieselben Koeffizienten. Aus $J_0$ folgt zuerst $\Delta(w_4+w_5+w_6)=0$, da $w_{16}$ festliegt und die übrigen veränderlichen Gewichte in dieser Zeile fehlen. Dann liefert $J_1$

$$
(t_{18}-1)\Delta w_{18}+(t_{19}-1)\Delta w_{19}=0.
$$

Setze $M_i=\sum_{j\succ i}c_{ij}w_j$, $\epsilon=10^{-11}$ und $\alpha=(t_{20}-t_{17})/\epsilon$ mit $0<\alpha<5\cdot10^{-10}$. Innerhalb jeder Ordnung stimmen die Ausgangskoeffizienten von 17 und 20 bis auf $c_{20,18}-c_{17,18}=\epsilon$ überein. Dies gilt auch für die jeweiligen Endspalten. Die Differenz $J_{20}-J_{17}$ hat in beiden Lösungen denselben Sollwert. Daraus folgt

$$
0=\epsilon(t_{18}-t_{20})\Delta w_{18}-(t_{20}-t_{17})\Delta M_{17}.
$$

Die Ausgangskoeffizienten von 16 und 17 stimmen bei allen Zielen positiven Gewichts bis auf $c_{16,19}=1$ und $c_{17,19}=0$ überein. Der Eingang bei 16 bleibt wegen der Bindung seines Gewichts gleich, jener bei 17 verschwindet. Aus $J_{16}-J_{17}$ folgt daher

$$
0=(t_{17}-t_{16})\Delta M_{17}+(t_{19}-t_{16})\Delta w_{19}.
$$

Elimination von $\Delta M_{17}$ und $\Delta w_{19}$ ergibt

$$
\big[(t_{17}-t_{16})(t_{18}-t_{20})(t_{19}-1)
-\alpha(t_{19}-t_{16})(t_{18}-1)\big]\Delta w_{18}=0.
$$

Der Faktor in eckigen Klammern ist grösser als $0{,}50$. Also gelten $\Delta w_{18}=\Delta w_{19}=0$ exakt. Die Gewichte bei 4 und 5 stimmen innerhalb jeder Lösung überein, weil auch ihre Ausgangskoeffizienten identisch sind und $G_4=G_5=-B\ne0$ gilt. Somit kompensiert $\Delta w_4=\Delta w_5=-\Delta w_6/2$ die Änderung des Gewichts bei 6 im gesamten Anfangsbereich.

Trotz dieser Bindungen ergibt die zweite Lösung

$$
3{,}01612314945\cdot10^{-6}<w_6^*-w_6<3{,}01612314946\cdot10^{-6},
$$

$$
2{,}84489346699\cdot10^{-8}<w_{21}-w_{21}^*<2{,}84489346700\cdot10^{-8}.
$$

Hier stimmt zusätzlich die gesamte strikte Vergangenheit von 21 überein. Das Beispiel zeigt die Bedeutung der hälftigen Teilung für den genannten Satz aus I1.9. Die Rechnung beweist die Existenz eines gemeinsamen Anteils im angegebenen Intervall. Sie macht keine Aussage für einen beliebig vorgegebenen Anteil.

## 4. Rationale Prüfung und Geltungsbereich

[sechs.py](sechs.py) berechnet die Referenz mit [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.py) und nutzt die [Prüffunktionen aus I1.14](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/gegenprobe.py). Es baut die Gleichungen aus jeder vollständigen transitiven Ordnung neu auf. An 8, 9 und 10 stehen die Produkte $w_i t_i$ als Variablen. Mit $\lambda_A=\lambda$, $\lambda_B=1-\lambda$, $X_j=\lambda_jt_j$ lautet ein Endbeitrag $H c_{ij}(X_j-\lambda_jt_i)$. Dadurch bleiben die Systeme quadratisch. Für V0 und V1 ergeben sich je 35 stationäre Gleichungen plus eine Bindung auf 36 Variablen. Im Zusatzvergleich kommt der Anteil als Variable und die zweite Bindung als Gleichung hinzu.

Für jede exakte Referenzbindung deckt der Prüfer das ganze Intervall $b+10^{-76}\xi$ mit $|\xi|\le1$ ab. Die Referenzrechnung garantiert, dass der tatsächliche Wert darin liegt. Derselbe Wert kann in beide Systeme eingesetzt werden. Die Gleichheit folgt aus den Bindungsgleichungen selbst.

Um einen rationalen Mittelpunkt $x$ bildet der Prüfer für das System $f=0$ die Abbildung $T(v)=v-Pf(x+v)$ mit einer rationalen Näherung $P$ an die inverse Ableitung. Im Würfel mit Radius $r=10^{-30}$ und in der Maximumsnorm ergeben die Summen der Koeffizientenbeträge, skaliert nach ihrem Grad in $v$, die Schranken

$$
\sup\|T(v)\|_\infty<10^{-17}r,\qquad
\sup\|DT(v)\|_\infty<2\cdot10^{-17}.
$$

Die Abbildung kontrahiert den Würfel in sein Inneres. Da $I-DT=P Df$ invertierbar ist, ist auch $P$ invertierbar. Der Fixpunkt löst die ursprünglichen Gleichungen. Die Eindeutigkeit gilt jeweils in der geprüften Box. Der Prüfer kontrolliert ausserdem die vier Nullgewichte, die strikten Gewichtsschranken für alle weiteren Ereignisse und jede geforderte Zeitordnung durch Kreuzprodukte mit positiven Nennern.

Die Gegenbeispiele betreffen das Modell mit freier Wahl der Endeltern. Die ursprüngliche Paarregel schliesst die geänderten Ordnungen aus. Die Rechnungen belegen keine physikalische Rückwirkung späterer Ereignisse. Die Entstehung einer verbindlichen Anschlussregel bleibt offen.

Im Hauptverzeichnis des entpackten Pakets mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS sechs.py
~~~
