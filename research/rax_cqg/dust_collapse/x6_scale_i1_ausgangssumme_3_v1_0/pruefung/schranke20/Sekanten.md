# I1.20 · Was bei fest vorgegebenen Hilfsuhren unmöglich wird

## Aussage

Wir verwenden die [Drei-Enden-Architektur aus I1.19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/lokal19/Nachweis.md). Die Hauptuhr $T$ gehört zum Ende mit den gemeinsamen Kindern ab 23 als direkten Eltern. Die Hilfsuhren $U,V$ gehören zu den Elternpaaren $(2,17)$ und $(2,20)$. Ihre Gewichte sind $H/2,H/4,H/4$ mit $H=2^{-20}$. Die folgenden zwei Angaben trennen die gemeinsame Lage vom Versatz.

$$
M=(U+V)/2,\qquad \delta=(V-U)/2.
$$

Je zwei stationäre Lösungen auf den vorgegebenen Zeitästen haben denselben Modus L, B oder U, dieselben $s,D,W$ und dieselbe mittlere Hilfsuhr $M$. Der Wert von $M$ ist beliebig. Die Sollreaktionen $j_0,j_1,j_2$ bleiben gleich. Der Quellenanteil $a$ darf zwischen $-1{,}5\cdot10^{-9}$ und $1{,}5\cdot10^{-9}$ variieren. Die Gewichte im Stamm liegen im Intervall $[0,1]$ mit den unveränderten festen Gewichten. Es gelten die D-Bereiche von I1.19, $|W-2049|\le0{,}01$, $S=2^{21}$ und $Z=S(t_3-19/6)\in[-32,34]$. Die Differenz zweite minus erste Lösung heisst $\Delta$.

**Ausschluss.** Sind beide Hilfsuhren vorab festgelegt und ist nur $T\le250$ gefordert, so können zwei verschiedene Werte von $a$ keine gemeinsame Uhr $t_3$ haben. Das gilt sogar ohne zusätzliche obere Grenzen für die beiden Hilfsuhren. Aus der [Reaktion bei 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/grenze19/Schranken.md) folgt

$$
A_3=Z-(W-2048)+t_3+(9-t_2)/8,\qquad \Delta A_3=(S+1)\Delta t_3.
$$

Eine einzige Vorschrift $A_3(s,j_2)$ kann daher keine stationäre Fortsetzung für zwei verschiedene Quellenanteile derselben übrigen Präparation garantieren. Das gilt auch für vorab mit $s,D$ gewählte Hilfsuhren, solange deren Werte im Vergleich unverändert sind. Der Schluss erfordert weder Eindeutigkeit des vollen Systems noch einen stetigen Lösungsweg.

**Quantitative Grenzen bei $T,U,V\le17$.** Für jedes zulässige Lösungspaar mit nichtverschwindendem Nenner gelten folgende strikte Schranken.

| Zusätzlich fest | Quotient | Untergrenze | Obergrenze |
|---|---|---:|---:|
| $\delta$, also $U,V$ | $\Delta t_3/\Delta a$ | 0,00136 | 0,00185 |
| $\delta$, also $U,V$ | $\Delta A_3/\Delta a$ | 2 860 | 3 864 |
| $Z$, also $t_3$ | $\Delta\delta/\Delta a$ | −1,17 · 10⁻⁷ | −1,08 · 10⁻⁷ |
| $a$ | $\Delta t_3/\Delta\delta$ | 12 500 | 15 900 |

Falls beide Endwerte von $a$ bei festen Hilfsuhren fortsetzbar sind, liegen die Uhren bei 3 somit mehr als $4{,}08\cdot10^{-12}$ auseinander. Jede gemeinsame Prognose verfehlt mindestens einen der beiden Werte um mehr als $2{,}04\cdot10^{-12}$. Soll stattdessen $t_3$ fest bleiben, muss $\delta$ mit wachsendem $a$ um mehr als $3{,}24\cdot10^{-16}$ abnehmen. Dies sind notwendige Bedingungen. Ein gemeinsames Wertepaar für die Hilfsuhren wird nicht vorausgesetzt, wenn nur die mittlere Hilfsuhr festgehalten ist.

## 1. Sekanten der Zeitäste

Alle Zeitgleichungen $F_j=19+\sum_i c_{ij}(t_j-t_i)^2=0$ auf den gewählten Ästen liefern nacheinander die Stammuhren ausser 7 bis 10 aus $a,Z$ und den festen Angaben. Für einen Parameter $x\in\{a,Z\}$ gilt

$$
\partial_x t_j=\frac{\sum_i c_{ij}(t_j-t_i)\partial_x t_i}{\sum_i c_{ij}(t_j-t_i)}.
$$

[Die Zeitrechnung aus I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/monoton.py) schliesst die Uhren und die Ableitungen nach Z ein und prüft das Vorzeichen des Nenners. Für $a$ werden die Quellenableitungen $p'_{15},p'_{17},p'_{20},p'_{22}=(0,1/2,1/2,-1)$ durch $K=2S$ geteilt und über die gleiche Rekursion fortgesetzt. Entlang der Strecke in der $(a,Z)$-Ebene zwischen beiden Eingaben liegen die gemittelten Ableitungen $y_i^a,y_i^Z$ in den berechneten Intervallen. Damit ist exakt

$$
\Delta t_i=y_i^a\Delta a+y_i^Z\Delta Z.
$$

Nur die Zeitäste werden entlang dieser Strecke ausgewertet. Die Gewichte und Enduhren müssen zwischen den beiden Lösungen keine stationäre Familie bilden.

Für $j=8,9,10$ sei $X_j=w_j t_j$. Zum Einschluss von $t_7$ bestimmen wir zuerst aus $J_{15}=0$ eine Schranke. Der Koeffizient der unbekannten Uhr ist $-8w_7\ne0$. Anschliessend ergeben $J_{11},J_{12},J_{14}$ nacheinander $X_8,X_9,X_{10}$ mit jeweiligem Diagonalkoeffizienten −8. In $t_7=7+J_7/S$ eingesetzt ergeben drei Durchgänge $6{,}9995<t_7<7{,}0005$. Zusätzlich schliessen wir die Gewichte der gemeinsamen Kinder und danach das Gewicht 21 direkt aus $w_i=\sum_{j\succ i}c_{ij}w_j(t_j-t_i)/G_i$ ein, wobei $G_i=\sum_{k\prec i}c_{ki}(t_i-t_k)$. Diese Zeilen benötigen allein eine Schranke für die Hauptuhr.

## 2. Differenz der Reaktionsgleichungen

Ein Hochzeichen 0 bezeichnet die erste, 1 die zweite Lösung. Für einen inneren Fluss $f_{ij}=c_{ij}w_j(t_j-t_i)$ gilt

$$
\Delta f_{ij}=c_{ij}[(t_j^1-t_i^1)\Delta w_j+w_j^0(\Delta t_j-\Delta t_i)].
$$

An den offenen Ausgängen 8 bis 10 verwenden wir $\Delta f_{ij}=c_{ij}(\Delta X_j-t_i^1\Delta w_j-w_j^0\Delta t_i)$. Ein Fluss zählt positiv an der Quelle und negativ am Ziel, soweit dort Reaktionszeilen vorliegen. Für die Hilfsuhren gilt $\Delta U=-\Delta\delta$ und $\Delta V=\Delta\delta$. An den Ursprüngen ausser 17 und 20 haben die beiden Endspalten identische Kopplungen, ihre Verschiebungen heben sich auf. In der rechten Seite der Zeile 17 bleibt $+(H/4)\Delta\delta$.

Die nahezu gleichen Zeilen 17 und 20 werden durch 17 und die normierte Differenz ersetzt. Mit $d=D/10^6$, $\epsilon=10^{-11}$, $t_{20}-t_{17}=\epsilon d/K$ und $p_{20}-p_{17}=\epsilon d$ ist die Differenz der beiden Reaktionsreste geteilt durch $\epsilon$ gleich

$$
(t_{18}-t_{17})w_{18}-\frac{d}{K}\sum_j c_{20,j}w_j-d+\frac{H}{2\epsilon}\delta.
$$

Hier ist das Hilfsende mit Uhr $V$ in der Summe enthalten. Die Gleichung folgt aus der Kopplungsdifferenz $c_{20,18}-c_{17,18}=\epsilon$ und den zwei unterschiedlichen Hilfsanschlüssen. Nach Differenzbildung zwischen den Lösungen steht rechts $w_{18}^0(\Delta t_{17}-\Delta t_{18})-H\Delta\delta/(2\epsilon)$.

Wir behalten zunächst alle vorgeschriebenen Reaktionen ausser 7. Die unbekannten Differenzen der freien Stammgewichte, der drei Produkte $X_j$, von $t_7$ und $T$ bilden den Vektor $u$. Es entsteht je nach Zweig ein quadratisches lineares System mit 20 oder 21 Zeilen,

$$
B u=b_a\Delta a+b_Z\Delta Z+b_\delta\Delta\delta .
$$

Die Quellenvorgaben liefern $p'_i\Delta a$, die Reaktion bei 3 liefert $\Delta Z$. Alle sonstigen in der vorigen Rechnung bereits bestimmten Uhrendifferenzen gehen mit umgekehrtem Vorzeichen auf die rechte Seite. Die Einträge werden über alle zulässigen Felder beider Lösungen eingeschlossen.

## 3. Rationale Invertierbarkeit und letzte Zeile

Für jede der drei rechten Seiten erzeugt der Rechner einen Mittelpunkt $x$ und eine rationale Näherungsinverse $P$ zur Intervallmitte von $B$. Für die komponentenweisen Betragsgrenzen $C\ge |I-PB|$ und $y\ge |P(b-Bx)|$ prüft er mit rationalen Zahlen einen strikt positiven Vektor $r$ mit $y+Cr<r$. Dann gilt $Cr<r$, also kontrahiert die Abbildung $v\mapsto v+P(b-Bv)$ in der gewichteten Maximumsnorm und bildet die Box um $x$ in sich ab. Insbesondere sind $PB$ und damit $B$ und $P$ invertierbar. Der Fixpunkt liegt in der Box und löst $Bv=b$. Der Prüfweg umfasst jede zulässige tatsächliche Matrix samt rechter Seite.

Einsetzen der drei Spalten in die ausgeschlossene Reaktionsdifferenz

$$
0=\sum_{j=8}^{10}c_{7j}(\Delta X_j-t_7^1\Delta w_j-w_j^0\Delta t_7)
 -w_7\sum_{i\prec7}c_{i7}(\Delta t_7-\Delta t_i)-S\Delta t_7
$$

ergibt $0=C_a\Delta a+C_Z\Delta Z+C_\delta\Delta\delta$. Bei $T\le250$ auf dem gesamten ursprünglichen Z-Bereich bestätigt die Rechnung $C_a<-34\cdot10^6$ und $|C_Z|<66\,000$. Damit ist $\Delta a\ne0$ bei $\Delta Z=\Delta\delta=0$ unmöglich.

Für die quantitativen Grenzen bei drei beschränkten Uhren wird die [Schranke aus I1.19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/grenze19/Schranken.md) verwendet. Schon $T,U,V\le250$ impliziert $-3{,}1<Z<-2{,}75$ in beiden Zweigen. Die Intervallrechnung über diese grössere Z-Box liefert

| Höchstwert aller drei Uhren | $C_a$ | $C_Z$ | $C_\delta$ |
|---|---:|---:|---:|
| 17 | (−70 bis −66) · 10⁶ | (17 700 bis 23 200) | (−609 bis −589) · 10¹² |
| 250 | (−87 bis −35) · 10⁶ | (17 700 bis 23 200) | (−609 bis −589) · 10¹² |

Der Prüfer verwendet bei der Division die ungerundeten Einschliessungen pro Zweig. Für feste Hilfsuhren ist der Quotient $-C_a/(SC_Z)$, für eine feste Anfangsuhr $-C_a/C_\delta$, für einen festen Quellenanteil $-C_\delta/(SC_Z)$. Für $T,U,V\le250$ bleibt insbesondere $0{,}0007<\Delta t_3/\Delta a<0{,}0024$ bei festen Hilfsuhren.

Nachrechnung im entpackten Hauptverzeichnis mit `python3 -IBS schranke20/sekante.py`. Die Abhängigkeiten aus I1.19 müssen unter `ref/` liegen. Die Untersuchung gilt für die geprüften Anschlüsse. Eine Änderung der gemeinsamen Lage $M$ zwischen den Lösungen, eine andere Endarchitektur oder eine zusätzliche Abhängigkeit der Anfangsreaktionen von $a$ ist nicht Gegenstand dieses Ausschlusses.
