# Was ein endlicher Anbau am alten Rand ändern muss

## Voraussetzungen

Die alte Ordnung $X$ ist ein Ideal der grösseren endlichen Ordnung $X\sqcup Y$. Die Ordnung auf $X$ bleibt erhalten, $Y$ ist nicht leer und darf interne Relationen haben. Die Zeiten erfüllen $t_i<t_j$ für $i\prec j$. Unvergleichbare Orte dürfen gleiche Zeiten haben. Die Vergangenheiten der neuen Orte werden in der **gesamten** Ordnung gezählt. Mit $c_{iq}=\beta(|I(i,q)|)$ und $\beta=(1,-9,16,-8,0,\ldots)$ lautet der Zusatz zur dimensionslosen Feldwirkung

$$
I_+=-\frac12\sum_{q\in Y}w_q F_q,\qquad
F_q=19+\sum_{i\prec q}c_{iq}(t_q-t_i)^2.
$$

Die neuen $0<w_q<1$ und $t_q$ sind unabhängig frei variierbar. Es gibt keine weiteren neuen Lasten, keine Änderung der alten Koeffizienten und keine Neuskalierung. Differenziert wird bei fester Ordnung. Ein zusätzlicher geometrischer Summand kann den Wirkungswert verändern, trägt hier aber zu keiner dieser Ableitungen bei. Alle alten Felder, Rollen, Parameter und Gleichungen bleiben erhalten. Diese Bedingung ist nach der Variation zu prüfen.

Es sei $r_i=\partial I_+/\partial t_i$. Das ist die Reaktionsänderung $\Delta J_i$ für $i\in X$ und $J_i$ für $i\in Y$. Unter den alten Zeitgleichungen gilt $r_i=0$ für $i\in X\setminus H$. Die freigegebenen alten Randreaktionen liegen in $H\subseteq A\cup B$. Hier sind $A=\{0,1,2\}$ und $B=\{8,9,10,T\}$ mit dem **alten** Endort $T$. Die Steller an 3 und 7 sowie die Quellen $Z=\{15,17,20,22\}$ behalten ihre Vorgaben. Auch bei einer Quelle mit altem Gewicht null muss $r_i=0$ gelten. Der neue ausgehende Beitrag trägt das Gewicht des Ziels. Die alten Gewichtsableitungen ändern sich nicht.

## Zwei Bilanzen und ein Ausschluss

Schreibe $W_Y=\sum_{q\in Y}w_q$ zur Unterscheidung vom alten Stellerparameter $W$. Für jede Belegung und jedes $a\in\mathbb R$ gilt

$$
\sum_{i\in X\cup Y}r_i=0,\qquad
\sum_{i\in X\cup Y}(t_i-a)r_i
=19W_Y-\sum_{q\in Y} w_qF_q=19W_Y+2I_+ .
$$

Das Paar $(i,q)$ trägt $f_{iq}=w_qc_{iq}(t_q-t_i)$ an $i$ und $-f_{iq}$ an $q$ bei. Im Zeitmoment ergibt das $-w_qc_{iq}(t_q-t_i)^2$. Die Formeln gelten unabhängig von der Anzahl interner Paare. Sie folgen auch aus Verschiebungsinvarianz und der Homogenität des quadratischen Anteils. Die Zeitverschiebung oder Streckung wird hier als Identität des Zusatzes verwendet. Sie muss keine zulässige Änderung alter Randdaten sein.

Bei $F_q=J_q=0$ für alle neuen Orte bleiben genau die Bedingungen

$$
\sum_{h\in H}r_h=0,\qquad
\sum_{h\in H}(t_h-a)r_h=19W_Y>0 .
$$

**Folge.** Sind alle alten Reaktionen fest, ist jeder solche Anbau ausgeschlossen. Gleiches gilt, wenn nur ein Ort oder nur eine Zeit reagieren darf. Bei verschiedenen Zeiten setze $D=\max_H t_h-\min_H t_h$. Dann

$$
\sum_{h\in H}|r_h|\ge \frac{38W_Y}{D},\qquad
\max_{h\in H}|r_h|\ge \frac{19W_Y}{\min_a\sum_{h\in H}|t_h-a|}.
$$

Für die erste Schranke nehme man den Mittelpunkt der Extremzeiten, für die zweite einen Median. Bei nur zwei verschiedenen Randzeiten betragen die summierten Änderungen an der früheren und der späteren Zeit exakt $-19W_Y/D$ und $+19W_Y/D$. Allgemein ist der mit positiven Reaktionen gewichtete Zeitmittelwert grösser als der mit Beträgen negativer Reaktionen gebildete. Die Ordnung liefert keinen Vergleich zwischen $T$ und 10.

Für Näherungslösungen gilt $19W_Y\le\sum_{i\in X\cup Y}|t_i-a||r_i|+\sum_{q\in Y}w_q|F_q|$. Wird $a$ geeignet gewählt, ist dies ein notwendiger Test auch bei kleinen Residuen. Aus $I_+=0$ bei $F_q=0$ folgt keine verschwindende Randableitung. Das Zeitmoment ist eine algebraische Reaktionsbilanz. Eine physikalische Energie oder ein positiver Massenstrom wurde damit nicht bestimmt.

## Teilgruppen und Homogenität

Verbinde neue Orte ungerichtet, wenn sie durch einen nichtverschwindenden Koeffizienten miteinander verbunden sind oder beide am selben alten Ort ausserhalb von $H$ einen nichtverschwindenden Beitrag haben. Für jede Zusammenhangskomponente gelten die beiden Bilanzen separat, mit ihrem eigenen Anteil an den Randreaktionen. Denn jede vorgeschriebene Nullzeile enthält nur Beiträge aus einer Komponente. Damit muss jede Komponente mindestens zwei verschiedene reagierende Randzeiten erreichen. Gemeinsame freie Randreaktionen sind vor dem Vergleich mit einer globalen Last zu addieren.

Bei erlaubten Randreaktionen ohne Funktionsvorgabe bleiben alle Nullgleichungen unter $w_q\mapsto u w_q$ für $q\in Y$ und $0<u<1$ erhalten. Jede Lösung erzeugt so eine ganze Familie. Das $W_Y$ in den unteren Schranken ist wesentlich. Eine positive Untergrenze allein aus der Anzahl neuer Orte folgt daraus nicht.

## Prüfung vom Ende der Ordnung her

Setze $G_q=\sum_{i\prec q} c_{iq}(t_q-t_i)$. Die neuen Zeitgleichungen lauten

$$
w_q G_q=\sum_{z\in Y,\ q\prec z} w_z c_{qz}(t_z-t_q).
$$

Ein maximales $q$ braucht $G_q=0$. Schreibt man $F_q(y)=A_qy^2-2B_q y+C_q$ als Polynom seiner eigenen Zeit, gilt $G_q=A_qt_q-B_q$. Ist $A_q\ne0$, so sind $B_q^2=A_q C_q$ und $t_q=B_q/A_q$ notwendig. Bei $A_q=0$ müssen alle drei Koeffizienten verschwinden. In beiden Fällen bleibt die strikte Zeitordnung zu prüfen.

Hat $q$ mindestens einen Nachfolger und sind alle seine Nachfolger maximal, sind diese sämtlich direkte Nachfolger. Dann erzwingt dieselbe Gleichung **$G_q>0$**. Für einen endlichen Anbau mit mindestens einer internen Relation existiert immer ein solcher Ort. Man nimmt einen maximalen unter den nichtmaximalen neuen Orten.

## Schärferer Ausschluss beim Anschluss allein an die Anfangskette

Hier gelte zusätzlich $X\cap J^-(q)\subseteq A$ für jedes $q\in Y$. Setze $b=t_2=2+k/2^{21}$ mit $|k|\le32$. Insbesondere gilt $1<b<3$. Die Höhe eines neuen Ortes zählt nur neue Orte auf einer längsten dort endenden Kette.

**Höhe eins.** Leere Vergangenheit und $\{0\}$ ergeben positive $F_q$. Bei $\{0,1,2\}$ bleibt $19+16y^2-9(y-1)^2+(y-b)^2>0$ für $y>b$. Damit braucht jeder minimale neue Ort die Vergangenheit $\{0,1\}$ und die Zeit

$$x=(\sqrt{161}-1)/8,\qquad G_q=-\sqrt{161}<0.$$

**Höhe zwei.** Über 1 liegen in der Vergangenheit genau $m$ untereinander unvergleichbare Orte, darunter mindestens ein neuer minimaler Ort. Ihre Zeiten $u_i$ sind $x$ oder $b$. Für $y=t_q>\max_i u_i$ gilt

$$
F_q(y)=19+\beta(m+1)y^2+\beta(m)(y-1)^2+\sum_i(y-u_i)^2 .
$$

Bei $m=1$ ist $16y^2-9(y-1)^2>0$. Bei $m=2$ ist $19-8y^2+16(y-1)^2=8(y-2)^2+3>0$. Bei $m\ge4$ bleibt $19$ plus eine Quadratsumme. Nur $m=3$ ist möglich. Dann gilt $G_q=-8(y-1)+\sum_i(y-u_i)<-5(y-1)<0$.

Ein Anbau der Höhe eins scheitert am maximalen Ort. Bei Höhe zwei oder drei gibt es einen nichtmaximalen Ort mit ausschliesslich maximalen Nachfolgern, selbst höchstens von Höhe zwei. Dort müsste $G_q>0$ gelten. **Jeder mögliche Anbau allein an $A$ hätte daher Höhe mindestens vier, unabhängig von seiner Breite.**

**Beliebige Höhe.** Die einzigen Beiträge zu $r_0$ stammen von minimalen neuen Orten. Für Höhe zwei war $m=3$ nötig, also liegen schon vier innere Orte zwischen 0 und dem Ziel. Für jede grössere Höhe bleiben mindestens so viele erhalten. Mit $W_1$ als Gewichtssumme der minimalen neuen Orte folgt

$$
r_0=-9xW_1,\qquad
(b-1)r_2=19W_Y-9xW_1\ge (19-9x)W_Y>0.
$$

Insbesondere ist jeder endliche Anbau mit alten Vorgängern ausschliesslich aus $\{0,1\}$ ausgeschlossen, auch bei offenen Anfangsreaktionen. Dasselbe gilt für Anschluss allein an $A$ bei festem $J_2$. Die Bedingung an die alten **Vorgänger** ist wesentlich. Andere alte Orte können selbst dann weitere Koeffizienten erzeugen, wenn ihre Reaktionsänderung am Ende null ist.

## Form und Skala der reagierenden Randzeiten

Für eine fest gewählte endliche Anbauordnung und eine vorgegebene Form $u_h$ der Randzeiten $t_h=a+\lambda u_h$ für $h\in H$ sind höchstens endlich viele Skalen $\lambda$ möglich. Die übrigen alten Zeiten dürfen in diesem notwendigen Test sogar mitlaufen, sofern $r_i=0$ dort gilt.

Ein algebraischer Beweis benutzt nur die polynomialen Bedingungen $F_q=0$ für $q\in Y$, $r_i=0$ ausserhalb $H$ und $vW_Y=1$ mit einer zusätzlichen Variablen $v$. Setze $K=\mathbb Q(u_h:h\in H)$. Wäre das von diesen Gleichungen erzeugte Ideal über dem rationalen Funktionenkörper $K(\lambda)$ echt, so ergäbe der Quotient nach einem darüberliegenden maximalen Ideal einen Lösungskörper. Die Ableitung $D\lambda=1$ mit $D|_K=0$ lässt sich auf diesen Körper fortsetzen. Dazu setzt man die Ableitung auf einer Transzendenzbasis gleich null und differenziert die Minimalpolynome der übrigen Elemente. In Charakteristik null sind sie separabel.

Im Lösungskörper gilt $I_+=0$. Die Kettenregel liefert unter Verwendung der beiden Bilanzen

$$
0=DI_+=\sum_{h\in H}r_h(Da+u_h)=\sum_{h\in H}r_hu_h,\qquad
\lambda\sum_{h\in H}r_hu_h=19W_Y\ne0 .
$$

Das ist ein Widerspruch. Also enthält das Ideal über $K(\lambda)$ die Eins. Nach Beseitigung der Nenner erhält man ein von null verschiedenes Polynom aus $K[\lambda]$, das auf jeder reellen Lösung verschwindet. Dieser Beweis setzt keine glatte Lösungsfamilie voraus.

Beim Anschluss allein an $A$ lässt sich ebenso $b=t_2$ selbst als Parameter verwenden. Die vorige Schranke erzwingt $r_2>0$. Nimmt man die Gleichung $v r_2=1$ hinzu, führt $Db=1$ bei festen $t_0=0$, $t_1=1$ zu $0=DI_+=r_2$. Pro fester Anbauordnung gibt es also nur endlich viele mögliche $b$. Über alle endlichen Ordnungen sind es höchstens abzählbar viele algebraische Zahlen. Das entscheidet keinen der vorgegebenen rationalen Werte für $b$ im tiefen Fall. Ebenso ist eine Änderung der gesamten Zeitskala keine Freiheit der alten S1-Kalibrierung.

## Gegenprobe für allgemeine Randdaten

Betrachte eine eigene alte Ordnung mit einem Ort bei 0, der unter genau einem von zehn untereinander unvergleichbaren alten Orten bei $d=\sqrt{19/90}$ liegt. Alle alten Zeiten sind Randdaten. Ein freier neuer Ort über allen elf hat

$$
F(y)=19-9y^2+10(y-d)^2=(y-10d)^2 .
$$

Bei $y=10d$ und beliebigem $0<w<1$ sind die beiden neuen Ableitungen null. Die alte Reaktion bei 0 ändert sich um $-90dw$, jede der zehn anderen um $9dw$. Die Normschranke ist mit Gleichheit erfüllt. Das Beispiel zeigt, dass die Bilanzen sich bei reagierenden Rändern tatsächlich realisieren lassen. Es ist keine Erweiterung von N25 oder N26.

## Reichweite

Ohne zusätzliche Bedingungen an die alten Vorgänger entscheiden die Bilanzen alle Fälle mit festen alten Reaktionen. Bei mehreren reagierenden alten Zeiten liefern sie notwendige Bedingungen. Für beliebig tiefe Anbauten mit freien Randreaktionen in N25 und N26 bleibt die Existenzfrage allgemein offen.
