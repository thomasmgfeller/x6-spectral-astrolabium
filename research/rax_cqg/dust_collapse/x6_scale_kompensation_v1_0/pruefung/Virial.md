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

## Lokaler Anbau über Leser 18

In N25 und N26 gilt für die abgeschlossene alte Vergangenheit

$$
S=J^-[18]=\{0,1,2,15,16,17,20,18\}.
$$

Unter den alten Randorten liegen nur $0,1,2$ in $S$. Für **jeden** neuen Ort $q$ sei der alte Teil seiner Vergangenheit genau $S$. Dann liegen zwischen $0$ und $q$ bereits sieben alte Orte, zwischen $1$ und $q$ vier, nämlich $2,15,16,18$. In beiden Fällen verschwindet der Koeffizient. Neue Zwischenorte können diese Zahlen nur erhöhen. Bei $2$ liegen die drei alten Orte $15,16,18$ dazwischen. Damit bleibt unter den alten Randreaktionen höchstens $r_2$ wirksam.

Die Summenbilanz fordert $r_2=0$, das Zeitmoment bei $a=t_2$ fordert $0=19W_Y$. **Ein solcher nichtleerer Anbau beliebiger endlicher Höhe und Breite ist ausgeschlossen, selbst bei offenen alten Randreaktionen.** Interne negative Beiträge oder Kompensation zwischen verschiedenen neuen Orten ändern die beiden Bilanzen nicht.

In diesem Spezialfall genügen die alten inneren und die neuen Zeitgleichungen gemeinsam. Für jeden minimalen neuen Ort $q$ gilt $c_{2q}=-8$, für jeden nichtminimalen neuen Ort $c_{2q}=0$, weil zusätzlich ein neuer Vorgänger zwischen $2$ und $q$ liegt. Daher

$$
r_2=-8\sum_{q\in\min Y}w_q(t_q-t_2)<0.
$$

Dies widerspricht der Summenbilanz, sobald alle neuen Zeitgleichungen gelten, auch ohne $F_q=0$. Für diesen stärkeren Test müssen die neuen Zeiten frei und die Gewichte positiv sein, die Gewichte selbst brauchen keine freie Variation.

Die erste Aussage mit dem Zeitmoment gilt allgemeiner, wenn jeder neue Ort über 18 liegt und kein neuer Ort einen alten Randort aus $B$ in seiner Vergangenheit hat. Durch weitere alte innere Vorgänger können $c_{0q}$ und $c_{1q}$ nicht wieder aktiv werden. Die schärfere Formel für $r_2$ setzt die zuvor festgelegte Vergangenheit voraus. Allein die Existenz eines neuen Nachfolgers von 18 in einem sonst unbeschränkten Anbau reicht für diesen Schluss nicht.

## Grenzen

Die Bilanzen gelten für den in Abschnitt 02 von #580 gewählten S1-Zusatz mit unabhängigen Variationen. Eine neue vorgegebene Randzeit, eine äussere Last, ein weiterer Steller, ein geändertes altes Feld oder ein feldabhängiger Koeffizient kann zusätzliche Beiträge erzeugen. Bei mehreren tatsächlich wirksamen alten Randzeiten bleiben die Bilanzen notwendige Tests. Aus ihnen allein folgt für diesen Fall kein allgemeiner Ausschluss.
