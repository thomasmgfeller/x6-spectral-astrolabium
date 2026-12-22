# I1.12 · Die sieben ursprünglichen Randlasten

**Ergebnis.** An jedem der sechs I1.6-Quader gibt es sieben unabhängige virtuelle Antworten. Die innere Stationarität erhält diesen Rang. Die anschliessende Festlegung aller Präparationsdaten isoliert hingegen eine einzige Lösung. Schon bei Variation von D allein liegen die tatsächlichen Lasten in keinem echten affinen Unterraum von $\mathbb R^7$.

Wir verwenden den Staubsektor von [S1, Abschnitte „Sieben offene Grössen“ und „Was an einem Schnitt erhalten bleiben muss“](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) auf den [I1.6-Ordnungen und Eingabequadern](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md). Die Enduhr heisst $T=N-1$. Ihr Gewicht bleibt $2^{-20}$. Die sieben Koordinaten und ihre konjugierten Lasten sind

$$
b=(t_8,t_9,t_{10},t_T,w_8,w_9,w_{10}),\qquad
L=(J_8,J_9,J_{10},J_T,-F_8/2,-F_9/2,-F_{10}/2).
$$

Für $d_{ij}=t_j-t_i$ gilt $F_j=19+\sum_i c_{ij}d_{ij}^2$, $G_j=\sum_i c_{ij}d_{ij}$ und $J_i=\sum_j c_{ij}w_j d_{ij}-w_iG_i$. Alle Summen verwenden die markierten Relationen. Die innere Variation hält $b$ fest. Nach Einsetzen der inneren Gleichungen ist die Randform $L\cdot db$. Ändert man zusätzlich den Steller W, kommt in der S1-Normierung $t_3\,dW$ hinzu. Die Anfangsuhren bleiben fest.

## Virtuelle Variation vor der stationären Elimination

Bei festem Rand und festen Gewichten betrachte die sieben inneren Uhren $(11,16,12,13,14,18,23)$. Jede Spalte von $\partial L/\partial t_i$ enthält oben $w_j c_{ij}$ für die vier Randuhren und unten $c_{ij}d_{ij}$ für die drei Randgewichte. Auf $8,9,10$ haben die ersten drei Paare jeweils dieselben Koeffizienten $(-8,0,0)$, $(16,-8,0)$ und $(-9,16,-8)$. Uhr 23 trifft davon keine, aber $c_{23,T}=1$. Paarsubtraktion und Entwicklung nach Spalte 23 ergeben als Determinantenbetrag

$$
8^6 w_8w_9w_{10}w_T\,
|(t_{16}-t_{11})(t_{13}-t_{12})(t_{18}-t_{14})|>0.
$$

Auch die direkte Randableitung bei festem Inneren ist regulär. Die drei Gewichte koppeln dreieckig an die ersten drei Uhren mit Diagonale $-G_j$. Der Gewichtsblock ist null. Die getrennte Enduhr liefert $-w_T\sum_i c_{iT}$, also $27w_T$ in N25 und $4w_T$ in N26. Das gibt vier positive und drei negative Eigenwerte. Für die nötigen Schranken

$$
-G_8>9t_8,\qquad G_9>9t_9,\qquad -G_{10}>7t_{10}
$$

genügt $6{,}99<t_7<t_8<t_9<t_{10}$. Beiträge anderer Randuhren haben jeweils das günstige Vorzeichen, insbesondere $-9d_{8,10}+d_{9,10}<0$. Die übrigen Terme sind affin in der Zielzeit. Der Prüfer testet Wert bei $6{,}99$ und Steigung mit rationalen Hüllen der inneren Uhren.

## Nach innerer Stationarität

Sei $y$ der Vektor der inneren Uhren, freien inneren Gewichte und vier Hilfsimpulse $\pi$. Zunächst werden allein $\mathcal I_y=0$ gelöst. Für die Hesse-Matrix $H$ folgt dann lokal

$$
D_b L_{\rm stat}=H_{bb}-H_{by}H_{yy}^{-1}H_{yb}.
$$

Wir beweisen die Invertierbarkeit von $H_{yy}$ und bestimmen die Trägheit des Ausdrucks durch Differenz der Trägheiten von $H$ und $H_{yy}$. Dabei bezeichnen $v_i$ die Uhrvariationen. Die Anfangsvariationen sind null. Das Eliminieren der vier Impulse liefert vier positive Richtungen und lässt mit $S=2^{21}$, $Z=(15,17,20,22)$ die Zeitform

$$
-\sum_{ij}c_{ij}w_j(v_j-v_i)^2-S(v_3^2+v_7^2)
-2S\left(\sum_{i\in Z}v_i^2-\tfrac15(\sum_{i\in Z}v_i)^2\right).
$$

Jedes freie Gewicht fügt eine positive und eine negative Richtung hinzu. Übrig bleibt die Zeitform auf dem Kern der gemischten Zeilen

$$
G_jv_j=\sum_i c_{ij}d_{ij}v_i.
$$

Denn diese Zeilen sind in kausaler Reihenfolge mit durchweg von null getrennten Diagonalen auflösbar. Nimmt man die Zeilen selbst als Koordinaten, bilden sie mit den Gewichtsvariationen reguläre Sattelblöcke. Alle Terme der Zeitform mit einer solchen Koordinate lassen sich durch Verschieben der zugehörigen Gewichtsvariation entfernen.

Für $H_{yy}$ bleiben die sechs Uhren $(3,7,15,17,20,22)$ frei, alle vier Randuhren sind fest. Für $H$ kommen die drei Randgewichte mit ihren drei Zeilen hinzu. Jetzt bleibt ausser den sechs Uhren noch $v_T$ frei. Auf $v_T=0$ schreibt der Prüfer in beiden Fällen $v_i=\rho_i\cdot v_{\rm sechs}$. Bei beweglichem Rand genügt für $j=8,9,10$ die Schranke

$$
\|\rho_j\|_1\le \sum_i |c_{ij}|\,\|\rho_i\|_1/g_j,\qquad (g_8,g_9,g_{10})=(9,9,7)
$$

aus $0\le d_{ij}\le t_j$. Die drei Randspalten tragen pro Matrixeintrag zusammen höchstens $\sum_{j=8}^{10}w_j\sum_i |c_{ij}|(\|\rho_i\|_1+\|\rho_j\|_1)^2<9000$ bei. Die symmetrische Intervallelimination in Reihenfolge $(3,7,17,20,22,15)$ ergibt in beiden Fällen sechs Pivots unter $-2\cdot10^6$. Die reine $v_T$-Richtung ist positiv. Daher ist $H_{yy}$ regulär und die reduzierte Antwort hat Trägheit **(4 positiv, 3 negativ)**. Offene Lasten mussten dazu nirgends verschwinden.

## Welche Richtungen sind tatsächlich zugelassen?

Die Karte $b\mapsto(J_0,J_1,J_2,\pi)$ nach innerer Elimination ist ebenfalls lokal regulär. Denn mit diesen sieben zusätzlichen Vorgaben ist das vollständige Gleichungssystem regulär. Nach Einsetzen von $\pi=p$ und der vier zugehörigen Uhren gilt für das [zentrierte System](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/differenzen.md) $P D H_{\rm Gleichungen}=I-D\Phi$ mit $\|D\Phi\|_r<0{,}057$. Beide Faktoren links sind quadratisch. Auch der Koordinatenwechsel $X_j=w_jt_j$ ist regulär. Eliminieren des inneren Blocks liefert die behauptete Karte.

Damit bleiben in S1 bei festem $p$ und freien drei Anfangsreaktionen lokal drei Richtungen, auf denen die Lastableitung injektiv ist. I1.6 schreibt auch diese Reaktionen vor. Bei vollständig fester Eingabe bleibt keine Richtung. Sieben frei einstellbare Reaktionen und Impulse wären eine Erweiterung der Präparation.

**Differentieller Rang bei wechselnder Eingabe.** Im Mittelpunkt jedes Quaders haben die Abbildungen $(D,a,W)\mapsto b$ und $(D,a,W)\mapsto L$ jeweils Rang drei. Der Prüfer trennt sogar alle 35 Dreierminoren jeder Ableitung von null. Bei festem $W=2049$ folgt dort Rang zwei. Die linearen Koeffizienten in den normierten Eingaben sind genau die Ableitungen im Ursprung. Für jeden einzelnen Koeffizienten genügt die I1.6-Schranke $6\cdot10^{-20}$ in der Koeffizientensummennorm. Für $X_j/w_j$ wird die Quotientenregel verwendet.

**Affiner Rang sieben.** Setze $a=0$, $W=2049$, $u=(2D-l-h)/(h-l)=k/4$ mit $k=-4,\ldots,3$ im jeweiligen D-Intervall $[l,h]$. Die Iteration aus I1.5 umschliesst die acht exakten zulässigen Lösungen durch ihr rational ausgewertetes Residuum geteilt durch $1-q$ in der gewichteten Norm. In jeder Klasse bilde die sieben Lastdifferenzen zur ersten Lösung als Zeilen von $A$. Für die Intervallmitte $C$ wird $VC=I$ exakt geprüft. Mit der Radiusmatrix $R$ ergibt sich $\|\,|V|R\,\|_\infty<10^{-14}$. Somit ist jede eingeschlossene Matrix regulär. Die exakten Lösungen sind hier wesentlich, besonders im schmalen Modus U.

Keine feste, von null verschiedene Randverschiebung liefert also über diese Familie stets dieselbe virtuelle Arbeit. Das verbietet keine nichtlineare Parametrisierung. Die Rechnung führt kein Messgerät ein und beweist keine zeitlich gerichtete Übertragung der Antworten.

[Prüfer](rand.py) im entpackten Hauptordner mit `python3 -IBS gesamt/rand.py` ausführen.
