# S1 · Einheiten und Herkunft der 19 in der Staubwirkung

**Befund.** Die Zahl 19 hat eine dokumentierte Herkunft. Sie ist der Betrag des zweiten Schichtmoments einer äquidistanten Kette. X6 überträgt deren Uhrnormierung auf die endlichen Ordnungen N25 und N26. Die sechs Änderungsterme im Materiekern, die äusseren Sollwerte und eine physikalische Eichung dieser Uhr brauchen jeweils eine eigene Begründung.

Die internen Links sind auf den geprüften Stand [3ce076f, Autonomie 7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728) festgelegt. Die Rekonstruktion verwendet $T_*$ für die Zeiteinheit und $s=2^{21}$ für die Stellerkonstante. Dadurch bleibt der Unterschied zwischen den beiden früher mit $s$ bezeichneten Grössen sichtbar. $T_i$ bezeichnet hier eine dimensionsbehaftete Uhr. Der letzte Ereignisindex heisst in dieser Notiz $N-1$.

## 1. Vom Schichtoperator zum Materieterm

Bei Lichtgeschwindigkeit eins hat die Uhr $T_i$ die Dimension Länge. Für $i\prec j$ sei $r_{ij}$ die Zahl der Ereignisse strikt zwischen $i$ und $j$. Setze $b=(1,-9,16,-8,0,\ldots)$ und $a_0=4/(\sqrt{6}\,\ell^2)$. Der vierdimensionale, unverschmierte Benincasa–Dowker-Operator lautet

$$
(B\phi)_j=a_0\left[-\phi_j+\sum_{i\prec j} b_{r_{ij}}\phi_i\right].
$$

Die erste Schicht hat $r=0$. Der Index des Ziels steht bei der Matrix $B_{ji}$ vorn und beim Paar $c_{ij}$ hinten. Im Folgenden steht $B^{(c)}$ für dieselbe Formel mit den jeweils geprüften Paarwerten $c_{ij}$. Der ursprüngliche Operator benutzt $c_{ij}=b_{r_{ij}}$.

X6 setzt für den wirbelfreien Staubkandidaten

$$
\begin{aligned}
\Gamma_j[T]
&=\tfrac12\left[B^{(c)}(T^2)_j-2T_j(B^{(c)}T)_j+T_j^2(B^{(c)}1)_j\right]\\
&=\frac{a_0}{2}\sum_{i\prec j}c_{ij}(T_j-T_i)^2,\\
S_d&=-\tfrac12\sum_j\omega_j(1+\Gamma_j).
\end{aligned}
$$

Die zweite Zeile folgt auf jeder endlichen Ordnung durch Ausmultiplizieren. Die Diagonale fällt weg. Der Beitrag mit $B^{(c)}1$ sichert die Invarianz von $\Gamma$ unter einer konstanten Verschiebung der Uhr. Für den ursprünglichen Operator motiviert der Grenzwert $\Box-R/2$ diese Kombination, weil der Term ohne Ableitungen formal verschwindet. Der Grenzwertsatz betrifft einen Poisson-Mittelwert unter Bedingungen an Feld und Raumzeit. Er liefert für die sechs markierten Paare und die einzelnen endlichen Ordnungen keine entsprechende Konvergenzaussage.

Quellen sind [Benincasa und Dowker, korrigierte Fassung v4, Gl. (2)–(3)](https://arxiv.org/abs/1001.2725v4), [Belenchia, Benincasa und Dowker, Grenzwert des Mittels](https://arxiv.org/abs/1510.04656v2) und der [X6-Variationskandidat vom 6. November 2026, §§1–2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/variation_v0_1/DERIVATION.md#L30-L103).

## 2. Woher die 19 kommt

In der Kette mit konstanter Schrittweite $T_*$ trägt der Vorgänger im Abstand $h=1,2,3,4$ den Koeffizienten $b_{h-1}$. Für einen inneren Ort mit allen vier Vorgängern gilt

$$
\sum_{h=1}^4 b_{h-1} h^2=1-9\cdot4+16\cdot9-8\cdot16=-19.
$$

Daher ist $\Gamma_j=-19a_0T_*^2/2$. Die unabhängige Variation eines inneren positiven Dichtegewichts verlangt $1+\Gamma_j=0$. Für diese Kettenuhr folgt

$$
T_*^2=\frac{2}{19a_0}=\frac{\sqrt6}{38}\ell^2.
$$

Der [Kettennachweis vom 13. November 2026, §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/geometry_dynamics_v0_1/agents/source_clock.md#L37-L57) hält die ersten und letzten vier Punkte fest. Bei konstanten positiven Gewichten stimmen im Inneren zusätzlich die ein- und ausgehenden Beiträge der Uhrgleichung überein. In den Einheiten dieses [N11-Vergleichs](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/geometry_dynamics_v0_1/README.md#L3-L27) ist $\ell=1$. Die gleiche Konvention erscheint im [N15-Bericht vom 20. November, §§1 und 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/synchronized_distributed_dust_v0_1/README.md#L5-L29) und in der [Methodenstudie zu N23](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/methods/staubball-methoden.md#L95-L106).

Auf N25 und N26 ist die Übernahme von $T_*$ eine Modellkonvention. Sie setzt weder eine gleichmässige Kette in diesen Ordnungen voraus noch impliziert sie, dass die Uhr die Eigenzeit der Staubmaterie misst. Der Sollwert $19/6$ am Steller 3 wird separat vorgegeben.

## 3. Einheiten und Arbeitswirkung

Wir schreiben die im Projekt teils gleich bezeichneten Gewichte ausdrücklich als $\omega_j=S_* w_j$ mit fester Wirkungseinheit $S_*>0$. Die Uhren erfüllen $T_j=T_0+T_*t_j$ bei festem Zeitursprung. Die folgende Tabelle rekonstruiert die Einheiten der Gleichungen.

| Grösse | Dimension bei Lichtgeschwindigkeit eins |
|---|---|
| $T_j,T_*,\ell$ | Länge |
| $a_0,B$ | inverse Länge zum Quadrat |
| $\rho_j$ im Staubansatz | Wirkung pro Vierervolumen |
| $\omega_j=\ell^4\rho_j$, $S_*$, $S_d$ | Wirkung |
| $t_j,w_j,c_{ij},\Gamma_j,F_j,J_i$ | dimensionslos in den Arbeitsgleichungen |
| $\partial S_d/\partial T_i$ | Wirkung pro Länge |

Das integrierte Dichtegewicht $\omega_j$ ist von einer Ruhemasse auf einem räumlichen Schnitt zu unterscheiden. Die Definition des Gewichtes liefert weder einen positiven Strom noch die räumliche Messvorschrift dafür. Die Konstruktion setzt $\ell$ und die Umrechnung bei der Feldvariation fest.

Direktes Einsetzen liefert

$$
\begin{aligned}
F_j &=19(1+\Gamma_j)=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2,\\
\mathcal I_d&=19S_d/S_*=-\tfrac12\sum_j w_j F_j,\\
f_{ij}&=c_{ij}w_j(t_j-t_i),\quad
J_i=\sum_{i\prec j} f_{ij}-\sum_{h\prec i} f_{hi},\\
\frac{\partial S_d}{\partial T_i}&=\frac{S_*}{19T_*}J_i,\qquad
\frac{\partial S_d}{\partial\omega_j}=-\frac{F_j}{38}.
\end{aligned}
$$

Die ursprüngliche gerichtete Kantenreaktion ist $\omega_j a_0c_{ij}(T_j-T_i)/2$. Der Faktor $1/2$ ist durch die Umrechnung bereits in $S_*/(19T_*)$ enthalten. Ein weiteres Halbieren von $f_{ij}$ wäre falsch. Im isolierten Materieterm gilt $\sum_iJ_i=0$ durch paarweise Aufhebung. Obwohl die einzelnen $F_j$ nur Vorgängerzeiten benutzen, umfasst die Zeitvariation auch Nachfolger.

Diese Umrechnung folgt der [Randwirkungsstudie vom 15. Dezember 2026, §§2–3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/pruefung/Nachweis.md#L13-L30) und der [ursprünglichen Stromvariation](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/variation_v0_1/DERIVATION.md#L148-L190). Der positive Gesamtfaktor bewahrt die stationären Gleichungen bei konsistenter Skalierung aller Terme. Für eine Quantenphase bliebe $S_{A,\mathrm{phys}}/\hbar=S_*\mathcal I_A/(19\hbar)$ massgeblich. Eine Identifikation von $\mathcal I_A$ mit der Phase bedürfte einer zusätzlichen Festlegung.

## 4. Die sechs markierten Paare

Alle sechs Paare sind in beiden Ordnungen Links. Ihr unveränderter Schichtwert ist daher jeweils 1. Geändert wird der Materieteil.

| Paar | Zusatz | Gesamtwert $c_{ij}$ |
|---|---:|---:|
| $15\to16$, $16\to18$, $17\to18$, $18\to7$ | $-10^{-11}$ je Paar | $1-10^{-11}$ |
| $22\to7$ | $-89/8$ | $-81/8$ |
| $22\to21$ | $19969/256$ | $20225/256$ |

Einen solchen Unterschied zwischen Links kann eine Funktion der Zwischenzahl allein nicht liefern. Die [Gegenrechnung an Ereignis 21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_emergente_metrik_bd_randterme_v0_1/Gutachten.md#L15-L48) zeigt, dass N26 unter den dortigen Voraussetzungen mit dem rohen Wert an $22\to21$ scheitert. Daraus folgt keine eindeutige Herleitung der gewählten Korrektur.

Die geometrische Zählform $D(C)=N-M_0+9M_1-16M_2+8M_3$ verwendet weiterhin die unmarkierten Schichten. Sie beträgt 46 für N25 und −48 für N26. Sie ist bei fester Ordnung unabhängig von den Feldern. Ihre relative Bedeutung beim Wechsel der Ordnung bleibt eine eigene Frage.

## 5. Anschluss an die offene Variante A

In den Arbeitsgrössen der [Autonomie 6, §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/pruefung/Nachweis.md#L24-L47) schreiben wir bei festen Quellen bis auf einen feldunabhängigen Term

$$
\mathcal I_A=\frac{19S_{A,\mathrm{phys}}}{S_*}
=\mathcal I_d-\frac{s}{2}\big[(t_3-19/6)^2+(t_7-7)^2\big]
 +(W-2048)t_3-\sum_{i\in Z}p_i t_i .
$$

Ein dimensionsloser Lastwert $p_i$ entspricht damit einer Reaktion $S_*p_i/(19T_*)$. Die physikalischen Koeffizienten zu $s$ und $K$ hätten den gemeinsamen Umrechnungsfaktor $S_*/(19T_*^2)$. $K$ steht hier in der separaten Bedingung $t_i-\tau_i=(p_i+\sum_{l\in Z}p_l)/K$ auf $Z=\{15,17,20,22\}$. Die [Randwirkungsstudie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/pruefung/Nachweis.md#L68-L84) behandelt eine bewegliche Realisierung mit gemeinsamem Bezug für $K=s$ und $W=2048$.

[Autonomie 7, §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/pruefung/Nachweis.md#L12-L33) hält die Anfangszeiten und die vier Marken fest. Die Bedingung $J_i=p_i$ an den Marken ist zusätzlich auferlegt. An den offenen Ausgängen $8,9,10,N-1$ wird keine verschwindende Randreaktion gefordert. Eine geschlossene physikalische Randpräparation folgt aus der Normierung nicht.

## 6. Eigene Offline-Gegenprüfung

[einheiten.py](einheiten.py) liest ausschliesslich das über SHA-256 identifizierte Modell aus dem Originalarchiv der Anfangsreaktionen. Auf einem neu gewählten rationalen Testfeld je Ordnung prüft es die rohe und die korrigierte Kopplung. Die drei Kettenmomente sind $(0,-1,-19)$. Alle 102 Produktidentitäten und 204 partiellen Ableitungen stimmen exakt. Die zentralen Differenzen sind bei der gegebenen Polynomordnung exakt. Formale Ableitungen an fixierten Variablen dienen ausschliesslich der Vorzeichenkontrolle. Die Testfelder sind keine stationären Lösungen.

```sh
python3 -IBS einheiten.py X6_Anfangsreaktionen/Modell.json
```
