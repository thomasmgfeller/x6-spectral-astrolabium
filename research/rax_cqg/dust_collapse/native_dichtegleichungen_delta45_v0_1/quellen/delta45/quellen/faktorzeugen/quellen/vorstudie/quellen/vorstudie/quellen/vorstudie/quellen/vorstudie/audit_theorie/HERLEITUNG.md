# Vollständige mathematische Randantwort: Theorie und Einschließungsnorm

## 1. Eingefrorener Gegenstand

Der [Prüfplan](../Pruefplan.md) führt den veröffentlichten
[Anschlussvertrag](../quellen/vorstudie/Anschlussvertrag.md) aus. Die gesonderte
[Arithmetikfestlegung](../Implementationsfestlegung.md) bestimmt vor der neuen
numerischen Auswertung ein gemeinsames auswärts gerichtetes Dyadikgitter und
sämtliche Rundungsstellen. Beide Dokumente werden im Theorieprüfer durch ihre
SHA-256-Prüfsummen unverändert verlangt.

Wissenschaftlicher Ausgangspunkt ist die unveränderte Studie aus PR #465,
Commit `c33e9d85711ee13654dcc49cbf4957b2d3f1df43`. Für N25 und N26 wird nur
die vollständige archivierte Wirkung `archived_pairs` verwendet. Die sechs
alten Abweichungen vom geometrischen BD-Kern bleiben benannte
Modellannahmen. Die früheren reinen BD-Ausschlüsse bleiben erhalten.

Der Prüfer [theorie_pruefen.py](theorie_pruefen.py) liest die vollständigen
Ordnungen, rationalen Paarkoeffizienten und Variablenmasken aus dem gepinnten
[Rohsnapshot](../quellen/vorstudie/quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz).
Er importiert keine wissenschaftliche Implementierung anderer Rollen oder
der Vorstudie. Vollständige symbolische Ableitungen werden gegen eine zweite
direkte Zusammenstellung der Beiträge jedes ursprünglichen Wirkungspaars
verglichen. Die tatsächlichen Matrizen, Permutationen und rationalen
Polynomkoeffizienten stehen im [Theorieregister](Theorieregister.json);
[Quellen.json](Quellen.json) dokumentiert die vier gepinnten Eingaben.

## 2. Vollständige Variationsräume und Hessianblöcke

Die skalierte Wirkung lautet

\[
Q_N(y,w)=19\sum_jw_j+
\sum_{i\prec j}\kappa_{ij}w_j(y_j-y_i)^2.
\]

Die Gewichte `w15,w17,w20,w22` bleiben auf null fixierte Stratumdaten.
Ihre Uhren bleiben frei. Die ursprünglichen freien Variablen werden als

```text
z = (alle freien Uhren, danach alle freien Gewichte)
```

angeordnet. Die alten freien Uhrstellen sind
`4,5,6,11,12,13,14,15,16,17,18,19,20,21,22`, die alten freien Gewichtstellen
`4,5,6,11,12,13,14,16,18,19,21`. Die neuen inneren Ereignisse sind bei N25
`{23}` und bei N26 `{23,24}`. Ihre jeweiligen Uhren und Gewichte werden am
Ende des entsprechenden ursprünglichen Blocks angefügt. Die beiden neuen
N26-Ereignisse bleiben getrennte unvergleichbare Ereignisse.

| Ordnung | Freie Uhren k | Freie Gewichte m | Gesamtdimension |
| --- | ---: | ---: | ---: |
| N25 | 16 | 12 | 28 |
| N26 | 17 | 13 | 30 |

Der Randvektor b enthält genau die 18 veröffentlichten Argumentplätze:

```text
y0,y1,y2,y3, w0,w1,w2,w3,
y7,y8,y9,y10, w7,w8,w9,w10, tau,W.
```

`tau` und `y7` werden vor jeder Ableitung unabhängig gehalten. Ihre gleichen
Archivwerte begründen keinen Pullback vor der Differentiation. Kein festes
Nullgewicht wird in den freien oder offenen Randvektor aufgenommen.

Die vollständige Hesse-Matrix in der Reihenfolge `(z,b)` ist

\[
H=\begin{pmatrix}H_{zz}&H_{zb}\\H_{bz}&H_{bb}\end{pmatrix}.
\]

Alle Blöcke werden aus der vollständigen ursprünglichen Wirkung gebildet.
Auch rein gehaltene Paarbeiträge bleiben erhalten. Für ein aktives Paar
`κ_ij w_j(y_j−y_i)²` sind die Uhr-Uhr-Einträge

```text
H_ii += 2κ_ij w_j,    H_jj += 2κ_ij w_j,
H_ij += −2κ_ij w_j,   H_ji += −2κ_ij w_j.
```

Die gemischten Einträge sind

```text
H_yi,wj = H_wj,yi += −2κ_ij(y_j−y_i),
H_yj,wj = H_wj,yj +=  2κ_ij(y_j−y_i).
```

Alle Gewicht-Gewicht-Einträge verschwinden. Bei einem fest auf null
gesetzten Zielgewicht entfällt dessen Paarterm erst durch die erklärte
Stratumrestriktion. Die direkte Zusammenstellung stimmt in sämtlichen
**4.420 Einträgen** der beiden vollständigen Matrizen mit der symbolischen
zweiten Ableitung überein.

## 3. Ursprüngliche Residuen sind kein symmetrischer Hessian

Die ursprünglichen Residuen stehen in der Reihenfolge

\[
F=\begin{pmatrix}Q_{w_{\rm frei}}\\-Q_{y_{\rm frei}}/2\end{pmatrix},
\qquad
\nabla_z Q=\begin{pmatrix}Q_{y_{\rm frei}}\\Q_{w_{\rm frei}}\end{pmatrix}.
\]

Für die tatsächlichen, ungleichen Blockgrößen k und m lautet die konstante
Zeilenabbildung

\[
L=\begin{pmatrix}
0_{m\times k}&I_m\\
-I_k/2&0_{k\times m}
\end{pmatrix},\qquad
L^{-1}=\begin{pmatrix}
0_{k\times m}&-2I_k\\
I_m&0_{m\times k}
\end{pmatrix}.
\]

Das ist eine Vertauschung der zwei Zeilenblöcke, gefolgt von der Skalierung
der Uhrzeilen mit `−1/2`. Es folgt exakt

\[
F=L\nabla_zQ,\qquad J=L H_{zz},\qquad F_b=L H_{zb},
\qquad H_{zz}^{-1}=J^{-1}L.
\]

Die letzte rechte Multiplikation mit L ist wesentlich. `J=H_zz` oder
`H_zz^{-1}=J^{-1}` wäre in der ursprünglichen Residuenordnung falsch.

Das Programm bildet die ursprünglichen Dichte- und Flussresiduen sowie ihre
Jacobi-Einträge nochmals unmittelbar aus den Paaren und prüft alle
58 Residuen, 1.684 freien Jacobi-Einträge und 1.044 Rand-Jacobi-Einträge
gegen diese Relationen. Die Zeilenpermutation und alle Faktoren sind im
Register explizit enthalten.

Die ältere Darstellung „26 alte Variablen, danach die tatsächlichen neuen
Uhr-Gewicht-Paare“ besitzt eine andere Spaltenordnung. Für die im Register
ausgeschriebene Permutationsmatrix P gilt

```text
z_original = P z_vorher,
H_zz,original = P H_zz,vorher Pᵀ,
J_original = L P H_zz,vorher Pᵀ.
```

Auch diese 1.684 Einträge werden exakt geprüft. Die Numerik verwendet direkt
die ursprüngliche Uhr-dann-Gewicht-Reihenfolge, sodass dort keine zusätzliche
Variablenpermutation stillschweigend einzusetzen ist.

## 4. Lokaler stationärer Zweig und Schur-Operator

Die Originalzertifikate liefern für jede ursprüngliche Box und ihr gehaltenes
Parametergebiet die radiusgewichtete Schranke

\[
\|D^{-1}(I-AJ)D\|_\infty\le q<1,
\]

mit dem ursprünglichen rationalen Vorkonditionierer A und den positiven
ursprünglichen Variablenradien in D. Daher ist `AJ` invertierbar. Da A und J
quadratisch sind, sind beide invertierbar. Mit invertierbarem L folgt die
Invertierbarkeit von `H_zz=L^{-1}J`. Die fünf verengten Boxen liegen in der
jeweiligen Originalbox; die ursprüngliche uniforme Schranke bleibt auf ihnen
gültig.

Der Satz über implizite Funktionen bestimmt um jede zertifizierte Wurzel
einen lokalen glatten Zweig `z_star(b)` des vollständigen stationären
Problems. Aus der Ableitung der freien Gleichungen folgt

\[
H_{zz}\frac{dz_\star}{db}+H_{zb}=0,
\qquad
\frac{dz_\star}{db}=-H_{zz}^{-1}H_{zb}.
\]

Mit der bereits festgelegten Konvention `p_b=−d_bS_on` und
`Q=−38S(sy,w)` ergibt der vollständige Hüllensatz

\[
R:=\frac{dp_b}{db}
=\frac1{38}\left(H_{bb}-H_{bz}H_{zz}^{-1}H_{zb}\right).
\]

Die vollständigen freien Gleichungen sind dabei unverändert erforderlich.
Die Hesse-Blöcke dürfen auf ganzen Boxen eingeschlossen werden; die
Interpretation des Schur-Ausdrucks als Ableitung der stationären
Randreaktion gilt an der tatsächlichen stationären Lösung.

Die Schur-Formel wird zusätzlich als exakte abstrakte Matrixidentität geprüft:

\[
\begin{pmatrix}I&-H_{zz}^{-1}H_{zb}\\0&I\end{pmatrix}^{\!T}
H
\begin{pmatrix}I&-H_{zz}^{-1}H_{zb}\\0&I\end{pmatrix}
=\begin{pmatrix}H_{zz}&0\\0&38R\end{pmatrix}.
\]

Diese Prüfung setzt nur die zuvor nachgerechnete Blocksymmetrie und die
zertifizierte Invertierbarkeit voraus. Eine große symbolische Vollinversion
oder eine unkontrollierte numerische Inversion wird nicht als Ersatz benutzt.

## 5. Symmetrie, Uhrverschiebung und exakte Nullantworten

Da `H_zz` und `H_bb` symmetrisch sind und `H_bz=H_zbᵀ` gilt, ist auch
`H_zz^{-1}` symmetrisch. Daher ist **R exakt symmetrisch**. Der Theorieprüfer
verifiziert diese Schlusskette zusätzlich mit abstrakter Matrixalgebra.

Für eine gemeinsame Verschiebung sämtlicher Uhren hängt Q unverändert nur
von Uhrdifferenzen ab. Der volle Verschiebungsvektor zerfällt in `u_z` und
`u_b`. In `u_z` stehen Einsen an allen freien Uhren und Nullen an freien
Gewichten. In `u_b` stehen genau **neun Einsen** an den acht alten gehaltenen
Uhren und an `tau`, sonst Nullen. Die tatsächlichen vollständigen
Polynomblöcke erfüllen exakt

\[
H_{zz}u_z+H_{zb}u_b=0,\qquad
H_{bz}u_z+H_{bb}u_b=0.
\]

Zusammen mit invertierbarem `H_zz` folgt

\[
38Ru_b=H_{bb}u_b-H_{bz}H_{zz}^{-1}H_{zb}u_b
=H_{bb}u_b+H_{bz}u_z=0.
\]

Die 94 tatsächlichen Komponenten der beiden Blockidentitäten werden exakt
geprüft. Der gemeinsame Verschiebungsmodus der vollständigen Randantwort
steht nicht im Widerspruch zu einem invertierbaren 4×4-Teilblock: Er
verschiebt alle frühen, späten und terminalen Uhren gemeinsam.

Die vier frühen Gewichtskovektoren hängen wegen des Anfangsideals
`I={0,1,2,3}` ausschließlich von frühen gehaltenen Uhren ab. Rechnerisch
werden sowohl alle 232 entsprechenden Einträge von `H_wI,z` als auch die
80 Einträge von `H_wI,B` für die zehn späten/terminalen Argumente als exakt
null identifiziert. Die Schur-Formel liefert daher

\[
R_{w_I,B}=0_{4\times10}.
\]

Zusätzlich ergibt die tatsächliche ursprüngliche Paarstruktur
`H_yI,B=0_{4×10}` für beide Ordnungen. Somit entsteht die gesuchte gemischte
Uhrantwort hier vollständig aus dem stationären inneren Schur-Term. Dieser
strukturelle Befund legt dessen numerischen Rang nicht fest.

## 6. Native Koordinaten und Einheiten

Es bleibt bei einer gemeinsamen positiven, während der Variationen festen
Skala `T=s y`, `s²=2/(19a)`. Die vollständige native Wirkung ist

\[
S=-\frac12\sum_jw_j-
\frac a4\sum_{i\prec j}\kappa_{ij}w_j(T_j-T_i)^2.
\]

Alle 4.420 zweiten Ableitungen werden gegen die entsprechende
Koordinatentransformation der vollständigen nativen Wirkung geprüft. Für
die Randkarte sei `L_b` diagonal mit s an allen neun Uhrplätzen und 1 an
den neun Gewichtplätzen. Dann gilt

\[
p_{\rm native}=L_b^{-T}p_{\rm raw},\qquad
R_{\rm native}=L_b^{-T}R_{\rm raw}L_b^{-1}.
\]

Die numerischen Zielzeilen sind ausschließlich frühe Uhrkovektoren. Deshalb
werden die späten/terminalen Uhrspalten beim Übergang zur nativen Karte
durch `s²`, die späten/terminalen Gewichtspalten durch s geteilt. Für den
festen 4×4-Minor aus frühen und späten Uhrplätzen folgt

\[
\det R_{I,L}^{\rm native}=s^{-8}\det R_{I,L}^{\rm raw}.
\]

Die Determinanten-Skalierung wird als allgemeine symbolische 4×4-Identität
geprüft. Rang und Vorzeichen bleiben bei jeder festen positiven Skala
erhalten. Ein numerischer Wert für a oder s wird nicht gewählt.

## 7. Neun festgelegte Neumann-Terme und direkte Restfortpflanzung

Setze für jeden tatsächlichen Jacobian auf der verengten Box

\[
E=I-AJ,\qquad M_{\rm true}=D^{-1}ED,
\qquad \|M_{\rm true}\|_\infty\le q<1.
\]

Es werden die **ursprünglichen Radien und das ursprüngliche zertifizierte
q** verwendet. Aus `AJ=D(I−M_true)D^{-1}` folgt mit der korrekten
Multiplikationsreihenfolge

\[
J^{-1}
=D\left(\sum_{k=0}^{8}M_{\rm true}^{k}+R_E\right)D^{-1}A,
\qquad
\|R_E\|_\infty\le\beta:=\frac{q^9}{1-q}.
\]

A steht rechts von der inversen Neumann-Reihe. Die endliche Identität
`(I−M)(I+M+...+M⁸)=I−M⁹` wird als nichtkommutative Polynomidentität geprüft;
der Normrest folgt aus der konvergierenden geometrischen Majorante. Es
werden genau neun Terme verwendet, einschließlich des Identitätsterms.

Seien I die vier frühen Uhrzeilen und B die zehn Zielspalten in der Reihenfolge

```text
y7,y8,y9,y10,w7,w8,w9,w10,tau,W.
```

Definiere die tatsächlichen Matrizen

\[
C_{\rm true}=H_{Iz}D,\quad
V_{\rm true}=D^{-1}A L H_{zB},\quad
B_{0,\rm true}=H_{IB}.
\]

Die rechte Residuenabbildung L bleibt in V enthalten. Der Zielblock ist

\[
R_{IB}=\frac1{38}\left[
B_{0,\rm true}-C_{\rm true}
\left(\sum_{k=0}^8M_{\rm true}^k+R_E\right)V_{\rm true}\right].
\]

Eine vollständige Intervallmatrix für `J^{-1}` ist dazu nicht erforderlich.
Für jede Komponente des Restterms gilt unmittelbar

\[
\begin{aligned}
|(C_{\rm true}R_EV_{\rm true})_{ij}|
&\le\sum_a |C_{ia}|\sum_b |(R_E)_{ab}|\,|V_{bj}|\\
&\le\left(\sum_a |C_{ia}|\right)
\|R_E\|_\infty\max_b |V_{bj}|\\
&\le\|C_{i,:}\|_1\,\beta\,\|V_{:,j}\|_\infty.
\end{aligned}
\]

Die C- und V-Normen werden mit den maximalen absoluten Endpunkten ihrer
eingeschlossenen Intervalle nach oben begrenzt. Die Antwort erhält somit den
symmetrischen Rest `[-eps_ij,+eps_ij]` mit

\[
\varepsilon_{ij}\ge
\frac{\|C_{i,:}\|_1\,q^9\,\|V_{:,j}\|_\infty}{38(1-q)}.
\]

Das Minuszeichen des Schur-Terms ist durch den symmetrischen Rest korrekt
berücksichtigt. Die Matrizen dürfen von denselben Parametern abhängen; die
Einschließungs- und Normargumente verlangen keine Unabhängigkeit.

## 8. Warum die feste Dyadik den Beweis erhält

Für `h=2^(−256)` enthält

\[
\operatorname{round}([a,b])=
[\lfloor a/h\rfloor h,\lceil b/h\rceil h]
\]

jedes ursprüngliche rationale Intervall. Die beiden Grenzen werden durch
Ganzzahlarithmetik bestimmt. Dies ist eine erklärte Verbreiterung, keine
Gleitkommaannahme und keine Änderung von Zentren, Lösungsboxen oder
Vorkonditionierern.

Die initialen äußeren Intervalle M,C,V,B0 entstehen genau an den im
Addendum festgelegten Stellen. Insbesondere gilt für jedes tatsächliche
Argumenttupel `M_true∈M`, `C_true∈C` und `V_true∈V`. Induktiv enthält

```text
T0=V,
Tk=round(M T(k−1)),  k=1,...,8,
```

den jeweiligen wahren Term `M_true^k V_true`. Jedes Skalarprodukt wird
vor der Rundung als vollständige exakte Dot-Summe ausgewertet. Die Summe
`S8=T0+...+T8` ist danach exakt dyadisch. Der festgelegte endliche Beitrag

```text
K=round((B0−round(C S8))/38)
```

enthält deshalb den wahren endlichen Schur-Beitrag. Der zuvor bewiesene
skalare Rest wird exakt rational berechnet und dann nach oben auf dasselbe
Gitter gerundet. Das Endintervall `K_ij+[-eps_ij,+eps_ij]` bleibt einschließend.

Entscheidend ist die Trennung der beiden Aussagen: **q begrenzt jedes wahre
M_true durch den ursprünglichen Zertifikatstest.** Die absichtlich
verbreiterte Intervallmatrix M kann als vollständige Intervallbox eine
größere Zeilensummennorm besitzen. Das hebt die ursprüngliche Schranke für
die tatsächlichen Matrizen nicht auf. Der Neumann-Rest wird für M_true
bewiesen und verwendet in diesem Auftrag weiterhin das ursprüngliche q.

Die Präzision bleibt in allen Fällen 256 Bit. Die Zahl der Terme, das Gitter
und die Rundungsstellen werden nach Sichtung eines Ergebnisses nicht
angepasst. Eine engere mögliche Normabschätzung wäre ein anderer gesonderter
Auftrag und wird hier nicht anstelle des ursprünglichen q eingesetzt.

## 9. Fester Minor, Rangregel und Reziprozität

Für jeden der 32 Fälle wird ausschließlich der 4×4-Minor mit frühen
Uhrzeilen und den vier späten Uhrspalten `(y7,y8,y9,y10)` verwendet. Die
Intervallauswertung benutzt den festen Leibniz-Ausdruck über alle
24 Permutationen. Dessen Übereinstimmung mit der symbolischen Determinante
wird im Theorieprüfer für eine allgemeine 4×4-Matrix nachgerechnet. Es gibt
keine Pivot- oder Minorenwahl nach Sichtung der Ergebnisse.

Ein streng nullfreies Determinantenintervall beweist für jedes gehaltene
Parameter-Tupel einen invertierbaren 4×4-Teilblock. Der 4×10-Zielblock hat
damit exakt Rang vier. Ein nullhaltiges äußeres Intervall ist **OPEN** und
beweist keinen Rangdefekt. Ein Rangdefekt würde einen separaten exakten
Identitätsnachweis benötigen.

Aus der vollständigen Symmetrie folgt exakt `R_LI=R_ILᵀ`. Ein zertifizierter
regulärer Uhr-Mischblock ist daher in beiden Richtungen regulär. Das ist
Reziprozität partieller Ableitungen der stationären mathematischen
Randreaktionen bei festgehaltenen übrigen Randargumenten. Es verlangt nicht,
dass jeder einzelne Matrixeintrag ungleich null ist. Insbesondere ist dies
kein Signal- oder Propagatorbegriff: Der Befund begründet weder physikalische
Retardierung noch deren Verletzung.

## 10. Reproduzierbarkeit und Grenzen

Der Theorieprüfer enthält zusätzlich zu den vollständigen tatsächlichen
Polynomprüfungen je N sieben exakte abstrakte Matrixidentitäten: implizite
Ableitung, Reaktions-Kettenregel, Symmetrie, Schur-Kongruenz,
Uhrverschiebungs-Schluss, native Antwortkongruenz und die korrekte Stellung
des Vorkonditionierers. Die vollständigen Zählungen stehen im Register.
Diese internen rechnerischen Identitätsprüfungen werden nicht als
Beweisassistentenverifikation oder externe Replikation bezeichnet.

Der gewöhnliche Aufruf ist lesend und verlangt bytegleiche Register:

```sh
python3 -B audit_theorie/theorie_pruefen.py --check
```

Die Ableitungen betreffen die formale lokale offene Fortsetzung des
stationären Wirkungsproblems. Ein archiviertes einpunktiges Parameterintervall
wird dadurch nicht zu einem zulässigen Variationsbereich. Die zertifizierten
Werte- und Rangbehauptungen sind auf die angegebenen ursprünglichen
Parameterboxen und die acht diskreten Terminalgewichte beschränkt.

Ein lokaler Rangbefund ersetzt keine physikalische vollständige
Anfangspräparation und rechtfertigt ohne weitere Voraussetzungen keine
Dimension einer physikalischen Lösungsfamilie. Die Normrechnung verändert
keine Modelleingabe, führt keine neue Wurzelsuche aus und fügt den fünf
festgelegten Bildschnitten keinen weiteren hinzu.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame
vollständige physikalische Anfangspräparation NOT_PROVED.**
