# I1.15 · Welche Bedingungen bestimmen die beiden frühen Gewichte?

**Satz.** Wir betrachten die sechs Familien der offenen Variante A mit fester Paarregel und der Präparation aus I1.6. Schreibe $x=w_{16}$ und $y=w_{19}$. In einer Umgebung jeder exakten Referenzlösung lassen sich die beiden Gewichte unabhängig verändern, wenn alle vorgeschriebenen Gleichungen ausser den Reaktionsgleichungen bei 6 und 7 erfüllt bleiben müssen. Bleibt nur eine dieser beiden Reaktionen frei, ändern sich entlang einer lokalen Kurve **beide** Gewichte. Gelten beide Bedingungen, so ist die Referenzlösung lokal eindeutig, sofern bei zwei gleich schweren Enden deren relativer Zeitversatz festgehalten wird.

Für die Gewichte spielt der Versatz keine Rolle. Beide Enden haben identische Kopplungsspalten, je das Gewicht $H/2$ mit $H=2^{-20}$ und offene Uhren. Ihr Beitrag in jeder Reaktionszeile hängt nur von der mittleren Enduhr $T$ ab. Es genügt daher die ursprüngliche Rechnung mit einem Ende vom Gewicht $H$. Für die gemeinsame Kinduhr $u$ ist die Rückkehr zu den beiden Uhren $u+(1\pm\eta)(T-u)$ mit festem $|\eta|<1$ möglich. Bei der Referenz liegen alle weiteren unmittelbaren Endeltern vor $u$. Die strikten Ungleichungen bleiben in hinreichend kleinen Umgebungen erhalten.

## 1. Welche Angaben sind früh zugänglich?

Die strikten Vorgängermengen lauten

$$
P_{16}=\{0,1,2,15\},\qquad P_{19}=P_{16}\cup\{16\}.
$$

Direkte Eltern sind 15 bzw. 16. Ein Empfänger bei 19 darf daher das schon erzeugte $x$ verwenden. Die Uhren bei 3, 17, 20 und 22 sind bei keinem der beiden Ereignisse als frühere Messungen verfügbar. Die Ordnung erlaubt den Transport der bei 0 vorbereiteten Angaben Modus, $D$, $a$ sowie der Reaktionsvorgaben, des Signals $s$ bei 2 und eines bereits dort festgelegten $W$ über 15. Dieser Transport ist eine Modellannahme. Eine unabhängige spätere Auswahl von $W$ bei 3 wäre eine andere Aufgabe.

Die [Weitergabe in I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md) setzt an 2 bereits zwei tabellierte Polynome $P_x,P_y$ ein. Mit $G_j=\sum_{i\prec j}c_{ij}(t_j-t_i)$ lauten die gesendeten Beträge $-G_{16}P_x$ und $(-G_{19}+t_{19}-t_{16})P_y$. Die beiden Faktoren sind bekannt und positiv. Deshalb enthalten diese Nachrichten schon die beiden Zielwerte. Die Tabelle wurde an vollständigen stationären Ordnungen berechnet. Ebenso wenig sind die beiden noch unbekannten Summen über ausgehende Verbindungen aus [I1.4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/schnitt.md) unabhängig gegebene lokale Messungen. Der [Rechner bei 21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/Herleitung.md) verwendet $x,y$ als Eingaben.

Hier fixieren wir sämtliche frühen Präparationsdaten, den Zweig und die Anschlussregel. Wir betrachten sogar alle Modellgleichungen bis auf zwei einzeln benannte Bedingungen. Der folgende Nachweis betrifft die Freiheit im **Teilsystem**. Er beweist keine Mehrdeutigkeit der vollständigen stationären Aufgabe. Eine Rechnung mit den Gleichungen des gesamten festgelegten Modells benötigt keine tatsächlich gemessenen späteren Felder. Die physikalische Herkunft dieser Modellvorgaben bleibt offen.

## 2. Direkter Beweis für die sechs vollständigen Parameterbereiche

Bezeichne mit $F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2$ den Zeitrest und mit

$$
R_i=\sum_{i\prec j}c_{ij}w_j(t_j-t_i)-w_iG_i-J_i^{\rm soll}
$$

den Reaktionsrest. Der vollständige Vektor $\mathcal H(v)$ enthält zuerst alle vorgeschriebenen $F_j$ und dann die $R_i$ in aufsteigender Reihenfolge. Er hat 33 bzw. 35 Komponenten. Die freien Modellkoordinaten $v$ berücksichtigen die Verschiebung des Ursprungs wie in [I1.5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/differenzen.md). An den offenen Ausgängen 8, 9, 10 steht $X_j=w_jt_j$ anstelle von $t_j$. Wegen der positiven Gewichte ist die Koordinatenänderung lokal umkehrbar.

Die dort verifizierte Abbildung $\Phi(v)=v-P\mathcal H(v)$ hat in der gewichteten Maximumsnorm $\|v\|_r=\max_i |v_i|/r_i$ eine Ableitung mit Norm höchstens $\rho<0{,}057$. Somit ist $I-D\Phi=P D\mathcal H$ invertierbar. Beide Faktoren sind quadratisch, also ist auch $D\mathcal H$ invertierbar. Für kleine $(\alpha,\beta)$ gibt es nach dem Satz über die lokale Umkehrfunktion einen glatten Zweig

$$
\mathcal H(v(\alpha,\beta))=\alpha e_{R_6}+\beta e_{R_7},
$$

wobei die beiden Einheitsvektoren die Reaktionszeilen 6 und 7 bezeichnen. Alle übrigen Bedingungen bleiben exakt erfüllt. Das Vorzeichen bezieht sich auf die Änderung des Restes bei festem Sollwert.

### Zwei Spalten der inversen Ableitung

Sei $L$ die Ableitung von $(x,y)$ nach $(\alpha,\beta)$ an der Referenz. Ihre Spalten sind die Gewichtseinträge der Vektoren $h=(D\mathcal H)^{-1}e$ für die beiden Einheitsvektoren $e$. Mit $p=Pe$ gilt

$$
h=p+D\Phi\,h,\qquad
|h_i-p_i|\le r_i\|p\|_r\,\rho/(1-\rho).
$$

Der [Prüfer](zweifrei.py) erzeugt dieselbe rationale Matrix $P$ wie die Referenz. Er gewinnt aus den Beträgen der Polynomkoeffizienten von $\Phi$ eine komponentenweise Schranke $M\ge |D\Phi|$. Dazu leitet er jedes Monom nach jedem Vorkommen einer freien Variablen ab und setzt für die übrigen Faktoren die jeweiligen Radien ein. Normierte Eingaben haben Radius eins. Für eine bisherige Schranke $a\ge |h-p|$ folgt aus der ersten Gleichung die weitere Schranke $M(|p|+a)$. Sie wird siebenmal mit Aufrundung auf Vielfache von $10^{-110}$ angewendet.

| Eintrag von $L$ | Strikte Untergrenze | Strikte Obergrenze |
|---|---:|---:|
| $\partial_\alpha x$ | $2{,}70\cdot10^{-5}$ | $3{,}04\cdot10^{-5}$ |
| $\partial_\alpha y$ | $3{,}30\cdot10^{-7}$ | $4{,}14\cdot10^{-7}$ |
| $\partial_\beta x$ | $2{,}24\cdot10^{-7}$ | $2{,}28\cdot10^{-7}$ |
| $\partial_\beta y$ | $3{,}80\cdot10^{-9}$ | $3{,}86\cdot10^{-9}$ |

Daraus folgt $\det L>2{,}70\cdot10^{-5}\cdot3{,}80\cdot10^{-9}-2{,}28\cdot10^{-7}\cdot4{,}14\cdot10^{-7}>8\cdot10^{-15}$. Eine zweite Anwendung des Umkehrsatzes zeigt, dass $(x,y)$ lokale Koordinaten des Teilsystems sind. Auf jeder einzelnen Achse der Restebene ändern sich beide Gewichte mit strikt positiver Ableitung am Ausgangspunkt. Für die vollständige Lösung muss $(\alpha,\beta)=(0,0)$ gelten. Alle Schlüsse sind lokal, die Ableitungsschranken gelten an den Referenzlösungen über die sechs vollständigen Eingabebereiche. Eine einheitliche Grösse der zulässigen Gewichtsumgebungen wird nicht behauptet.

## 3. Konstruktive Gegenprüfung mit frei eingesetzten Gewichten

Eine zweite Rechnung geht von $x,y$ aus und setzt die übrigen Modellfelder in folgender Reihenfolge. Noch unbekannte Terme dürfen beim Isolieren der jeweils nächsten Variablen vorübergehend null gesetzt werden. Dabei bezeichnet $A(v)=U-Vv$ eine affine Funktion. Für $A(t_i)=a$ und $A(t_j)=b$ gilt $V=(a-b)/(t_j-t_i)$ und $U=a+Vt_i$.

1. Die Zeitgleichungen bestimmen $t_{16},t_{19}$ aus ihren Vorgängern. Aus der Präparation folgen die Quelluhren. Der [Rechenweg aus I1.14](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/Herleitung.md) bestimmt bei eingesetzten $x,y$ nacheinander $w_{18}$, $z=t_3$, $f=t_4=t_5=t_6$, die Uhr bei 21 und die gemeinsame Kinduhr $u$. Die beiden reduzierten Reaktionen liefern $w_{21}$ und das Kindgewicht $r$. Es gilt $T=u+rG_{23}/H$. Die bekannten Vorzeichen der einfachen Zeitwurzeln liefern auch $t_{11},t_{12},t_{13},t_{14}$. Der Wert $z$ ist hier eine Hilfsvariable der Modellrechnung.
2. Die Zeile 0 bestimmt die Summe $A_w=w_4+w_5+w_6$ über $fA_w=((1-9t_2+16z)/8-J_0^{\rm soll})/8-t_{16}x$. In den Zeilen 0 bis 3 tritt nur diese Summe auf. Bis zur letzten Aufteilung kann sie daher vollständig bei 6 stehen.
3. Zeile 15 bestimmt $t_7$ mit Koeffizient $-8w_7$. In den Zeilen 17 und 20 tritt der noch offene Beitrag $-8(X_8-w_8t_i)$ auf. Seine beiden Werte bestimmen $X_8,w_8$ durch affine Interpolation. Die Zeile 16 ist durch die Formel für $w_{18}$ bereits berücksichtigt. Die Uhren bei 17 und 20 unterscheiden sich exakt um $10^{-17}D/2^{22}>0$. Die Rechnung verwendet Brüche.
4. Bei 19 und 22 bleiben die Beiträge $U-Vt_i$ mit $U=16X_9-8X_{10}$ und $V=16w_9-8w_{10}$. Die beiden Gleichungen bestimmen $U,V$. Die Zeile 18 wurde bei der Herleitung der Gewichte von 21 und der Kinder bereits verwendet.
5. Die Zeilen 2 und 3 bestimmen nacheinander $w_{11},w_{13}$ mit Koeffizienten $-8(t_{11}-t_2)$ und $-8(t_{13}-t_3)$. Zeile 14 enthält den bekannten Beitrag $U-Vt_{14}$ und bestimmt $w_{14}$ mit Koeffizient $-G_{14}$. Anschliessend bestimmt Zeile 11 das Gewicht $w_{12}$ mit Koeffizient $t_{12}-t_{11}$.
6. Bei 12 und 13 bleibt je ein Beitrag $-8(X_9-w_9t_i)$. Die beiden Werte liefern $X_9,w_9$ und damit auch $X_{10},w_{10}$ aus $U,V$. Die Zeilen 4 und 5 bestimmen die gleichen Gewichte über ihre jeweiligen Faktoren $-G_i$. Zuletzt gilt $w_6=A_w-w_4-w_5$. Die Reste bei 6 und 7 können nun direkt ausgewertet werden.

Die zusätzlichen Nenner sind im Referenzbereich getrennt. Insbesondere prüft das Programm $t_{12}-t_{13}>0{,}11$, $t_{12}-t_{11}>0{,}19$, $t_{11}-t_2>2{,}7$, $t_{13}-t_3>1{,}6$, $-G_{14}>11$ und $-G_4>1$. Die Prüfung nutzt die I1.6-Polynome mit ihrer nachgewiesenen Feldschranke von $6\cdot10^{-20}$. Die Trennungen aus I1.14 bleiben durch Stetigkeit auch in hinreichend kleinen Umgebungen gültig.

## 4. Umfang der numerischen Probe

In jeder Familie dient das I1.6-Polynompaar bei $D=1941$, $a=0$, $W=2049$ als Mittelpunkt eines Tests. Der relative Versatz beträgt $1/3$. Einzeln werden $x$ um $\pm10^{-11}$ oder $y$ um $\pm10^{-13}$ verändert. Die Rechnung für die übrigen Felder erhält die vorgegebene Kopplungsstruktur und die frühen Eingaben. Die 24 Versuche prüfen positive freie Gewichte, alle strikten Zeitbeziehungen und sämtliche 33 bzw. 35 Gleichungen direkt aus den Kanten. Für jeden Versuch gilt

$$
|R_6|>8{,}9\cdot10^{-7},\qquad |R_7|>1{,}12\cdot10^{-4}.
$$

Die übrigen 31 bzw. 33 Restbeträge liegen jeweils unter $1{,}2\cdot10^{-62}$. Diese Schranke gilt für die Testpunkte mit endlich gerundeten Hilfswurzeln. Die exakte lokale Freiheit folgt aus Abschnitt 2.

Ausführung im entpackten Hauptverzeichnis mit Python 3.12 und der Standardbibliothek

~~~sh
python3 -IBS zweifrei.py
~~~
