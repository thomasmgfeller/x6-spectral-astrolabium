# I1.5 · Erhaltung und Grenzen eines gemeinsamen Skalars

Wir betrachten die sechs Familien L, B, U mit je einem oder zwei gemeinsamen Kindern aus I1.3 und I1.4. Es gelten der jeweilige volle Präparationsbereich, die ursprünglichen Impulse mit $a=0$, $W=2049$ und $w_T=2^{-20}$. Der Reihenparameter $z$ ist die affine Normierung von $D=10^6d$ auf $[-1,1]$. Ein Grad in $z$ entspricht demselben Grad in $D$.

## Wie sich zwei vorbereitete Beträge aufteilen

Seien $x=w_{16}$, $y=w_{19}$, $A=-G_{16}$, $B=-G_{19}$ und $q=t_{19}-t_{16}$. Aus der Vergangenheit der beiden Ereignisse folgen eindeutige Zeiten. Sie sind unabhängig von $D$ und dem Zweig. Die Kopplungen der Zeile 16 sind $(-8,16,-9,1-\epsilon)$ auf $(0,1,2,15)$. Für 19 sind sie $(-8,16,-9,1)$ auf $(1,2,15,16)$. Da sich die zweite Koeffizientenfolge zu null summiert, liefert $F_{19}=0$ direkt

$$
 B=t_{16}-8+16t_2-9t_{15},\qquad
 q=\frac{19-8(t_{16}-1)^2+16(t_{16}-t_2)^2-9(t_{16}-t_{15})^2}{2B}.
$$

Es gilt $A,B,q>0$ und $AB>1$. Die Beiträge aus $\{0,1,2,15\}$ summieren sich bei 16 zu $-Ax$, bei 19 zu $-(B+q)y$. Definiere die Beträge $C_{16}=Ax$, $C_{19}=(B+q)y$ und $D_i=-R_i$ für die beiden äusseren Flusssummen des Schnitts bis 19. Hier ist $D_i$ ein Flussbetrag, der Index unterscheidet ihn vom Präparationsparameter $D$. Aus $J_{16}=J_{19}=0$ folgt

$$
 \begin{pmatrix}D_{16}\\D_{19}\end{pmatrix}
 =
 \begin{pmatrix}1&\theta\\0&1-\theta\end{pmatrix}
 \begin{pmatrix}C_{16}\\C_{19}\end{pmatrix},
 \qquad \theta=\frac{q}{B+q},\quad
 0{,}499664255431<\theta<0{,}499664255432.
$$

Die Spaltensummen sind eins. Damit gilt $D_{16}+D_{19}=C_{16}+C_{19}$. Genau $\theta C_{19}=qy$ ist der positive innere Beitrag von 16 nach 19. Der Rest $(1-\theta)C_{19}$ ergibt $D_{19}$. Werden beide Beträge vor 16 angeliefert und ist das Folgegesetz der Kette vorgegeben, so lässt sich die Aufteilung ohne weitere Randdaten vornehmen. Ihre Herleitung liefert keine Quelle für die Beträge. Eine Berechnung von $C_{19}$ aus dem gesuchten $y$ wäre zirkulär. Das Vorzeichen bezieht sich auf die mathematische Bilanz. Eine materielle Interpretation ist offen.

## Was ein einzelner Zustand mit affiner Auslese leisten kann

**Satz.** In jeder der sechs Familien gibt es auf keinem Teilintervall positiver Länge eine Identität

$$
 \alpha(D)R_{16}+\beta(D)R_{19}=P(D)
$$

mit reellen Polynomen und $(\alpha,\beta)$ nicht beide identisch null in einer der folgenden Klassen.

| Koeffizienten | Rechte Seite |
| --- | --- |
| $\alpha,\beta$ konstant | $\deg P\le32$ |
| $\deg\alpha,\deg\beta\le10$ | $\deg P\le12$ |

Die gleiche Aussage gilt für $(x,y)$ und $(C_{16},C_{19})$. Alle drei Paare gehen durch konstante invertierbare Matrizen ineinander über.

Hieraus folgt der Ausschluss einer gemeinsamen beliebigen Skalarfunktion $h$ in

$$
 R_i=b_i(D)+c_i(D)h(D).
$$

Bei konstanten $c_i$ sind alle Polynome $b_i$ bis Grad 32 ausgeschlossen. Bei $\deg c_i\le10$ gilt dies für $\deg b_i\le2$. Multipliziere die erste Zeile mit $c_{19}$ und die zweite mit $c_{16}$ und subtrahiere. Falls beide $c_i$ identisch verschwinden, widerspricht bereits eine einzelne Zeile dem Satz. Dasselbe Argument erfasst feste Flussverhältnisse. Zu den zulässigen additiven Termen der zweiten Klasse gehören affine Kombinationen von $d,J_0,J_1,J_2,P_{15}$ und der quadratischen Schalterreserve. Der Ausschluss setzt keine Stetigkeit von $h$ voraus. Er trifft keine Aussage über allgemeine nichtlineare Auslesefunktionen oder beliebig hohe Polynomgrade.

## Rationale Prüfung des Satzes

Der Prüfer bildet die 33 bzw. 35 Gleichungen $H$ direkt aus der Basis von I1.3. Für die Abweichungen $v$ gilt $T(v)=v-P_0 H(v)$ mit rationalem Vorfaktor $P_0$. Für die Betragsummen $a,b,c$ je Zeile mit null, einem oder zwei unbekannten Faktoren und mit deren Radien $r_j$ wird

$$
 a+b+c<0{,}801r_i,\qquad b+2c<r_i/2
$$

verifiziert. Wie in I1.3 gelten diese Schranken in der Algebra absolut summierbarer Potenzreihen. Die eindeutige Basislösung ist daher im Innern des Parameterintervalls analytisch. Eine polynomial gewichtete Identität auf einem Teilintervall würde nach dem Identitätssatz auch um $z=0$ gelten.

Betrachte nun nur die Koeffizienten bis einschliesslich Ordnung 34, also die Algebra modulo $z^{35}$ mit der Summe der Koeffizientenbeträge als Norm. Das Weglassen höherer Terme vergrössert diese Norm nicht. Die Projektion respektiert Summen und Produkte. Daher ist die Projektion der exakten Lösung der eindeutige Fixpunkt im selben Radienbereich. Das Programm erzeugt mit ganzzahliger Rechnung einen Näherungsvorschlag $p$ aus $H$, prüft seine Lage in der Kugel und berechnet das projizierte Residuum von $T$ exakt. Mit $e_i=2r_i\max_j\|T_j(p)-p_j\|_1/r_j$ gilt $\|v_i-p_i\|_1\le e_i$ im Quotienten. Für beide Gewichtsreihen liegt diese Schranke unter $10^{-307}$. Dies ist ausschliesslich ein Koeffizientenfehler bis Ordnung 34. Für eine Näherung der Funktionswerte müssten zusätzlich die Ordnungen ab 35 berücksichtigt werden.

1. Seien $X_k,Y_k$ die vorgeschlagenen Koeffizienten für $x,y$. Für den Betrag von $X_{33}Y_{34}-X_{34}Y_{33}$ bestätigt der Prüfer mehr als das $10^{53}$-Fache der Schranke
   $$(|X_{33}|+|X_{34}|)e_y+(|Y_{33}|+|Y_{34}|)e_x+2 e_x e_y.$$
   Die beiden exakten Koeffizientenzeilen sind linear unabhängig. Die rechte Seite vom Grad höchstens 32 verschwindet auf beiden Zeilen.
2. Betrachte die Koeffizienten der Ordnungen 13 bis 34 in den 22 Spalten $z^j x,z^j y$, $0\le j\le10$. In jeder Zeile kommt jeder Koeffizient von $x$ oder $y$ höchstens einmal vor. Die maximale Zeilensummennorm der Abweichung von der Vorschlagsmatrix $V$ beträgt daher höchstens $e_x+e_y$. Für eine rational berechnete Matrix $Y$ prüft das Programm $\|I-YV\|_\infty+\|Y\|_\infty(e_x+e_y)<10^{-30}$. Die exakte Matrix ist invertierbar. Ein Polynom vom Grad höchstens 12 verschwindet in allen diesen Zeilen.

Die Rechnung verwendet nur die Modell- und Arithmetikroutinen in `ref/old`. Keine gespeicherte Lösung oder Antworttafel ist Eingabe. Ausführen mit Python 3.12 und der Standardbibliothek.

~~~sh
python3 -IBS basisfall.py
~~~
