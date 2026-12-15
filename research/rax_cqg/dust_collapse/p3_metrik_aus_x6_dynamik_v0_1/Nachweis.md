# Emergenz der Metrik aus der X6-Dynamik

**X6 · CST-DUST · 15. Dezember 2026 · Interne mathematische Modellprüfung**

## 1. Was aus der Dynamik folgt

Wir untersuchen die stationären Lösungen der Variante A mit offenem Ausgang aus [#527, Abschnitt 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9860f9260ba0751a45d2a910b72eabd3e268b202/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/Nachweis.md). Die beiden Ordnungen und die sechs Sonderkopplungen sind vorgegeben. Eine autonome Verteilung über Ordnungen fehlt. Es werden weder Raumkoordinaten noch eine Oppenheimer–Snyder-Metrik als Daten eingespeist.

Sei $P_j$ die strikte Vergangenheit des Ereignisses $j$, $n_{ij}$ die Zahl strikt zwischen $i$ und $j$ liegender Elemente und $d_i=t_j-t_i>0$ bei festem $j$. Der rohe Koeffizient ist $b_n=(1,-9,16,-8,0,\ldots)_n$. Für $c_{ij}$ wird davon $10^{-11}$ auf $(15,16),(16,18),(17,18),(18,7)$ abgezogen, auf $(22,7)$ wird $89/8$ abgezogen und auf $(22,21)$ wird $19969/256$ addiert.

Die Gewichtsgleichung und die stationäre Zeitbilanz lauten

$$
F_j(t)=19+\sum_{i\in P_j} c_{ij} d_i^2=0,\qquad
J_i=\sum_{i\prec k} f_{ik}-\sum_{a\prec i} f_{ai},
\qquad f_{ik}=c_{ik}w_k(t_k-t_i).
$$

Die $F$-Gleichung gilt an $4,5,6,11,12,13,14,16,18,19,21,23$ und in N26 zusätzlich an 24. Es sind 12 und 13 Stellen, auch wenn ein Teil der Vergangenheit identisch ist. Die Zahl 25 zählt Paare aus Ordnung und Stelle. Die Zeilen sind keine unabhängigen Stichproben.

**Herleitung.** Bei festgehaltener Ordnung und Kopplung sind die gemischten Variationen von $F$ exakt berechenbar. Für beliebige reelle Skalarfelder $U,V$ ergibt sich

$$
\Gamma_j(U,V)=\frac1{38}\left.\partial_s\partial_r
 F_j(t+sU+rV)\right|_{s=r=0}
 =\frac1{19}\sum_{i\in P_j}c_{ij}(U_i-U_j)(V_i-V_j).
$$

Die Variation ist eine Ableitung des Polynoms im umgebenden Feldraum. Die variierten Zeiten müssen keine Lösungen sein. Für die Lösung folgt $\Gamma_j(t,t)=-1$. **Die Norm der Uhr steckt schon in der Gleichung.** Weder ihre physikalische Eichung noch die Existenz dreier unabhängiger Raumrichtungen folgt daraus. Die Deutung der polarisierten Form als inverse Metrik ist die hier geprüfte Hypothese. Sie ist keine Folgerung aus einer Analyse aller Ausbreitungsmoden der gekoppelten $F,J$-Gleichungen.

**Eingabebereich.** Es gelten $t_0=0$, $t_1=1$, $t_2=2+k/2^{21}$, in H ganzzahlig $1\le |k|\le32$, in G $1\le |k|\le6$. An $Z=(15,17,20,22)$ sind die Gewichte null und $t_i=\tau_i+(p_i+\sum_{a\in Z}p_a)/K$ mit $|p_i|\le10^{-7}$, $K\ge2^{21}$. Die nominellen Zeiten sind in der Eingabe enthalten. $\tau_{15}=3+k/2^{21}$ und $\tau_{17}=\tau_{20}$. Die Gewichte an 0 bis 3 sind $1/8$, an 7 gilt der positive Festwert aus dem Modell und am letzten Ereignis $2^{-20}$. Die übrigen Gewichte ausserhalb von $Z$ liegen strikt zwischen null und eins. Für $0\le W\le4096$ gilt

$$
J_3=2^{21}(t_3-19/6)-(W-2048),\qquad J_7=2^{21}(t_7-7).
$$

Die drei Anfangsreaktionen sind frei. Auf $Z$ ist $J_i=p_i$, an den übrigen inneren Stellen $J_i=0$. An $8,9,10,N-1$ sind keine $F$- oder $J$-Vorgaben auferlegt. Die Zeitgrenzen folgen aus #525 und #527. Der Volltest berechnet sie erneut. Für 18 wird zusätzlich $t_{18}<5{,}037$ aus der Zweigprüfung von #527 verwendet. Bei 4, 5 und 6 gilt dieselbe lineare Gleichung mit eindeutigem Wert, also $t_4=t_5=t_6$. Bei 23 und 24 in N26 ist nur die gemeinsame spätere Nullstelle kausal zulässig.

Die nachstehenden Ausschlüsse gelten für **jede Lösung in diesem Bereich, sofern sie existiert**. Der Existenzbeweis von #527 liefert für H mit $k=32$, $K=2^{21}$, $W=2048$ und $p=(0,-10^{-14},10^{-14},0)$ je eine Lösung. Die drei Anfangsreaktionen unterscheiden sich zwischen den Ordnungen.

## 2. Welche Metrik wird geprüft?

Gesucht sind $s$ weitere reelle Felder zusammen mit $t$, so dass $\Gamma$ die Signatur $(-,+,\ldots,+)$ hat. Im ersten Test wird die inverse Matrix der Form an $j$ als **ein einziger konstanter Tensor** für die Differenzen im betrachteten Bereich $P_j\cup\{j\}$ benutzt. Das ist eine zusätzliche Annahme über endliche Abstände. In einer gekrümmten Raumzeit oder einer nichtlinearen Karte kann dieser Test selbst bei einer sinnvollen infinitesimalen Metrik scheitern.

Wegen $\Gamma(t,t)=-1$ lassen sich die räumlichen Felder durch eine invertierbare lineare Transformation bei festem $t$ zur Uhr orthogonal machen und normieren. Sei $x_i\in\mathbb R^s$ ihr Wert relativ zu $x_j=0$. Die Gleichungen werden dann

$$
\sum_i c_{ij}d_i x_i=0,\qquad
\sum_i c_{ij}x_ix_i^{\mathsf T}=19 I_s.
$$

Die **einseitige** Anforderung für alle vergleichbaren Paare im Bereich lautet $\|x_i-x_k\|\le t_k-t_i$ bei $i\prec k$. Die **vollständige Ordnungstreue** verlangt zusätzlich $\|x_i-x_k\|>|t_k-t_i|$ für jedes unvergleichbare Paar. Wir zählen lichtartige Differenzen als kausal. Der Test ist lokal pro Auswertestelle und erlaubt dort sogar eigene Felder. Eine gemeinsame Karte würde alle Einzeltests bestehen müssen.

## 3. Ausschluss bereits einer Raumrichtung an 22 Stellen

Nehmen wir eine räumliche Komponente und schreiben $v_i=x_i/d_i$. Dann ist $|v_i|\le1$. Für positive Koeffizienten sei $a_i=c_{ij}d_i^2/19$ und $A=\sum_+ a_i$. Die Absolutbeträge der negativen Gewichte summieren sich wegen $F_j=0$ zu $1+A$. Der verschwindende Mischterm setzt die positiv und negativ gewichteten ersten Momente gleich. Cauchy–Schwarz auf der negativen Seite liefert für das notwendige zweite Moment $H$ die Schranke

$$
H=\frac1{19}\sum_i c_{ij} x_i^2
\le\sum_+ a_i v_i^2-\frac{(\sum_+ a_i v_i)^2}{1+A}.
$$

Multiplikation mit $1+A$ gibt rechts $\sum_+ a_i v_i^2+\sum_{i<k,+}a_i a_k(v_i-v_k)^2$, wobei jedes ungeordnete positive Paar einmal zählt. Wähle einen positiven Vorgänger $h$ und $D=\{i:c_{ij}>0,\ h\prec i\}$. Für $i\in D$ ist $v_h$ die konvexe Kombination von $v_i$ und $(x_h-x_i)/(d_h-d_i)$ mit erstem Gewicht $d_i/d_h$. Beide Zahlen liegen in $[-1,1]$. Die gewichtete Varianz liefert

$$
(v_i-v_h)^2\le(d_h/d_i-1)(1-v_h^2).
$$

Setze $B=\sum_{i\in D} a_i(d_h/d_i-1)$ und $L=4\sum a_i a_k$ über alle positiven Paare ausser $\{h,i\}$ mit $i\in D$. Die herausgenommenen Paare kosten zusammen höchstens $a_h B(1-v_h^2)$. Für $B\le1$ wird dieser Betrag durch das Defizit $a_h(1-v_h^2)$ des ersten Summanden gedeckt. Also

$$
H\le\frac{A+L}{1+A}.
$$

Für $L<1$ ist diese Schranke in beiden Variablen monoton. Für die obere Grenze von $B$ wird der Faktor $a_i(d_h/d_i-1)$ direkt als $c_{ij}d_i(t_i-t_h)/19$ berechnet. Über beide Reihen bleibt $B<0{,}166$, $L<0{,}611$. Die folgenden Zahlen sind nach oben gerundet.

| Stelle | $h$ | $D$ | H-Reihe | G-Reihe |
|:--|--:|:--|--:|--:|
| 4, 5, 6 | 1 | 3 | 0,874478 | 0,874434 |
| 11 | 3 | 4, 5 | 0,688913 | 0,688308 |
| 12 | 6 | leer | 0,059672 | 0,058760 |
| 13 | 4 | leer | 0,148798 | 0,148160 |
| 14 | 6 | 12, 13 | 0,861619 | 0,856525 |
| 16 | 1 | 15 | 0,884165 | 0,884150 |
| 18 | 2 | 16 | 0,896501 | 0,900283 |
| 19 | 2 | 16 | 0,884198 | 0,884156 |
| 21 | 15 | 19 | 0,925349 | 0,922492 |

Jede Raumkomponente müsste $H=1$ erreichen. Schon eine einzige ist an diesen elf Stellen beider Ordnungen ausgeschlossen. Es genügt jeweils ein Teil der bekannten Vergleiche. Die Aussage betrifft jede Wahl räumlicher Skalarfelder für den hier festgelegten Test.

## 4. Was an 23 und 24 möglich ist

### 4.1 Zwei Raumrichtungen sind ausgeschlossen

Für $j=23$ sowie $j=24$ in N26 sei $C=\operatorname{diag}(c_{ij})$ auf den elf aktiven Vorgängern in aufsteigender Reihenfolge, $d=(d_i)$ und $f=Cd$. Die räumlichen Spalten liegen in $f^\perp$. Definiere eine Hilfsform $K_*$ durch $x^{\mathsf T}K_*x=\sum_{(i,k)}q_{ik}(x_i-x_k)^2$ mit $x_j=0$. Die Gewichte sind nach explorativer Optimierung gewählte Beweishilfen.

| Vergleiche | $q$ |
|:--|--:|
| 3 zu 4, 5 und 6 | je 2 |
| 16 zu 19 | 32/5 |
| 17 und 20 zu 22 | je 15 |
| 19 zu 21 | 24 |
| 22 zu 21 | 66 |
| 21 zu $j$ | 4 |

Die Summe der Hilfsformen über alle Raumspalten ist durch $\sum q_{ik}(t_k-t_i)^2$ beschränkt. Die obere Grenze beträgt 19,375269 in H und 18,739417 in G.

Für $A_\lambda=K_*-\lambda C$ ermittelt die symmetrische rationale Elimination bei $\lambda=0{,}36$ genau einen und bei $0{,}70$ genau zwei negative Pivotwerte. Alle Pivots sind ungleich null. In beiden Fällen gilt im gesamten Zeitquader $f^{\mathsf T}A_\lambda^{-1}f<0$. Die oberen Grenzen in H sind −11,840108 und −1,479138, in G −15,023786 und −0,741664. Dazu wird $f=Ut$ mit gemeinsamer Zielzeit geschrieben und $M=U^{\mathsf T}A_\lambda^{-1}U$ gebildet. Für Quaderzentrum $a$ und Radien $r$ ist die obere Grenze $a^{\mathsf T}Ma+2|Ma|^{\mathsf T}r+r^{\mathsf T}|M|r$ mit elementweisen Beträgen.

Die Gerade durch $A_\lambda^{-1}f$ ist negativ und bezüglich $A_\lambda$ orthogonal zu $f^\perp$. Auf dem Unterraum bleibt daher genau eine negative Richtung weniger. Dort gilt $K_*\ge0{,}36C$ als Formenungleichung. Auf jeder zweidimensionalen Ebene darin gibt es ausserdem eine Richtung mit $K_*\ge0{,}70C$.

Zwei Raumspalten mit $C$-Gram-Matrix $19I_2$ kann man so drehen, dass eine in dieser Richtung liegt. Zusammen benötigen sie mindestens $19(0{,}36+0{,}70)=20{,}14$. Das überschreitet die zulässige Obergrenze. Bei mehr als zwei Spalten gilt dasselbe für ein beliebiges Paar.

### 4.2 Eine einseitige Lösung existiert

Als Positivkontrolle wählen wir nach Sichtung der Daten das folgende Feld. Es ist eine Konstruktion. Eine physikalische Auswahlregel für das Feld liegt nicht vor.

| Ereignisse | $y_i$ |
|:--|--:|
| 0, 1, 2, 16 und $j$ | 0 |
| 3, 15 und 19 | 1 |
| 4, 5 und 6 | 1/2 |
| 17 und 20 | 3/2 |
| 21 | 6/5 |
| 22 | 13/10 |

Mit $m=\sum c_{ij}d_i y_i/19$, $b=\sum c_{ij} y_i^2/19$ und $H=b+m^2$ löst $x_i=(y_i+m d_i)/\sqrt H$ die beiden Momentgleichungen exakt. Es gilt $H>1{,}79$. Über alle 59 vergleichbaren Paare ist der grösste Quotient aus räumlichem Abstand und Zeitdifferenz höchstens 0,809239 in H und 0,793189 in G. Die Kontrolle zeigt, dass der einseitige Test erfüllbar ist. Schon 4 und 5 haben aber gleiche Zeit und gleichen Ort, obwohl sie unvergleichbar sind.

### 4.3 Keine andere einzelne Raumrichtung erhält die vollständige Ordnung

Spiegle die Raumachse so, dass 17 rechts von 1 liegt. Zwei vergleichbare Punkte, die beide zu einem dritten unvergleichbar sind, müssen auf derselben Seite des dritten liegen. Sonst wäre ihr Abstand nach der Dreiecksungleichung für die Zeiten grösser als ihre Zeitdifferenz.

Auch 20 liegt rechts von 1. Bei entgegengesetzter Lage müsste der Abstand von 17 und 20 grösser als $(t_{17}-t_1)+(t_{20}-t_1)$ sein. Ihr gemeinsamer Nachfolger 22 erlaubt höchstens $(t_{22}-t_{17})+(t_{22}-t_{20})$. Damit liegen 17 und 20 rechts von 19, denn $1\prec19$. Aus $1\prec2$, $17\prec22$ und $2\prec15$ folgt nacheinander 17 rechts von 2, 22 rechts von 2 und 22 rechts von 15. Für $i=4,5,6$ folgt aus $1\prec i$, $17\prec21$, $15\prec21$ entsprechend 17 rechts von $i$, 21 rechts von $i$ und 15 rechts von $i$. Alle dafür benötigten Unvergleichbarkeiten werden direkt in der Ordnung geprüft.

Sei $u=(x_4+x_5+x_6)/3$, $s=t_4=t_5=t_6$ und $S=\sum c_{ij}d_i x_i$. Fasse die drei Beiträge mit gleicher Zeit zu $3(t_j-s)u$ zusammen. Die folgenden Ersetzungen der Reihe nach liefern eine untere Grenze für $S$.

$$
\begin{aligned}
 x_3&\le u+s-t_3,\\
 x_a&\ge x_{19}+t_{19}-t_a\quad (a=17,20),\\
 x_a&\ge x_{21}-(t_{21}-t_a)\quad (a=16,19),\\
 x_{21}&\ge x_{22}-(t_{21}-t_{22}),\\
 x_{22}&\ge x_{15}+t_{22}-t_{15},\\
 x_{15}&\ge u+s-t_{15},\\
 u&\ge -(t_j-s).
\end{aligned}
$$

Der Koeffizient der ersten Ersetzung ist negativ. Alle danach gerade zu ersetzenden Koeffizienten sind positiv. Die Intervallrechnung gibt $S\ge40{,}022715$ in H und $S\ge46{,}364840$ in G. Gefordert ist $S=0$. Damit schliesst auch die letzte mögliche Raumrichtung eine exakte Wiedergabe der gesamten Ordnung aus. Bei einer radialen Projektion einer höherdimensionalen Raumzeit können zusätzliche kausale Paare auftreten. Diese Zusatzforderung an eine vollständige Karte darf deshalb nicht ungeprüft auf einen radialen Quotienten übertragen werden.

## 5. Auswertung der vorhandenen X6-Felder

In den zwei Lösungswürfeln von #527 mit Radius $10^{-28}$ prüfen wir $Y=w$, $|P_i|$, $\sum_{k\in P_i}w_k$ und die maximale Anzahl von Links einer in $i$ endenden Kette. Es sind Kandidaten für eine zweite Koordinate. Keiner ist als Arealradius geeicht. Die Zeilen $F$ und $J$ werden an den rationalen Mittelpunkten erneut ausgewertet. Der maximale absolute Rest ist kleiner als $10^{-63}$. Die Existenz in den Würfeln stützt sich auf die gesonderte Kontraktionsprüfung von #527.

Setze $y_i=Y_i-Y_j$. Die inverse Kandidatenmatrix ist

$$
\begin{pmatrix}-1&-m\\-m&b\end{pmatrix},
\quad m=\sum_i c_{ij}d_i y_i/19,\quad b=\sum_i c_{ij}y_i^2/19.
$$

Ihre Determinante ist $-H=-(b+m^2)$. Für $H>0$ ist jeder Vorgänger mit $(y_i+m d_i)^2>H d_i^2$ ein direkter Widerspruch. Die Intervallauswertung liefert 19, 25, 23 und 25 Lorentzsignaturen in der genannten Feldreihenfolge. Alle 92 haben mindestens einen solchen Vorgänger. Bei den anderen acht Fällen ist $H<0$. Diese vier Felder wurden explorativ ausgewählt. Die Abschnitte 3 und 4 gelten unabhängig von dieser Auswahl.

## 6. Können andere Schichtgewichte die Signatur retten?

Jetzt entfällt jede Forderung an endliche Kausalabstände. Die stationären Zeiten werden beibehalten. Anstelle von $c_{ij}$ steht in der **Auslese** eine beliebige reelle Zahl $\beta_{n_{ij}}$ je Schicht, gemeinsam für alle Stellen einer Historie. Die Gewichte dürfen sogar von der Historie abhängen. Sonderkanten oder eigene Normierungen je Empfänger gehören nicht zu diesem Test.

**Satz.** Eine gemeinsame negative Uhrnorm an 4, 11, 13, 16, 18 und 19 ist mit einer vierdimensionalen Signatur $(-+++)$ an 16 unvereinbar.

Definiere den Zeilenvektor $R_j(n)=\sum_{i:n_{ij}=n}d_i^2$ für $0\le n\le6$, $Q_j=R_j\cdot\beta$ und $r=R_{16}$. Keine der sechs Zeilen braucht höhere Schichten. Gleiche Uhrnorm verlangt $(R_j-r)\cdot\beta=0$. Schreibe $D=(r-R_4)_{0:3}$ mit den vier Einträgen 0 bis 3 und beginne mit $H=R_{18}-r$ als Hilfsvektor. Für $(n,j)=(6,13),(5,11),(4,19)$ ersetze nacheinander

$$
H\leftarrow H-\frac{H_n}{(R_j-r)_n}(R_j-r)
$$

und streiche die eliminierte Komponente. Die Nenner sind von null getrennt. Für die ersten vier Schichtgewichte gilt jetzt $D\cdot\beta=H\cdot\beta=0$. Die vier Einträge von $D$ sind mindestens 0,5024. Die benachbarten Zweispaltenminoren der Zeilen $(D,H)$ sind mindestens 1,1239. Die aufeinanderfolgenden Dreispaltenminoren der Zeilen $(D,H,r)$ sind mindestens 0,0253 und 3,1860. Das folgt aus 81’920 nach aussen gerundeten Intervallrechnungen mit Raster $10^{-18}$, aufgeteilt in zwei Reihen, 64 Intervalle des Steuerparameters, 320 Intervalle von $t_3$ und beide Wurzeln bei 18. Die Rechnung überdeckt sogar die reellen Zwischenwerte von $k$ in den für diese sechs Zeilen benötigten Daten.

Folglich steigen $x_i=H_i/D_i$ streng an und die Sekantensteigungen von $y_i=r_i/D_i$ wachsen streng. Bei 16 gibt es genau vier Vorgänger mit je einer Schicht von 0 bis 3. Für vierdimensionale Lorentzsignatur muss die Differenzenmatrix invertierbar sein, und nach dem Trägheitssatz muss genau eines dieser vier Gewichte negativ sein, die drei übrigen positiv. Sei $k_*$ dieser eine negative Index. Aus den beiden Nullsummen folgt, dass $x_{k_*}$ ein gewichtetes Mittel der drei übrigen $x_i$ ist, mit Gewichten $D_i\beta_i/(-D_{k_*}\beta_{k_*})$. Für einen Randindex ist dies unmöglich. Für einen inneren Index liegt $y_{k_*}$ wegen der strengen Konvexität unter demselben Mittel der $y_i$. Also $Q_{16}=r\cdot\beta>0$. Dies widerspricht der geforderten negativen Uhrnorm.

**Quantitative Gegenprobe.** Bei unabhängiger Bernoulli-Ausdünnung mit Behaltewahrscheinlichkeit $p$ und festem Ziel hat die gemittelte Schichtregel bis auf einen gemeinsamen positiven Faktor die Form

$$
\beta_n(p)=\sum_{m=0}^{\min(n,3)} b_m {n\choose m}p^m(1-p)^{n-m}.
$$

Für die richtige Signatur an 16 kommt wegen der Vorzeichen der vier ersten Polynome nur $p\in[0{,}038;0{,}0554]\cup[0{,}516;0{,}844]$ in Frage. Diese Intervalle sind äussere Einschliessungen. Im zweiten ist $Q_{16}>15{,}32$. Im ersten ergeben die Bernstein-Koeffizienten auf dem ganzen Intervall $Q_{19}-6Q_{16}<-1{,}22$ und $Q_{21}-16Q_{16}<-1{,}64$. Für $Q_{16}<0$ folgt $|Q_{21}|>16|Q_{16}|$ bei ebenfalls negativem $Q_{21}$. Die beste gemeinsame positive Skalierung zweier negativer Werte mit Beträgen $u<v$ hat maximalen Fehler $(v-u)/(v+u)$ zum Ziel $-1$. Bei $Q_{16}\ge0$ ist der Fehler mindestens eins. Damit gilt unter der Signaturbedingung für jeden gemeinsamen Faktor $a>0$

$$
\max_{j\in\{16,21\}}|1+aQ_j|>15/17.
$$

Das ist eine Schranke für die dimensionslose **quadratische Uhrnorm** einer speziellen Auslese. Sie ist weder ein Fehler einer physikalisch gemessenen Zeit noch eine allgemeine Genauigkeitsschranke für gekrümmte Metriken.

## 7. Reichweite und nächste Entscheidung

Die Ableitung einer normierten Zeitkomponente gelingt. Eine über den betrachteten endlichen Bereich konstante, zur Ordnung passende Lorentzmetrik scheitert mit der direkten X6-Form. Auch eine andere überall gleiche reine Schichtregel kann die gemeinsame Uhrnorm bei geforderter 4D-Signatur nicht halten. Damit ist ein weiterer Suchlauf nur über gemeinsame Koeffizienten für dieses Ziel entbehrlich.

**Vorgeschlagener Anschlussversuch.** An den beiden stationären Lösungen die linearisierte Antwort auf getrennte lokale Quellen berechnen. Zeitvariation, Gewichtsvariation und Randreaktion getrennt protokollieren. Eine retardierte Antwort braucht eine begründete Vorwärtsvorschrift. Falls eine solche Vorschrift vorliegt, aus einem Teil der Laufzeiten örtliche Kegel bestimmen und zusätzliche, zurückgehaltene Laufzeiten und Ordnungsrelationen vorhersagen. Bei fehlender eindeutiger retardierter Antwort ist zuerst deren Auswahl zu klären. Eine ortsabhängige Reskalierung auf den Sollwert wäre keine unabhängige Prüfung.

Offen bleiben die Erzeugung der Ordnung, ein Verfeinerungsgesetz, der physikalische Arealradius, die Masseneichung, der Kollaps und der Kontinuumsgrenzwert. N25 und N26 bilden keine Dichtefolge. Es wurde kein neuer P3-Radius freigegeben. **P3 bleibt auf HOLD.** Die neue Prüfung ist eine interne, computerunterstützte Herleitung mit rationalen Zertifikaten. Der ergänzende [Lean-Nachweis mit Mathlib](lean/README.md) prüft den normierten Ansatz ab den ausgewiesenen Eingangsintervallen. Die Existenz der vollständigen stationären Lösungen stützt sich auf die Vorstudie. Eine unabhängige Replikation steht aus.

## Quellen und Reproduzierbarkeit

- [#527 · Autonomie 5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/9860f9260ba0751a45d2a910b72eabd3e268b202/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1) liefert das Modell, die früheren Intervallboxen und die beiden Existenzzeugen.
- [#528 · Metrikprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/09e7346f6655ebe0564e0c0f2d2b107583173957/research/rax_cqg/dust_collapse/p3_emergente_metrik_bd_randterme_v0_1) liefert den Eingabeauszug und die frühere Signaturschranke.
- [#531 · Poisson und Staubrand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/fb401c74393073d655ebd87b0cfebda7af9de3d5/research/rax_cqg/dust_collapse/p3_poisson_metrik_rand_v0_1) untersucht den Messoperator bei vorgegebener Geometrie.
- [Benincasa und Dowker, 2010](https://arxiv.org/abs/1001.2725), [Belenchia, Benincasa und Dowker, 2016](https://arxiv.org/abs/1510.04656) und [Surya, 2019](https://arxiv.org/abs/1903.11544) geben den fachlichen Hintergrund zu retardierten Operatoren, bedingten Mittelwertgrenzen und kausalen Mengen. Die endlichen X6-Ausschlüsse sind Resultate der vorliegenden Rechnung.

Das Prüfarchiv enthält die Eingaben, Rechenprogramme, alle vier Ergebnistabellen, die Herleitung und eine SHA-256-Prüfliste. Nach dem Entpacken im Paketverzeichnis prüft `python3 -I -B -S verify.py --full` auch die verwendeten Vorstudien. Die Beweistexte begründen die analytischen Schlüsse aus den überprüften Ungleichungen.
