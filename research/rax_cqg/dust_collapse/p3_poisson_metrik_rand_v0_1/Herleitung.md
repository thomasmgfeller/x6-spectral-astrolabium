# Vom Poisson-Prozess zur Metrik am Staubrand

X6 · CST-DUST · Fragen 2 und 3 · 14. Dezember 2026

**Hauptergebnis.** Am vorgegebenen regulären Oppenheimer–Snyder-Rand liefert die vollständige Zählung im radialen Modell die richtige mittlere Masse. Werden die Zwischenereignisse auf jeder Seite separat gezählt, entsteht ein systematischer Zusatz. Bei festem Prüfradius $r$ und $L\to\infty$ gilt

$$
\lim \mathbb E\,\widehat m_{\mathrm{voll}}=M,\qquad
\lim \mathbb E\,\widehat m_{\mathrm{getrennt}}=\frac r4+\frac{3M}{2}.
$$

Der Zusatz $r/4+M/2$ bleibt bei beliebig dichter Streuung erhalten. Bereits im flachen Kontrollfall $M=0$, $r=10$ entsteht die Scheinmasse $5/2$. Auch bei völlig korrekt aufeinander abgestimmter Innen- und Aussenmetrik kann die Schichtzählung somit einen falschen Befund erzeugen.

**Welche Aussage ist bewiesen?** Wir berechnen das Verhalten eines vorgegebenen diskreten Messoperators auf einem Poisson-Prozess. In zwei Dimensionen ist die gekrümmte Referenz der radiale Quotient einer fest vorgegebenen Raumzeit. Die vierdimensionale Rechnung behandelt einen ebenen Schnitt in Minkowski-Raumzeit. Beide Prüfungen trennen die Wirkung der Zählregel von der physikalischen Randgeometrie. Die Entstehung des Staubs, der Uhr und der Geometrie aus der X6-Dynamik bleibt offen.

## 1 · Was zufällig ist {#prozess}

Wir wählen ein messbares, endliches Fenster $D$ in der Vergangenheit des Messpunkts $o$, mit Volumenmass $dV$, $0<W=\int_D dV<\infty$. Die folgenden Gleichungen gelten auch für ein ortsabhängiges Volumenelement. Setze $\mu=dV/W$, $z=\rho W$ mit physischer Dichte $\rho>0$.

1. Die Zahl $P$ der Punkte im Fenster hat Verteilung $\Pr(P=n)=e^{-z}z^n/n!$.
2. Bedingt auf $P=n$ sind die Lagen $Y_1,\ldots,Y_n$ unabhängig mit gemeinsamem Gesetz $\mu$.
3. Der Auslesepunkt $o$ ist fest eingesetzt. Er bleibt bei jeder Ausdünnung erhalten. Die physikalischen Volumenmasse sind diffus. Zufällige Doppelpunkte und Treffer auf der Trennfläche haben Wahrscheinlichkeit null.

Formal verwenden wir die disjunkte Vereinigung der Räume $D^n$, einschliesslich der leeren Konfiguration. Ihr Mass ist die Summe der Produktmasse $\mu^{\otimes n}$ mit den obigen Poisson-Gewichten. Die Reihenentwicklung von $e^z$ gibt Gesamtmasse eins und $\mathbb EP=z$. Die Etiketten dienen der Integration. Die ausgewerteten Summen sind permutationsinvariant.

Für jedes messbare $f$ mit $0\le f\le1$ ist das erzeugende Funktional

$$
\begin{aligned}
\mathbb E\prod_{i=1}^{P} f(Y_i)
 &= e^{-z}\sum_{n=0}^\infty\frac{z^n}{n!}
    \left(\int_D f\,d\mu\right)^n\\
 &=\exp\left(\rho\int_D(f-1)\,dV\right).
\end{aligned}
$$

Setzt man $f=t_i$ auf disjunkten Mengen $D_i$ und sonst eins, erhält man das Produkt $\prod_i\exp(\rho V(D_i)(t_i-1))$. Durch Koeffizientenvergleich sind die Punktzahlen auf den disjunkten Mengen unabhängige Poisson-Zahlen. Auf überlappenden Mengen ist die Kovarianz $\rho V(D_1\cap D_2)$, wie die Zerlegung in drei disjunkte Teile zeigt.

**Lean 4.** `PPP.process_prob`, `PPP.length_int`, `PPP.pgfl` und `PPP.point_count` prüfen das Wahrscheinlichkeitsmass, die Integrierbarkeit, das Funktional und die Verteilung auf jeder messbaren Teilmenge. Die Folgerung zur gemeinsamen Verteilung durch Koeffizientenvergleich ist hier analytisch ausgeführt.

## 2 · Der zufällige Vorgänger {#mecke}

Für einen Vorgänger $y$ ist $J_y$ die Menge der berücksichtigten Zwischenpunkte. Die Relation $\{(y,x): x\in J_y\}$ sei messbar. In der vollen Rechnung ist $J_y=\{x:y\prec x\prec o\}\cap D$. In der getrennten Rechnung bleibt nur die Seite von $y$. Setze $V_y=V(J_y)$ und $\eta=\sum_i\delta_{Y_i}$.

Für die Quelle $Y_i$ lautet die Zahl der Zwischenpunkte $n_i=(\eta-\delta_{Y_i})(J_{Y_i})$. Diese Schreibweise schliesst eine Selbstzählung konstruktiv aus. Anstelle einer Bedingung auf einen Treffer am exakten Punkt $y$ summieren wir alle möglichen Quellen. Für eine integrierbare messbare Auswertung $H$ ergibt Symmetrie

$$
\begin{aligned}
\mathbb E\sum_i H(Y_i,\eta-\delta_{Y_i})
&=\sum_{n\ge1}\frac{e^{-z}z^n}{n!}\,n
\int_D\mathbb E_{n-1}H(y,\eta_{n-1})\,d\mu(y)\\
&=z\int_D\sum_{m\ge0}\frac{e^{-z}z^m}{m!}
          \mathbb E_mH(y,\eta_m)\,d\mu(y)\\
&=\rho\int_D\mathbb E H(y,\eta)\,dV(y).
\end{aligned}
$$

Hier besteht $\eta_m$ aus $m$ unabhängigen Punkten. Der zweite Schritt verwendet $m=n-1$ und $n/n!=1/(n-1)!$. Dies ist die reduzierte Mecke-Identität im endlichen Fenster. Bei den nachfolgenden Summanden genügt $\lvert H(y,\cdot)\rvert\le B\lvert g(y)\rvert$ mit $\int |g|\,d\mu<\infty$. Die Absolutsumme ist im Mittel höchstens $zB\int|g|\,d\mu$. Damit sind die Vertauschungen gerechtfertigt.

Unter dem Integral rechts besitzt die Restwolke wieder das ursprüngliche Poisson-Gesetz. Also ist $\eta(J_y)$ für festes $y$ Poisson-verteilt mit Mittel $\rho V_y$. Das ist die entscheidende Begründung des Schichtgesetzes. Eine gleichmässige Auswahl eines Punkts aus einer bereits gezogenen, nichtleeren Wolke würde die Konfigurationen anders gewichten.

**Lean 4.** `PPP.extractPoint_eq` entfernt den jeweiligen Index aus dem Produkt. `PPP.layer_eval`, `PPP.size_bias` und `PPP.mecke` führen die Rechnung für die benötigten Schichtfunktionen aus. Die allgemeine Formel für beliebiges $H$ dient hier dem analytischen Beweis.

## 3 · Ausdünnung und Benincasa–Dowker-Gewichte {#operator}

Jedes Ereignis ausser $o$ erhält genau eine unabhängige Bernoulli-Marke mit Erfolgswahrscheinlichkeit $0<p\le1$. Die wirksame Dichte ist $k=p\rho$. Das erzeugende Funktional der markierten Teilwolke folgt mit $1-p+pf$ unmittelbar aus Abschnitt 1. Ihre Intensität ist $k\,dV$.

Sei $b_j$ das Gewicht einer Quelle mit $j$ strikt inneren Ereignissen. Die analytisch über die Marken gemittelte Schichtfunktion ist

$$
h_p(n)=\sum_{j=0}^n b_j {n\choose j}p^j(1-p)^{n-j}.
$$

Bedingt auf die gesamte ursprüngliche Wolke wird die Quelle selbst mit Wahrscheinlichkeit $p$ behalten. Ihre Marke ist von den Marken ihrer Zwischenpunkte unabhängig. Deshalb steht ein **weiterer Faktor $p$ vor der Summe**. Dieselbe Marke darf in den Intervallen mehrerer Quellen vorkommen. Die Linearität des Erwartungswerts reicht aus. Für $p=1$ gilt exakt $h_1(n)=b_n$.

Für $P_y\sim{\mathrm{Pois}}(\ell)$, $\ell=\rho V_y$, erhält man durch $n=j+m$

$$
\begin{aligned}
\mathbb E\left[{P_y\choose j}p^j(1-p)^{P_y-j}\mathbf 1_{\{P_y\ge j\}}\right]
&= e^{-\ell}\frac{(p\ell)^j}{j!}
   \sum_{m\ge0}\frac{((1-p)\ell)^m}{m!}\\
&= e^{-p\ell}\frac{(p\ell)^j}{j!}.
\end{aligned}
$$

Terme mit $P_y<j$ werden als null definiert. Damit ist $\mathbb E h_p(P_y)=K_b(kV_y)$, wobei $K_b(w)=e^{-w}\sum_j b_jw^j/j!$. Alternativ zählt man bei gegebenen $m$ Restpunkten direkt eine Binomialzahl mit Trefferwahrscheinlichkeit $p\mu(J_y)$. Diese zweite Route verwendet Lean.

### Vom linearen Operator zur quadratischen Messung

Wir wählen die Signatur $(-,+,+,+)$ und schreiben $\Delta U(y)=U(y)-U(o)$. Die Polarisierung

$$
\Gamma_B(U,V)=\tfrac12\big[B(UV)-U(o)B(V)-V(o)B(U)+U(o)V(o)B(1)\big](o)
$$

löscht den Diagonalterm einschliesslich eines lokalen Multiplikationspotentials. Für jede Quelle bleibt die Hälfte des linearen Gewichts mal $\Delta U\,\Delta V$. Für den Kontinuumsoperator $\Box$ folgt aus der Produktregel $\Gamma_\Box=g^{ab}\partial_aU\,\partial_bV$. Die Feldnamen an $\Gamma$ bezeichnen Argumente. Bei Koordinatenfeldern erhält man Einträge der inversen Metrik.

Das Modell gibt die folgenden Schichtgewichte und Vorfaktoren vor. Die Poisson-Verteilung liefert ihre Mittelung. Sie wählt keinen eindeutigen Wellenoperator aus.

| Dimension | Schichten ab $j=0$ | Vorfaktor $\alpha$ nach Polarisierung |
|---|---|---|
| 4 | $1,-9,16,-8$ | $2\sqrt{k}/\sqrt6$ |
| 2 | $1,-2,1$ | $2k$ |

Alle übrigen Gewichte verschwinden. Mit einer deterministischen Quellenmaske $\chi$ und $g=\chi\,\Delta U\,\Delta V$ lautet die gemessene Zufallsgrösse und ihr exakter Erwartungswert

$$
\widehat\Gamma=\alpha p\sum_i g(Y_i)h_p(n_i),\qquad
\boxed{\mathbb E\widehat\Gamma=\alpha k\int_D g(y)K_b(kV_y)\,dV(y)}.
$$

Insbesondere gelten

$$
K_4(w)=e^{-w}(1-9w+8w^2-4w^3/3),\qquad
K_2(w)=e^{-w}(1-2w+w^2/2).
$$

Jede Rohzählung und jede analytisch über die Marken gemittelte Zählung mit gleichem $k$ haben somit denselben Erwartungswert. Ein einmaliges zufälliges Ausdünnen führt wieder zu einer rohen Poisson-Wolke. Das bedingte Mitteln über alle Marken entfernt die bedingte Markenvarianz.

**Lean 4.** `PPP.pois_bin`, `PPP.mark_integral`, `PPP.layer_mean`, `PPP.weighted_mean`, `PPP.bd4_mean` und `PPP.bd2_mean` beweisen die Formeln für messbare Relationen und beschränkte messbare Felder. Der formale Leser verwendet die analytisch gemittelte Markenfunktion. Das zusätzliche Markieren einer konkreten Wolke ist im Paket separat durch vollständige Aufzählung überprüft.

## 4 · Der Rand als physikalische Schnittstelle {#rand}

Unterteile $J_y=J_y^{\mathrm{eigen}}\sqcup J_y^{\mathrm{quer}}$. Für denselben Vorgänger gilt auf **jeder** Wolke $n=n_{\mathrm{eigen}}+n_{\mathrm{quer}}$. Die getrennte Buchführung der Quellensummen ist exakt additiv, solange die Schichtzahlen erhalten bleiben. Werden auch die Zwischenpunkte getrennt, muss man für jede Quelle den Beitrag

$$
\alpha p\,g(y)\big[h_p(n_{\mathrm{eigen}}+n_{\mathrm{quer}})-h_p(n_{\mathrm{eigen}})\big]
$$

zur getrennten Auslese addieren, um die volle Antwort zu rekonstruieren. Wegen der wechselnden Gewichte existiert keine allgemeine Monotonie. Schon bei $p=1$ in vier Dimensionen ändert ein einziger zusätzlicher Zwischenpunkt das Gewicht bei $n=0$ um $-10$, bei $n=1$ um $+25$.

Im Mittel ergibt sich bei identischer Quellenmenge exakt

$$
\mathbb E(\widehat\Gamma_{\mathrm{getrennt}}-\widehat\Gamma_{\mathrm{voll}})
=\alpha k\int_D g\,[K_b(kV_{\mathrm{eigen}})-K_b(k(V_{\mathrm{eigen}}+V_{\mathrm{quer}}))]\,dV.
$$

Bei eingeschränkten Quellen kommt der Wegfall der betreffenden Summanden hinzu. Der grenzüberschreitende Inhalt gehört damit zu den erforderlichen Schnittstellendaten dieses Lesers. Ein physikalischer Oberflächenstress oder ein Randterm der gesamten Gravitationswirkung müsste über eine eigene Dynamik bestimmt werden.

**Lean 4.** `PPP.mask_sum` beweist die Additivität bei erhaltener Zählung pro Konfiguration. `PPP.union_count` und `PPP.glue` prüfen die Rekonstruktion aus disjunkten Teilzahlen.


## 5 · Vier Dimensionen am ebenen Schnitt {#kegel}

### Vom kartesischen Kegel zum Volumenpaar

Wir nehmen das Innere des vergangenen Lichtkegels bis zur Tiefe $A>0$. Seine Zeitschnitte sind Bälle vom Radius $U$, daher $W=\int_0^A4\pi U^3\,dU/3=\pi A^4/3$. Die Ebene $Z=0$ enthält $o$. Setze $u=U/A$, $r_\parallel=\sqrt{X^2+Y^2}/A$, $q=\sqrt{u^2-r_\parallel^2}$ und $t=|Z|/(Aq)$. Bis auf Nullmengen gilt $0<q<u<1$, $0<t<1$.

Eine Rotation und ein tangentialer Lorentz-Boost mit Geschwindigkeit $r_\parallel/u$ bringen den Vorgänger auf die Achse mit positiven Vergangenheitskoordinaten $(Aq,0,0,Aqt)$, gegebenenfalls nach Spiegelung. Der Boost lässt die Trennebene invariant. Ein zweiter Boost mit Geschwindigkeit $t$ in Normalenrichtung bringt den Vorgänger in Ruhe. Die Eigenzeit des Intervalls ist $\tau=Aq\sqrt{1-t^2}$. Die inverse Transformation der Normalenkoordinate ist $Z=(Z'+tS)/\sqrt{1-t^2}$. Die eigene Seite erfüllt daher $Z'\ge-tS$. Beide Transformationen haben Betrag der Jacobi-Determinante eins.

Zum Zeitpunkt $S=\tau s$ hat der Diamant den Kugelradius $\tau b$, $b=\min(s,1-s)$. Die gesamte vierdimensionale Zeitintegration ergibt $V_0=(4\pi/3)\tau^4\int_0^1 b^3ds=\pi\tau^4/24$. Der verlorene Teil hat nach Integration der Kreisscheiben $\pi(b^2-z^2)$ von $ts$ bis $b$ das dimensionslose Kappenvolumen $\pi(b-ts)^2(2b+ts)/3$. Er existiert bis $s=1/(1+t)$. Daher gilt für den verbleibenden Anteil

$$
\begin{aligned}
F(t)&=1-8\int_0^{1/(1+t)}(b-ts)^2(2b+ts)\,ds\\
&=1-\frac{(1-t)^2(1+2t)}{2(1+t)^2},\qquad V_1=F(t)V_0.
\end{aligned}
$$

Die letzte Gleichung folgt durch Integration der beiden kubischen Polynome beidseits $s=1/2$. Es gelten $F(0)=1/2$, $F(1)=1$ und $1-F=O((1-t)^2)$. Die Ebene endet geometrisch nicht am Fenster. Für jeden Vorgänger liegt sein ganzes Intervall innerhalb des betrachteten Kegels.

### Die beiden Integrationsformeln in Lean

In Zylinderkoordinaten ist $r_\parallel |dr_\parallel|=q\,dq$ bei festem $u$ und $d|Z|=Aq\,dt$ bei festem $q$. Der Faktor aus dem Azimut und den beiden Seiten ist $4\pi$. Es folgt $d^4y=4\pi A^4q^2\,du\,dq\,dt$ nach Winkelmittel. Für $\Delta U\Delta V$ lauten die gemittelten Quadrate in Einheiten $A^2$ der Reihe nach $u^2$, $q^2t^2$ und $(u^2-q^2)/2$ für TT, ZZ und XX. YY stimmt mit XX überein. Gemischte Komponenten verschwinden durch Spiegelung bei symmetrischer Zählung.

Integration über $q<u<1$ liefert die drei Gewichte

$$
G_T=\frac{q^2(1-q^3)}3,\qquad
G_Z=t^2q^4(1-q),\qquad
G_X=\frac{q^2(1-q^3)}6-\frac{q^4(1-q)}2 .
$$

Damit ist für jede stetige Testfunktion $h$ des Volumenpaars und jedes dieser Felder $g$ die erste benötigte Identität bewiesen,

$$
\int_D g\,h(V_1,V_0)\,dV=
4\pi A^6\int_0^1\!\int_0^1 G\,h(F(t)V_0,V_0)\,dq\,dt .
$$

Für die zweite wählen wir Kugelkoordinaten mit dimensionslosem Raumradius $R_3$ und $v=u^2-R_3^2$. Es gilt $R_3^2|dR_3|=\sqrt{u^2-v}\,dv/2$. Nach Winkelmittel ist das Quadrat jeder Raumrichtung $R_3^2/3$. Also gilt für jede stetige Funktion $\phi$

$$
\int_D g\,\phi(V_0)dV=2\pi A^6\int_0^1 J(v)\phi(\pi A^4v^2/24)\,dv .
$$

Setze $L_v=\log[(1+\sqrt{1-v})/\sqrt v]$. Direkte Integration, etwa mit $u=\sqrt v\cosh a$, ergibt

$$
\begin{aligned}
J_T(v)&=\int_{\sqrt v}^{1}u^2\sqrt{u^2-v}\,du
=\frac{(2-v)\sqrt{1-v}-v^2L_v}{8},\\
J_Z(v)&=\frac13\int_{\sqrt v}^{1}(u^2-v)^{3/2}\,du
=\frac{(2-5v)\sqrt{1-v}+3v^2L_v}{24}.
\end{aligned}
$$

Diese Formeln begründen die Voraussetzungen `pair` und `radial` in `PPP.Cone.Data`. Der Lean-Code verwendet $A=1$ und die Winkelvariable $1-t$. Reskalierung des Fensters ersetzt $k$ durch $kA^4$. Die beiden Faktoren $A^4$ und $A^2$ absorbieren sich in $(kA^4)^{3/2}$. Die kartesischen Koordinatenwechsel samt den Boosts sind hier analytisch bewiesen. Lean prüft die Kappenintegration, die reduzierten Gewichte und die Konsequenzen der beiden Integrationsformeln.

### Grenzwerte und Vorzeichen

Setze $\lambda=\pi kA^4/24$, $D_4=8\pi(24/\pi)^{3/2}/\sqrt6=384/\sqrt\pi$ und $w=\lambda q^4(1-t^2)^2$. Abschnitt 3 liefert den getrennten Mittelwert $D_4\lambda^{3/2}\int\!\int G K_4(wF)\,dq\,dt$. Im vollen Fall steht $K_4(w)$. Die Differenz ist stets getrennt minus voll.

Für $a>0$ liefert dreimalige Anwendung der Gamma-Rekursion

$$
\int_0^\infty w^{a-1}K_4(w)\,dw=\Gamma(a)P(a),\qquad
P(a)=(1-2a)(1-a)(1-2a/3).
$$

Betrachte einen Term $t^m q^n(1-q^j)$ mit $n=2,4$ und $j>0$. Substitution von $w$ gibt $q^n\,dq=w^{a-1}dw/[4\lambda^a(1-t^2)^{2a}]$ mit $a=(n+1)/4$. Der Faktor $1-q^j$ mit Bereichsindikator ist zwischen null und eins und konvergiert für festes $w$ und $t<1$ gegen eins. Für die Differenz gilt nach dem Mittelwertsatz und $F\ge1/2$

$$
|K_4(wF)-K_4(w)|\le C(1-t)^2w(1+w^3)e^{-w/2}.
$$

Nach Einbezug des Jacobi-Faktors ist der Exponent am Rand $2-2a>-1$. Das liefert eine integrierbare Majorante für die Differenz. Nach dominierter Konvergenz hat der mit $\lambda^a$ multiplizierte Momentenunterschied den Grenzwert

$$
H_{am}=\frac{\Gamma(a)P(a)}4
\int_0^1 t^m\frac{F(t)^{-a}-1}{(1-t^2)^{2a}}\,dt .
$$

Der Integralteil ist strikt positiv. Der Faktor $1-q^j$ blieb bis zum Grenzübergang erhalten. So entfällt eine separate Behandlung des kritischen Exponenten für $q^5$.

| Differenz | Normierung | Grenzwert |
|---|---|---|
| $\Delta\Gamma_{TT}$ | $\lambda^{3/4}$ | $c_T=D_4H_{3/4,0}/3<0$ |
| $\Delta\Gamma_{ZZ}$ | $\lambda^{1/4}$ | $c_Z=D_4H_{5/4,2}>0$ |
| $\Delta\Gamma_{XX},\Delta\Gamma_{YY}$ | $\lambda^{3/4}$ | $c_T/2<0$ |

Jede Differenz ist durch die angegebene Normierung zu teilen. Für die ungeteilte Kontrolle erhalten wir $D_4\lambda^{3/2}\int_0^1J(v)K_4(\lambda v^2)\,dv/2$. In der Entwicklung bei null verschwinden die Beiträge der Potenzen $1,v,v^2$ im Grenzwert, weil $P(1/2)=P(1)=P(3/2)=0$. Die abgeschnittenen exponentiellen Ausläufer gehen gegen null. Es bleibt $v^2\log v/16$ für TT und dessen Negatives für die Raumrichtungen. Der Rest nach Abzug des quadratischen Polynoms und des Logarithmus ist $O(v^3)$ nahe null und liefert $O(\lambda^{-1/2})$.

Mit $w=\lambda v^2$ ist der Zeitgrenzwert $D_4\Gamma(3/2)P'(3/2)/128=-1$. Der $\log\lambda$-Term verschwindet wegen $P(3/2)=0$. Die Ableitung unter dem Integral ist wegen exponentiellen Abfalls und lokaler Integrierbarkeit des Logarithmus zulässig. Somit konvergiert die volle mittlere Matrix gegen $\operatorname{diag}(-1,1,1,1)$. Bei Trennung divergieren die zeitliche und beide tangentialen Komponenten nach unten, die normale nach oben.

**Lean 4.** `X6.cap_fraction`, `X6.angular_weights`, `X6.radial_weights`, `X6.moment_limit`, `X6.signs` und `X6.uncut_control` prüfen die betreffenden Integralresultate. `PPP.Cone.means` sowie `coneTT`, `coneZZ` und `coneXX` verbinden die Prozessmittel mit diesen Grenzwerten unter den offengelegten geometrischen Voraussetzungen. Die Aussage betrifft den Messpunkt auf einem scharfen ebenen Schnitt bei festem äusserem Zeitabschluss.

## 6 · Das radiale Modell und seine vier Zählweisen {#radial}

### Vorgegebener Anschluss

Wir verwenden die räumlich flache, marginal gebundene Oppenheimer–Snyder–Datt-Referenz mit $G=c=1$ und ohne kosmologische Konstante. Der Anfangsradius ist 10. Mit $\dot R_b=-\sqrt{2M/R_b}$ folgt $R_b^{3/2}=10^{3/2}-(3/2)\sqrt{2M}\,T_{\mathrm{phys}}$. Bei $T_*=5\sqrt5/6$ setzen wir die lokale Uhr $T$ auf null. Dann

$$
r=10(1-\sqrt M/8)^{2/3},\quad s=\sqrt{2M/r},\quad b=s/(2r).
$$

Für $M\in\{0,1/4,1,4\}$ ist $r>8$, $s<1$. Die Fläche des Randes liefert $R=\sqrt{\mathcal A/(4\pi)}$. Der gemessene Misner–Sharp-Ausdruck ist $\widehat m=r(1-\widehat\Gamma_{RR})/2$. Hier ist $r$ fest vorgegeben. Bei mitgeschätztem Radius käme eine Kovarianz hinzu.

Die vergangenen Nullkoordinaten $(x,y)$ liegen im Einheitsquadrat, $o=(0,0)$, der Staub liegt bei $x\le y$. Der Quotient hat Linienelement $-C\,dx\,dy$, daher $dV=C\,dx\,dy/2$. Die Winkelrichtungen des vierdimensionalen Modells werden in dieser Streuung ausgelassen. Setze $w(z)=1+bz$, $a(z)=w(z)^2$, $t_b(z)=-z-bz^2-b^2z^3/3$ und $R_b(z)=r a(z)$. Innen gilt mit $z=(x+y)/2$

$$
T=t_b(z),\qquad R=a(z)[r+(x-y)/2],\qquad C=a(z)^2.
$$

Aussen sei $F_R=1-2M/R$ und $dr_\star/dR=1/F_R$. Aus der freien Fallenergie eins und $dR_b/dT=-s/w$ erhält man entlang der Oberfläche $dt_{\mathrm{Schw}}/dT=1/F_{R_b}$. Für die Beträge der Ableitungen der optischen Koordinaten $t_{\mathrm{Schw}}\mp r_\star$ nach $z$ folgt

$$
A_-(z)=\frac{a(z)}{1-s/w(z)},\qquad B_+(z)=\frac{a(z)}{1+s/w(z)}.
$$

Die retardierte Koordinate wird am Durchgang $x$ festgelegt, die avancierte am Durchgang $y$. Die Differenz liefert

$$
r_\star(R)-r_\star(R_b(x))=\frac12\int_y^x B_+(z)\,dz,\qquad
C=F_R A_-(x)B_+(y).
$$

Der Radius ist wegen $R\ge R_b(x)>2M$ eindeutig. Entlang des Zweigs mit festem $y$ ist $dT/dR=-1/(1+\sqrt{2M/R})$, also

$$
T=t_b(y)-\int_{R_b(y)}^R\frac{dR'}{1+\sqrt{2M/R'}}.
$$

Am Übergang stimmen $T,R,C$ und die ersten Ableitungen der beiden Messfelder überein. Dies folgt für $R$ aus $R_x=F_R A_-/2$, $R_y=-F_R B_+/2$, für $T$ durch die letzte Integration. Auf der Oberfläche ist die Eigenzeit gemeinsam, die Bewegung geodätisch und die nach aussen gerichtete Normalenableitung $n(R)=1$ auf beiden Seiten. Damit stimmen auch die Zeit- und Winkelanteile der extrinsischen Krümmung überein. Die normale Staubstromkomponente verschwindet. Das ist ein schichtfreier geometrischer Anschluss als Eingabe.

### Von der Dichte zu den Volumina

Die Referenz setzt $\rho_2=2N$, $p=L/N$ mit $0<L\le N$ und $k_2=2L$. Die Zahl der Punkte hat Mittel $N\int C\,dx\,dy$. Nur im flachen Einheitsquadrat ist dieses Mittel genau $N$.

Zur Erzeugung kann man homogen mit Intensität $1{,}5N$ streuen und ortsabhängig mit Wahrscheinlichkeit $C/1{,}5$ akzeptieren. Im Funktional aus Abschnitt 1 ersetzt man $f$ durch $1+(C/1{,}5)(f-1)$. Der Exponent wird $N\int C(f-1)\,dx\,dy$. Diese Akzeptanz erzeugt die Referenzdichte und ist von der späteren Ausdünnung $p$ zu unterscheiden.

Die Schranke für die Akzeptanz folgt aus $b<1/16$. Innen ist $C\le(17/16)^4$. Aussen gilt $d\log F_R/dr_\star=2M/R^2\le1/8$ und $r_\star(R)-r_\star(R_b(x))\le(17/16)^2/2$. Der Faktor $(1+s/w(x))/(1+s/w(y))$ ist höchstens eins. Zusammen folgt $C\le(17/16)^4\exp((17/16)^2/16)<1{,}5$.

Für $\ell=\min(x,y)$ zerlegen wir das offene Rechteck zum Ursprung. Wegen $C/2=B_+(v)\partial_u R(u,v)$ aussen lauten die beiden Teilvolumina

$$
V_i=\tfrac12\int_0^\ell du\int_u^y a((u+v)/2)^2\,dv,\qquad
V_e=\int_0^\ell B_+(v)[R(x,v)-R_b(v)]\,dv.
$$

Im Pufferfall entfällt bei einer behaltenen Quelle zusätzlich

$$
V_{\mathrm{weg}}=\int_0^{(x-1/2)_+} B_+(v)[R(x,v)-R(v+1/2,v)]\,dv .
$$

| Code | Quellen | Gezähltes Volumen |
|---|---|---|
| 0 · Voll | alle | $V_i+V_e$ |
| 1 · Getrennt | alle | $V_i$ innen, $V_e$ aussen |
| 2 · Innen | $x\le y$ | $V_i$ |
| 3 · Puffer | $x-y\le1/2$ | $V_i+V_e-V_{\mathrm{weg}}$ |

Einsetzen in die Poisson-Formel ergibt für jede Variante den endlichen exakten Mittelwert

$$
\mathbb E\widehat\Gamma_{UV}
=4L^2\int_{(0,1)^2}\chi\,C\,\Delta U\,\Delta V\,K_2(2LV)\,dx\,dy.
$$


## 7 · Flacher Kontrollfall bis zur zufälligen Masse {#flach}

Bei $M=0$ gilt $C=1$, $\Delta R=(x-y)/2$ und $W=1/2$. Setze $q=\max(x,y)$, $t=\min(x,y)/q$. Die beiden Dreiecke haben je Jacobi-Faktor $q$. In der vollen Zählung ist $2V=xy=q^2t$. Bei Trennung fällt ein Dreieck der Koordinatenfläche $\min(x,y)^2/2$ weg. Somit ist $2V=q^2 f_d(t)$ mit $f_d(t)=t-dt^2/2$, $d=0$ für voll, $d=1$ für getrennt. Beide Dreiecke liefern gleich grosse Beiträge. Es folgt

$$
\mathbb E\widehat\Gamma_{RR}
=2L^2\int_0^1(1-t)^2\int_0^1q^3 K_2(Lq^2 f_d(t))\,dq\,dt .
$$

Die Ableitung von $q^4e^{-bq^2}(1-bq^2)/4$ nach $q$ ist $q^3K_2(bq^2)$. Nach Auswertung ergibt sich

$$
\mathbb E\widehat\Gamma_{RR}
=\frac{L^2}2\int_0^1(1-t)^2e^{-Lf_d(t)}(1-Lf_d(t))\,dt .
$$

Für $d=0$ ist das $1-2/L+(1+2/L)e^{-L}\to1$. Für $d=1$ gilt $f'_1=1-t$. Partielle Integration mit $d(f_1 e^{-Lf_1})$ lässt $L^2\int f_1 e^{-Lf_1}dt/2$ übrig, da der Randterm an beiden Enden verschwindet. Mit $v=Lt$ gilt $v/2\le L f_1(v/L)\le v$ auf $0<v<L$. Dominierte Konvergenz mit $v e^{-v/2}$ liefert $\tfrac12\int_0^\infty v e^{-v}dv=1/2$.

Damit konvergiert das Mittel von $5(1-\widehat\Gamma_{RR})$ gegen $0$ bzw. $5/2$. Die Masse ist affin in der Radialkomponente, sodass man den Erwartungswert hier vertauschen darf.

**Vollständige formale Kette.** `PPP.Square.triangle_area`, `area_eq`, `diagonal`, `rr_mean`, `exact_mass` und `mass_limit` verbinden die Poisson-Wolke mit diesen beiden Grenzwerten. Für jede Funktion $N(L)$ genügt $N(L)\ge L$ für alle hinreichend grossen $L$. Das schliesst die Rohzählung $N=L$ ein und ist zunächst eine Aussage über den Erwartungswert.

## 8 · Grenzwertsatz für den gekrümmten Staubrand {#grenzwert}

### Warum eine lokale Taylorentwicklung allein nicht genügt

Nahe einer Nullachse kann $LV$ auch für Quellen mit endlichem Abstand beschränkt bleiben. Eine lokale Ersetzung der Geometrie unter dem ganzen Integral ist deshalb begründungspflichtig. Wir integrieren zunächst quer zur jeweiligen Nullachse und nutzen zwei exakte Auslöschungen des Kerns.

Auf dem äusseren Dreieck schreibe $(x,y)=(q,qt)$, auf dem inneren $(x,y)=(qt,q)$. Für jedes dieser Dreiecke definiere

$$
H(q,t)=2V(q,t)/q^2,\quad
h(q,t)=C(q,t)\frac{\Delta U(q,t)}q\frac{\Delta V_{\mathrm{Feld}}(q,t)}q,\quad
I(q,z)=\int_0^1 h(q,t)K_2(zH(q,t))\,dt .
$$

Hier unterscheidet der Zusatz «Feld» das zweite Messfeld vom Intervallvolumen. Zunächst gelten die Regeln voll und getrennt. Ein Dreieck bis $q=Q$, $0<Q\le1$, liefert nach $z=Lq^2$ genau

$$
E_L=4L^2\int_0^Q q^3 I(q,Lq^2)\,dq
=2\int_0^{LQ^2} z I(\sqrt{z/L},z)\,dz .
$$

#### Gleichmässige Kontrolle des Restes

Die Referenzfelder besitzen auf jedem abgeschlossenen Dreieck glatte einseitige Fortsetzungen. Innen folgt dies aus den Polynomen. Aussen folgen Glattheit und beschränkte Ableitungen aus der impliziten Radiusgleichung auf dem kompakten Gebiet mit $R-2M\ge r-2M>0$. Die Quotienten $\Delta U/q$ setzen sich durch Integration der Richtungsableitung bis $q=0$ glatt fort. Für das Volumen skaliert man die beiden Integrationsvariablen im Rechteck durch $q$.

Explizit hat bei Quelle $(q,qt)$ die gleiche Seite den normierten Inhalt $\int_0^t dv\int_v^1 C(qu,qv)\,du$. Die gegenüberliegende Seite ergänzt $\int_0^t dv\int_0^v C(qu,qv)\,du$. Bei $(qt,q)$ werden die Argumente vertauscht. Die einseitigen Formeln werden jeweils nur auf ihrer Seite verwendet. Das zeigt die glatte Abhängigkeit von $(q,t)$, auch an $q=0$. Es gilt $H(0,t)=f_d(t)$, weil $C(0,0)=1$.

Mit $c=\min C>0$ gilt $H(q,t)\ge ct/2$ und $H_t(q,0)\ge c$. Es gibt also ein einheitliches $\epsilon>0$ mit $H_t\ge c/2$ für $0\le t\le\epsilon$. Im übrigen Bereich ist der Kern für grosses $z$ gleichmässig exponentiell klein. Nahe null setzen wir $v=H(q,t)$. Die transformierte Dichte $B(q,v)=h(q,t)/H_t(q,t)$ besitzt dort gleichmässig beschränkte zweite Ableitungen in $v$. Der obere Endpunkt ist mindestens $c\epsilon/2$.

Die beiden Momente

$$
\int_0^\infty K_2(w)\,dw=1-2+1=0,\qquad
\int_0^\infty wK_2(w)\,dw=1-4+3=0
$$

annullieren den konstanten und linearen Tayloranteil von $B$ nach Fortsetzung der beiden Polynomterme im Integral bis unendlich. Die dafür ergänzten Endstücke sind exponentiell klein. Der Taylorrest ist höchstens $C_1 v^2$, sein Integral gegen $|K_2(zv)|$ höchstens $C_1 z^{-3}\int w^2|K_2(w)|dw$. Für $z\le1$ genügt Beschränktheit. Insgesamt

$$
|I(q,z)|\le C_2(1+z)^{-3}\qquad(0\le q\le Q,\ z\ge0).
$$

Die gleiche Majorante gilt bei $q=0$. Nach Fortsetzung des Integranden durch null ausserhalb $z<LQ^2$ ist $2C_2z/(1+z)^3$ integrierbar. Für festes $z$ konvergiert $I(\sqrt{z/L},z)$ gegen $I(0,z)$. Dominierte Konvergenz zeigt, dass die Differenz zwischen der gekrümmten und der am Messpunkt linearisierten Rechnung verschwindet. Damit ist der Schritt vom ganzen Nullquadrat zum Tangentialmodell begründet. Ein absolutes Integrieren über $z$ vor der Auslöschung in $t$ wäre an der Nullachse im Allgemeinen unzulässig.

### Auswertung des führenden Terms

Schreibe $(U_x,U_y)=(a,b)$ und $(V_x,V_y)=(c,e)$ am Messpunkt. Die Buchstaben in diesem Absatz sind Ableitungen. Auf beiden Dreiecken ist $h(0,t)$ jeweils ein quadratisches Polynom,

$$
h_x(t)=(a+bt)(c+et),\qquad h_y(t)=(b+at)(e+ct).
$$

Für $P(t)=A+Bt+Ct^2$ reduziert die Integration aus Abschnitt 7 den Beitrag eines Dreiecks auf

$$
\mathcal R_{d,\Lambda}(P)=\Lambda^2\int_0^1 P(t)e^{-\Lambda f_d(t)}
(1-\Lambda f_d(t))\,dt,\qquad \Lambda=LQ^2.
$$

Die Funktionen $(1-t)^2$, $f_d'(t)=1-dt$ und $t^2$ haben unter $\mathcal R$ die Grenzwerte $2-d$, $0$ und $0$. Der erste folgt aus Abschnitt 7. Beim zweiten verbleibt $\Lambda^2 f_d(1)e^{-\Lambda f_d(1)}$. Beim dritten setze $x=\Lambda f_d(t)$. Der Betrag des Integranden einschliesslich Vorfaktor ist durch $4x^2(1+x)e^{-x}\le32$ beschränkt und geht punktweise gegen null. Die Schranke folgt aus $e^x\ge x^j/j!$ für $j=2,3$.

Mit $A_0=(-B-dA)/(2-d)$ gilt

$$
P(t)=A_0(1-t)^2+(A-A_0)f'_d(t)+(C-A_0)t^2 .
$$

Somit ist der Grenzwert $-B-dA$. Summation beider Dreiecke ergibt den bilinearen Grenzwertsatz

$$
\boxed{\lim_{L\to\infty}\mathbb E\widehat\Gamma_{UV}
=-2(ae+bc)-d(ac+be).}
$$

Für $U=V$ ist der Unterschied getrennt minus voll gleich $-(a^2+b^2)$. Die Trennung verschiebt also jedes nichttriviale Feldquadrat in diesen normierten Nullkoordinaten nach unten. Diese Vorzeichenaussage gilt im beschriebenen zweidimensionalen Grenzwert. Die vierdimensionale Normalenkomponente hat ein anderes Verhalten.

### Innenrechnung und endlicher Puffer

Für die Innenrechnung bleibt nur $h_y$. Ihr Grenzwert ist $-(ae+bc)-be$.

Beim Puffer $x-y\le a_0=1/2$ ist $q\le a_0$ auf beiden Dreiecken vollständig. Dieser Teil liefert bereits den vollen Grenzwert mit $Q=a_0$. Für innere Quellen $y=q>a_0$ und $x\le a_0$ ist das Intervall vollständig. Die normierte Winkelintegration bis $t=a_0/q\ge a_0$ erfüllt dieselbe Abschätzung wie oben. Ihr Beitrag verschwindet, da $z\ge La_0^2$. Für innere Quellen mit $x>a_0$ bleibt mindestens das Quadrat $(0,a_0)^2$ erhalten. Der Beitrag ist dann exponentiell klein.

Für äussere Quellen $x>a_0$ bleibt ein schmaler Bereich nahe $(a_0,0)$ zu prüfen. Setze $x=a_0+\xi/L$, $y=\eta/L$. Die Quellenmaske verlangt $0\le\xi\le\eta$. Das volle Rechteck verliert eine Dreiecksfläche $\xi^2/(2L^2)$. Daher konvergiert $2LV_{\mathrm{Puffer}}$ für feste $\xi,\eta$ gegen $\beta\eta$ mit $\beta=\int_0^{a_0}C(u,0)du>0$. Das verbleibende Rechteck enthält $(0,a_0)\times(0,y)$, also ist $2LV_{\mathrm{Puffer}}\ge ca_0\eta$. Ausserdem gilt $2LV_{\mathrm{Puffer}}\le\max C\,\eta$. Der Jacobi-Faktor $L^{-2}$ hebt den Vorfaktor bis auf 4 auf. Eine integrierbare Majorante auf dem Keil ist eine Konstante mal $(1+\eta^2)e^{-ca_0\eta}$. Es bleibt im Limes ein konstanter Feldfaktor mal

$$
\int_0^\infty\!\int_0^\eta K_2(\beta\eta)\,d\xi\,d\eta
=\beta^{-2}\int_0^\infty wK_2(w)\,dw=0 .
$$

Damit liefert dieser feste Puffer denselben Grenzwert wie die volle Rechnung. Für schrumpfende Puffer folgt daraus noch keine Aussage.

### Konsequenzen für den Staubball

Am Ereignis ist $\nabla T=(-1/2,-1/2)$ und $\nabla R=((s+1)/2,(s-1)/2)$ in den Nullkoordinaten. Einsetzen liefert die Grenzwerte der **mittleren** Komponenten.

| Zählung | TT | TR | RR |
|---|---|---|---|
| Voll und Puffer | $-1$ | $s$ | $1-s^2$ |
| Getrennt | $-3/2$ | $3s/2$ | $(1-3s^2)/2$ |
| Innen | $-3/4$ | $s/2+(s-1)/4$ | $(1-s^2)/2-(s-1)^2/4$ |

Für die Innenrechnung ist der gemischte Korrekturterm $-T_yR_y=(s-1)/4$. Wegen $rs^2=2M$ folgt die eingangs angegebene Massenformel. Die Determinante der Grenzmatrix ist voll $-1$ und getrennt $-3/4$. Die Determinante der Einzelmessungen enthält zusätzliche Kovarianzen.

**Physikalische Konsequenz.** Für $1/3<s^2<1$ erzeugt die getrennte Zählung bereits ein negatives RR, obwohl der Referenzwert positiv ist. Bei $M=4$ beträgt der volle Wert $+0{,}030869$ und der getrennte $-0{,}953696$. Ein solches Vorzeichen kann allein aus der Schnittbehandlung stammen. Eine Aussage über gefangene Flächen erfordert unabhängige Kontrolle beider Nullentwicklungen.

**Lean 4.** `PPP.Wedge.polynomial_limit`, `tangent_limit`, `defect` und `os_components` prüfen die Grenzintegrale und die Komponenten im Tangentialmodell. `PPP.Wedge.os_mass` überträgt das Ergebnis unter expliziter Voraussetzung eines verschwindenden RR-Restes. Die gleichmässige Restabschätzung, die Pufferrechnung und die Geometrie des gekrümmten Anschlusses sind analytische Beweise in diesem Abschnitt.


## 9 · Vom Mittelwert zur einzelnen Punktwolke {#varianz}

### Exakte Varianz mit überlappenden Intervallen

Setze $S=\widehat\Gamma$, $K_y=K_b(kV_y)$ und $P_y\sim{\mathrm{Pois}}(\rho V_y)$. Bei zwei fest eingesetzten Quellen $y,y'$ zerlege $J_y\cup J_{y'}$ in die exklusiven Teile und den Schnitt. Bezeichne deren unabhängige Poisson-Zahlen mit $A,A',C_0$ bei jeweils ursprünglicher Dichte $\rho$. Definiere

$$
\begin{aligned}
D_{yy'}=\mathbb E\big[
 &h_p(A+C_0+\mathbf1_{\{y'\in J_y\}})\\
 &{}\cdot h_p(A'+C_0+\mathbf1_{\{y\in J_{y'}\}})\big].
\end{aligned}
$$

Die Indikatoren erfassen, dass eine ausgezeichnete Quelle im Intervall der anderen liegen kann. Für $S^2$ gibt der Diagonalanteil die einfache Mecke-Summe. Bei verschiedenen Quellen wird $n(n-1)/n!=1/(n-2)!$ verwendet. Subtraktion des Mittelwertquadrats ergibt

$$
\begin{aligned}
\operatorname{Var}S=\alpha^2p^2\bigg[
 &\rho\int_D g(y)^2\mathbb E[h_p(P_y)^2]\,dV(y)\\
 &+\rho^2\int_{D^2}g(y)g(y')
 (D_{yy'}-K_yK_{y'})\,dV(y)\,dV(y')\bigg].
\end{aligned}
$$

Dies ist die Varianz des bedingt über die Marken gemittelten Lesers. Für beschränktes $g$ und endliche Gewichte ist jedes Integral endlich, da $|S|\le|\alpha|p\|g\|_\infty\max|b_j|P$ und $\mathbb EP^2=z^2+z$.

### Eine hinreichende gemeinsame Skalierung

Schreibe $B=\max_j|b_j|$, $G=\sup|g|$ und $\kappa=kW=pz$. Hinzufügen eines weiteren potenziellen Zwischenpunkts ändert $h_p$ nur bei erfolgreicher Marke. Also gilt $|h_p(n+1)-h_p(n)|\le2Bp$. Der neue Punkt ist auch selbst Quelle. Bei einer bestehenden Konfiguration mit $n$ Punkten ist die Gesamtänderung höchstens $|\alpha|pBG(1+2pn)$.

Zur Varianzschranke färbe die Punkte unabhängig mit $m$ gleich wahrscheinlichen Farben. Das erzeugende Funktional zeigt durch Einsetzen von $m^{-1}\sum f_i$ die Unabhängigkeit der Farbwolken. Sei $S_{-i}$ die Auslese nach Entfernung von Farbe $i$. Für die Filtration der ersten $i$ Farben ist die Differenz der bedingten Erwartungen von $S_{-i}$ bei Schritt $i$ null. Die entsprechende Differenz für $S$ ist daher diejenige für $S-S_{-i}$. Orthogonalität der Martingaldifferenzen und die Kontraktion der orthogonalen Projektion auf den jeweiligen Differenzraum geben

$$
\operatorname{Var}S\le\sum_{i=1}^m\mathbb E(S-S_{-i})^2.
$$

Bedingt auf $P$ hat jede Farbe $K_i\sim{\mathrm{Bin}}(P,1/m)$. Bei $K_i>0$ ist der Löschfehler höchstens $|\alpha|pBG K_i[1+2p(P-1)]$. Summiert man die bedingten zweiten Momente der Farbzahlen, erhält man $P+P(P-1)/m$. Der zweite Term verschwindet für $m\to\infty$ wegen endlicher Poisson-Momente. Mit $\mathbb E[P f(P-1)]=z\mathbb E f(P)$ folgt

$$
\boxed{\operatorname{Var}S\le
\alpha^2 B^2G^2p^2z\big[(1+2\kappa)^2+4p^2z\big].}
$$

Für festes Fenster und feste beschränkte Felder genügen bei $\kappa\to\infty$ die folgenden Bedingungen für verschwindende absolute Varianz.

| Dimension | Hinreichende Bedingung | Herkunft |
|---|---|---|
| 4 | $\kappa^5/z\to0$ | $\alpha^2$ proportional zu $k$ |
| 2 | $\kappa^6/z\to0$ | $\alpha^2$ proportional zu $k^2$ |

Denn $p^2z=\kappa^2/z$ und die Klammer ist $O(\kappa^2)$. Die Schranken sind konservativ. Sie begründen keine Mindestdichte und keine praktische Empfehlung zur Rechenlast.

Im radialen Modell genügt beispielsweise $N(L)=L^7$ für $L\ge1$ in den gewählten Fenstereinheiten. Dann verschwindet die Varianz. Wegen der affinen Massenformel und der bewiesenen Mittelwertgrenzen konvergiert die gemessene Masse **im quadratischen Mittel** gegen $M$ bei vollständiger Zählung und gegen $r/4+3M/2$ bei Trennung. Damit kann ein Leser mit immer kleineren Zufallsschwankungen auf einen systematisch falschen Wert zulaufen. Für die rohe Folge $N=L$ liefert diese Schranke keine Konzentrationsaussage.

Die Zweipunktrechnung und die Varianzschranke sind hier analytisch hergeleitet. Sie sind im Lean-Audit nicht enthalten.

## 10 · Gegenrechnungen und Reproduzierbarkeit {#tests}

### Gekrümmte Referenz

Die Grenzformeln wurden ohne Anpassung von Parametern gegen die endlichen Erwartungsintegrale geprüft. Die Rechnung verwendet alle vier Massen, vier Zählweisen und $L=512,2048,8192,32768$. Die Gauss-Legendre-Knoten werden auf jedem Teilgebiet kubisch zu den unteren Integrationsgrenzen verdichtet. Die Felder und Volumenfunktionen stammen aus der vorangegangenen Referenzrechnung. Dieser Test nutzt eine neue Auflösung auf derselben physikalischen Grundlage.

| $M$ | Voll bei $L=32768$ | Getrennt bei $L=32768$ | Grenzwert getrennt |
|---|---|---|---|
| 0 | 0,000305 | 2,499847 | 2,500000 |
| 0,25 | 0,250017 | 2,769623 | 2,769717 |
| 1 | 0,999134 | 3,787408 | 3,787066 |
| 4 | 3,995141 | 8,068286 | 8,063705 |

Die Tabelle zeigt Massen. Die grösste Änderung einer ausgegebenen Komponente oder Masse zwischen den Quadraturordnungen 88/10 und 132/15 lag unter $5{,}1\cdot10^{-7}$. Dies misst die beobachtete numerische Stabilität. Eine garantierte Einschliessung der Integrale folgt daraus nicht.

### Tatsächliche Poisson-Streuungen

`streuung.py` erzeugt vier unabhängige Serien zu je 20 000 Konfigurationen mit festem Startwert 27182818. Im flachen Nullquadrat gilt $L=16$, im kartesischen vierdimensionalen Kegel $\lambda=4$ und $A=1$. Jeweils werden $p=1$ und $p=1/2$ getestet. Die Teilung wird auf derselben Wolke wie die Vollzählung ausgewertet. Im Kegel ist $U$ die vierte Wurzel einer Gleichverteilung, der Raumradius das Produkt von $U$ und der dritten Wurzel einer weiteren Gleichverteilung. Eine normierte dreidimensionale Standardnormalverteilung liefert die Richtung. Gezählt wird durch unmittelbaren Vergleich aller Punktpaare.

| Gepaarte Differenz | $p$ | Integral | Mittel | Standardfehler |
|---|---|---|---|---|
| 2D · RR | 1 | −0,27826 | −0,27371 | 0,07397 |
| 2D · RR | 1/2 | −0,27826 | −0,28993 | 0,01331 |
| 4D · TT | 1 | −4,60108 | −4,23339 | 0,79605 |
| 4D · TT | 1/2 | −4,60108 | −4,73783 | 0,15514 |

Der geschätzte Standardfehler ist die Stichprobenstandardabweichung der jeweiligen Einzelgrösse oder gepaarten Differenz geteilt durch $\sqrt{20000}$. Über alle 24 Zeilen einschliesslich ZZ und XX war die grösste absolute Abweichung vom Integral 1,766 geschätzte Standardfehler oder kleiner. Die Zeilen teilen sich Realisierungen. Der Vergleich ist eine interne Implementierungskontrolle. Er ersetzt weder den Grenzwertbeweis noch eine unabhängige Replikation.

Für eine feste achtelementige Kette mit vorgegebenen Seitenmarken wurde zusätzlich jede der 256 möglichen globalen Ausdünnungen durchgezählt. In zwölf Kombinationen aus Dimension, Zählregel und $p\in\{1/5,1/2,1\}$ stimmte der rational berechnete Mittelwert exakt mit der bedingten Schichtformel überein.

### Prüfgrenzen

| Aussage | Art des Nachweises |
|---|---|
| Endlicher Poisson-Prozess, Schichten und beide BD-Mittel | Lean 4 und analytische Herleitung |
| Additive Quellenaufteilung, Rekonstruktion aus Teilzahlen | Lean 4 pro Konfiguration |
| Flaches Nullquadrat bis zum Erwartungswert der Masse | Durchgehend Lean 4 |
| Vierdimensionaler Kegel | Kartesische Transformation analytisch, reduzierte Integrale und bedingte Prozessgrenzen in Lean 4 |
| Gekrümmter radialer Übergang | Uniforme Restabschätzung und Puffer analytisch, führendes Integral und bedingte Massenformel in Lean 4 |
| Schwankungen und hinreichende Skalierung | Analytischer Beweis |
| Entstehung einer vierdimensionalen Staubraumzeit aus nativen X6-Historien | Offen |

Die Prüfung mit Lean 4.24.0 und Mathlib umfasst 159 öffentliche Sätze, davon 80 in der neuen Erweiterung und 79 aus zehn unverändert übernommenen Modulen. Das Audit weist für jeden Satz nur `propext`, `Classical.choice` und `Quot.sound` aus. Die geometrischen Hypothesen sind in den betreffenden Sätzen sichtbar. Eine solche Hypothese ist trotz erfolgreicher Typprüfung weiterhin für die konkrete Anwendung zu belegen.

**Entscheidung für die weitere Forschung.** Bei einem schichtfreien Anschluss muss die Auslese die kausalen Querbeziehungen erhalten oder deren Beitrag rekonstruieren. Eine nachträgliche Addition bereits separat gewichteter Antworten reicht im Allgemeinen nicht. Der nächste dynamische Nachweis benötigt native Historien mit unabhängiger Uhr, Flächenmessung, Randlage und Querzählung. Die Referenzrechnung allein begründet keine Freigabe der P3-Kollapsprüfung.

## 11 · Quellen und Bezug zur Vorstudie {#quellen}

- [Last und Penrose, Lectures on the Poisson Process](https://www.math.kit.edu/stoch/~last/seite/lectures_on_the_poisson_process/media/lastpenrose2017.pdf). Kapitel 3 bis 5, insbesondere die Mecke-Identität und ihre mehrfache Anwendung. Die benötigte endliche Fassung ist oben ausgerechnet.
- [Benincasa und Dowker, The Scalar Curvature of a Causal Set](https://arxiv.org/abs/1001.2725). Vierdimensionale Schichtregel.
- [Generalized Causal Set d’Alembertians](https://arxiv.org/abs/1403.1622). Operatorfamilie und Normierungen in verschiedenen Dimensionen.
- [The continuum limit of a 4-dimensional causal set scalar d’Alembertian](https://arxiv.org/abs/1510.04656). Hintergrund zum glatten Kontinuumsvergleich. Der scharfe Schnitt wird hier gesondert behandelt.
- [Kanai, Siino und Hosoya, Gravitational collapse in Painlevé-Gullstrand coordinates](https://arxiv.org/abs/1008.0470) und [Giusti und Faraoni zur Misner–Sharp-Masse, Gleichung (2.4)](https://arxiv.org/abs/2005.04770). Die konkrete Karte und ihre Annahmen sind in Abschnitt 6 angegeben.
- [X6, formale Randprüfung im Stand von #529](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/a6cd07a9caf1e4684e2643bb928903c6a3295cb7/research/rax_cqg/dust_collapse/p3_metrik_rand_lean4_v0_1). Herkunft der zehn übernommenen Module. Die neue Rechnung ergänzt die stochastische Herleitung, die geometrische Reduktion im Nullquadrat und den gekrümmten radialen Grenzwert.
