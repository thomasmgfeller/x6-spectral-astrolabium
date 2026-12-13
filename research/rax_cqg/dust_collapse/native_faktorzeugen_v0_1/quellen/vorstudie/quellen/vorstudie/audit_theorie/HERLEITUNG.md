# Gemischte mathematische Randkarte: Theorie und unabhängige Blockprüfung

Stand: 9. Dezember 2026, Europe/Zurich.

**Ergebnis:** Die vorhandenen regulären stationären Lösungen besitzen
lokale gemischte mathematische Randkarten. Vier frühe Uhrkovektoren können
in diesen Karten die vier späten Uhrvorgaben ersetzen. Sechs späte
beziehungsweise terminale Daten bleiben gehalten. Eine gemeinsame
N25-/N26-Präparation und eine retardierte Anfangswerttheorie folgen daraus
nicht.

## 1. Quellen, Auftrag und Prüfweise

Der bereits veröffentlichte
[Anschlussvertrag](../quellen/vorstudie/Anschlussvertrag.md) aus PR #467,
Merge-Commit `f330e163ec69ea144f2d42253ccb54fbdcf57520`, wird unverändert
ausgeführt. Der neue [Prüfplan](../Pruefplan.md) hat SHA-256
`de024efff0329c5004d3c137b461e217ac0ccdc54cec58f2e5f015f9ad2d3153`.
Das vollständige Quelleninventar hat SHA-256
`c5431cfa90ecb73cc8bb81484860fc3b2d3f86fe74828aee8279cd6307def5c3`.
Diese lokalen Festlegungen sind keine externe oder blinde Präregistrierung.

Der getrennte [Theorieprüfer](theorie_pruefen.py) verwendet die gepinnten
ursprünglichen Daten und SymPy 1.14.0. Er importiert weder die neue
Hauptimplementierung noch deren Ergebnisregister. Die tatsächliche Wirkung
wird aus den ursprünglichen rationalen Paargewichten rekonstruiert. Die
ursprünglichen Residuen und ihre Zeilenabbildung werden gegen das bereits
veröffentlichte Theorieregister geprüft. Die abstrakten Matrixidentitäten
werden mit den tatsächlichen Innenraumdimensionen 28 und 30 ausgewertet.

Die vollständigen Prüfresultate stehen im
[Theorieregister](Theorieregister.json); das eigene
[Quellenregister](Quellen.json) benennt alle gelesenen Originaldateien.
Der Standardaufruf und `--check` sind lesend. `--write` dient ausschliesslich
dem Zusammenbau vor der Paketversiegelung.

Die 32 vorhandenen Innenregularitäts- und Randrangzertifikate sind
**übernommene Voraussetzungen**. Der Theorieprüfer kontrolliert ihre
gepinnten Zuordnungen und die bereits gespeicherten strikten Schranken;
er erzeugt keine neuen numerischen Zertifikate oder Lösungsboxen.

## 2. Tatsächliche Variablen und vollständige Wirkung

Die unveränderte skalierte Wirkung auf dem festen Nullstratum lautet

\[
Q_N(y,w)=19\sum_jw_j+
\sum_{i\prec j}\kappa_{ij}w_j(y_j-y_i)^2.
\]

Es wird ausschliesslich der dokumentierte modifizierte
`archived_pairs`-Kern verwendet. Die vier Gewichte `w15,w17,w20,w22`
bleiben auf null gehalten; ihre Uhren bleiben freie Innenvariablen.
Die sechs alten Änderungen gegenüber `pure_BD` werden durch diesen Auftrag
nicht begründet oder verändert.

Für beide Ordnungen gilt die feste Aufteilung

\[
e=(y_0,y_1,y_2,y_3),\qquad
l=(y_7,y_8,y_9,y_{10}),
\]

\[
c=(w_0,w_1,w_2,w_3,w_7,w_8,w_9,w_{10},\tau,W).
\]

Der ursprüngliche Innenvektor z enthält zuerst alle freien Uhren und danach
alle freien Gewichte. Die Terminaluhr τ ist ein eigenes Argument und wird
nicht mit y7 identifiziert. N26 besitzt zwei getrennte neue Innenereignisse.

| Ordnung | Freie Uhren k | Freie Gewichte m | z-Dimension | Neue Unbekannte (z,l) |
| --- | ---: | ---: | ---: | ---: |
| N25 | 16 | 12 | 28 | 32 |
| N26 | 17 | 13 | 30 | 34 |

Die ursprünglichen freien Uhren an den vier festen Nullgewichten sind in
diesen Zahlen enthalten. Die aktive Argumentpartition ist vollständig:
z, e, l und c enthalten bei N25 genau 46, bei N26 genau 48 verschiedene
Argumentplätze.

## 3. Residuenordnung, Faktor 38 und mathematische Kovektoren

Der z-Gradient und die ursprünglichen Residuen haben unterschiedliche
Zeilenordnungen:

\[
\nabla_zQ=\begin{pmatrix}Q_{y_f}\\Q_{w_f}\end{pmatrix},
\qquad
F=\begin{pmatrix}Q_{w_f}\\-Q_{y_f}/2\end{pmatrix}
=L\nabla_zQ.
\]

Dabei sind

\[
L=\begin{pmatrix}0_{m\times k}&I_m\\-I_k/2&0_{k\times m}\end{pmatrix},
\quad
L^{-1}=\begin{pmatrix}0_{k\times m}&-2I_k\\I_m&0_{m\times k}\end{pmatrix}.
\]

Die ungleichen Blockgrössen werden tatsächlich verwendet. Der Prüfer
bestätigt beide Inversenidentitäten, alle 58 ursprünglichen freien Residuen
und die Übereinstimmung mit der gepinnten alten Zeilenabbildung. Es gilt

\[
J=F_z=L H_{zz},\qquad
F_l=L H_{zl},\qquad F_e=L H_{ze},\qquad
H_{zz}^{-1}=J^{-1}L.
\]

Die Stellung von L rechts von J^(−1) ist wesentlich. Die ursprüngliche
Innenregularität von J und die Invertierbarkeit von L sichern diejenige
von H_zz. Weder J=H_zz noch H_zz^(−1)=J^(−1) ist zulässig.

Die bestehende Normierung ist `Q=−38 S(sy,w)` und der mathematische
Randkovektor wird mit `p=−dS_on` bezeichnet. In den rohen Uhrkoordinaten
folgt daher mit positivem Vorzeichen

\[
p_I=\frac{Q_e}{38}.
\]

Auf einem vollständigen stationären Zweig verschwindet Q_z. Der Hüllensatz
identifiziert deshalb den partiell ausgewerteten Ausdruck Q_e/38 mit der
vollständigen e-Ableitung von Q_on/38. Die vier Kovektorgleichungen werden
nicht nochmals mit 38 multipliziert; ihre genaue Normierung bleibt Teil
des Jacobians.

## 4. Gemischte Relation und Schur-Faktorisierung

Mit vier formalen Eingaben \(\bar p_I\) lautet die neue Beschreibung
derselben stationären Relation

\[
\mathcal G(z,l;e,c,\bar p_I)=
\begin{pmatrix}F(z;e,l,c)\\Q_e(z;e,l,c)/38-\bar p_I\end{pmatrix}=0.
\]

Die frühen Uhren e bleiben Eingaben. Die vier späten Uhren l werden für
die gemischte Karte zu zusätzlichen Unbekannten. Es werden keine vier
zusätzlichen freien Stationaritätsbedingungen Q_l=0 eingeführt.

Setze

\[
U=F_l=L H_{zl},\qquad V=H_{ez}/38,\qquad D=H_{el}/38.
\]

Dann ist der vollständige gemischte Jacobian bezüglich `(z,l)`

\[
\mathcal J=\begin{pmatrix}J&U\\V&D\end{pmatrix}.
\]

Die tatsächlichen ursprünglichen Polynome erfüllen `H_el=0` in beiden
Ordnungen. Daraus folgt nicht B=0: Nach stationärer Anpassung des Inneren
ist die relevante Ableitung

\[
B=D-VJ^{-1}U
=\frac{H_{el}-H_{ez}J^{-1}L H_{zl}}{38}.
\]

Dies ist genau der bereits in allen 32 benannten Fällen reguläre
vier-Uhr-Block der vollständigen stationären Randantwort.

Der Prüfer bestätigt die beidseitige Blockelimination

\[
\begin{pmatrix}I&0\\-VJ^{-1}&I\end{pmatrix}
\mathcal J
\begin{pmatrix}I&-J^{-1}U\\0&I\end{pmatrix}
=\begin{pmatrix}J&0\\0&B\end{pmatrix}.
\]

Beide Eliminatoren sind unitriangulär und haben Determinante eins. Deshalb
folgt exakt

\[
\det\mathcal J=\det J\,\det B\ne0.
\]

Die Determinantenfaktorisierung ist eine Folgerung aus der tatsächlich
geprüften Blockidentität und der Determinantenregel für Dreiecksmatrizen.
Es wird keine neue 32×32- oder 34×34-Determinante ausmultipliziert.
Ebenso wird keine neue numerische Vollinverse berechnet. Der Faktor
38^(−4) steckt bereits im vierdimensionalen Block B; er darf nicht
hinzugefügt oder entfernt werden.

## 5. Lokale Karte und implizite Ableitungen

Um jeden der vorhandenen stationären Zustände liefert die reguläre
gemischte Jacobi-Matrix den Satz über implizite Funktionen:

\[
(e,c,\bar p_I)\longmapsto(z,l).
\]

Die jeweilige Karte liegt um das eigene Kovektortupel des betreffenden
Ausgangszustands. Das Argument ist lokal; eine gemeinsame Karte über alle
32 Fälle oder über beide Ordnungen wird nicht bewiesen.

### Änderung der frühen Uhrkovektoren bei festen e und c

Differentiation der vollständigen gemischten Gleichungen ergibt

\[
\mathcal J
\begin{pmatrix}z_{\bar p}\\l_{\bar p}\end{pmatrix}
=\begin{pmatrix}0\\I_4\end{pmatrix}.
\]

Das positive Vorzeichen rechts folgt aus dem Term `−pbar` in G. Die exakte
Lösung als Blockausdruck lautet

\[
\boxed{l_{\bar p}=B^{-1}},\qquad
\boxed{z_{\bar p}=-J^{-1}F_lB^{-1}}.
\]

Der Prüfer setzt diese Ausdrücke in beide Blockzeilen ein. Keine neue
Normschranke für B^(−1) oder endliche zulässige Kovektoränderung wird
daraus berechnet.

### Änderung der frühen Uhren bei festen pbar und c

Nun ergibt die vollständige Differentiation

\[
Jz_e+F_l l_e+F_e=0,
\qquad
Vz_e+D l_e+Q_{ee}/38=0.
\]

Nach Eliminierung von z_e verbleibt

\[
B l_e+R_{II}=0,
\quad
R_{II}=\frac{H_{ee}-H_{ez}J^{-1}L H_{ze}}{38}.
\]

Damit gilt

\[
\boxed{l_e=-B^{-1}R_{II}},\qquad
z_e=-J^{-1}F_e+J^{-1}F_lB^{-1}R_{II}.
\]

R_II ist der frühe/frühe Block derselben vollständigen stationären
Randantwort. Ihn durch den direkten Hesse-Block H_ee/38 zu ersetzen würde
die stationäre Anpassung des Inneren übergehen. Der Theorieprüfer kontrolliert
die beiden Gleichungen nichtkommutativ; die Reihenfolge der Matrixfaktoren
und das Minuszeichen bleiben erhalten.

## 6. Die frühen Gewichtskovektoren sind keine zusätzlichen freien Daten

Das ursprüngliche Anfangsideal besteht aus den vier Ereignissen 0,1,2,3.
Für die Gewichte an diesen Stellen können nur eingehende Paarterme
innerhalb desselben Ideals beitragen. Es gilt deshalb für beide Ordnungen
als exakte Polynomidentität

\[
p_{w_j}=\frac{Q_{w_j}}{38}
=\frac{19+\sum_{i\prec j}\kappa_{ij}(e_j-e_i)^2}{38},
\qquad j=0,1,2,3.
\]

Die tatsächlichen sechs frühen Paarkoeffizienten sind in N25 und N26
identisch. Die vier Formeln lauten

\[
p_{w_0}=\frac12,
\]

\[
p_{w_1}=\frac12+\frac{(e_1-e_0)^2}{38},
\]

\[
p_{w_2}=\frac12+
\frac{-9(e_2-e_0)^2+(e_2-e_1)^2}{38},
\]

\[
p_{w_3}=\frac12+
\frac{16(e_3-e_0)^2-9(e_3-e_1)^2+(e_3-e_2)^2}{38}.
\]

Direkte Ableitung der vollständigen Wirkung und die getrennte Formel aus
eingehenden ursprünglichen Paaren stimmen überein. Alle Ableitungen nach
anderen aktiven Variablen verschwinden exakt: 168 für N25 und 176 für N26,
zusammen **344 Nullidentitäten**. Die vier Polynome stimmen zwischen den
Ordnungen exakt überein.

Bei gemeinsamen frühen Uhren sind diese Gewichtskovektoren somit bereits
gleich. Vier beliebige zusätzliche Vorgaben für sie wären nur zulässig,
wenn sie die dargestellten Polynomrelationen erfüllten. Die gemischte
Karte besitzt keine vier weiteren unabhängigen Eingaben an diesen Stellen.

## 7. Datenbilanz und fortbestehende späte Vorgaben

Die gemischte Karte besitzt weiterhin 18 mathematische Eingabeargumente:

| Eingaben | Anzahl |
| --- | ---: |
| Frühe Uhren e | 4 |
| Frühe Gewichte w0,w1,w2,w3 | 4 |
| Frühe mathematische Uhrkovektoren pbar | 4 |
| Späte Gewichte w7,w8,w9,w10 | 4 |
| Terminaluhr τ und Terminalgewicht W | 2 |

Die vier späten Uhrwerte l werden Ausgaben. Die vier späten Gewichte sowie
τ und W bleiben Eingaben. Die Rechnung bestimmt diese sechs Argumente
nicht aus den frühen Daten und weist sie nicht als entbehrlich nach.
Die Aufzählung ist eine Argumentbilanz; sie zählt keine identifizierten
physikalischen Freiheitsgrade.

Volle Regularität von B liefert jeweils ein lokales Bildgebiet um die
eigenen frühen Kovektorwerte. Die bisherigen N25-/N26-Werte sind bei gleichen
archivierten späten Uhren getrennt. Zwei lokal offene Bildgebiete um
verschiedene Punkte müssen sich nicht schneiden. Weder das gleiche
frühe Koordinatentupel noch die Regularität beider Karten beweist daher
eine gemeinsame erreichbare frühe Kovektorvorgabe für beide Ordnungen.

Auch ein gemeinsames mathematisches Tupel wäre erst dann belegt, wenn
ein gemeinsamer Wert und vollständige zulässige stationäre Lösungen in
beiden Ordnungen gesondert nachgewiesen wären. Dieser Auftrag führt
keinen solchen Vergleichspunkt und keine entsprechende Wurzelsuche ein.

## 8. Die Randkarte ändert das Variationsprinzip nicht

Die gemischte Relation ist eine algebraische Umparametrisierung der
vorhandenen stationären Relation. Sie ist nicht die Stationarität von Q
bezüglich aller neuen Unbekannten `(z,l)`.

Insbesondere liefert

\[
\widehat Q=Q-38\bar p_I\cdot e
\]

bei gehaltenem e dieselben Ableitungen nach z und l wie Q. Der Zusatzterm
ist bezüglich dieser Variationen konstant. Der Prüfer kontrolliert alle
**66** entsprechenden tatsächlichen Ableitungsidentitäten. Aus diesem
Randterm entsteht bei gehaltenem e keine neue Gleichung für p_I.

Würde e stattdessen frei variiert, ergäbe sich

\[
\widehat Q_e=38(p_I-\bar p_I)=0.
\]

Das wäre ein geänderter Vertrag, in dem die frühen Uhren nicht mehr als
gehaltene Eingaben dienen. Eine zusätzliche freie Variation von l würde
die Bedingungen

\[
Q_l=38p_l=0
\]

erzeugen. Die vier tatsächlichen späten Kovektorpolynome sind in beiden
Ordnungen nicht identisch null; diese Bedingungen sind keine automatisch
erfüllten Identitäten und gehören nicht zu G. Die Rechnung begründet
weder solche neuen Randbedingungen noch eine physische
Legendre-Transformation.

## 9. Prüfresultate und Reichweite

| Getrennte Theorieprüfung | Exakte Kontrollen |
| --- | ---: |
| Nichtkommutative Blockidentitäten | 22 |
| Ursprüngliche freie Residuen | 58 |
| Einträge beider L-Inversenidentitäten | 3.368 |
| Direkter früher/später Hesse-Block | 32 Nullen |
| Frühe Gewichtskovektorformeln | 8 |
| N25-/N26-Identitäten dieser Polynome | 4 |
| Nullableitungen nach allen nichtfrühen Argumenten | 344 |
| Vorzeichen und Faktor der frühen Uhrkovektoren | 8 |
| Unveränderte erlaubte Variationen des linearen Randterms | 66 |
| Geänderte Gleichungen bei freiem e | 8 |
| Zusätzliche Bedingungen bei freiem l | 8 |

Die Blockidentitäten umfassen die beidseitige Schur-Elimination,
Eliminatorinversen, die formale gemischte Blockinverse, die beiden
impliziten Ableitungen, die korrekte Stellung von L und den Faktor 1/38.
Die formale Blockinverse wird durch symbolische Multiplikation geprüft;
es erfolgt keine neue Inversion einer numerisch ausgewerteten Matrix.

Der lesende Aufruf ist

```sh
python3 -B audit_theorie/theorie_pruefen.py --check
```

Das ist eine getrennte interne symbolische Prüfung mit gemeinsamen
Originaldaten und derselben SymPy-Bibliothek. Eine externe Replikation
oder formale Verifikation durch einen Beweisassistenten wird nicht behauptet.

Die lokalen Karten beruhen auf 32 bereits zertifizierten Ausgangsfällen.
Es wurden keine neuen Wurzeln, Parameterpunkte, Antwortintervalle,
Bildschnitte, Minoren, Umgebungshalbmesser oder numerischen Skalen
berechnet. Einelementige archivierte Parameterbereiche bleiben unverändert.
Der implizite Funktionensatz liefert eine formale lokale mathematische
Existenzumgebung und keine quantitativ zertifizierte physikalische
Präparationsdomäne.

Die unterschiedlichen archivierten N26-light-Vorzeichen werden nicht über
ungeprüfte Zwischengewichte verbunden. Ein durchgehend zulässiger
stationärer Fortsetzungszweig wurde nicht bewiesen. Die symmetrische
stationäre Randantwort ist weiterhin kein retardierter Signalpropagator.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation NOT_PROVED.**
