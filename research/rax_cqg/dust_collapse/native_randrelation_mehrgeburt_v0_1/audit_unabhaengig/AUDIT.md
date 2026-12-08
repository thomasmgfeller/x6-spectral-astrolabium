# Getrennte Kontrolle der bedingten nativen Randrelation

Diese Kontrolle rekonstruiert die Koeffizienten aus allen offenen Intervallen der ursprünglichen Ordnungen und bildet anschließend die vollständigen Wirkungen. Sie importiert weder die Hauptimplementierung noch eine andere Auditimplementierung. Die sechs alten Modifikationen werden nicht entfernt: Die vollständigen Wirkungen `pure_BD` und `archived_pairs` werden getrennt subtrahiert. Ihre neuen Differenzwirkungen stimmen überein, ohne dass dadurch alte stationäre Belegungen gleichgesetzt werden.

## 1. Gemeinsame Zwischenzeile und unterschiedliche Terminalzeilen

Für die alten Uhrargumente (b_i=T_i) mit

\[
K=\{3,4,5,6,15,16,17,19,20,21,22\}
\]

ergibt die unabhängige Intervallzählung folgende vollständigen nichtverschwindenden alten Trägerkoeffizienten. N25 hat ein freies Zwischenereignis; N26 hat zwei unvergleichbare freie Zwischenereignisse mit derselben Zeile.

| (i) | Zwischenzeile (c_i) | Terminal N25 (d_i^{25}) | Terminal N26 (d_i^{26}) |
| --- | ---: | ---: | ---: |
| 3 | −8 | 0 | 0 |
| 4 | 1 | −9 | 16 |
| 5 | 1 | −9 | 16 |
| 6 | 1 | −9 | 16 |
| 15 | −8 | 0 | 0 |
| 16 | 16 | −8 | 0 |
| 17 | 16 | −8 | 0 |
| 19 | −9 | 16 | −8 |
| 20 | 16 | −8 | 0 |
| 21 | 1 | −9 | 16 |
| 22 | −9 | 16 | −8 |

Es gilt (sum c_i=18), (sum d_i^{25}=-28) und (sum d_i^{26}=48). Jeder neue Zwischenort koppelt mit Koeffizient 1 an seinen Terminalort. In N26 besteht keine Relation zwischen den beiden Zwischenorten. Die alten Orte 0, 1 und 2 haben verschwindende neue Wirkungskoeffizienten, bleiben aber kinematische Vorgänger. Die maximalen alten Vorgänger sind genau 4, 5, 6 und 21.

Setze (m=1) für N25 und (m=2) für N26, (x_j,w_j) für die freien Zwischenpaare und (t,W) für die gehaltenen Terminaldaten. Mit

\[
B=\sum_i c_i b_i,\qquad C=\sum_i c_i b_i^2,
\qquad A(x)=18x^2-2Bx+C,
\]

\[
J_N(t)=\sum_i d_i^N(t-b_i)^2
\]

ist die vollständige Erweiterung

\[
\Delta S_N=-\frac12\left(W+\sum_{j=1}^m w_j\right)
-\frac a4\left[
\sum_{j=1}^m w_jA(x_j)
+W\left(J_N(t)+\sum_{j=1}^m(t-x_j)^2\right)\right].
\]

Diese Darstellung wurde mit der Differenz beider vollständigen Wirkungen verglichen. Die neuen-neuen Paare sind vollständig enthalten.

## 2. Exakte Lösung im positiven strikten Vertrag

Die unveränderten freien Gleichungen eines Zwischenpaares lauten

\[
F_w=-\frac a4\left(18x^2-2Bx+C+\frac2a\right)=0,
\]

\[
F_x=-\frac a2\left[w(18x-B)+W(x-t)\right]=0.
\]

Setze

\[
D=B^2-18\left(C+\frac2a\right),\qquad
L=\max(b_4,b_5,b_6,b_{21}).
\]

**Unter (a>0), (W>0) und sämtlichen alten strikten Ordnungsbedingungen existiert genau dann eine zulässige kritische Lösung, wenn**

\[
D>0,\qquad L<r<t,\qquad r=\frac{B+\sqrt D}{18}.
\]

**Sie ist eindeutig** und lautet für jedes Zwischenpaar

\[
x_j=r,\qquad w_j=\frac{W(t-r)}{\sqrt D}>0.
\]

Der Beweis kommt ohne unkontrolliertes Quadrieren aus. Die Gewichtsbedingung ist eine quadratische Gleichung, deren vollständige Quadratform

\[
18\left(18x^2-2Bx+C+2/a\right)=(18x-B)^2-D
\]

direkt geprüft wird. Bei (D<0) existiert keine reelle Wurzel. Bei (D=0) gilt (18x-B=0); die ursprüngliche Uhrgleichung wird dann zu (aW(t-x)/2>0), kann also in der offenen Domäne nicht verschwinden. Bei (D>0) erzwingt die Uhrgleichung (w(18x-B)=W(t-x)>0). Deshalb ist nur die obere Wurzel zulässig. Die untere Wurzel erzwingt bei derselben strikten Uhrordnung ein negatives Gewicht. Die dargestellten Ausdrücke werden in beide ursprünglichen Gleichungen zurückeingesetzt.

Die Bedingungen (L<r<t) reichen zusammen mit der alten vollständigen Ordnung für alle neuen strikten Relationen aus. Jeder alte neue Vorgänger liegt unter einem der vier maximalen Vorgänger; sämtliche neuen Orte liegen nach den Zwischenorten beziehungsweise sind diese selbst. In N26 ist (x_{23}=x_{24}) erlaubt: Die beiden Ereignisse sind unvergleichbar. Eine zusätzliche numerische Labelordnung würde die tatsächliche Domäne verändern.

Eine radikalfreie, äquivalente Form setzt (q=18t-B) und (v_k=18b_k-B) für (k\in\{4,5,6,21\}). Zusätzlich zu (D>0) gilt dann

\[
q>0,\qquad D<q^2,
\]

und für jedes (k) entweder (v_k\leq0) oder (v_k>0\) und (D>v_k^2). Die Vorzeichenbedingungen stehen vor den quadrierten Ungleichungen. Gleichheit an einem Uhrendpunkt bleibt ausgeschlossen.

## 3. Hesse-Matrix, voller Rang und Ausnahmefälle

Für jedes freie Paar ergibt die vollständige Variation

\[
H_j=\begin{pmatrix}
-\frac a2(18w_j+W)&-\frac a2(18x_j-B)\\
-\frac a2(18x_j-B)&0
\end{pmatrix},
\qquad \det H_j=-\frac{a^2}{4}(18x_j-B)^2.
\]

N26 hat genau die direkte Summe zweier solcher Blöcke. Auf der zulässigen kritischen Lösung ist ((18r-B)^2=D>0). Daher ist die innere Hesse-Matrix überall invertierbar. Sie bildet eine nichtverschwindende quadratische Untermatrix des vollständigen Differentials (d_{(b,u)}F). Dessen Rang ist somit 2 beziehungsweise 4. Die kritischen Punkte sind Sättel mit Trägheit ((1,1)) beziehungsweise ((2,2)), keine durch dieses Ergebnis nachgewiesenen Minima.

**Innerhalb des offenen Vertrags gibt es weder mehrere zulässige Zweige noch singuläre kritische Punkte.** Diese Aussage folgt aus der tatsächlichen Lösung und den berechneten Matrizen; sie wird nicht aus einem allgemeinen Satz über singuläre Hesse-Matrizen abgeleitet.

Nullnenner und Randfälle werden in den ursprünglichen Gleichungen behandelt. Für (w=0), (a,W>0) und (t>x) bleibt (F_x=aW(t-x)/2>0). Bei (W=0), (w>0) und (a>0) würde die Uhrgleichung (18x-B=0) erzwingen und die Dichtegleichung zusätzlich (D=0); der Terminalwert (W=0) liegt außerhalb des geprüften Vertrags. Bei (D=0) und gleichzeitig (t=x) kann eine algebraische kritische Familie auftreten, verletzt aber die strikte Uhrordnung. Solche Randfamilien dürfen nicht stillschweigend in die offene positive Domäne aufgenommen werden. Ebenso können negative Terminalgewichte andere algebraische Lösungen zulassen; sie gehören nicht zur vorliegenden Relation.

## 4. Vollständiger Kovektor und direkter Lagrange-Nachweis

Für jedes (i\in K) ergibt sich mit der festgelegten Support-Orientierung

\[
p_i=-\frac a2\left[
mwc_i(r-b_i)+Wd_i^N(t-b_i)\right].
\]

Die alten Uhrkomponenten außerhalb (K) und alle alten Gewichtsableitungen verschwinden. Am gehaltenen alten Ort 3 wird die Reaktion angegeben; sie wird nicht zu einer neu verlangten freien Nullgleichung.

Auf der kritischen Lösung verschwinden sämtliche mit den freien Gewichten multiplizierten Beiträge. Daher lautet die reduzierte Wirkung

\[
S_{\rm red}=-\frac W2-\frac{aW}{4}
\left[J_N(t)+m(t-r)^2\right].
\]

Die implizite Ableitung der quadratischen Gleichung ergibt

\[
\frac{\partial r}{\partial b_i}
=\frac{c_i(r-b_i)}{18r-B}
=\frac{c_i(r-b_i)}{\sqrt D}.
\]

Direktes Differenzieren zeigt (p=-d_bS_{\rm red}). Der Prüfer kontrolliert zusätzlich die Symmetrie der gemischten Ableitungen des Kovektors. Damit ist die Relation für feste zulässige Terminal- und kinematische Daten ein glatter exakter Graph über der offenen zulässigen Menge der elf Randuhren. Die kanonische Einsform zieht auf (-dS_{\rm red}) zurück; ihre äußere Ableitung ist null. Der Graph hat Dimension elf in einem 22-dimensionalen Kotangentialraum und ist deshalb lagrangesch. Eine Zusammenhangsaussage über seine Domäne wird nicht benötigt und nicht behauptet.

Die gehaltenen Terminalgradienten werden separat geprüft:

\[
q_t=-\frac{aW}{2}\left[
\sum_i d_i^N(t-b_i)+m(t-r)\right],
\]

\[
q_W=-\frac12-\frac a4\left[J_N(t)+m(t-r)^2\right].
\]

Hier bedeutet (q=dS). Ein gleichzeitiges Variieren des Terminalwertes und einer numerisch gleichen alten Uhr wäre ein zusätzlicher Rand-Pullback und ist in dieser partiellen Ableitung nicht enthalten.

## 5. Bedingtes Korollar zur gemeinsamen vollständigen alten Geschichte

### 5.1 Identische Terminaldaten

Bei identischen vollständigen alten (T,w), derselben alten Kernfassung und identischen (a,t,W) besitzen beide Erweiterungen dieselben bedingten Werte (r,w). An der freien alten Uhr 15 ist

\[
p^{25}_{15}=4aw(r-T_{15})>0,\qquad
p^{26}_{15}=8aw(r-T_{15})=2p^{25}_{15}.
\]

Die notwendige Verklebung verlangt jeweils (partial_{T_{15}}S_O=p_{15}). Derselbe alte vollständige Zustand unter derselben Wirkung kann nicht beide verschiedenen rechten Seiten zugleich liefern. Hier wird **keine separate alte Stationarität vorausgesetzt**. Es ist ein algebraisches Korollar der neuen Kovektoren unter den genannten Gleichheitsbedingungen.

Der hier verwendete Faktor zwei setzt identische Terminaldaten voraus. Kleinere gemeinsame Anfangsideale, verschiedene alte Belegungen und eine gesondert begründete physische Anfangswerttheorie bleiben offen. Am gehaltenen Ort 3 tritt derselbe Faktor zwei auf, doch dort wird keine neue freie Verklebungsgleichung verlangt. Die mathematischen Kovektoren sind nicht dadurch als physisch gemessene Impulse identifiziert.

### 5.2 Auch unterschiedliche positive gehaltene Terminaldaten

Die beiden freien alten Uhren 15 und 16 liefern zusammen ein stärkeres Zertifikat. Die Terminaldaten ((t_{25},W_{25})) und ((t_{26},W_{26})) dürfen jetzt verschieden sein. Die ganze alte Belegung, die alte Kernfassung und (a) bleiben identisch; die Terminalparameter werden in jeder Randaufgabe weiterhin unabhängig gehalten. Die eindeutige Zwischenzeit (r) hängt nur von alten Uhren und (a) ab und ist deshalb weiterhin gemeinsam. Die Zwischengewichte heißen nun (w_{25}) und (w_{26}).

Aus den direkt aus den vollständigen Wirkungen differenzierten Kovektoren folgt

\[
p^{25}_{15}-p^{26}_{15}
=4a(r-T_{15})(w_{25}-2w_{26}).
\]

Da (r-T_{15}>0), erzwingt die Gleichheit an der ersten freien alten Uhr (w_{25}=2w_{26}). Mit (c_{16}=16), (d^{25}_{16}=-8) und (d^{26}_{16}=0) folgt dann an der zweiten freien alten Uhr

\[
p^{25}_{16}-p^{26}_{16}
=4aW_{25}(t_{25}-T_{16})>0.
\]

Die letzte Lücke ist aufgrund (T_{16}<r<t_{25}) strikt positiv. Beide alten Ableitungen können folglich nicht zugleich mit beiden Antworten übereinstimmen. Es wird weder ein Terminalparameter angepasst noch eine alte stationäre Voraussetzung benutzt.

Ein divisionsfreies Zertifikat fasst diese Trennung in einer Randkombination zusammen:

\[
\Xi=(r-T_{15})p_{16}+2(r-T_{16})p_{15}.
\]

Direktes Einsetzen ergibt

\[
\Xi_{26}=0,\qquad
\Xi_{25}=4aW_{25}(t_{25}-T_{16})(r-T_{15})>0.
\]

Damit sind die beiden bedingten Kovektorantworten selbst bei verschiedenen positiven gehaltenen Terminaldaten disjunkt, sofern dieselben alten Uhren und dieselbe Skala verwendet werden. Für eine gemeinsame vollständige alte Belegung unter derselben alten Wirkung widerspricht dies den beiden notwendigen freien Verklebungsgleichungen. Es bleibt eine Aussage über den erklärten Variationsvertrag. Kleinere gemeinsame Anfangsideale, verschiedene alte Belegungen oder Kernfassungen, zusätzliche Wechselwirkungen und ein Rand-Pullback, der die bisher unabhängigen gehaltenen Terminalparameter anders mitvariiert, werden dadurch nicht entschieden. (Xi) wird nicht als verfügbares physisches Messobservable ausgegeben.

## 6. Reproduktion und Grenzen

`unabhaengig_pruefen.py` benötigt SymPy 1.14.0. Standardaufruf und `--check` lesen nur und vergleichen das vollständige Ergebnis bytegenau mit `Unabhaengiges_Register.json`. `--write` dient dem erstmaligen Aufbau dieses Auditregisters. Mit `--source` kann die gepinnte ursprüngliche `Stationaritaetsdaten.json.gz` explizit angegeben werden; sonst wird `../quellen/Stationaritaetsdaten.json.gz` verwendet.

128 Ableitungsidentitäten umfassen 92 alte Uhr-/Gewichtsidentitäten, vier gehaltene Terminalableitungen und 32 exakt zentrale Differenzen sämtlicher freien, elf alten Rand- und beiden Terminalvariablen. Dazu kommen die vollständigen Wirkungs-, Koeffizienten-, Hesse-, Rang-, kritischen Substitutions- und Exaktheitszertifikate. Drei synthetische reduzierte Ausnahmefälle prüfen ausdrücklich, dass algebraische Lösungen außerhalb des positiven strikten Vertrags nicht als zulässige physische Präparationen gezählt werden.

Diese Kontrolle liefert eine bedingte endliche mathematische Randrelation. Sie erzeugt keine alte globale stationäre Lösung, keine gemeinsame physische Anfangspräparation, keinen gemessenen Randimpuls, keine Arealradius- oder Massenkalibrierung. **P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.**
