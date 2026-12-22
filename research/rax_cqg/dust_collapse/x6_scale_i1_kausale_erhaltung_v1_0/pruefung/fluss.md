# I1.10 · Was die Meldung an 19 erhält

**Die zweite Meldung hat eine lokale Bedeutung.** Sie misst den negativen Nettofluss aus dem Anfangsstück bis 15 in die Spalte 19. Man kann diesen Betrag auch aus zwei gemischten Flusssummen gewinnen, ohne den Anteil von 16 gesondert zu kennen. Sein Wert ist aber nicht durch die lokalen Uhren oder durch Stationarität bei festem $t_3$ bestimmt. Ihn beim Teilen des Endes zu erhalten bleibt eine zusätzliche Annahme.

Wir benutzen die [Eingaben und Zweige aus I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md) und die [zwei unabhängigen Endzeiten aus I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md). Die Aussagen über das Kodieren gelten für reelle Eingaben. Sie betreffen ausschliesslich die Rekonstruktion eines Gewichts.

## 1. Eine Ablesung aus zwei Flusssummen

Seien $x=w_{16}$, $y=w_{19}$, $I=\{0,1,2,15\}$ und $f_{ij}=c_{ij}w_j(t_j-t_i)$. Im Ideal bis 19 gibt es von I zu den beiden letzten Ereignissen die folgenden Beiträge. In der Tabelle gilt $P_i=-f_{i,16}-f_{i,19}=u_i x+v_i y$. Schreibe $d_{ij}=t_j-t_i$ und $\varepsilon=10^{-11}$.

| i | $u_i$ | $v_i$ |
|---|---:|---:|
| 0 | $8t_{16}$ | 0 |
| 1 | $-16d_{1,16}$ | $8d_{1,19}$ |
| 2 | $9d_{2,16}$ | $-16d_{2,19}$ |
| 15 | $-(1-\varepsilon)d_{15,16}$ | $9d_{15,19}$ |

Damit sind $A=\sum u_i=-G_{16}$ und
$\chi=\sum v_i=t_{19}-8+16t_2-9t_{15}=B+\ell$ mit $B=-G_{19}$ und $\ell=t_{19}-t_{16}$. Die [Aufteilung aus I1.5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/basisfall.md) ergibt $C_{16}=Ax$, $C_{19}=\chi y$. Der innere Fluss $f_{16,19}=\ell y$ hebt sich im Gesamtfluss auf. Nennt man die negativen Flusssummen aus 16 und 19 in den übrigen Graphen $D_{16}$ und $D_{19}$, folgt aus $J_{16}=J_{19}=0$

$$
D_{16}=C_{16}+\ell y,\qquad
D_{19}=C_{19}-\ell y,\qquad
D_{16}+D_{19}=\sum_{i\in I}P_i.
$$

**Neue Ablesung.** Die beiden letzten Orte vor 16 sind 2 und 15. Setze $a_0=-u_{15}$, $b_0=u_2$ und $Z=a_0v_2+b_0v_{15}$. Beide Faktoren sind positiv und $275<Z<277$. Dann gilt bereits ohne die beiden J-Gleichungen

$$
\boxed{C_{19}=\frac{\chi}{Z}\left(a_0P_2+b_0P_{15}\right).}
$$

Denn $a_0u_2+b_0u_{15}=0$. Jede lineare Kombination dieser zwei Summen, die x für alle Werte eliminiert, muss genau dieses Gewichtsverhältnis haben. Die Normierung stammt aus dem Nettofluss der gesamten Spalte. Die Wahl der zwei Zeilen ist eine Einschränkung. Aus allen vier Zeilen funktionieren mit positiven Faktoren genau die Paare $(0,1),(0,15),(2,15)$. Das Paar $(1,2)$ liefert nach Elimination ein negatives Vorzeichen bei y. Bei den übrigen Paaren haben die x-Beiträge dasselbe Vorzeichen. Keine Einzelzeile eliminiert x.

Die vier Flüsse der neuen Ablesung sind bei der Geburt von 19 in seiner Vergangenheit und an 19 selbst auswertbar. Für eine Auswertung am Ort 19 müssen die früheren Beiträge zugänglich sein. Kennt man nur die allgemeine Reaktionsgleichung am jeweiligen Ort i, ist $P_i$ gleich der Reaktion ohne die beiden Beiträge abzüglich des Sollwerts. In dieser zweiten Darstellung sind spätere Nachfolger enthalten. Zum Beispiel wirken bei 15 auch 18 und 21 mit. Die Identität liefert deshalb keine Vorhersage bei 15.

Die [tatsächliche Regel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/wachstum.py) berechnet am Ort 2 aus der Präparation, dem Schalter und W die Zahl $M=\widehat\chi\,\widehat y$. Sie reicht M über 15 und 16 weiter. Der Hut bezeichnet die vorab kalibrierten Polynome. Bei 19 setzt die Regel $y=M/\widehat\chi$. Die Flusszerlegung erklärt, was diese Zahl bilanziert. Die Kalibrierung legt fest, **welchen** Betrag 2 sendet. Um ihn vorab aus den $P_i$ zu beziehen, bräuchte man schon die Flüsse nach 19.

## 2. Was die Gleichungen offenlassen

**Die lokalen Reaktionen schliessen sich nicht.** Bei festgehaltenen Uhren betrachte die sechs J-Zeilen in der Reihenfolge $(19,16,15,2,1,0)$. Darin bilden die Gewichte der späteren Orte $(9,8,23,11,18,4)$ eine obere Dreiecksmatrix. Die Diagonale besteht aus $(16,-8,-8,-8,-8,-8)$, jeweils multipliziert mit dem strikt positiven Zeitabstand der zugehörigen Relation. Beide Stämme haben diese Struktur. Beliebige Ergänzungen um maximale Enden ändern die alten Kopplungen nicht. Keine von null verschiedene Linearkombination der sechs lokalen Reaktionen kann deshalb alle späteren Beiträge ausblenden. Für diese sechs Zeilen allein können kleine Änderungen von y stets durch die sechs Gewichte ausgeglichen werden, solange man von einer zulässigen Lösung mit strikt inneren Gewichten ausgeht. Die F-Gleichungen verwenden nur Uhren.

**Auch bei vollständiger Stationarität bleibt eine Wahl.** Im [Einzelfeldbeispiel I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.md) für N26, L, $D=1941$, $a=0$, $s=+1$, $W=2049$ wird $t_3$ exakt auf dem Referenzwert gehalten. Die Enden haben die direkten Eltern $(12,23,24)$ und $(14,23,24)$ und je das Gewicht $2^{-21}$. [fluss.py](fluss.py) baut die Gleichungen für diese Ordnung nochmals auf, übernimmt die rationale Fixpunktprüfung und schliesst die Änderungen gegenüber der exakten stationären Referenz ein.

$$
-2{,}396\cdot10^{-10}<\Delta x<-2{,}395\cdot10^{-10},\qquad
-4{,}057\cdot10^{-12}<\Delta y<-4{,}055\cdot10^{-12},
$$

$$
-8{,}110\cdot10^{-12}<\Delta C_{19}<-8{,}109\cdot10^{-12}.
$$

Die Uhren an 16 und 19 stimmen exakt überein. Beide Bilanzgleichungen gelten in beiden Lösungen. Damit erzwingen sie weder die Erhaltung von $C_{19}$ noch die des Gesamtflusses zwischen verschiedenen Endordnungen. Die jeweilige Gleichheit von Zu- und Abfluss bleibt erhalten.

## 3. Genauigkeit der vorhandenen Meldung

Die beiden F-Gleichungen folgen allein aus dem Ideal bis 19. Die Kopplungen summieren sich bei 16 zu $-\varepsilon$ und bei 19 zu null. Für $t_{16}>t_{15}$ ist die Ableitung von $F_{16}$ kleiner als $-1{,}998$. Die Steigung von $F_{19}$ in seiner eigenen Uhr ist $-2B$. An den gespeicherten Uhren sind die beiden F-Restbeträge kleiner als $5\cdot10^{-61}$ und $8\cdot10^{-61}$. Bei zugelassenem Rest r ist daher der Abstand zu den gespeicherten Uhren begrenzt durch

$$
e_{16}=\frac{r+5\cdot10^{-61}}{1{,}998},\qquad
e_{19}=\frac{r+8\cdot10^{-61}+2e_{16}}{2}.
$$

Hier gelten $B>1$ und $2\widehat\ell+e_{16}<2$. Letzteres beschränkt die Änderung des Quadrats $(\widehat t_{19}-t_{16})^2$. Für $r=0$ bleibt $e_{19}<10^{-60}$, für $r=7\cdot10^{-21}$ bleibt $e_{19}<7{,}1\cdot10^{-21}$. Derselbe Fehler gilt für $\chi$, da $t_2,t_{15}$ fest sind. Es gilt $1{,}9993899<\chi<1{,}9993900$.

Mit Stern für die exakte Referenz und der [zertifizierten Gewichtsschranke](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/vorlauf.py) $|\widehat y-y^*|<4{,}6\cdot10^{-25}$ folgt über alle sechs Parameterquader

$$
|M-C_{19}^*|<9{,}2\cdot10^{-25}.
$$

**Prüfung der fortgesetzten Lösung.** Ist $|C_{19}-M|\le1{,}99938\cdot10^{-17}$, so folgt aus $|M|<0{,}015$ zunächst $y<0{,}008$. Dann gilt

$$
|y-y^*|\le
\frac{|C_{19}-M|+7{,}1\cdot10^{-21}\,y}{\widehat\chi}
+4{,}6\cdot10^{-25}<10^{-17}.
$$

Dies ersetzt die Gewichtsschranke in der verstärkten Prüfung von I1.9. Die Bedingungen an Uhr 3, an die übrigen Gleichungen, die Differenz der Reste bei 17 und 20 und die Kindergewichte bleiben bestehen. Für die exakte Fassung bedeutet $C_{19}=C_{19}^*$ genau $y=y^*$. Die endliche Meldung M allein liefert keine exakte Gleichheit mit $C_{19}^*$.

**Direkte Rundung.** Wird M auf das nächstgelegene Vielfache von $b^{-n}$ gerundet und durch $\widehat\chi$ geteilt, genügt $b^{-n}/(2\widehat\chi)+4{,}6\cdot10^{-25}<10^{-17}$. Das erfordert für dieses Format mindestens 17 dezimale oder 55 binäre Nachkommastellen. Bei einer Stelle weniger übersteigt schon der halbe Gitterschritt nach Umrechnung und Abzug des Referenzfehlers die Toleranz. In jedem Zweig überspannt M bereits bei $a=0,W=2049$ durch Variation von D ein Intervall der Länge über $10^{-7}$. Es enthält also Gittermitten für diese beiden gröberen Raster. Bei noch gröberen geschachtelten Rastern kann der Abstand zum nächsten Gitterpunkt nur zunehmen. Die Rundung garantiert weder den Rückschluss auf W in I1.6 noch die übrigen Gleichungsreste.

## 4. Wie viel fehlt nach dem ersten Gewicht?

Der Empfänger kennt Modus, Zweig und $x=w_{16}$, aber keine weitere veränderliche Eingabe. Der Sender kennt die Präparation samt Modus und Zweig sowie im freien Fall auch W. Gesucht ist $y=w_{19}$ der exakten Referenz. Als x darf alternativ auch der unverfälschte Polynomwert $\widehat x$ übermittelt sein. Die folgende Tabelle nennt die **minimale feste Bitlänge zusätzlich zu x** für den absoluten Fehler höchstens $10^{-17}$. Die letzte Spalte zählt unterscheidbare Nachrichten für den früheren Fehler unter $5{,}3\cdot10^{-11}$.

| Modus | Stamm | Bits bei W = 2049 | Bits bei freiem W | Nachrichten für die frühere Toleranz in beiden Fällen |
|---|---|---:|---:|---:|
| L | N25 | 24 | 24 | 3 |
| L | N26 | 24 | 24 | 3 |
| B | N25 | 24 | 25 | 4 |
| B | N26 | 25 | 25 | 4 |
| U | N25 | 24 | 24 | 3 |
| U | N26 | 24 | 24 | 3 |

Hier ist $|W-2049|\le0{,}01$ im freien Fall. Die Tabelle beschreibt einen anderen Empfänger als die direkte Rundung. Sie schliesst eine zusätzliche Kenntnis etwa von D oder a aus. Bei bekanntem Modus, D und a kann [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md) aus seinem unverfälschten Polynomgewicht den Zweig und einen rationalen Stellwert rekonstruieren. Die Tabelle gibt keine Untergrenze für einen Empfänger mit dieser Zusatzinformation.

### Konstruktive obere Schranke

Seien X und Y die gespeicherten Polynome von x und y in den normierten Koordinaten $u,v,z$ von D, a und W. Indizes bezeichnen den konstanten oder jeweiligen linearen Koeffizienten. Mit $g=Y_u/X_u$ kodiere der Sender

$$
r=Y-Y_0-g(X-X_0).
$$

Die Summe H der Beträge aller Koeffizienten von r begrenzt seinen Betrag. Bei festem W setzt man vorab $z=0$. Teile $[-H,H]$ in n gleich grosse Intervalle und sende den Index. Der Empfänger addiert den Intervallmittelpunkt zu $Y_0+g(x-X_0)$. Der Gesamtfehler beträgt höchstens

$$
H/n+4{,}6\cdot10^{-25}+|g|\,2{,}1\cdot10^{-23}.
$$

Der letzte Summand stammt aus dem [Fehler von X](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/zertifikat.py). Der Prüfer bestätigt die strikte Toleranz für $n=2^b$ bei der angegebenen Bitlänge b. Für die frühere Toleranz werden direkt $n=3$ oder $n=4$ verwendet.

### Untere Schranke bei genau gleichem x

Für festes W setze $\sigma=0$, sonst wähle $\sigma=\pm1$ so, dass $\sigma(Y_z-gX_z)\le0$. Auf dem Quadrat $|q|,|v|\le1$ verwende

$$
z=\sigma v,\qquad u=\alpha v+\beta q,\qquad
\alpha=-\frac{X_v+\sigma X_z}{X_u},\qquad \beta=\frac{h}{X_u}.
$$

Es gilt $U=|\alpha|+|\beta|<0{,}018$. Für ein Polynom P sei $N(P)$ die Summe der Beträge aller Terme ab Grad zwei, jeweils mit $U^i$ für den u-Exponenten i gewichtet. Bei $\sigma=0$ entfallen alle z-Terme. Definiere

$$
X_r=h-N(X)-2{,}1\cdot10^{-23},\quad
L=-(\alpha Y_u+Y_v+\sigma Y_z)-|\beta Y_u|-N(Y)-4{,}6\cdot10^{-25}.
$$

Für $h=10^{-11}$ sind beide Grössen positiv und $L>1{,}506\cdot10^{-10}$. Das Bild enthält das offene Rechteck um $(X_0,Y_0)$ mit Halbbreiten $X_r,L$. Für jeden inneren Zielpunkt sind auf den gegenüberliegenden q-Rändern die Abweichungen der ersten Koordinate strikt negativ bzw. positiv. Auf den v-Rändern gilt für die zweite Koordinate das umgekehrte Vorzeichen. Der Satz von Poincaré und Miranda liefert eine gemeinsame Nullstelle. Die erforderliche Stetigkeit folgt für die Polynome unmittelbar und für die exakte Referenz aus der gleichmässigen Fixpunktkonvergenz. Dasselbe Argument gilt für das Paar $(\widehat x,y^*)$.

Damit ist selbst bei genau $x=X_0$ ein ganzes y-Intervall der Länge $2L$ zu überdecken. Jede Zusatznachricht kann bei Fehler e nur ein Intervall der Länge $2e$ abdecken. Der Prüfer zeigt für jeden Fall $ne<L$ bei einem Bit weniger bzw. einer Nachricht weniger. Für exakte Rekonstruktion genügt keine endliche Nachrichtenmenge.

**Gesamtfluss allein.** Setzt man $W=2049$ und $h=2{,}6\cdot10^{-10}$, gelten sogar $X_r>2{,}59\cdot10^{-10}$ und $L>1{,}44\cdot10^{-10}$. Bei $|d|\le1{,}2\cdot10^{-10}$ liegen daher alle Punkte

$$
(x,y)=(X_0-\chi d/A,\ Y_0+d)
$$

im Bild der exakten Referenz. Sie haben wegen der konstanten Uhren denselben Gesamtfluss $Ax+\chi y$. Zwischen diesen Präparationen ändern sich D und der Zusatzimpuls. Der Gesamtfluss allein bestimmt y selbst für die frühere Toleranz nicht. Sind dagegen Gesamtfluss und x beide bekannt, folgt y durch Subtraktion und Division durch $\chi$.

## Prüflauf

`python3 -IBS fluss.py` verwendet die Python-Standardbibliothek und das mitgelieferte Verzeichnis `ref`. Die Rechnung nutzt die in I1.6 und I1.9 zertifizierten Referenzfehler. Sie kontrolliert die Kopplungen, alle neuen rationalen Schranken, die zwölf Fälle der Kodierung und die exakte Gegenlösung.
