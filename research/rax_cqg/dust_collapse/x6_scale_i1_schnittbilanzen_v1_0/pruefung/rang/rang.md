# I1.13 · Welche Fehler entgehen den beiden Budgets?

**Ergebnis.** Die beiden Endsummen $Q,K$ lassen bei festen Uhren genau fünf unabhängige Richtungen von Reaktionsfehlern auf den sieben Orten in $U$ unentdeckt. Um alle sieben Zeilen allein durch feste lineare Endsummen zu prüfen, braucht man sieben unabhängige Summen. Selbst alle sieben Ortskonten zusammen übersehen bestimmte Fehler ausserhalb von $U$.

Die Probe fragt, was ein Prüfer an einem möglicherweise fehlerhaften Feldsatz erkennen kann. Ausgangspunkt ist eine zulässige stationäre Lösung der offenen Variante A. Wir ändern einzelne freie Gewichte und lassen sämtliche Zeiten, die Ordnung, die Kopplungen und die Eingaben unverändert. Alle Zeitgleichungen $F_j=0$ bleiben erfüllt, denn sie enthalten keine Gewichte. Die gestörten Felder verletzen gezielt Reaktionsgleichungen. Der [Schnittsatz für vollständig stationäre Lösungen](../ref/Schnitt.md) bleibt gültig.

## Sieben unabhängige Störungen

Es gilt $f_{ij}=c_{ij}w_j(t_j-t_i)$. Ein Ortskonto misst den noch offenen Betrag $J_i^{\rm soll}-J_i$. Wir betrachten die Fehler mit dem umgekehrten Vorzeichen $b_i=\delta J_i$. Ordne Zeilen und Zielgewichte wie folgt.

$$
 U=(0,1,2,15,3,16,19),\qquad V=(4,18,11,23,13,8,9).
$$

Bei 8 und 9 wird die gespeicherte Produktkoordinate $X_j=w_jt_j$ stets so mitgeändert, dass die Uhr $t_j$ fest bleibt. Alle Ziele in $V$ liegen ausserhalb des Ideals $U$. Kein eingehender Beitrag in $U$ ändert sich. Die Antwort ist daher exakt linear, auch für endliche Änderungen.

$$
 b_i=\sum_{j\in V}c_{ij}(t_j-t_i)\,\delta w_j.
$$

In beiden Stämmen N25 und N26 ergibt das Auszählen aller Zwischenereignisse mit den sechs festen Korrekturen für $\epsilon=10^{-11}$ die Kopplungstabelle

$$
 (c_{ij})_{U,V}=
 \begin{pmatrix}
 -8&0&0&0&0&0&0\\
 16&-8&0&0&0&0&0\\
 -9&16&-8&0&0&0&0\\
 0&-9&0&-8&0&0&0\\
 1&0&16&-8&-8&0&0\\
 0&1-\epsilon&0&16&0&-8&0\\
 0&0&0&-9&0&-9&16
 \end{pmatrix}.
$$

Die Tabelle bleibt erhalten, wenn ausschliesslich die anschliessenden maximalen Enden variieren. Der [Prüfer](rang.py) vergleicht die aus der Referenzordnung berechneten Einträge mit einem zweiten Aufbau aus den tatsächlichen Vorgängermengen des I1.6-Vorwärtslaufs.

Jedes Diagonalpaar ist strikt geordnet. Deshalb hat die Antwortmatrix die Determinante

$$
 (-8)^6\,16\prod_{k=1}^7(t_{V_k}-t_{U_k})>0 .
$$

Jeder hinreichend kleine Fehlervektor $b$ lässt sich somit durch erlaubte Gewichtsänderungen darstellen. Hier genügen die offenen Grenzen $0<w_j<1$ für die gewählten Zielgewichte. Mitveränderte Reaktionen ausserhalb von $U$ sind zugelassen.

## Was die Projektion verliert

Am fertigen Schnitt sind die Änderungen der beiden Budgets

$$
 (\delta Q,\delta K)=\left(\sum_{i\in U} b_i,\ \sum_{i\in U}g(t_i)b_i\right).
$$

Die beiden Zeilen haben Rang zwei. Die Zeiten $t_0,t_1,t_2$ sind verschieden, und das normierte quadratische Polynom $g$ kann an drei verschiedenen Stellen nicht denselben Wert annehmen. Damit hat der Kern im Raum der sieben Reaktionsfehler Dimension $7-2=5$. Das gilt auch für die zugehörigen beiden projizierten Restsummen, da sich die Sollwerte und alle Innenfelder von $U$ in diesem Versuch nicht ändern.

Jede Familie von weniger als sieben festen linearen Endprüfungen dieser sieben Reaktionsfehler hat einen nichttrivialen Kern. Die Invertierbarkeit der Antwortmatrix macht kleine Fehler aus diesem Kern tatsächlich erreichbar. Sieben einzelne Zeilenprüfungen genügen. Die Untergrenze betrifft weder nichtlineare Prüfungen wie eine Summe der Fehlerquadrate noch ein vollständiges zeitliches Protokoll. Sie betrifft auch nicht die Zahl der Signale zur Vorhersage bereits stationärer Felder.

**Vier Störrichtungen, die sogar jedes quadratische Moment überstehen.** Wähle nacheinander $x=15,3,16,19$ und $D_x=\{0,1,2,x\}$. Setze

$$
 b_i^{(x)}=\frac{1}{\prod_{j\in D_x\setminus\{i\}}(t_i-t_j)}
 \quad(i\in D_x),\qquad b_i^{(x)}=0\quad(i\notin D_x).
$$

Die vier Zeiten jeder Gruppe sind strikt geordnet. Aus dem kubischen Leitkoeffizienten der Lagrange-Interpolation von $1,t,t^2$ folgt für jeden dieser Leser $p$ die Identität $\sum_i p(t_i)b_i^{(x)}=0$. Jede Richtung hat ihren eigenen vierten Ort mit nicht verschwindendem Eintrag. Sie sind daher unabhängig. Das sind vier der fünf Richtungen für das feste Paar $1,g$. Wer zusätzlich das lineare Zeitmoment prüft, hat drei unabhängige Zeilen und übersieht noch genau diese vier Richtungen samt ihren Linearkombinationen.

## Härtetest mit Gewicht 12

Ein noch stärkerer Test lässt jeden einzelnen bei $U$ sichtbaren Beitrag unverändert. Die einzigen von null verschiedenen Einträge der Spalte 12 sind

$$
 c_{4,12}=-9,\quad c_{5,12}=-9,\quad c_{6,12}=1,\quad c_{11,12}=1.
$$

Kein Ausgangsort dieser vier Beiträge liegt in $U$. Erhöhe allein $w_{12}$ um $\eta=(1-w_{12})/2$. Das Gewicht bleibt strikt zwischen null und eins. Jede Relation mit mindestens einem Ort in $U$ trägt exakt denselben Fluss wie zuvor. Für jede zulässige Geburtsreihenfolge der gleichen Ordnung bleiben damit alle sieben Kontoverläufe ab der jeweiligen Geburt unverändert, sofern alte Felder und Kopplungen fest bleiben. Trotzdem ist

$$
 \delta J_6=\eta(t_{12}-t_6)>0 .
$$

Die Sollreaktion bei 6 bleibt null. Damit genügt auch die lückenlose Kontrolle des festen Schnitts allein nicht für die vollständige Stationarität.

## Rechenprobe

Im Hauptordner mit Python 3.12 ausführen.

~~~sh
python3 -IBS rang/rang.py
~~~

Die Strukturbeweise verwenden nur die Ordnung, die Kopplungen, die strikten Zeit- und Gewichtsgrenzen und den Grad von $g$. Für die zusätzlichen Zahlenproben nutzt der Prüfer die rationalen I1.6-Vorwärtsfelder bei $D=1941,a=0,W=2049$ in den drei Modi beider Stämme. Diese endlichen Näherungen dienen als Ausgangspunkt für exakte **Differenztests**. Für jede der vier Richtungen wird das Dreieckssystem gelöst und die Gewichtsänderung verkleinert, bis mindestens die halbe ursprüngliche Reserve zu jeder Gewichtsgrenze bleibt. Aus allen Flüssen vor und nach dem Eingriff werden die drei Momente neu gebildet. Der Härtetest vergleicht alle einzelnen bei $U$ anliegenden Flüsse und die Reaktionsänderung bei 6. Alle 24 Momentproben und sechs Eingriffe bei 12 verwenden ausschliesslich Bruchrechnung.
