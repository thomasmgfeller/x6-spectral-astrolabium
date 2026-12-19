# Welche Art von Last kann ein vorbereiteter Speicher ausgleichen?

## Die verschiedenen Prüfbedingungen

Die bisherigen Felder $x$ haben einen festen Wert $x_0$. Die alten inneren Gleichungen werden nach der Variation weiter verlangt. Wir schreiben $\Phi$ für das zusätzliche statische Potential mit umgekehrtem Vorzeichen zur Zusatzwirkung. Für eine alte Zeit ist die Reaktionsänderung $R=-\Phi_x$. In den folgenden Ableitungen meint $x$ die jeweils untersuchten alten Koordinaten. Bei einer vorgegebenen offenen Randreaktion ist die entsprechende Bedingung getrennt zu formulieren.

Alle Geräteeinstellungen und der Anfangszustand werden vor der Lastwahl festgelegt. Ein Gerät darf die Menge zulässiger Lasten kennen. Sein früher Zustand darf nicht davon abhängen, welche Last tatsächlich gewählt wird. Nach der Wahl darf sich ein kausal erreichter Speicher verändern.

Man muss drei Fragen trennen.

1. Ist $w$ ein vorgegebener Eingang oder wird auch nach $w$ frei variiert?
2. Werden zwei einzelne Werte oder sämtliche Werte eines offenen Intervalls verlangt?
3. Gilt der Ausgleich nur im stationären Endzustand oder während des ganzen Versuchs?

Eine glatte stationäre Elimination liefert noch keine dynamische Entwicklung. Eine positive gespeicherte Energie allein macht die Hesse-Matrix des gesamten stationären Problems nicht positiv definit.

## Das einfache Ziel mit freiem Gewicht

Seien $t=t_z$ die neue Uhr, $s$ die weiteren Speichergrössen und

$$
\Phi(x,t,s,w)=U(x,t,s)+w L(x,t),\qquad L=F_z/2 .
$$

Die stationären Gleichungen für den Speicher lauten $U_s=0$. Angenommen, die feste Präparation bestimmt daraus für gegebenes $(x,t)$ eindeutig $s=S(x,t)$, ohne einen zusätzlichen Eingang. Dies gilt etwa bei einer eindeutig minimierenden Speicherlage. Dann verlangt ein freies Gewicht $L=0$. Zu jeder zulässigen einfachen Uhrwurzel gibt es höchstens einen Wert

$$
w=-\frac{U_t(x_0,t,S(x_0,t))}{L_t(x_0,t)} .
$$

Bei der alleinigen alten Vergangenheit $J^-[18]$ gibt es unter den geprüften Monotoniebedingungen genau eine solche Wurzel $t_*$. Zwei verschiedene freie positive Gewichte sind damit ausgeschlossen. Hält man trotzdem an derselben Uhrwurzel fest, so unterscheiden sich die alten Restreaktionen bei 18 für zwei Lasten um $(w_2-w_1)(t_*-t_{18})$. Mindestens eine hat Betrag $\ge |w_2-w_1|(t_*-t_{18})/2$. Ohne die Gleichung $L=0$ darf sich die neue Uhr mit dem Eingang ändern.

Diese Argumentation scheitert bei einer zusätzlichen unmittelbaren Gewichtskopplung im Speicher, mehreren nicht eindeutig ausgewählten Speicherlagen oder einer anderen Lastgleichung. Eindeutigkeit allein für das volle Problem bei jeweils festem $w$ ersetzt die geforderte Eindeutigkeit bei $(x,t)$ nicht.

## Stationäre Elimination und die Antwort am alten Anschluss

Allgemeiner seien $y$ alle frei eingestellten neuen Variablen ausser $w$, und $\Phi(x,y,w)$ sei zweimal stetig differenzierbar. Auf einem glatten Zweig $\Phi_y=0$ mit invertierbarer Matrix $H=\Phi_{yy}$ schreiben wir

$$
V(x,w)=\Phi(x,Y(x,w),w),\qquad R=-V_x,\qquad Q=V_w .
$$

Das implizite Differenzieren und die Kettenregel ergeben

$$
Y_w=-H^{-1}\Phi_{yw},\qquad
Q=\Phi_w,\qquad
Q_w=\Phi_{ww}-\Phi_{wy}H^{-1}\Phi_{yw},\qquad
R_w=-\partial_x Q .
$$

Alle partiellen Ableitungen von $\Phi$ werden am gleichen Punkt ausgewertet. Die Änderung der eliminierten Speicherlage gehört zur Antwort. Die rohe Paarableitung bei eingefrorenem Speicher wäre eine andere Grösse.

Verlangt man $R(x_0,w)=0$ auf einem offenen Intervall, so verschwindet dort die reduzierte lineare Antwort $R_w$ am geprüften Anschluss. Ein interner Messwert $Y$ oder die gespeicherte Energie kann trotzdem von $w$ abhängen. Aus zwei einzelnen Nullwerten folgt lediglich $\int_{w_1}^{w_2}R_w\,dw=0$, wenn ein glatter Zweig dazwischen existiert. Eine verschwindende Ableitung an den Endpunkten folgt daraus nicht.

Wird $w$ zusätzlich frei variiert, gilt $Q=0$. Auf einer offenen Familie solcher Lösungen ist $V$ in $w$ konstant und $Q_w=0$. Der volle stationäre Hesse-Block in $(y,w)$ hat dann die Nullrichtung $(Y_w,1)$. Das schliesst eine isolierte reguläre Lösung für jeden Wert der Familie unter denselben Eingaben aus.

## Zwei verschiedene freie Gewichte auf einem stabilen Zweig

Für ein in der Last affines Potential $\Phi=U(x,y)+w L(x,y)$ und $H$ positiv definit gilt sogar

$$
Q_w=-\chi,\qquad
\chi=L_y^\top H^{-1}L_y\ge0 .
$$

**Satz.** Zwei verschiedene Gewichte $w_1<w_2$ mit $Q(w_1)=Q(w_2)=0$ sind auf ein und demselben durchgehend stabilen Zweig unmöglich, sobald $L_y$ auch nur an einer Stelle ungleich null ist. Es genügt insbesondere eine einfache Uhrwurzel an einem der Endpunkte.

**Beweis.** Aus $Q(w_1)-Q(w_2)=\int_{w_1}^{w_2}\chi\,dw$ folgt wegen Stetigkeit und Nichtnegativität $\chi=0$ auf dem ganzen Intervall. Dann gelten $L_y=0$ und $Y_w=0$. Bei gleichen alten Reaktionen an beiden Enden folgt ferner $(w_2-w_1)L_x=0$. In diesem Ausnahmefall hat der Lastterm weder eine neue noch eine untersuchte alte Feldableitung. Für nicht exakt gelöste Endpunkte ist mindestens eines der beiden Residuen $|Q(w_i)|$ so gross wie die Hälfte des Integrals.

Auch ohne eine Zweigannahme gilt ein Ausschluss, wenn beide Speicherlagen globale Minima in $y$ auf demselben offenen zulässigen Gebiet sind. Bei $L(x_0,y_1)=L(x_0,y_2)=0$ liefert gegenseitiges Einsetzen $U(x_0,y_1)=U(x_0,y_2)$. Jeder der beiden Punkte ist dann bei beiden Lasten ein globales Minimum. Subtraktion der beiden Stationaritätsgleichungen am selben Punkt zeigt $L_y=0$. Die inneren Uhrwurzeln im S1-Test mit $L_t\ne0$ scheiden aus. Wenn man gerade die zulässigen Mengen mit $w$ verändert, ist das gegenseitige Einsetzen gesondert zu begründen.

Ein weiterer Test gilt für ein gemeinsames Minimum in $(y,w)$. Der quadratische Block

$$
\begin{pmatrix}H&L_y\\L_y^\top&0\end{pmatrix}
$$

ist bei $L_y\ne0$ indefinit. Denn zu einem Richtungsvektor $d$ mit $L_y^\top d\ne0$ kann die Gewichtskomponente mit beliebigem Vorzeichen und Betrag hinzugefügt werden. Ein stationärer Sattelpunkt bleibt algebraisch möglich. Die S1-Wirkung fordert selbst kein Minimum.

## Scharfe Grenze für zwei getrennte lokale Minima

Die blosse lokale Stabilität bei jedem der zwei isolierten Gewichte genügt nicht. Wähle eine reguläre Koordinate $u=L(x,t)$, zwei verschiedene $0<w_1,w_2<1$ und

$$
c(s)=w_1+(w_2-w_1)(3s^2-2s^3),\qquad
\Phi=w u+\frac12(u-c(s))^2+4s^2(s-1)^2 .
$$

Bei $(u,s,w)=(0,0,w_1)$ oder $(0,1,w_2)$ verschwinden alle ersten Ableitungen einschliesslich der alten Reaktionen. Der Hesse-Block in $(u,s)$ ist diagonal mit Einträgen $1$ und $8+c(s)c''(s)>2$. Dennoch gilt $L_u=1$. Die Punkte liegen auf verschiedenen lokal stabilen Zweigen. Das Beispiel stellt zwei stationäre Möglichkeiten dar. Ein Mechanismus der späteren Auswahl aus einem gemeinsamen Anfangszustand ist damit nicht angegeben.

## Energie bei vorgeschriebenem Gewicht

Wird $w$ von aussen festgelegt, ist $Q=0$ keine Pflichtgleichung. Auf dem obigen stabilen affinen Zweig bei festen $x$ gilt

$$
\frac{dV}{dw}=L,\qquad
\frac{dU}{dw}=U_y^\top Y_w=-w\,\frac{dL}{dw}=w\chi.
$$

Die zweite Gleichung zählt die Änderung des Anteils $U$ ohne Lastwechselwirkung. Sie ist eine statische Identität. Eine dynamische Energiebilanz braucht zusätzlich Trägheit, Dissipation und die Arbeit an sämtlichen Eingängen. In der separaten Konstruktion in Speicher.md sind diese Grössen angegeben.

## Dynamischer Ausschluss bei unmittelbarer Lastantwort

Seien nach der Elimination aller algebraischen Variablen der dynamische Zustand $s$, die Entwicklungszeit $\tau$ und die vollständige Reaktionsänderung einer alten Pflichtzeile durch

$$
\dot s=f(\tau,s,w),\qquad R=A(\tau,s)+B(\tau,s)w
$$

gegeben. Die Funktionen seien stetig und lokal Lipschitz in den Zustands- und Eingangsvariablen. Es gebe keinen weiteren wählbaren Eingang. Solange $B\ne0$ ist, kann von demselben Anfangszustand aus **höchstens ein** stetiges Lastprofil $R=0$ während des gesamten Versuchs erfüllen.

Denn $w=-A/B$ ist dann eindeutig bestimmt. Einsetzen in die Zustandsgleichung ergibt eine lokal eindeutige Differentialgleichung ohne verbleibenden freien Eingang. Zwei verschiedene Profile würden deren Eindeutigkeit verletzen. Bei bloss lokal eindeutiger Auflösung einer nichtlinearen Reaktion nach $w$ gilt der Schluss auf demselben regulären Zweig bis zum ersten Verlust dieser Auflösbarkeit.

Für eine direkte S1-Last mit festem oder rein dynamischem $t_z$ und einem zusätzlichen Gegenbeitrag ohne direkte Abhängigkeit von $w$ ist $B=t_z-t_{18}>0$. Eine augenblicklich algebraisch verstellbare Uhr muss dagegen zuerst eliminiert werden. Dass die rohe Lastspalte positiv ist, sagt dann nichts über den dafür massgeblichen Koeffizienten. In der Konstruktion in Speicher.md verschwindet die reduzierte Lastableitung am gemeinsamen Startpunkt. Die beiden Verläufe können sich dort trennen.

### Quantitative Form

Seien $|B|\ge b_0>0$, $|w|\le W$ und $L_A,L_B,L_s,L_w$ gemeinsame Lipschitzkonstanten von $A,B$ in $s$ sowie von $f$ in $s,w$ im betrachteten Bereich. Setze $C=L_A+WL_B$, $\gamma=L_s+CL_w/b_0$ und $\psi(T)=\int_0^T e^{\gamma t}dt$. Für zwei Verläufe mit denselben Anfangsdaten gilt auf $[0,T]$

$$
\max_{i=1,2}\|R_i\|_\infty
\ge \frac{b_0\,\|w_2-w_1\|_\infty}{2(1+C L_w\psi(T)/b_0)} .
$$

In der Tat gilt punktweise $b_0|\Delta w|\le|\Delta R|+C|\Delta s|$. Einsetzen in die Differenz der Zustandsgleichungen liefert fast überall $(|\Delta s|)'\le\gamma|\Delta s|+(L_w/b_0)\|\Delta R\|_\infty$. Integration mit dem Faktor $e^{-\gamma t}$ ergibt $\|\Delta s\|_\infty\le (L_w/b_0)\psi(T)\|\Delta R\|_\infty$. Nochmals die erste Ungleichung und die Dreiecksungleichung liefern die Behauptung.

Dieser Ausschluss braucht keine Passivität. Er verlangt durchgehende Erfüllung der alten Gleichung, einen eindeutigen regulären Zustand und den angegebenen unmittelbaren Einfluss der Last. Ein nur stationärer Vergleich zweier Endpunkte erfüllt diese Voraussetzungen nicht automatisch.
