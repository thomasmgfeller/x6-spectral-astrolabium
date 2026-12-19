# Die Wirkung des diskreten Staubmodells

X6-SCALE · S1   /   Forschungsbericht   /   18. Dezember 2026

**Welche Gleichungen folgen aus einer gemeinsamen Wirkung?** Für eine festgelegte, markierte kausale Ordnung erzeugt ein einziges Funktional alle inneren Gleichungen von Autonomie 7. Vier Hilfsimpulse machen dabei sichtbar, wie sich Zeitmarken und Reaktionen zueinander verhalten. Die vorgegebene Präparation wählt aus den stationären Lösungen aus.

## Die vollständige Arbeitswirkung

Für die dimensionslose Wirkung $\mathcal I_A=19 S_A/S_*$, die gegebene Ordnung $C$, die Zeiten $t$, Gewichte $w$ und Hilfsimpulse $\pi$ gilt im Staubsektor

$$\begin{aligned}
\mathcal I_A[C,t,w,\pi]={}&g_D D(C)-\frac12\sum_j w_j F_j(t)\\
&-\frac{s}{2}\left[(t_3-19/6)^2+(t_7-7)^2\right]\\
&+(W-2048)t_3\\
&-\pi^\top(t_Z-\tau)+\frac{1}{2K}\pi^\top M\pi .
\end{aligned}$$

$$ F_j=19+\sum_{i\prec j} c_{ij}(t_j-t_i)^2,\qquad M=I_4+\mathbf 1\mathbf 1^\top . $$

$D(C)$ ist der geometrische Intervallsummand. $Z=(15,17,20,22)$ enthält die vier Quellenorte. $s=2^{21}$ gehört zu den beiden Stellern, $K$ zum gemeinsamen Bezug der vier Marken. $I_4$ ist die Einheitsmatrix, $\mathbf 1$ der Vierervektor aus Einsen. Die Variation geht der Bedingung $\pi=p$ voraus.

## Was die Rechnung entscheidet

In allen 22 überprüften Lösungen sind sämtliche sieben Ableitungen am offenen Ausgang von null verschieden. Dort einfach freie, unbelastete Variation zu verlangen würde jedes dieser Beispiele ausschliessen. Ausserdem reicht die unmarkierte Ordnung allein zur Rekonstruktion der sechs Korrekturen im Staubterm nicht aus.

> **S1 ist als mathematische Formulierung abgeschlossen.** Die physikalische Wahl der Ordnung, die Herkunft der Markierungen und die Dynamik der Umgebung bleiben offen. P3 bleibt auf HOLD.

# Die physikalische Referenz

Kontinuumsmodell   /   Feldgleichungen und Einheiten

Ziel ist wirbelfreier, druckloser Staub vor dem Auftreten von Kaustiken. Wir setzen die Lichtgeschwindigkeit auf eins, verwenden die Signatur $(-+++)$ und wählen $\Lambda=0$. In einem Gebiet $\Omega$ mit passendem äusserem Randterm lautet die klassische Referenz [1, 2]

$$\begin{aligned}
S_{\mathrm{ref}}[g,T,\rho]={}&\frac{1}{16\pi G}\int_\Omega \sqrt{-g}\,R\,{\mathrm{d}}^4x + S_{\partial\Omega}\\
&-\frac12\int_\Omega\sqrt{-g}\,\rho\,
\left(g^{ab}\partial_a T\,\partial_bT+1\right){\mathrm{d}}^4x .
\end{aligned}$$

$T$ ist das Staubpotential, $\rho$ das Dichtefeld, $R$ die skalare Krümmung und $g$ unter der Wurzel die Determinante der Metrik. Die genaue Randwirkung hängt von Randtyp und festgehaltenen Daten ab.

## Vor der Anwendung der Zwangsbedingung variieren

Die Variation von $\rho$ setzt die Norm des Gradienten fest. Die Variation von $T$ ergibt die Kontinuitätsgleichung. Erst nach der metrischen Variation setzen wir die Normierung ein. Mit $u_a=-\partial_aT$ und zukunftsgerichtetem $u^a$ ergibt sich

$$u^a u_a=-1,\quad \nabla_a(\rho u^a)=0,\quad G_{ab}=8\pi G\,\rho u_a u_b.$$

Wegen $\nabla_a u_b=\nabla_b u_a$ folgt $u^a\nabla_a u_b=\nabla_b(u^a u_a)/2=0$. Entlang der Staubweltlinien gilt $u^a\partial_aT=1$. Hieraus stammt das Ziel, die Uhr mit der Eigenzeit zu identifizieren.

## Wie werden die diskreten Grössen gemessen?

Wir nennen die Länge der Diskretisierung $\ell$ und die frei gewählte Wirkungseinheit $S_*>0$. Die Umrechnung ist

$$T_i=T_0+T_*t_i,\qquad \omega_i=\ell^4\rho_i=S_*w_i .$$

$T_*$ hat die Dimension Länge. $\rho_i$ hat die Dimension Wirkung pro Vierervolumen. Das integrierte Gewicht $\omega_i$ trägt die Dimension Wirkung. Eine Ruhemasse würde eine eigenständige Auswertung auf einem räumlichen Schnitt verlangen.

> **Status der Referenz.** Die Kontinuumsgleichungen setzen eine Metrik voraus. Dass die diskrete Ordnung und die stationären Felder eine solche Metrik mit diesen Gleichungen hervorbringen, ist die spätere Korrespondenzfrage.

# Wie die Ordnung in die Wirkung eingeht

Geometrie   /   Staub   /   Skalare Probe

Sei $C=(X,\prec)$ eine endliche strikte partielle Ordnung mit $N=|X|$. Für jedes vergleichbare Paar zählen wir $r_{ij}=|\{k:i\prec k\prec j\}|$. $N_r$ zählt die Paare mit $r$ Zwischenereignissen. Der unverschmierte vierdimensionale Ansatz verwendet $b_{ij}=b(r_{ij})$ mit $b=(1,-9,16,-8,0,\ldots)$ ab Index null. Ausserhalb der Relation sind die Einträge null [3, 4].

## Geometrie und dimensionsbehaftete Gesamtform

$$D(C)=N-\sum_{i\prec j}b_{ij}=N-N_0+9N_1-16N_2+8N_3.$$

$$\kappa=\frac{4\ell^2}{\sqrt6\,\ell_P^2},\qquad \ell_P^2=8\pi G\hbar,\qquad g_D=\frac{19\hbar\kappa}{S_*}.$$

In dieser Konvention ergibt sich für den erweiterten Projektkandidaten

$$ S_{\mathrm{S1}}=\hbar\kappa D(C)+S_d+S_\Phi+\frac{S_*}{19}(\mathcal I_{3,7}+\mathcal I_Z)+S_{\mathrm{aussen}} .$$

$\mathcal I_{3,7}$ und $\mathcal I_Z$ sind die Steller- und Markenterme in Abschnitt 1. Der Kontrollwert $S_{\mathrm{aussen}}=0$ bedeutet, dass keine zusätzliche äussere Gravitationswirkung eingesetzt ist. Die offenen Anschlüsse bleiben separate Randdaten. Im geprüften A7-Sektor ist $\Phi=0$. Dann gilt $S_{\mathrm{S1}}=S_A$.

## Die beiden Materieterme

Für eine Paarmatrix $h$ bezeichne $\Gamma^h$ die in Abschnitt 4 definierte quadratische Form. Der Staub verwendet $c=b+\delta c$. Für die optionale skalare Probe behalten wir den ursprünglichen Kern $b$ des Minimalmodells bei [5].

$$S_d=-\frac12\sum_j\omega_j(1+\Gamma_j^c[T]),\qquad
S_\Phi=-\frac12\sum_j v_j(\Gamma_j^b[\Phi]+\mu^2\Phi_j^2).$$

Hier sind $v_j=\ell^4$, $[\mu]=L^{-1}$ und $[\Phi]^2=[S]/L^2$. Die separate Geometrie bestimmt beide Terme. Auf festem $C$ fehlt eine direkte Kopplung von $\Phi$ an $T$ oder $w$. Die Verwendung von $c$ für den Staub und von $b$ für die Probe hält die sechs Ausnahmen aus dem geometrischen und dem skalaren Kern heraus.

> **Modellentscheidung.** Die Gesamtform verbindet den früheren Geometrie- und Skalaransatz mit der markierten Variante A. Die Rechnungen von A7 bestimmen den Gravitationsvorfaktor und eine allfällige zusätzliche Randwirkung nicht.

# Vom retardierten Operator zur Zahl 19

Uhrnormierung   /   Geometrischer Kern und Markierungen

Mit $a_0=4/(\sqrt6\,\ell^2)$ und festen Paarwerten $h_{ij}$ definieren wir $B^h$ durch $(B^h f)_j=a_0(-f_j+\sum_{i\prec j}h_{ij}f_i)$. Die Kombination

$$\begin{aligned}
\Gamma_j^h[f]&=\tfrac12\left[B^h(f^2)_j-2 f_j(B^h f)_j+f_j^2(B^h 1)_j\right]\\
&=\frac{a_0}{2}\sum_{i\prec j}h_{ij}(f_j-f_i)^2
\end{aligned}$$

ist exakt invariant unter $f\mapsto f+\mathrm{const}$. Im formalen Grenzfall $B^b\to\square-R/2$ verschwindet der Term ohne Ableitungen aus der Kombination. Die bekannten Aussagen zum Poisson-Mittelwert des ursprünglichen Operators sichern keinen Grenzwert des korrigierten Kerns $c$ [3, 6].

## Rekonstruktion der Zeiteinheit

Auf einer gleichmässigen Kette mit Schrittweite $T_*$ und mindestens vier Vorgängern ergibt die Dichtevariation $1+\Gamma^b=0$. Für diese Kette gilt [7]

$$\sum_{h=1}^4 b(h-1)h^2=1-36+144-128=-19,\qquad
T_*^2=\frac{2}{19a_0}=\frac{\sqrt6}{38}\ell^2.$$

Die Übertragung dieser Zeiteinheit auf A7 ergibt $F_j=19(1+\Gamma_j^c[T])$ und $\mathcal I_d=19S_d/S_*=-\sum_j w_jF_j/2$. Der Sollwert $19/6$ an Ereignis 3 wird gesondert vorgegeben.

## Die sechs Ausnahmen der Variante A

Alle sechs Paare haben $r_{ij}=0$. Die unveränderte Kopplung wäre jeweils eins. Mit $\epsilon=10^{-11}$ ergeben sich folgende Werte [8, 9].

| Geordnetes Paar | Änderung | Gesamtwert |
|---|---|---|
| $(15,16),(16,18),(17,18),(18,7)$ | $-\epsilon$ | $1-\epsilon$ |
| $(22,7)$ | $-89/8$ | $-81/8$ |
| $(22,21)$ | $19969/256$ | $20225/256$ |

> **Konsequenz für die Skalierung.** Die 19 ist durch eine bestimmte Kettennormierung erklärt. Die sechs zusätzlichen Kopplungen sind Eingaben. Eine Herleitung aus denselben Intervallzahlen ist ausgeschlossen, weil gleiche Intervallzahlen hier verschiedene Werte tragen.

# Was an den Grenzen vorgegeben ist

Definitionsbereich   /   Markierte Variante A

Die Zahlen auf den Ereignissen sind Bezeichnungen. Eine Relation $i\prec j$ verlangt $t_i<t_j$. Wir schreiben $e=N-1$ für das Endereignis, um es vom Staubpotential $T$ zu unterscheiden. Die beiden Ordnungen, ihre Relationen und die Sollzeittabellen sind im archivierten Modell festgelegt [8, 9].

## Die Eingabe eines Variationsproblems

Die äussere Vorgabe ist $q=(g,k,W,K,p)$. In der Reihe $g=H$ gilt $1\leq |k|\leq32$, in der Reihe $g=G$ gilt $1\leq |k|\leq6$ mit ganzzahligem $k$. Damit sind 76 Tabellenzeilen erfasst. Zu jeder gehört $\tau(g,k)$ mit $\tau_{17}=\tau_{20}$. Ferner gelten

$$0\leq W\leq4096,\qquad K\geq s=2^{21},\qquad \|p\|_\infty\leq10^{-7}.$$

An $A=\{0,1,2\}$ gilt $t_A=(0,1,2+k/s)$. Die drei zugehörigen Reaktionen sind Ausgaben. Die vier Orte $Z=(15,17,20,22)$ haben Gewicht null. Alle anderen Gewichte sind strikt zwischen null und eins. Für die festen Gewichte gilt

$$w_0=w_1=w_2=w_3=\frac18,\quad w_e=2^{-20},\quad
 w_7=\frac{786361718748578919257229775609}{2\cdot10^{32}}.$$

## Sieben offene Grössen

Am Ausgang $B=\{8,9,10,e\}$ bilden die vier Zeiten und drei Gewichte den Anschluss $b_\partial=(t_8,t_9,t_{10},t_e,w_8,w_9,w_{10})$. Für eine einzelne innere Variation halten wir diese Werte fest. Die offene Aufgabe umfasst alle zulässigen Anschlüsse. So bleiben die Reaktionen am Ausgang erhalten.

Die freien Gewichte liegen auf $U=\{4,5,6,11,12,13,14,16,18,19,21\}\cup\{23,\ldots,e-1\}$. Mit $V=X\setminus(A\cup B)$ lautet die vollständige Lösungsvorschrift

$$\mathcal L_A(C,q)=\bigcup_{b_\partial}
\left\{(t,w,\pi):\;\partial_{(t_V,w_U,\pi)}\mathcal I_A=0,\ \pi=p\right\}.$$

Die Vereinigung ist auf die oben genannten Wertebereiche und die jeweilige Spur eingeschränkt. Ein festes Anfangstripel würde drei zusätzliche Gleichungen bedeuten.

> **Wichtig für die Reproduktion.** In den Beispielen fixieren die Prüfer zusätzlich $t_9,t_{10},w_{16}$, um einzelne Lösungen zu isolieren. Die Gleichung für die Variation von $w_{16}$ bleibt im System. Diese drei Festlegungen gehören nicht zum allgemeinen Gesetz.

# Vier Zeitmarken aus einem gemeinsamen Bezug

Hilfsvariablen   /   Äquivalenz der beiden Darstellungen

Setze $z=t_Z-\tau$ und $M=I_4+\mathbf 1\mathbf 1^\top$. Die vier Komponenten von $\pi$ sind Rechenvariablen. Die gemischte Form der Quelle ist

$$\mathcal I_Z=-\pi^\top z+\frac{1}{2K}\pi^\top M\pi .$$

Die unabhängigen Variationen nach $\pi$ und den vier Zeiten in $Z$ liefern

$$\partial_\pi\mathcal I_A=-z+M\pi/K=0,\qquad
\partial_{t_Z}\mathcal I_A=J_Z-\pi=0.$$

$J$ bezeichnet die reine Reaktion des Staubterms. Für einen bereits festgelegten Versuch wählen wir die Lösungen mit $\pi=p$. Damit gelten genau die beiden Gleichungen von A7

$$t_Z=\tau+\frac{p+\mathbf1\sum_{i\in Z}p_i}{K},\qquad J_Z=p.$$

**Die Reihenfolge ist wesentlich.** Würde man $\pi=p$ bereits in der Wirkung einsetzen und nur die Zeiten variieren, fehlten die vier Gleichungen für die Zeitmarken. Die Nebenbedingung an die Lösung ist keine nachträgliche Anpassung des Versuchs.

## Elimination und Rückrechnung

$M$ hat die Eigenwerte $5,1,1,1$. Die Elimination von $\pi=KM^{-1}z$ ergibt

$$\mathcal I_Z^{\mathrm{red}}=-\frac K2 z^\top M^{-1}z,\qquad
M^{-1}=I_4-\frac15\mathbf1\mathbf1^\top.$$

Denselben Ausdruck erhält man, wenn man eine gemeinsame Referenz $r$ einführt und stationär eliminiert [8]

$$\mathcal I_Z(r)=-\frac K2\left[r^2+\sum_{i\in Z}(z_i-r)^2\right],
\qquad r=\frac15\sum_{i\in Z}z_i.$$

Dann ist $\pi_i=K(z_i-r)$. Für $W=2048$ und $K=s$ entspricht dies dem früheren Referenzversuch. S1 hält die Steifigkeit der Marken und die der Steller getrennt. Bei festem $p$ unterscheidet sich die gemischte Form von $-p^\top t_Z$ um $p^\top\tau+p^\top Mp/(2K)$. Diese Konstante ist bei einem Vergleich verschiedener Präparationen mitzuzählen.

> **Physikalische Grenze.** Ein gemeinsamer Bezug erklärt die algebraische Kopplung der Zeitmarken. Die Herkunft von $p,\tau,K$ und die kausale Verfügbarkeit dieser Daten bleiben eigene Fragen.

# Feldgleichungen und Kausalität

Erste Variation   /   Bilanz und Symmetrie

Die gerichtete Kantenreaktion und die Bilanz an einem Ereignis sind

$$f_{ij}=c_{ij}w_j(t_j-t_i),\qquad
J_i=\sum_{i\prec j} f_{ij}-\sum_{h\prec i} f_{hi}.$$

Differenziert man den Staubterm, erhält man $\partial_{w_j}\mathcal I_d=-F_j/2$ und $\partial_{t_i}\mathcal I_d=J_i$. In dimensionsbehafteten Grössen gilt $\partial S_d/\partial T_i=S_*J_i/(19T_*)$ bei festem Ursprung. Der Faktor $1/2$ der Wirkung ist in der Zeitableitung durch das Differenzieren des Quadrats aufgehoben.

## Die stationären Gleichungen

$$\begin{aligned}
F_j&=0 && (j\in U),\\
J_3&=s(t_3-19/6)-(W-2048),\qquad J_7=s(t_7-7),\\
J_Z&=\pi,\qquad t_Z=\tau+M\pi/K,\qquad \pi=p,\\
J_i&=0 && (i\in V\setminus(\{3,7\}\cup Z)).
\end{aligned}$$

Für das optionale Skalarfeld setze $j^\Phi_{ij}=a_0 v_j b_{ij}(\Phi_j-\Phi_i)/2$. An jedem frei variierten Skalarort gilt $\sum_{i\prec j} j^\Phi_{ij}-\sum_{h\prec i}j^\Phi_{hi}-v_i\mu^2\Phi_i=0$. Die Belegung $\Phi=0$ erfüllt diese Gleichung bei homogenen Daten.

## Warum die Zeitgleichung allein nicht ausreicht

$F_j$ enthält die Vorgängerzeiten und $t_j$. Die Gleichung kann mehrere Wurzeln haben. Der Vektor $J$ enthält zusätzlich Beiträge der Nachfolger. Mit der Inzidenzmatrix $L$ einer Relation, deren Zeile am Vorgänger $-1$ und am Ziel $+1$ enthält, gilt

$$\partial_t^2\mathcal I_d=-L^\top\operatorname{diag}(c_{ij}w_j)L.$$

Die Matrix ist symmetrisch. Eine einzelne reelle Wirkung mit zweimal stetig differenzierbaren Feldvariablen kann in denselben Variablen keinen strikt einseitigen, nichtdiagonalen Hesse-Block erzeugen. Eine kausale Lösungsregel wäre zusätzlich zu konstruieren.

> **Zwei genaue Prüfidentitäten.** Jede Kante liefert an ihren Enden entgegengesetzte Beiträge. Daher gelten $\sum_iJ_i=0$ und $\sum_i t_iJ_i=19\sum_j w_j-\sum_j w_j F_j$. Dies betrifft die Kantenreaktionen vor Abzug der Steller. Ein positiver Massestrom ist damit nicht identifiziert.

# Was an einem Schnitt erhalten bleiben muss

Randform   /   Zusammensetzung und Ordnungsänderung

Nach Einsetzen der inneren Gleichungen verbleibt bei konstanten Quellen auf den sieben Ausgangsgrössen

$$\Theta_B=\sum_{i\in B}J_i\,\delta t_i
 -\frac12\sum_{i=8,9,10}F_i\,\delta w_i.$$

Das Endgewicht ist fest. Für einen tatsächlich frei beweglichen Anschluss an ein anderes System muss dessen Randform die Gegenreaktion liefern. Variiert man im erweiterten Raum auch die Anfangszeiten bei weiterhin festem Referenzsystem, kommt $\sum_{i\in A}J_i\,\delta t_i$ hinzu. In A7 sind diese Zeitvariationen null. Das Randproblem lässt die drei Reaktionen als Ausgaben zu.

## Ein Schnitt durch dieselbe Geschichte

Teile $X=P\sqcup Q$ und zähle die Intervalle in den induzierten Teilordnungen neu. Setze $\Delta b=b-\bar b$, $\Delta c=c-\bar c$, wobei der Balken die getrennte Rechnung mit null für übergreifende Paare bezeichnet. Bei erhaltenem Paar bleiben die Markierungen erhalten. Für Geometrie und Staub fehlt in der getrennten Rechnung genau [8]

$$\mathcal I_{\mathrm{Schnitt}}
=-g_D\sum_{i\prec j}\Delta b_{ij}
-\frac12\sum_{i\prec j}w_j\Delta c_{ij}(t_j-t_i)^2.$$

Beim Skalarfeld kommt in physikalischen Einheiten $-a_0\sum_{i\prec j} v_j\Delta b_{ij}(\Phi_j-\Phi_i)^2/4$ hinzu. Die Steller und der gemeinsame Markenblock werden im Ganzen genau einmal gezählt. Eine Trennung des Markenblocks müsste auch seine gemischten Terme bewahren.

Auch zwei Endpunkte auf derselben Seite können einen anderen Koeffizienten erhalten, sobald ein Zwischenereignis auf der anderen Seite liegt. Bei einer Rechnung auf der vollständigen Ordnung ist der Schnittbeitrag bereits enthalten.

## Was eine Änderung der Ordnung bedeutet

Bei einer zulässigen Änderung $C\to C'$ auf derselben Ereignismenge mit unveränderten Feldern, Markierungen und Quellen liefert dieselbe Differenzformel die Wirkungsänderung, jetzt mit $\Delta b=b'-b$ und $\Delta c=c'-c$. Neu hinzugekommene und entfernte Paare zählen mit. Bei verändertem $N$ sind zusätzlich die Einzelterme und die Zuordnung der Felder zu regeln.

> **Offene Geometriefrage.** Bei festem $C$ ist $D(C)$ konstant. Eine endliche Wirkungsdifferenz legt weder eine Übergangswahrscheinlichkeit noch die Auswahl der Geschichte fest. Die Randform am Rechenschnitt ist kein hergeleitetes Anschlussgesetz für die Oberfläche eines Staubballs.

# Die Ordnung allein unterscheidet 17 und 20 nicht

Struktursatz   /   Notwendige Information für eine Kopplungsregel

**Satz.** Keine deterministische, unter Umbenennung kovariante Abbildung der unmarkierten Ordnung auf eine feste Paarmatrix kann die A7-Koeffizienten exakt reproduzieren. Dieser Befund gilt einzeln in N25 und N26. Er benötigt keine numerische Lösung.

## Beweis durch Vertauschung

Beide Ereignisse haben als einzige strikte Vergangenheit $\{0\}$ und dieselbe strikte Zukunft. Das Vertauschen von 17 und 20 bei festgehaltenen übrigen Ereignissen erhält daher die vollständige Relation. Die Prüfung verwendet alle 190 beziehungsweise 205 vergleichbaren Paare der archivierten Ordnungen [9].

Für jede Umbenennung $\sigma$ müsste $c_{\sigma i,\sigma j}(\sigma C)=c_{ij}(C)$ gelten. Für die beschriebene Vertauschung ist $\sigma C=C$ und $\sigma(18)=18$. Das verlangt $c_{17,18}=c_{20,18}$. Tatsächlich gilt aber

$$c_{17,18}=1-10^{-11},\qquad c_{20,18}=1.$$

Dieser Widerspruch bleibt auch bestehen, wenn die Regel die ganze unmarkierte Ordnung lesen darf. Eine unterscheidende Markierung oder zusätzliche Felddaten würden die Voraussetzungen ändern.

## Warum die kleine Abweichung wirksam ist

Setze $\Delta p=p_{20}-p_{17}$ und $L_{20}=\sum_{20\prec j} c_{20,j}w_j$. Die beiden Zielzeiten haben denselben Sollwert. Deshalb ist $t_{20}-t_{17}=\Delta p/K$. Wegen $w_{17}=w_{20}=0$ folgt aus der Differenz der beiden Reaktionen exakt

$$\Delta p\left(1+\frac{L_{20}}K\right)
=\epsilon w_{18}(t_{18}-t_{17}).$$

Die Summen der absoluten Koeffizienten der Zeile 20 sind 59 und 67. Also ist $|L_{20}|\leq67<K$. Setzt man nur $c_{17,18}$ auf eins zurück, verschwindet die rechte Seite und die Gleichungen erzwingen $\Delta p=0$. Die elf Präparationen von A7 haben alle $\Delta p>0$. Keine von ihnen lässt damit in diesem abgeänderten Modell eine Lösung zu.

> **Grenze des Satzes.** Die volle Präparation mit ungleichen Impulsen ist bereits markiert. Eine Regel, in der auch diese Daten mitvertauscht werden, kann kovariant sein. Der Satz betrifft die Rekonstruktion der festen Matrix allein aus der nackten Ordnung. Er schliesst alternative Dynamiken mit anderen Koeffizienten und Randbedingungen nicht aus.

# Die Rechnung an 22 Lösungen

Interne Reproduktion   /   Befunde an den offenen Ausgängen

Die Vergleichsreihe verwendet $H$, $k=32$, $W=2049$, $K=2^{22}$ und $p=(0,-\epsilon d/2,+\epsilon d/2,0)$ in der Reihenfolge $Z$. Der Wert $10^6d$ ist 1901, 2099 oder einer der neun Werte von 1941 bis 2021 in Zehnerschritten. Je eine vollständige Lösung pro Vorgabe und Ordnung wurde eingeschlossen. Alle verwenden die bereits veröffentlichten Daten [9].

## Zwei Darstellungen derselben Variation

Ein Programm summiert die Kanten. Ein zweites entwickelt das kubische Polynom in allen Zeiten, Gewichten und Hilfsimpulsen und differenziert die Monome einzeln. An den rationalen Mittelpunkten stimmen beide Wirkungswerte im Feldsektor und sämtliche 1’210 ersten Ableitungen exakt überein. Die Zahl 1’210 ergibt sich aus elf Fällen mit 54 und elf Fällen mit 56 Ableitungen.

Für die isolierten Beispiele bilden 34 beziehungsweise 36 Pflichtzeilen ein quadratisches System. Die exakte Inverse der Jacobi-Matrix am Mittelpunkt liefert im Radius $10^{-64}$ einen Newton-Schritt kleiner als $5\cdot10^{-73}$ und eine Kontraktionsschranke unter $8\cdot10^{-47}$. Damit liegt in jeder Box genau eine Lösung bei den zusätzlich fixierten Werten. Die Boxen belegen keine globale Eindeutigkeit.

## Was ein freier Ausgang ändern würde

Alle 154 Ausgangskomponenten der 22 Lösungen haben in den gewählten Einheiten einen Betrag über $10^{-4}$. Drei ausgewählte Reaktionen liegen in folgenden nach aussen gerundeten Bereichen. Die letzte Spalte zeigt $10^6J_e$.

| Ordnung | $J_9$ | $J_{10}$ | $10^6J_e$ |
|---|---|---|---|
| N25 | $[-1{,}291,-0{,}579]$ | $[0{,}474,1{,}374]$ | $[191,196]$ |
| N26 | $[-1{,}548,-0{,}636]$ | $[0{,}558,1{,}698]$ | $[-212,-207]$ |

Der Endwert wechselt in diesen Beispielen das Vorzeichen. Die Tabelle umfasst die 22 eingeschlossenen Lösungen. Eine Aussage über alle anderen möglichen Lösungen folgt daraus nicht.

> **Folgerung.** Mit unbelasteten, frei variierten Ausgängen bliebe keines dieser Beispiele stationär. Ob andere Lösungen unter einer solchen Bedingung existieren, ist offen. Die unabhängige interne Nachrechnung ersetzt keine externe Replikation.

# Was S1 für die Skalierung festlegt

Auswertung   /   Übergang zu S2

**Die Referenz für künftige Rechnungen steht fest.** Alle Tests verwenden dieselbe Normierung, dasselbe Vorzeichen der Reaktionen und eine ausgewiesene Liste der zulässigen Variationen. Die beiden Ordnungen liefern mit den unveränderten Schichtzahlen

| Ordnung | $N_0$ | $N_1$ | $N_2$ | $N_3$ | $D(C)$ |
|---|---|---|---|---|---|
| N25 | 40 | 29 | 27 | 29 | 46 |
| N26 | 45 | 27 | 32 | 30 | $-48$ |

Die Differenz $-94$ ist eine Differenz der geometrischen Summen. Die volle Wirkungsdifferenz braucht zusätzlich die Felder, die Normierung und die Zuordnung der Randdaten. Die beiden Zahlen bilden keine kontrollierte Verfeinerungsreihe.

## Welche Grössen dürfen mit der Auflösung laufen?

Bei festem Vierervolumen $V_4$ und einer Referenzdichte mit $\ell^4=V_4/N$ ergibt die Wahl des unverschmierten Kerns $T_*\propto N^{-1/4}$. Für eine feste physikalische Zeitspanne wächst die entsprechende dimensionslose Differenz wie $N^{1/4}$. Bei gleicher physikalischer Dichte und festem $S_*$ gilt $w_i=\ell^4\rho_i/S_*\propto N^{-1}$. Das ist eine Umrechnung für diesen Vergleich.

Eine physikalische Steifigkeit $k_{\mathrm{phys}}$ in einem Potential $k_{\mathrm{phys}}(\Delta T)^2/2$ entspricht dem dimensionslosen Koeffizienten $19 k_{\mathrm{phys}}T_*^2/S_*$. Ein dimensionsloser Steller mit konstantem $s$ hat beim Verfeinern daher im Allgemeinen eine andere physikalische Stärke. Auch $K$, die Sollwerte und die Lasten müssen vor dem Vergleich einer Skalierungsvorschrift folgen.

## Die nächste falsifizierbare Frage

Welche zusätzliche, vorab verfügbare Variable unterscheidet die Rollen von 17 und 20? S2 muss die Rollen unter Umbenennungen mitführen und für neue Ordnungen ohne Ereignisnummern definieren. Hängen Kopplungen von den variierten Feldern ab, gehört auch der Term $-\frac12\sum_{i\prec j}w_j(t_j-t_i)^2\,\delta c_{ij}$ zur Variation. Andernfalls würde man die Rückwirkung der neuen Regel auslassen.

> **Entscheidung.** S1 liefert die vollständige stationäre Referenz für Variante A. Die Definition einer skalenübergreifenden Dynamik, eine Vergleichsreihe bei grossem $N$ und ein Korrespondenznachweis stehen aus. P3 bleibt auf HOLD.

# Quellen und Reproduktion

Prüfstand   /   18. Dezember 2026   /   Version 1.0

Die internen Quellen sind auf den Merge-Commit [3ce076ff](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728) fixiert. Die Literaturnachweise begründen die verwendeten Referenzmodelle. Der markierte Staubkern, die Steller und die Aussagen zu den 22 Fällen gehören zu X6.

## Fachliteratur und Primärnachweise

[1] X6. [Modellvertrag, Abschnitte 2 und 5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) und [RAX-CQG, Abschnitte 2 bis 4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/docs/research/rax/cqg-v0.1/ARCHITECTURE.md). Kontinuumsziel, Bedingungen und Skalen.

[2] V. Husain und T. Pawłowski (2012). [Time and a physical Hamiltonian for quantum gravity](https://arxiv.org/abs/1108.1145). Irrotationaler Staub als Referenzfeld.

[3] D. M. T. Benincasa und F. Dowker (2010). [The Scalar Curvature of a Causal Set](https://arxiv.org/abs/1001.2725). Retardierter Operator und Intervallschichten.

[4] S. Surya (2019). [The causal set approach to quantum gravity](https://doi.org/10.1007/s41114-019-0023-1). M. Buck et al. (2015). [Boundary Terms for Causal Sets](https://arxiv.org/abs/1502.05388). Geometrische Summen und Grenzen ihrer Interpretation.

[5] X6. [Variationskandidat, Abschnitte 1 bis 5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/variation_v0_1/DERIVATION.md) und [gemeinsame Wirkung, Abschnitt 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/audit_wirkung/WIRKUNG.md). Einheiten, Skalarfeld und diskrete Variation.

[6] A. Belenchia, D. M. T. Benincasa und F. Dowker (2016). [The continuum limit of a 4-dimensional causal set scalar d'Alembertian](https://arxiv.org/abs/1510.04656).

[7] X6. [Kettenrechnung, Abschnitt 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/geometry_dynamics_v0_1/agents/source_clock.md). Zweites Schichtmoment und Normierung auf der äquidistanten Kette.

[8] X6. [Randwirkung, Abschnitte 2 und 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/pruefung/Nachweis.md), [Autonomie 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_autonomie_randbilanz_v0_1/Nachweis.md), [Autonomie 5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/Nachweis.md), [Autonomie 6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/pruefung/Nachweis.md) und [Kopplung an Ereignis 21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_emergente_metrik_bd_randterme_v0_1/Gutachten.md). Randvorgaben und Sonderterme.

[9] X6. [Autonomie 7, Nachweis](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/pruefung/Nachweis.md) und [Originalarchiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/X6_Autonomie_7_Pruefpaket.zip). Die Daten wurden für S1 wiederverwendet. Es gibt keine neue verblindete Stichprobe.

## Offline nachrechnen

Im entpackten Verzeichnis X6_SCALE_S1 startet **python3 -IBS verify.py** mit Python 3.12 die vollständige S1-Prüfung. Die Option **--mit-a7** wiederholt zusätzlich die Originalprüfung. Die Datei Randdaten.csv enthält die nach aussen gerundeten Intervalle in Einheiten von $10^{-12}$. Quellen.json nennt die einzelnen Dateien samt Prüfsummen. Der Browserbericht nutzt lokal darstellbares MathML.
