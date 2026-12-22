# I1.8 · Eindeutigkeit der beiden Endverknüpfungen

## 1. Welche Grössen festgehalten werden

Wir verwenden die in [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md) kalibrierte Ordnung und die dortigen Quellen. Ein Stamm N25 bzw. N26 enthält zunächst einen Ausgang T. Wir entfernen T und belassen die Ordnung auf den übrigen Ereignissen. Die bisherige strikte Vergangenheit von T heisst $P_*$. Ihre maximalen Elemente sind in N25 nur 23 und in N26 die vier Ereignisse 11, 13, 23, 24. Als Referenzzeit verwenden wir $t_*=t_T$ und als Gesamtgewicht $w_*=2^{-20}$.

**Innere Felder fest.** Alle Zeiten und Gewichte auf dem Stamm vor T ausser bei 8, 9, 10 bleiben genau so, wie I1.6 sie gesetzt hat. Das gilt für die tatsächlichen Polynome vierten Grades. Der Beweis gilt ebenso bei Verwendung der exakten I1.6-Referenzlösung. Die beiden Lesarten werden nicht gemischt. In der ersten werden die alten vorgeschriebenen Gleichungen mit Restbetrag unter $7\cdot10^{-21}$ erfüllt, in der zweiten exakt. Für den Vergleich sind die Sollwerte der Reaktionen in beiden Ordnungen jeweils gleich.

Wir setzen zwei neue unvergleichbare maximale Ausgänge A und B ein. Jeder darf ein beliebiges nach unten abgeschlossenes Vorgängerideal des Stamms erhalten, einschliesslich der leeren Menge. Die beiden Ideale dürfen gleich sein. Bei der Zählung bleiben die Ereignisse des Stamms bezeichnet. Nur der Tausch der beiden Ausgänge wird für die Zählung identifiziert. Es wird weder verlangt, dass ein Ausgang $P_*$ beibehält, noch, dass die früheren gemeinsamen Kinder an beide Ausgänge angeschlossen sind. Ausgänge A und B dürfen verschiedene, mit ihrer eigenen Vergangenheit verträgliche Zeiten $\tau_A,\tau_B$ haben. Ihre Gewichte sind $\lambda w_*,\mu w_*$ mit $\lambda,\mu>0$ und $\lambda+\mu=1$. Auch die Zeiten und Gewichte an 8, 9, 10 dürfen sich ändern.

## 2. Satz und Rückrichtung

Für jede vorgeschriebene Reaktionszeile sei $e_i=(J_i^{\rm neu}-J_i^{\rm alt})/w_*$. Setze $\eta=\max_i |e_i|$, $\kappa=1/50$ und $p=\min(\lambda,\mu)$.

**Satz.** Bei $\eta\le \kappa p$ haben beide Ausgänge das ursprüngliche Vorgängerideal $P_*$. Insbesondere gilt dies für jede exakt verträgliche Fortsetzung einer exakten Referenz mit positiven Anteilen. Bei zwei zugelassenen Restbeträgen von jeweils höchstens $7\cdot10^{-21}$ genügt

$$
p\ \ge\ \frac{2\cdot 7\cdot 10^{-21}}{\kappa w_*}=7{,}340032\cdot10^{-13}.
$$

Für die hälftige Teilung von I1.7 übersteigt bei jeder anderen Elternwahl mindestens ein neuer vorgeschriebener Restbetrag $w_*/100-7\cdot10^{-21}>9{,}5367\cdot10^{-9}$. Der Abstand betrifft die Reaktionsgleichungen. Die Toleranz eines einzelnen Gewichts ist eine andere Grösse.

**Existenz.** Mit $P_A=P_B=P_*$, $\tau_A=\tau_B=t_*$ und den alten Daten an 8, 9, 10 addieren sich beide Endbeiträge exakt zum alten Beitrag. Die übrigen Spalten bleiben unverändert. Bei gleicher Elternwahl wirkt allgemein nur die gewichtete mittlere Endzeit. Eine Eindeutigkeit aller Randwerte folgt hieraus nicht.

Die Untergrenze für $p$ ist hinreichend. Bei endlicher Resttoleranz kann sie nicht ersatzlos entfallen. [entscheidung.py](entscheidung.py) setzt in N26, L, $D=1941,a=0,W=2049$ am zweiten Ausgang die Eltern 11, 23, 24. Bei unveränderter Endzeit und Anteil $\mu=2^{-60}$ bestehen alle Resttests. Bei $\mu=1/2$ ist ein Rest grösser als $1{,}72\cdot10^{-5}$. Das kleine Gewicht liefert keinen exakten Nullrest.

## 3. Reduktion auf wenige Reaktionszeilen

Für ein Ideal P und ein Ereignis i darin bezeichne $c_i(P)$ den Schichtwert $(1,-9,16,-8,0)_{\min(h,4)}$ mit $h=|\{j\in P:i\prec j\}|$. Für $i\notin P$ gelte null. Keine der alten Sonderkorrekturen betrifft die beiden Endspalten oder einen Eintrag in die Spalten 8, 9, 10. Schreibe $a_i=c_i(P_A)$, $b_i=c_i(P_*)$, $c_i=c_i(P_B)$. Für die alten inneren Zeilen gilt

$$
 e_i=a_i\lambda(\tau_A-t_i)+c_i\mu(\tau_B-t_i)-b_i(t_*-t_i)+L_i,
$$

$$
 L_i=\frac{1}{w_*}\sum_{j=8}^{10}c_{ij}
 \left[\Delta(w_jt_j)-t_i\Delta w_j\right].
$$

Die [Modellgleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md) liefern dies durch Subtraktion, weil kein neuer Ausgang Vorgänger eines alten Ortes wird. Selbst wenn einer der offenen Orte Vorgänger eines Ausgangs ist, bleiben die genannten drei alten Spalten gleich.

Die Zeilen 4, 6, 21 und die gemeinsamen Kinder haben $L_i=0$. Die Zeilen $11,16,17$ tragen in Richtung 8, 9, 10 dieselben drei Koeffizienten $(-8,0,0)$. Die Zeilen $18,19,22$ tragen $(-9,16,-8)$. Innerhalb jeder Dreiergruppe ist $L_i$ daher eine einzige affine Funktion von $t_i$. Für das geordnete Tripel $(i,j,k)$ bilden wir

$$
 y_i=1,\qquad y_j=\frac{t_k-t_i}{t_j-t_k},\qquad y_k=\frac{t_i-t_j}{t_j-t_k}.
$$

Es gelten $\sum y=0$ und $\sum y t=0$, also $\sum yL=0$. Der Fehler der Zeilenkombination ist höchstens $\eta\sum |y|$. Die Nenner sind in sämtlichen geprüften Hüllen von null getrennt. Wir brauchen keine Grenzen für die Änderungen der drei offenen Ausgänge.

**Zeiten.** Die gemeinsamen Kinder sind $C=\{23\}$ bzw. $\{23,24\}$. Ihre Zeit ist $u=t_{23}$. Die Gleichheit bei zwei Kindern folgt bei den gespeicherten Polynomen aus Koeffizientengleichheit, bei exakter Lösung aus Vertauschbarkeit und Eindeutigkeit der Referenz. Schreibe $H=t_*-u$ und $d=u-t_{21}$. Die [rationalen Zeithüllen](starre.py) folgen aus den eingefrorenen Polynomen im gesamten Würfel mit Zuschlag $6\cdot10^{-20}$ für die exakte Lösung gemäss [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1d186b008d35c2487e3d28521b56f591a82457a0/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/zertifikat.py). Insbesondere gelten $H>1{,}9$, $d>1{,}22$, $u-t_6>2{,}5$, $u-t_{11}>1{,}7$, $u-t_{18}>1{,}4$.

## 4. Beide Ausgänge müssen alle Kinder enthalten

Im Ideal eines Ausgangs wirkt jedes enthaltene Kind mit Koeffizient 1. Fehlt eines bei beiden, ist sein Fehlerbetrag H. Bei 21 lautet der Endkoeffizient für null, eins und zwei enthaltene Kinder jeweils $1,-9,16$, sofern 21 enthalten ist, sonst 0.

**N25.** Falls nur A das Kind hat, ist $\lambda(\tau_A-u)=H+\delta$ mit $|\delta|\le\eta$. In Zeile 21 bleibt $9\mu d-9\delta$ zuzüglich eines nichtnegativen B-Beitrags. Es müsste $9\mu d\le10\eta$ gelten, im Widerspruch zu $9d>10\kappa$.

**N26, getrennte Kinder.** Erhält jeder Ausgang ein anderes einzelnes Kind, sind beide Beiträge bei 21 negativ. Das alte Ziel $16(H+d)$ ist positiv und übersteigt die Fehlerschranke.

**N26, A mit beiden und B mit einem Kind.** Das nur bei A vorhandene Kind gibt $\lambda(\tau_A-u)=H+\delta$ vor. Bei 21 verbleibt $16\delta-25\mu d-9\mu(\tau_B-u)$. Der letzte Term ist negativ. Es folgt der Widerspruch $25\mu d\le17\eta$.

**N26, A mit beiden und B ohne Kind.** Fehlt 21 bei B, ergibt sich ebenso $16\mu d\le17\eta$, was ausgeschlossen ist. Es bleibt der Fall, in dem B zwar 21, aber kein gemeinsames Kind enthält. Die beiden Reaktionen liefern

$$
 \lambda(\tau_A-u)=H+\delta,\qquad
 \mu(\tau_B-t_{21})=16\mu d+\delta_{21}-16\delta,
 \qquad |\delta|,|\delta_{21}|\le\eta.
$$

Setzt man dies in jede Zeile aus Abschnitt 3 ein, ist deren Endbeitrag gleich

$$
 \alpha_i+\mu\beta_i+(a_i-16c_i)\delta+c_i\delta_{21},\qquad
 \alpha_i=(a_i-b_i)(t_*-t_i),\quad
 \beta_i=(c_i-a_i)(u-t_i)+15c_i d.
$$

Für eine Einheitszeile ohne offenen Beitrag oder eine eliminierende Kombination y muss daher

$$
 0\in\alpha+\mu[\beta-E,\beta+E],\quad
 \alpha=\sum y_i\alpha_i,\quad\beta=\sum y_i\beta_i,\quad
 E=\kappa\sum |y_i|(1+|a_i|+17|c_i|)
$$

gelten. Hier wurde $\eta\le\kappa\mu$ verwendet, ohne durch eine unbekannte Zeit zu teilen. Der Prüfer schliesst $\alpha,\beta$ und E rational ein. Enthält der Intervallfaktor von $\mu$ keine Null, schneiden wir das zulässige Intervall für $\mu$ mit dem Quotienten aus $-\alpha$ und diesem Faktor. Ansonsten wird nur ein sicherer Widerspruch über die gesamte Restmenge akzeptiert. Die Extremwerte 0 und 1 sind ausgeschlossen. Von $18\cdot36=648$ Möglichkeiten scheitern 552 bereits in Zeile 6, 80 weitere in Zeile 4 und die letzten 16 an der Kombination aus 11, 16, 17. Dies ist eine vollständige Intervallprüfung ohne Rasterung von $\mu$ oder der Uhren.

## 5. Wenn alle Kinder bei beiden Ausgängen liegen

Die Kinderzeile liefert nun $|\lambda\tau_A+\mu\tau_B-t_*|\le\eta$. Deshalb trägt in jeder Zeile der alte Endkoeffizient $b_i$ nach Abzug des gemeinsamen Mittelwerts höchstens $|b_i|\eta$ zum Fehler bei. Ausserdem sind beide Uhren strikt grösser als u.

Unter den 18 Idealen pro Stamm, die alle Kinder enthalten, ist in N25 der alte Koeffizient $b_4=-9$ der kleinste. In N26 ist zuerst $b_6=-8$ der kleinste und danach, unter allen verbliebenen Idealen, $b_4=0$ der grösste Wert. Alle möglichen Abweichungen haben im jeweiligen Schritt dasselbe Vorzeichen und sind ganzzahlig. Ein abweichender Ausgang würde deshalb mindestens $p(u-t_i)$ beitragen, mehr als $(1+|b_i|)\eta$. Es bleiben folgende Möglichkeiten, jeweils zusätzlich zu den Kindern und ihrer Vorgeschichte.

| Stamm | Zusätzliche Orte vor einem Ausgang |
| --- | --- |
| N25 | keine oder nur 18 |
| N26 | 11 und 13 oder 11 und 12, jeweils optional mit 18 |

In N26 haben die Zeilen 16 und 17 bei diesen Idealen stets den Endkoeffizienten 0. Bei der Alternative mit 12 wechselt er in Zeile 11 von 1 auf $-9$. Nach der Kombination mit 16 und 17 wäre somit $10p(u-t_{11})\le(1+\sum |y|)\eta$ nötig. Die Zeithüllen schliessen das aus.

In beiden Stämmen kann jetzt höchstens noch 18 hinzukommen. Zeile 18 wechselt dann von 0 auf 1. Die beiden Zeilen 19 und 22 haben unveränderte, gleiche Endkoeffizienten. Nach Elimination mit 19 und 22 bliebe mindestens $p(u-t_{18})$ zu erklären. Der zugelassene Fehler beträgt höchstens $(\sum |y|+|b_{19}|(|y_{19}|+|y_{22}|))\eta$. Auch dies reicht nicht. Folglich stimmen beide Ideale mit $P_*$ überein.

## 6. Vollständige Zählung und Kausalität

Der Prüfer geht die Orte in einer linearen Erweiterung durch und lässt einen Ort genau dann zusätzlich zu, wenn seine Vorgänger schon enthalten sind. Jedes Ideal entsteht auf einem einzigen Pfad. Die Anzahl ungeordneter Paare mit Wiederholung beträgt für M Ideale $M(M+1)/2$.

| Stamm | Ideale | Paare | Ohne vollständige Kinderabdeckung | Beide Enden enthalten alle Kinder | Davon möglich |
| --- | ---: | ---: | ---: | ---: | ---: |
| N25 | 452 | 102 378 | 94 395 | 171 | 1 |
| N26 | 488 | 119 316 | 110 361 | 171 | 1 |

Zwischen den letzten beiden Prüfklassen liegen 7 812 bzw. 8 784 Paare, in denen alle Kinder insgesamt, aber nur teilweise an beiden Enden vorkommen. Die Zahlen beschreiben den Suchraum und keine Wahrscheinlichkeiten.

Der Satz ist eine Konsistenzbedingung für alte innere Felder. Er prüft global, welche Fortsetzungen diese erhalten. Die Ausführung braucht den globalen Test nicht bei jeder Geburt. [bindung.md](bindung.md) leitet die Entscheidung aus zwei vorhandenen Beträgen bei 15 ab und zeigt, wie die Ursprünge später lokal erkannt werden. Sind die übrigen inneren Felder frei, greift der [Gegenbeweis aus identischen frühen Eingaben](vergangenheit.md). Die alte Kalibrierung enthält bereits die Information über die Referenzordnung. Eine autonome physikalische Erklärung dieser Kalibrierung bleibt offen.
