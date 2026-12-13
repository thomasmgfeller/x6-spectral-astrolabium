# Reduzierte native Verklebung: vollständige Gleichungen und Jacobi-Matrix

## 1. Gegenstand und unveränderte Eingaben

Diese Herleitung führt den algebraischen Teil des veröffentlichten
Anschlussvertrags aus. Für N25 und N26 werden jeweils die ursprünglichen
vollständigen Varianten `pure_BD` und `archived_pairs` getrennt behandelt.
Die einzige wissenschaftliche Eingabe des Prüfers ist der unveränderte
Snapshot `quellen/Stationaritaetsdaten.json.gz`, SHA-256
`d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`.

Die alten freien Uhren sind

\[
I_T=(4,5,6,11,12,13,14,15,16,17,18,19,20,21,22),
\]

die alten freien Gewichte

\[
I_w=(4,5,6,11,12,13,14,16,18,19,21).
\]

Der reduzierte freie Vektor besitzt deshalb genau 26 Komponenten:

\[
z=(y_{I_T},w_{I_w}).
\]

Die alten Gewichte `w15,w17,w20,w22` bleiben auf dem festen Nullstratum.
Die vier zugehörigen Uhren bleiben frei. Alle übrigen alten gehaltenen
Uhren und Gewichte sind Parameter der Variationsaufgabe. Insbesondere sind
die alte Uhr `y7` und die neue Terminaluhr `tau` verschiedene gehaltene
Variablenplätze, selbst wenn ihre Archivwerte beide 2 sind. Keine Gleichung
für einen dieser gehaltenen Werte wird nachträglich zur freien Gleichung.

In N25 ist ein inneres Paar `(y23,w23)` frei und `(y24,w24)=(tau,W)` gehalten.
In N26 sind beide Paare `(y23,w23)` und `(y24,w24)` frei und
`(y25,w25)=(tau,W)` gehalten. Die beiden inneren Ereignisse von N26 sind
unvergleichbar. Der Prüfer bildet zuerst die vollständige Wirkung und alle
ursprünglichen Ableitungen, bevor er ihre gleichen kritischen Werte einsetzt.
Es wird keine Symmetriebedingung vor der Variation aufgezwungen.

## 2. Ursprüngliche Wirkung und Normierung

Für jede feste Ordnung und Kernvariante lautet der betrachtete native
Uhren-/Gewichtsteil, bis auf von diesen Variablen unabhängige Terme,

\[
S_N(T,w)=-\frac12\sum_{j<N}w_j
-\frac a4\sum_{i\prec j}\kappa_{ij}w_j(T_j-T_i)^2.
\]

Im geometrischen Kern wird `kappa` aus der Anzahl der Elemente des offenen
Ordnungsintervalls berechnet: `(1,-9,16,-8)` für 0,1,2,3 Elemente, danach 0.
Die archivierte Variante besitzt gegenüber diesem Kern genau sechs alte
Änderungen:

| Paar | `pure_BD` | `archived_pairs` |
| --- | ---: | ---: |
| 15 → 16 | 1 | 99999999999/100000000000 |
| 16 → 18 | 1 | 99999999999/100000000000 |
| 17 → 18 | 1 | 99999999999/100000000000 |
| 18 → 7 | 1 | 99999999999/100000000000 |
| 22 → 7 | 1 | −81/8 |
| 22 → 21 | 1 | 101 |

Die alten Einschränkungen der N25-/N26-Kerne stimmen jeweils mit dem
zugehörigen N23-Kern überein. Die neuen Wirkungsanteile stimmen zwischen den
beiden Kernvarianten überein. Daraus folgt keine Gleichheit ihrer alten
Gleichungen oder ihrer Lösungen.

Mit der unveränderten Rohkoordinatenbrücke

\[
T=s y,\qquad s>0,\qquad s^2=\frac{2}{19a}
\]

definieren wir die einheitlich skalierte Wirkung

\[
Q_N(y,w):=-38S_N(sy,w)
=19\sum_{j<N}w_j+
\sum_{i\prec j}\kappa_{ij}w_j(y_j-y_i)^2.
\]

`a` und damit `s` bleiben bei den freien Variationen fest. Die einheitliche
Normierung erlaubt eine symmetrische Jacobi-Matrix als Hesse-Matrix von
`Q_eff`. Sie ändert keine Nullstellen der freien Gleichungen.

Für den freien nativen Vektor ist `z_native=L z` mit

\[
L=\operatorname{diag}(sI_{15},I_{11}).
\]

Aus `F=grad Q_eff` und `J=dF` folgen deshalb exakt

\[
\nabla_{z_{\rm native}}S_{\rm eff}
=-\frac1{38}L^{-T}F,
\qquad
H_{z_{\rm native}}S_{\rm eff}
=-\frac1{38}L^{-T}JL^{-1}.
\]

Diese diagonalen Faktoren sind Teil der Herleitung; die rohe Jacobi-Matrix
darf nicht ohne Rücktransformation als native Hesse-Matrix ausgegeben werden.

## 3. Eindeutige innere Elimination

Sei `nu=1` für N25 und `nu=2` für N26. Die aus der vollständigen Ordnung
abgeleiteten neuen Koeffizienten lauten:

| Alter Index k | c_k: innere Geburt | d_k: N25-Terminal | d_k: N26-Terminal |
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

Alle nicht aufgelisteten `c_k,d_k` sind 0. Auch alte Vorgänger mit
Nullkoeffizienten bleiben Ordnungsbedingungen. Es gilt `sum c_k=18`.
Setze

\[
B=\sum_kc_ky_k,\quad C=\sum_kc_ky_k^2,\quad
D=B^2-18(C+19),\quad
R_N(\tau)=\sum_kd_k(\tau-y_k)^2.
\]

Der vollständige neue Wirkungsanteil ist

\[
\Delta Q_N
=\sum_{\alpha=1}^{\nu}u_\alpha
 [19+18x_\alpha^2-2Bx_\alpha+C]
+W\left[19+R_N(\tau)+
\sum_{\alpha=1}^{\nu}(\tau-x_\alpha)^2\right].
\]

Die beiden Gleichungen jedes inneren Paars sind

\[
\partial_{u_\alpha}\Delta Q_N
=19+18x_\alpha^2-2Bx_\alpha+C=0,
\]

\[
\partial_{x_\alpha}\Delta Q_N
=2[u_\alpha(18x_\alpha-B)+W(x_\alpha-\tau)]=0.
\]

Auf der bereits bestimmten zulässigen Domäne gelten die gesamte alte
strikte Ordnung, das ursprüngliche alte Gewichtsstratum sowie

\[
W>0,\quad D>0,\quad
\max(y_4,y_5,y_6,y_{21})<r<\tau.
\]

Dort folgt eindeutig

\[
r=\frac{B+\sqrt D}{18},\qquad
g:=\sqrt D=18r-B>0,\qquad
u=\frac{W(\tau-r)}g>0.
\]

Denn die Uhrgleichung erzwingt `18x-B>0`, während die Dichtegleichung
`(18x-B)^2=D` liefert. Das wählt allein die obere einfache Wurzel aus. Eine
doppelte Wurzel verträgt sich nicht mit `W>0` und `x<tau`. Alle inneren Paare
nehmen denselben Wert `(r,u)` an. Das ist bei N26 mit seiner tatsächlichen
Halbordnung vereinbar.

Nach Einsetzen verschwindet jeder mit `u` multiplizierte Klammerterm.
Die reduzierte Wirkung lautet somit

\[
Q_{\rm eff,N,v}(z;p)=Q_{O,v}(z;p)
+W[19+R_N(\tau)+\nu(\tau-r)^2].
\]

`p` bezeichnet sämtliche gehaltenen Parameter; für die freien Ableitungen
wird `p` festgehalten.

## 4. Alle 26 reduzierten freien Gleichungen

Die vollständigen individuellen Ausdrücke für alle vier Familien stehen
im `Theorieregister.json`, jeweils in `equations` mit `equation_labels`.
Die folgende indizierte Form schreibt dieselben 26 Gleichungen ohne
Auslassung; sie verwendet die im Register vollständig aufgelisteten
ursprünglichen alten Koeffizienten `kappa^(v)`.

Für **jedes der 15 k in I_T** lautet die Uhrgleichung:

\[
\begin{aligned}
F_{y_k}=2\bigg[&
w_k\sum_{h\prec k}\kappa^{(v)}_{hk}(y_k-y_h)
+\sum_{k\prec j<23}\kappa^{(v)}_{kj}w_j(y_k-y_j)\\
&+\nu u c_k(y_k-r)+Wd_k(y_k-\tau)
\bigg]=0.
\end{aligned}
\]

Das feste Nullstratum wird in dieser Gleichung eingesetzt; insbesondere
verschwindet der erste Term an einem alten Nullgewicht, während dessen
ausgehende Terme und neue Kopplungen erhalten bleiben.

Für **jedes der elf j in I_w** lautet die Gewichtsgleichung:

\[
F_{w_j}=19+\sum_{h\prec j}\kappa^{(v)}_{hj}(y_j-y_h)^2=0.
\]

**Keine alte freie Gewichtsgleichung erhält einen neuen Beitrag.** Der neue
Wirkungsanteil hängt von den alten Uhren, aber nicht von den alten Gewichten
ab. Diese Aussage wurde aus der vollständigen ursprünglichen Wirkung für
beide N und beide Kerne geprüft.

Setze `q_k=c_k(r-y_k)`. Implizites Differenzieren der einfachen Dichtewurzel
und der Gewichtslösung ergibt

\[
r_{,k}=\frac{q_k}{g},\quad
g_{,k}=\frac{18q_k}{g}-c_k,\quad
u_{,k}=\frac{uc_k}{g}-\frac{(W+18u)q_k}{g^2}.
\]

Diese Formeln sowie `ug=W(tau-r)` zeigen durch direkte Kettenregel, dass die
oben geschriebenen 26 Komponenten genau `grad Q_eff` sind. Bei alten
Gewichtsableitungen sind `r,g,u` konstant.

## 5. Die vollständige 26×26-Jacobi-Matrix

Der Indexvektor bleibt immer `(15 Uhren,11 Gewichte)`. Sei für jedes alte
Paar `i≺j` der eingeschränkte Inzidenzvektor `e_ij` gegeben durch
`(e_ij)_k=delta_kj-delta_ki`, wobei k nur die 15 freien Uhren durchläuft.
Dann definiere

\[
M^{(v)}=2\sum_{i\prec j<23}\kappa^{(v)}_{ij}w_j e_{ij}e_{ij}^{T},
\]

\[
N^{(v)}_{k\ell}
=2\sum_{h\prec\ell}\kappa^{(v)}_{h\ell}
(y_\ell-y_h)(\delta_{k\ell}-\delta_{kh}),
\quad k\in I_T,\ \ell\in I_w.
\]

In M werden die festen Nullgewichte eingesetzt. Die neue Korrektur H
besitzt für alle freien alten Uhrindizes i,j die expliziten Einträge

\[
\boxed{
H_{ij}
=2(Wd_i+\nu uc_i)\delta_{ij}
-\frac{2\nu u}{g}(c_iq_j+c_jq_i)
+\frac{2\nu(W+18u)}{g^2}q_iq_j.
}
\]

Damit ist die gesamte Jacobi-Matrix

\[
\boxed{
J=\begin{pmatrix}
M^{(v)}+H&N^{(v)}\\
(N^{(v)})^T&0_{11\times11}
\end{pmatrix}.
}
\]

Die neue Elimination ändert nur den Uhr-Uhr-Block. Jeder der 676 Einträge
ist für jede der vier Familien im Register ausdrücklich ausgeschrieben.
Die direkte totale Ableitung aller 26 Gleichungen stimmt eintragsweise mit
dieser Matrix überein. Ihre Symmetrie wird ebenfalls eintragsweise geprüft.

Die volle reduzierte Matrix wird hier **nicht allein wegen der
Invertierbarkeit des inneren Blocks als invertierbar behauptet**. Dafür
bedarf es eines gesonderten Nachweises in der jeweiligen Domäne.

## 6. Schur-Komplement aus dem tatsächlichen vollständigen freien Block

Ordne die ursprünglichen freien Variablen für diesen Nachweis als

\[
(z,x_1,u_1,\ldots,x_\nu,u_\nu).
\]

Die vollständig differenzierte Hesse-Matrix von `Q_N`, erst danach am
inneren kritischen Zweig ausgewertet, hat die Form

\[
H_{\rm full}=\begin{pmatrix}A&B_{\rm cross}\\B_{\rm cross}^T&C_{\rm inner}\end{pmatrix}.
\]

Dabei ist A die alte Hesse-Matrix plus die Diagonalkorrektur
`2(nu*u*c_i+W*d_i)` in den alten Uhrzeilen. Für jedes neue Paar lautet dessen
innerer Block

\[
C_1=\begin{pmatrix}2(18u+W)&2g\\2g&0\end{pmatrix},
\qquad \det C_1=-4D<0,
\]

\[
C_1^{-1}=
\begin{pmatrix}
0&1/(2g)\\
1/(2g)&-(18u+W)/(2g^2)
\end{pmatrix}.
\]

Bei N26 ist `C_inner=diag(C1,C1)` mit Determinante `16 D²>0`.
Der jeweilige alte Uhrkreuzvektor ist

\[
(B_{\rm cross})_{i,\alpha}=(-2uc_i,-2q_i),
\]

und für alte Gewichtszeilen ist er `(0,0)`.
Damit folgt direkt

\[
\boxed{J=A-B_{\rm cross}C_{\rm inner}^{-1}B_{\rm cross}^{T}.}
\]

Die Multiplikation pro innerem Paar liefert genau die letzten beiden
Terme aus H in Abschnitt 5. Der Prüfer rekonstruiert zunächst A, B und C
aus der vollständigen ursprünglichen Wirkung und vergleicht dann sämtliche
Einträge ihres Schur-Komplements mit dem separat hergeleiteten reduzierten
Jacobian. Die geprüften inneren Hesse-Blöcke umfassen tatsächlich zwei beziehungsweise
vier freie Variablen; die Antisymmetrierichtung zwischen den beiden N26-Paaren
wird nicht entfernt.

## 7. Vorzeichen und Reihenfolge des ursprünglichen Zertifizierers

Der ursprüngliche Archivzertifizierer verwendet Dichtegleichungen zuerst
und danach Uhrflussgleichungen. Seine Uhrflussgleichung ist

\[
g_k^{\rm source}
=\sum_{k\prec j}\kappa_{kj}w_j(y_j-y_k)
-w_k\sum_{h\prec k}\kappa_{hk}(y_k-y_h)
=-\frac12\partial_{y_k}Q_N.
\]

Sie ist also das **negative** halbe Uhrengefälle. Die Dichtegleichungen
stimmen mit `partial_w Q_N` überein. Für das reduzierte System gilt exakt

\[
R_{\rm source}=
\begin{pmatrix}F_w\\-F_y/2\end{pmatrix}
=S F,
\qquad
S=\begin{pmatrix}0_{11\times15}&I_{11}\\
-I_{15}/2&0_{15\times11}\end{pmatrix},
\]

\[
J_{\rm source}=S J.
\]

Dies ist eine Zeilenumordnung und -skalierung, keine symmetrische
Kongruenz. Die Variablen bleiben in der Reihenfolge Uhren, Gewichte.

Im vollständigen ursprünglichen System stehen die Variablen als
`(alte freie Uhren, neue Uhren, alte freie Gewichte, neue Gewichte)`.
Die im Register angegebenen beiden Variablenlisten bestimmen eindeutig
die Permutation V von der Reihenfolge aus Abschnitt 6 zu dieser Liste.
Mit `S_N` in derselben Blockform wie S, jedoch mit `15+nu` Uhren und
`11+nu` Gewichten, lautet der genaue Zusammenhang

\[
J_{\rm source,full}=S_N V H_{\rm full}V^T.
\]

Alle 116 ursprünglichen Dichte- und Uhrflusszeilen der vier Familien sind
aus den Koeffizienten nochmals direkt aufgebaut und gegen diese Vorzeichen
geprüft. Zertifikate dürfen nur unter einer entsprechend konsistenten
Variablen-, Residuen- und Vorzeichenkonvention übertragen werden.

## 8. Exakte Äquivalenz und Reichweite früherer Zertifikate

Für feste gehaltene Parameter p sei `u_star(z,p)` die vollständige innere
Lösung, mit einem Paar bei N25 und zwei Paaren bei N26. Auf der zulässigen
offenen Domäne gilt die Bijektion

\[
F(z;p)=0
\quad\Longleftrightarrow\quad
\nabla_{\rm free}Q_N(z,u_\star(z,p);p)=0.
\]

Die Hinrichtung folgt aus den bereits erfüllten inneren Gleichungen und
den 26 aus der vollständigen Wirkung übernommenen äußeren Gleichungen.
In der Rückrichtung muss jede zulässige innere Lösung wegen ihrer bereits
bewiesenen Eindeutigkeit gleich `u_star` sein. Die nichtverschwindenden
Skalen und Permutationen in Abschnitt 2 und 7 erhalten diese Nullstellen.

Die Domäne eines **früheren Boxzertifikats** muss dabei erhalten bleiben.
Für eine ursprüngliche Box `X_old × X_new` ist die richtige reduzierte Menge

\[
U_{\rm red}(p)=
\{z\in X_{\rm old}:\text{Zweig zulässig und }u_\star(z,p)\in X_{\rm new}\}.
\]

Eine gültige ursprüngliche Existenz- und Eindeutigkeitsaussage über die
vollständige Box überträgt sich auf diese Menge. Gilt das ursprüngliche
Zertifikat für jedes p in einer gehaltenen Parameterbox P, so gilt die
Übertragung punktweise für genau dieselben quantifizierten Parameter.
Eine unabhängige Verifikation dieser ursprünglichen Zertifikate ist Aufgabe
des gesonderten Herkunftsaudits; dieses Theorieregister erzeugt selbst kein
neues Existenzzertifikat.

**Eindeutigkeit auf U_red(p) ist nicht automatisch Eindeutigkeit auf der
gesamten alten Projektionsbox X_old.** Dazu wäre beispielsweise die
zusätzliche Einschließung `u_star(X_old,p) ⊆ X_new` oder eine gesonderte
Untersuchung außerhalb der Urbildmenge nötig. Komponentenweise Überlappungen
der berechneten und archivierten Intervalle reichen nicht. Diese Trennung
gilt auch bei uniformen Parameterzertifikaten.

### Bedingtes Nichtsingularitätskorollar aus dem ursprünglichen Vollzertifikat

Angenommen, ein gesondert verifiziertes ursprüngliches Zertifikat liefert
für alle Punkte der vollständigen Box und die zugelassenen gehaltenen
Parameter die strikte, mit den ursprünglichen positiven Variablenradien
gewichtete Schranke. Mit `D_rho=diag(rho_i)` und `rho_i>0` lautet sie

\[
\|D_\rho^{-1}(I-R_{\rm prec}J_{\rm source,full}(x;p))D_\rho\|_\infty<1.
\]

Dann ist `J_source,full` auf dieser zertifizierten Menge invertierbar.
Denn ein nichttrivialer Nullvektor v würde nach der invertierbaren
Radiusskalierung
`[D_rho^-1(I-R_prec J_source,full)D_rho](D_rho^-1 v)=D_rho^-1 v`
erfüllen und damit der strikten Normschranke widersprechen. Diese Gewichtung
ist wesentlich für den Anschluss an den tatsächlich geprüften ursprünglichen
Zertifizierer; eine ungewichtete Schranke wird nicht vorausgesetzt.
Es muss nicht vorausgesetzt werden, dass `R_prec` eine
exakte Inverse ist; die Schranke selbst erzwingt den vollen Rang.

Die Zeilen- und Variablentransformationen aus Abschnitt 7 sind invertierbar.
Also ist auch die entsprechend ausgewertete vollständige symmetrische
Hesse-Matrix invertierbar. Auf einem zulässigen inneren Zweig ist zusätzlich
`C_inner` invertierbar. Die beiden invertierbaren Dreieckstransformationen

\[
\begin{pmatrix}I&-B_{\rm cross}C_{\rm inner}^{-1}\\0&I\end{pmatrix}
H_{\rm full}
\begin{pmatrix}I&0\\-C_{\rm inner}^{-1}B_{\rm cross}^T&I\end{pmatrix}
=\begin{pmatrix}J&0\\0&C_{\rm inner}\end{pmatrix}
\]

zeigen dann die Invertierbarkeit des reduzierten J. Das gilt für jeden
zulässigen rekonstruierten Punkt innerhalb der ursprünglichen zertifizierten
Vollbox, insbesondere für jede dort zertifizierte stationäre Lösung und
dieselben gehaltenen Parameter. Es behauptet weiterhin keine
Nichtsingularität auf der gesamten alten Projektionsbox.

Das Korollar ist hier eine bedingte lineare Folgerung. Seine konkrete
Anwendung verlangt das tatsächlich überprüfte ursprüngliche Vollzertifikat;
die bloße Invertierbarkeit von `C_inner` oder ein Residuenintervall mit
Nullinhalt genügt nicht.

## 9. Unveränderte alte Gewichtsgleichung als Kernzeugnis

Am freien alten Gewicht 21 unterscheidet sich genau ein eingehender
Koeffizient: `kappa22,21=1` beziehungsweise `101`. Deshalb gilt exakt,
für beide N und unabhängig von allen Terminaldaten,

\[
\boxed{
F_{w_{21}}^{\rm pure}-F_{w_{21}}^{\rm archived}
=-100(y_{21}-y_{22})^2.
}
\]

Da `22≺21` zur strikten alten Ordnung gehört, ist diese Differenz auf der
zulässigen Domäne negativ. Eine identische alte Uhrbelegung kann daher
nicht in beiden Kernvarianten diese freie Gewichtsgleichung erfüllen.
Das schließt keine Lösung des anderen Kerns an anderen alten Daten aus.
Für einen Ausschluss einer ganzen Archivbox müssen tatsächliche
Residuenintervalle ausgewertet werden; die dazugehörigen 64 Fälle werden
im getrennten Intervallaudit behandelt.

## 10. Ausgeführte Prüfungen und Grenzen

Der eigenständige Prüfer verwendet nur den gepinnten Snapshot, Python und
SymPy 1.14.0. Er importiert keinen anderen Studienprüfer. Im Register stehen
die expliziten 104 Gleichungen und 2.704 Jacobi-Einträge der vier Familien.
Die tatsächlichen exakten Vergleiche umfassen:

| Vergleich | Anzahl |
| --- | ---: |
| Native Wirkung gegen Rohkoordinatenwirkung | 4 |
| Alte freie Gradienten aus vollständiger alter Wirkung | 52 |
| Ursprüngliche Dichte-/negative Halbflusszeilen | 116 |
| Reduzierter Gradient gegen ursprüngliche volle Variation | 104 |
| Gradient über direkte Kettenregel der reduzierten Wirkung | 104 |
| Vollständige originale Hesse-Blockeinträge | 3.056 |
| Vollständige Ableitung des reduzierten Gradienten | 2.704 |
| Schur-Komplement gegen reduzierten Jacobian | 2.704 |
| Symmetrieeinträge des reduzierten Jacobians | 2.704 |

Zusätzlich werden die innere Inverse, Diskriminanten- und Wurzelidentitäten,
die abgeleiteten inneren Lösungen und das Kernzeugnis aus Abschnitt 9 exakt
kontrolliert. Der gewöhnliche Aufruf und `--check` sind lesend und vergleichen
das gesamte deterministische Register bytegenau. Nur `--write` erzeugt es.

Eine frühe Implementationskontrolle verglich die symbolische innere
Inverse zunächst mit struktureller Matrixgleichheit. Eine noch nicht
gekürzte Null wurde dadurch zurückgewiesen. Der Prüfer verwendet hierfür
nun wie für die übrigen Identitäten die exakte eintragsweise rationale
Kürzung; keine Formel oder wissenschaftliche Aussage wurde geändert.

Neue Nullstellensuchen, Intervallerweiterungen und Unterteilungen wurden
hier nicht ausgeführt. Die Herleitung trifft keine neue physikalische
Randpräparation, identifiziert keinen physischen Wirkungskern und beweist
keinen Staubkollaps. **P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**
Physikalischer Randimpuls und Materietransfer bleiben **NOT_DERIVED**.
