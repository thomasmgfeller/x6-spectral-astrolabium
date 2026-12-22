# Was die Gleichungen bis 16 und 19 festlegen

**Satz.** Um jede zulässige stationäre Lösung der unten genannten Klasse lassen die Gleichungen im kausalen Vorbereich von 19 eine offene Umgebung des Paars $(x,y)=(w_{16},w_{19})$ zu, sobald die Flüsse über den Schnitt unbekannt sind. Das gilt sogar unter Beibehaltung aller vorgeschriebenen $F$ im gesamten Modell. Bezieht man die Reaktionsgleichungen bei 3, 17, 20 und 22 mit ein, bleibt bei zusätzlich festgehaltener Zeit $t_3$ ein Geradenstück. Unter der eigentlichen Bedingung bei 3 mit festem $W$ bleibt wieder eine offene Umgebung. Setzt man dagegen sämtliche Flüsse über den Schnitt auf null, scheitert bereits die Bilanz bei 16.

Die unterschiedlichen Paare lösen jeweils das **Teilsystem**. Die vollständige stationäre Aufgabe kann ein einziges Paar auswählen. Der Satz trennt die Information der Teilsysteme von jener der übrigen Gleichungen. Eine zusätzliche dynamische Regel könnte unter den lokal möglichen Paaren auswählen. Ihre Existenz oder ihre physikalische Herleitung lässt sich aus dem Rang allein nicht entscheiden.

## 1. Modell und Reichweite

Es gelten die offene Variante A und die Kopplungen aus [I1.3, § 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3e5ecd08595b8366520793f311a0ab09fc94ca33/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md). Für $i\prec j$ verwenden wir

$$
f_{ij}=c_{ij}w_j(t_j-t_i),\qquad
G_j=\sum_{i\prec j} c_{ij}(t_j-t_i),\qquad
J_i=\sum_{i\prec j}f_{ij}-w_iG_i,\qquad
F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2 .
$$

Alle Rechnungen gelten für N25 und N26, Reihe H, $S=2^{21}$, $K=2S$, $k=32$, $\epsilon=10^{-11}$, $w_T=2^{-20}$. Die Zeiten $t_0,t_1,t_2$ sind $0,1,b=2+32/S$. Die Gewichte bei 0 bis 3 sind $1/8$. Die vier Nullgewichte bei $15,17,20,22$ und das positive feste Gewicht bei 7 bleiben unverändert. Der Quellenvektor in dieser Reihenfolge ist

$$
p=(0,h-\epsilon d/2,h+\epsilon d/2,-2h),\qquad
t_i=\tau_i+p_i/K,\qquad J_i=p_i
\quad (i\in\{15,17,20,22\}).
$$

Die Summe der vier Impulse verschwindet. Für den ursprünglichen Versuch ist $h=0$. Die Rechnungen schliessen $|h|\le 10^{-8}$, $0{,}0019\le d\le0{,}0021$, $2048\le W\le2050$ und $-1{,}51\le J_0\le-0{,}187$ ein. Diese erweiterten Bereiche dienen ausschliesslich den bedingten Abschätzungen. Es wird keine Existenz auf dem ganzen Quader behauptet. Alle Vorgaben einschliesslich der drei Anfangsreaktionen, der Quellen, des Zweiges und von $W$ bleiben beim Vergleich der Gewichtspaare gleich.

Der Ausgangspunkt ist jeweils eine zulässige vollständige Lösung. Daher gelten die Wurzelwahl aus [I1.3, §§ 2.2 und 2.3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3e5ecd08595b8366520793f311a0ab09fc94ca33/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md) und $|J_3|<32$ aus § 2.4. Aus $J_3=S(t_3-19/6)-(W-2048)$ folgt für $z=t_3$ die offene Schranke

$$
19/6-32/S < z < 19/6+34/S.
$$

Die Intervallrechnung in `schnitt.py` schliesst sämtliche benötigten einfachen Wurzeln erneut ein und prüft $G_j\ne0$ für alle vorgeschriebenen $F_j$. Die betreffenden Zeiten hängen daher glatt von $z$ ab, soweit es in ihrer Vergangenheit liegt. Insbesondere sind $t_{16},t_{18},t_{19},t_{21}$ auf den gewählten Ästen unabhängig von $z$. Die Alternativpaare bleiben in einer kleinen Umgebung der vollständigen Lösung. Dort bleiben alle strikten Ungleichungen erhalten.

## 2. Drei Schnitte bei festgehaltenen Zeiten

Ein Schnitt wird hier durch ein Ordnungsideal $I$ gegeben. Mit jedem Ereignis liegen all seine Vorgänger in $I$. Wir behalten die vollständigen $J_i$ für $i\in I$ einschliesslich der nach aussen führenden Terme bei. Die Reaktionsgleichungen ausserhalb von $I$ werden für diesen Test weggelassen. Die äusseren Gewichte sind gemeinsame Variablen aller verbleibenden Gleichungen. Wir vergeben keine unabhängigen Ersatzwerte für einzelne Kanten.

| Ideal | Reihenfolge der Zeilen | Verwendete äussere Gewichte | Rang |
| --- | --- | --- | --- |
| $I_{16}$ | 0, 1, 15, 2, 16 | 4, 18, 21, 11, 8 | 5 |
| $I_{19}$ | wie oben, dazu 19 | dazu 9 | 6 |
| $I_{19}\cup\{3\}$ | wie oben, dazu 3 | dazu 13 | 7 |

Für eine äussere Spalte $j$ in Zeile $i$ ist der Eintrag $c_{ij}(t_j-t_i)$. Die drei Untermatrizen sind untere Dreiecksmatrizen. Die Diagonale der grössten ist

$$
-8t_4,\quad -8(t_{18}-t_1),\quad
16(t_{21}-t_{15}),\quad -8(t_{11}-t_2),\quad
-8(t_8-t_{16}),\quad 16(t_9-t_{19}),\quad -8(t_{13}-t_3).
$$

Jede Differenz auf einer dieser Relationen ist strikt positiv. Daher ist die Matrix $B_I$ des jeweiligen Schnitts invertierbar. Schreibe $A_I$ für die beiden Spalten der Gewichte bei 16 und 19. Da bei festen Zeiten jede Reaktion linear in den Gewichten ist, kompensiert

$$
\Delta w_{\rm aussen}=-B_I^{-1}A_I
\begin{pmatrix}\Delta x\\\Delta y\end{pmatrix}
$$

die Änderung der beiden Gewichte exakt. Alle Zeiten und damit alle $F$ bleiben unverändert. Die verwendeten Gewichte liegen an der vollständigen Lösung strikt zwischen null und eins. Hinreichend kleine Änderungen in jeder Richtung sind folglich möglich. Im Ideal $I_{16}$ ist nur $x$ das am Schnitt bereits erreichte Ziel, $y$ liegt noch ausserhalb.

## 3. Die zusätzliche Information der Quellen

Erweitere das dritte Ideal um 17, 20 und 22. Es umfasst nun zehn Ereignisse. Bei festem $z$ und unveränderten inneren Zeiten lassen sich neun Reaktionszeilen ohne $J_{16}$ nacheinander lösen.

| Zeilen | Variablen | Diagonaleintrag oder Blockdeterminante |
| --- | --- | --- |
| 0 | $w_4$ | $-8t_4$ |
| 1 | $u=w_{18}$ | $-8(t_{18}-1)$ |
| 15 | $w_{21}$ | $16(t_{21}-t_{15})$ |
| 17, 20 | $w_8,Z_8=w_8t_8$ | $64(t_{20}-t_{17})$ |
| 19, 22 | $w_9,w_{10}$ | $-128(t_{10}-t_9)(t_{22}-t_{19})$ |
| 2 | $w_{11}$ | $-8(t_{11}-t_2)$ |
| 3 | $w_{13}$ | $-8(t_{13}-t_3)$ |

Alle späteren Spalten haben in den früheren Zeilen Eintrag null. Es gilt $t_{20}-t_{17}=\epsilon d/K>0$ und die Intervallrechnung bestätigt $t_{22}>t_{19}$. Die anderen benötigten Zeitdifferenzen sind durch die Ordnung positiv. Keiner dieser Blöcke ist singulär. Das erste Zweierpaar kann sehr schlecht konditioniert sein. Die Behauptung betrifft eine lokale Umgebung ohne Vorgabe ihrer Grösse. Die freie Ausgangszeit $t_8$ wird als $Z_8/w_8$ rekonstruiert. Bei 8 ist $F_8$ offen, und keine vorgeschriebene $F$-Zeile enthält $t_8$. Alle anderen Ausgangszeiten können unverändert bleiben.

### Die verbleibende Gleichung

Setze $a=t_4=t_5=t_6$, $A=w_4+w_5+w_6$, $\tau=\tau_{17}=\tau_{20}=39/8$. Die drei Zeiten stimmen wegen der identischen linearen Gleichungen $F_4=F_5=F_6=0$ überein. Die ersten zwei Reaktionszeilen liefern

$$
B=\frac{(1-9b+16z)/8-J_0}{8},\qquad
aA=B-t_{16}x ,
$$

$$
u=\frac{1}{t_{18}-1}\left[
\frac{(b-2-9(z-1))/8-J_1}{8}
+2(1-1/a)B+2(t_{16}/a-1)x-(t_{19}-1)y\right].
$$

Um die gemeinsamen äusseren Terme der Zeilen 16, 17, 20 zu eliminieren, bilde die affine Funktion

$$
H(v)=\sum_{20\prec j}c_{20,j}w_j(t_j-v).
$$

Weil $w_{22}=0$ ist, fallen unterschiedliche Kanten zu 22 weg. Die Koeffizienten stimmen sonst bis auf die Korrektur an 18 und den zusätzlichen Beitrag von 19 in Zeile 16 überein. Deshalb gilt

$$
H(t_{20})=p_{20},\qquad H(t_{17})=p_{17}+\epsilon u(t_{18}-t_{17}),\qquad
J_{16}=H(t_{16})-\epsilon u(t_{18}-t_{16})+(t_{19}-t_{16})y-G_{16}x.
$$

Extrapoliere $H$ von $t_{17},t_{20}$ nach $t_{16}$. Die Quellenanteile liegen auf der Geraden $K(v-\tau)$. Der verbleibende Koeffizient von $u$ ist

$$
\Gamma=\epsilon\left[\frac{t_{20}-t_{16}}{t_{20}-t_{17}}(t_{18}-t_{17})-(t_{18}-t_{16})\right]
=\frac{K(t_{17}-t_{16})(t_{18}-t_{20})}{d}.
$$

Damit lautet die zehnte Gleichung nach der Elimination

$$
L(z,x,y)=-K(\tau-t_{16})+\Gamma u(z,x,y)+(t_{19}-t_{16})y-G_{16}x=0.
$$

Bei festem $z$ hängt diese Gleichung von keiner der übrigen frei wählbaren äusseren Variablen ab. Sie belegt zusammen mit den neun Pivots Rang genau neun. Es gilt $2{,}54\cdot10^8<\Gamma<2{,}81\cdot10^8$. Die mit $(t_{18}-1)/\Gamma$ normierten Koeffizienten von $x,y$ sind

$$
l_x=2(t_{16}/a-1)-G_{16}(t_{18}-1)/\Gamma>0,\qquad
l_y=1-t_{19}+(t_{19}-t_{16})(t_{18}-1)/\Gamma<0.
$$

Somit bleibt ein echtes Geradenstück mit Steigung $0{,}01691<-l_x/l_y<0{,}01695$. Beide Gewichte können sich verändern. Diese Steigung gilt im Teilsystem bei festem $z$ und ist keine Ableitung der vollständigen Lösung nach $d$.

### Festes W lässt die Zeit bei 3 beweglich

Unter der ursprünglichen Gleichung für $J_3$ darf $z$ variieren, denn der Sollwert ändert sich mit $z$ und die Zeile bei 3 wird abschliessend über $w_{13}$ erfüllt. Aus $F_4=0$ folgt $a'=(a-z)/G_4$. Es gilt $0<A\le B/a<0{,}185$. Bei festem $x,y$ ergibt sich wegen $B'=1/4$

$$
\partial_z u=\frac{-9/64+(1-1/a)/2+2a'A/a}{t_{18}-1},
\qquad
0{,}042<\partial_z u<0{,}058,\qquad
\partial_z L=\Gamma\partial_z u>10^7.
$$

Der Satz über implizite Funktionen liefert nun für jedes Paar in einer offenen Umgebung eine passende Zeit $z(x,y)$. Sämtliche vorgeschriebenen $F$ werden auf ihren einfachen Wurzelästen fortgesetzt. Die neun Blöcke bestimmen danach die äusseren Variablen. Strikte Positivität, Gewichtsschranken und Zeitordnung bleiben durch Stetigkeit lokal erhalten. Das zeigt die behauptete Freiheit beider Gewichte selbst im erweiterten Teilsystem bei festem $W$.

## 4. Erforderliche Flüsse

Bezeichne mit $R_i$ die Summe der aus $i$ herausführenden Beiträge zu Zielen ausserhalb von $I_{19}$. Die einzige innere ausgehende Kante von 16 geht zu 19 und hat $c_{16,19}=1$. Von 19 geht keine innere Kante aus. Schreibe $q=t_{19}-t_{16}$. Aus $J_{16}=J_{19}=0$ folgt

$$
\begin{pmatrix}R_{16}\\R_{19}\end{pmatrix}
=\begin{pmatrix}G_{16}&-q\\0&G_{19}\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
$$

Die Rechnung ergibt $-G_{16}>0{,}99987$, $-G_{19}>1{,}00036$, $q>0{,}99902$ und $G_{16}G_{19}>1$. Beide Nettoflüsse müssen strikt negativ sein. Die beiden skalaren Summen reichen bei bekannten Zeiten zur Rekonstruktion über $y=R_{19}/G_{19}$ und $x=(R_{16}+qy)/G_{16}$. Eine einzelne lineare Kombination der Flüsse kann eine offene Umgebung von Paaren nicht unterscheiden. Dies ist eine Rangaussage für lineare Messungen und keine Aussage über die Zahl beliebig kodierter Nachrichten.

Für $M_i^-=\sum_{j\notin I_{19},\ c_{ij}<0}|f_{ij}|$ folgt eine stärkere notwendige Bedingung. Die positiven Beiträge nach 7 sind wegen $t_7>t_{14}>6{,}334$ und des festen $w_7$ für 16 grösser als $0{,}1468$ und für 19 grösser als $0{,}00524$. Deshalb gilt

$$
M_{16}^->0{,}1468+0{,}99987x+0{,}99902y,
\qquad M_{19}^->0{,}00524+1{,}00036y .
$$

| Ursprung | Ziele mit negativer Kopplung in N25 | Ziele mit negativer Kopplung in N26 |
| --- | --- | --- |
| 16 | 8, 21, 24 | 8, 21 |
| 19 | 8, 10, 23 | 8, 10, 23, 24, 25 |

Somit scheitern das blosse Abschneiden und jede Fortsetzung ohne genügend negative Beiträge. Die Vorzeichen beziehen sich auf die mathematischen Beiträge $f_{ij}$. Eine Interpretation als physikalischer Transport negativer Masse ist daraus nicht ableitbar.

## 5. Nachrechnung

Das [vollständige Prüfpaket](../X6_SCALE_I1_Vorbereich_Pruefpaket.zip) entpacken und im enthaltenen Ordner `X6_SCALE_I1_Vorbereich` mit Python 3.12 ausführen.

```sh
python3 -IBS schnitt.py
```

Das Programm liest das geprüfte Modell und verwendet die Ordnungs-, Polynom- und Intervallroutinen in `old/i13`. Es kontrolliert die Ideale, die Nullmuster und Pivotkoeffizienten, die beiden Blockdeterminanten und die Identitäten der Extrapolation. Die Abschätzungen verwenden Brüche und nach aussen gerundete rationale Wurzelintervalle. Der Beweis der lokalen Fortsetzbarkeit beruht zusätzlich auf den oben angegebenen algebraischen Schritten und dem Satz über implizite Funktionen. Das Programm braucht keine gespeicherten Lösungen und erzeugt keine Dateien.
