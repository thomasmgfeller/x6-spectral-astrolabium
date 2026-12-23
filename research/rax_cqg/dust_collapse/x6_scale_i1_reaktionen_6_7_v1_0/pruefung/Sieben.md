# I1.16 · Wie der Bedarf an 7 die drei Ausgänge festlegt

Unter der festen Paarregel genügen die Uhren und Gewichte der 18 strikten Vorgänger von 7, um $t_7$ und die sechs Werte $t_j,w_j$ für $j=8,9,10$ zu bestimmen. Voraussetzung ist ein Vorbereich, der sich zu einer zulässigen [I1.15-Lösung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md) fortsetzen lässt. Die Rechnung benötigt weder die Zeitgleichungen bei 21 und den Kindern noch gemessene Felder des Seitenzweigs oder der Enden.

## Welche Bilanz entsteht beim Wachstum?

Setze $S=2^{21}$, $H=2^{-20}$ und $f_{ij}=c_{ij}w_j(t_j-t_i)$. Der Beitrag von Ziel $j$ zur Wirkung lautet

$$
\frac{w_j}{2}\left(19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2\right).
$$

Die Ableitung nach $t_i$ liefert am eigenen Ziel $w_iG_i$ mit $G_i=\sum_{k\prec i}c_{ki}(t_i-t_k)$, an späteren Zielen $-f_{ij}$. Hinzu kommt die Ableitung des Randterms. Sie ist bei 6 null und bei 7 gleich $S(t_7-7)$ aus $S(t_7-7)^2/2$. Der bei der Geburt feststehende **vorzeichenbehaftete Bedarf** und sein Rest auf einem wachsenden, nach unten abgeschlossenen Stamm $U$ mit $i\in U$ sind folglich

$$
b_i=w_iG_i+J_i^{\rm soll},\qquad b_i(U)=b_i-\sum_{j\in U,\ i\prec j} f_{ij}.
$$

Jedes neue Ziel kennt seinen eigenen Beitrag. Die Differenz zweier Reststände ist die Summe der entsprechenden Abbuchungen, unabhängig von deren Reihenfolge. Beim Zusammenführen von Zweigen darf jeder Beitrag mit Kennung $(i,j)$ nur einmal zählen. Der volle Rest ist $-R_i$, bei Stationarität also null. Der Koeffizient $c_{ij}$ bleibt ab der Geburt von $j$ fest, weil sein offenes Ordnungsintervall dann bereits vollständig ist. Die Summe über ein ganzes Ideal dient der Aussenprüfung. Sie setzt keine Rückmeldung an $i$ und keinen gemeinsamen Beobachter unvergleichbarer Zweige voraus. Bei 7 verlaufen alle Buchungen entlang einer einzigen Kette.

## Die Uhr bei 7 aus den Reaktionen gewinnen

Sei $P=\{0,\ldots,6,11,\ldots,20,22\}$. Schreibe $R_i^P=-b_i(P)$ und $f=t_4=t_5=t_6$. Von den hier verwendeten Vorgängerzeilen haben nur 15, 17 und 22 eine Quellenformel $J_i^{\rm soll}=2S(t_i-\tau_i)$. Setze $L=w_7(v-f)$ mit unbekannter Uhr $v=t_7$ und dem festen Gewicht $w_7$. Der neue Reaktionsrest lautet

$$
z_i=R_i^P+c_{i7}\big[w_7(f-t_i)+L\big].
$$

Die drei unbekannten Funktionen $p(x)=w_{21}(t_{21}-x)$, $q(x)=\sum_{h\,\text{Kind}} w_h(t_h-x)$ und $Y(x)=H(T-x)$ stehen für die Spalten von 21, der Kinder und der beiden Enden mit mittlerer Uhr $T$. Alle sind affin. Für die Ausgänge setze $\ell_j(x)=w_j(t_j-x)$ und

$$
A=-8\ell_8,\quad B=16\ell_8-8\ell_9,\quad C=-9\ell_8+16\ell_9-8\ell_{10}.
$$

Ein Index bezeichnet Auswertung bei $t_i$. Aus zwei Werten an verschiedenen Uhren ergibt sich die ganze Gerade.

**N25.** Die Zeilen 4 und 6 verlangen $R_4^P+q(f)-9Y(f)=z_6+q(f)-9Y(f)=0$. Weil $c_{67}=-8$, folgt unmittelbar $L=(R_6^P-R_4^P)/8$.

**N26.** Mit $r$ als Gesamtgewicht der Kinder liefern 4 und 6

$$
q(x)=-R_4^P+r(f-x),\qquad
Y(x)=(z_6-R_4^P)/8+H(f-x).
$$

Für beliebige $L,r$ werden der Reihe nach drei Geraden bestimmt.

1. $C_i=-z_i$ für $i=14,18$.
2. $p_i=(-z_i-C_i+9q_i+8Y_i)/\kappa_i$ für $i=19,22$ mit $\kappa_{19}=1$, $\kappa_{22}=20225/256$.
3. $A_i=-z_i+9p_i-16q_i$ für $i=16,17$.

Zwei verbleibende Gleichungen sind affin in $L,r$.

$$
z_{15}+16p_{15}-8q_{15}=0,\qquad z_{11}+A_{11}+Y_{11}=0.
$$

Für die Determinante setze $d_i=(t_{14}-t_i)/(t_{14}-t_{18})$ und $\epsilon=10^{-11}$. Interpoliere die Ableitungen $U=\partial_Lp$ und $V=\partial_rp$ aus $U_{19}=-8-\epsilon d_{19}$, $U_{22}=(25/8-\epsilon d_{22})/\kappa_{22}$ und $V_i=9(f-t_i)/\kappa_i$ für $i=19,22$. Weil $c_{11,7}=c_{16,7}=c_{17,7}=16$, hebt der Beitrag von $z_{11}$ die Ableitung $-16$ aus den beiden Stützstellen von $A$ auf. Mit $\partial_LY=-1$ ergibt sich

$$
-27240 <
\det\begin{pmatrix}
16U_{15}-8 & 16V_{15}-8(f-t_{15})\\
9U_{11}-1 & 9V_{11}-16(f-t_{11})
\end{pmatrix}
< -27217.
$$

[Der Prüfer](sieben.py) bestätigt diese Schranke mit rationalen Intervallen für $-5\le Z\le-2$, $1901\le D\le2050$, $|a|\le1{,}5\cdot10^{-9}$. Das umfasst nach [I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Monotonie.md) alle Lösungen der sechs Bereiche. Der Stellwert geht hier nur über $Z$ ein. Die Uhrabstände der Paare $(14,18),(22,19),(17,16),(12,13),(14,11)$ übersteigen jeweils $1{,}3$, $0{,}13$, $0{,}87$, $0{,}11$, $1{,}6$. Also ist $v=f+L/w_7$ eindeutig.

**Optional lässt sich das Muster erkennen.** Ist N25 oder N26 vorgegeben, ist die Ableitung vollständig. Andernfalls nutzt der Rechner das Vorzeichen von $R_4^P$. In N26 ist es wegen $-q(f)$ negativ. In N25 gilt für $u=t_{23}$ wegen der Reaktion an 23 die Identität $H(T-u)=w_{23}G_{23}$. Daher

$$
R_4^P=9H(u-f)+w_{23}\big[9G_{23}-(u-f)\big]>0.
$$

Nur zum Beweis dieser Vorzeichenregel nutzt die externe Intervallprüfung die I1.15-Schranken $G_{23}>19$ und $u<30$. Der Rechner benötigt keine dieser späteren Uhren.

## Die Kette 8, 9, 10

Setze $E=0$ für N25 und $E=Y$ für N26. Die Zeilen 11 bis 14 und 18 geben

$$
A_{11}=-z_{11}-E_{11},\quad B_{12}=-z_{12},\quad B_{13}=-z_{13}-E_{13},
\quad C_{14}=-z_{14},\quad C_{18}=-z_{18}.
$$

Die Last an 7 liefert den fehlenden Wert

$$
b_7=\ell_8(v)-9\ell_9(v)+16\ell_{10}(v)
=-\frac{29A(v)+23B(v)+16C(v)}8 .
$$

Da $v>t_{14}>t_{11}$, ist auch $A$ bestimmt. So genügt als Nachricht von 7 die eigene Uhr mit $t_{11}, A_{11}, B, C, b_7$. Die Kette setzt nacheinander

$$
\ell_8=-A/8,\quad \ell_9=(16\ell_8-B)/8,\quad
\ell_{10}=(-9\ell_8+16\ell_9-C)/8 .
$$

Aus $\ell_j(x)=X_j-w_jx$ folgen Gewicht und Uhr $X_j/w_j$. Jede zulässige Fortsetzung muss diese Werte haben. Wegen der vorausgesetzten Existenz erfüllen sie auch die übrigen Zeilen und die strikte Zeitordnung. Die Rechnung erzeugt keine beliebigen fortsetzbaren Anfangsdaten und erklärt die frühere Wahl der Gewichte noch nicht.

Wird allein die gewünschte Last um $\xi$ verändert, bei festem Vorbereich, fester Uhr 7 und festem Seitenzweig, bleiben $B,C,A_{11}$ gleich. Die Änderung von $A$ beträgt $-8\xi(x-t_{11})/[29(v-t_{11})]$. Das verändert auch die Reaktionen 16, 17 und 20 um diesen Ausdruck bei der jeweiligen Uhr. Ein Fehler bei 7 lässt sich also durch die drei Ausgänge allein nicht beheben.

## Nachrechnung

Mit Python 3.12 im entpackten Ordner ausführen.

~~~sh
python3 -IBS sieben.py
~~~

Der Rechner sieht je Fall nur die 18 Vorgänger. Die nachträgliche Prüfung verwendet 216 rationale I1.15-Kandidaten. Der Abstand zu diesen Näherungen liegt für $t_7$ unter $3{,}12\cdot10^{-108}$, für die Ausgangsuhren unter $2{,}25\cdot10^{-83}$ und für ihre Gewichte unter $3{,}96\cdot10^{-90}$. Das sind Vergleiche mit endlichen Kandidaten. Für alle 7 344 ursprünglichen Gleichungen mit zwei Enden bleibt der Betrag des Rests unter $8{,}09\cdot10^{-90}$, für $(R_{20}-R_{17})/\epsilon$ unter $5{,}39\cdot10^{-99}$. Die Bilanz an 7 schliesst exakt. Weitere 216 Eingriffe mit $\xi=10^{-9}$ prüfen die vier geänderten Zeilen. An je einem Kontrollpunkt pro Familie werden 3 072 Ideale und 9 462 legale Einzelschritte insgesamt auf beide Bilanzregeln geprüft.
