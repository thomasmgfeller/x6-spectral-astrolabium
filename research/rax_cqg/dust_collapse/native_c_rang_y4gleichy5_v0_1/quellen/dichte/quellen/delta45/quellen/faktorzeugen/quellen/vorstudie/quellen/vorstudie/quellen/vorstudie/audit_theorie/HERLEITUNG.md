# Feste Blocknorm: mathematischer Nachweis und Reichweite

Stand: 9. Dezember 2026, Europe/Zurich. Interne, getrennte Theorieprüfung.

## 1. Gegenstand und Eingangsgates

Diese Herleitung führt den unveränderten
[Anschlussvertrag](../quellen/vorstudie/Anschlussvertrag.md) der mit PR #466
veröffentlichten Studie aus. Ausgangscommit ist
`83945d6def56eb76fbf84206d40ecce034017a59`.
Der SHA-256 des Vertrags lautet
`2b6abe979d77d566a4d638a1b12d38fbe0cf99551e3e2c4cabb211c7d4826a56`;
der SHA-256 des vollständigen ursprünglichen Antwortregisters lautet
`ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8`.
Der Vertrag wurde nach Kenntnis der früheren Rang- und Breitenbefunde
formuliert. Seine Ausführung ist keine rückwirkende Präregistrierung.

Die wissenschaftlichen Eingaben sind genau die acht dort benannten offenen
Fälle: N25/N26, heavy/light, jeweils m=20,21. Alle endgültigen rationalen
Antwortintervalle bleiben unverändert. Der untersuchte Block B hat die
Zeilen `(p_y0,p_y1,p_y2,p_y3)` und die Spalten `(y7,y8,y9,y10)`.
Er ist genau der erste 4×4-Block der archivierten `response_bounds`.
Eine extrahierte Matrix muss zusätzlich mit den entsprechenden ursprünglichen
Endpunkten und ihrem kanonischen Inhaltshash übereinstimmen.

Die ursprüngliche Bilanz 24 zertifizierte und acht offene Fälle gehört
weiterhin zum Vorgängerversuch. Ein neues Zertifikat ergänzt diese Bilanz;
es ersetzt kein ursprüngliches Leibniz-Determinantenintervall. Das ursprüngliche
`OPEN` bezeichnet keine nachgewiesene Singularität. Die vollständigen
stationären Existenz- und Eindeutigkeitszertifikate der Vorstudie werden
durch die vorliegende Regularitätsprüfung weder ersetzt noch neu begründet.

## 2. Exakte Mittelpunktmatrix und eindeutige Inverse

Seien L und U die unteren und oberen rationalen Endpunkte von B, jeweils
eintragsweise mit L≤U. Definiere

\[
B_0=\frac{L+U}{2},\qquad D=\frac{U-L}{2}\ge0.
\]

D ist hier nur die 4×4-Matrix der Eintragsradien dieses Antwortblocks.
Sie ist **nicht** die in der Vorstudie verwendete Diagonalmatrix der Radien
der freien Lösungsvariablen. Ebenso ist B0 hier die Hilfsmittelpunktmatrix
und nicht der früher gleichnamig bezeichnete direkte Hesse-Block H_IB.

Der Mittelpunkt B0 wird nicht als tatsächlich realisierbare stationäre
Antwortmatrix behauptet. Wegen der Abhängigkeiten zwischen Antwortkomponenten
muss er keinem gemeinsamen physikalischen oder mathematischen Parameterpunkt
entsprechen. Die folgende Aussage gilt für die gesamte rechteckige
Intervallmatrix und ist deshalb auch für ihren physikalisch oder stationär
realisierbaren Teil gültig.

Die Determinante von B0 wird exakt rational berechnet. Bei `det(B0)=0`
endet der Fall mit `OPEN_MIDPOINT_SINGULAR`. Eine singuläre Mittelpunktmatrix
ist kein Nachweis einer singulären stationär realisierbaren Antwort.
Es wird keine alternative Hilfsmatrix gesucht.

Bei `det(B0)≠0` wird genau

\[
P_4=B_0^{-1}=\frac{\operatorname{adj}(B_0)}{\det B_0}
\]

berechnet. Die transponierte Lage der Cofaktoren in der Adjunkten ist
wesentlich. Die exakten Identitäten `P4 B0=I4` und `B0 P4=I4` sind
Eingangsgates für das Normzertifikat. Die dafür benötigten
Cofaktordeterminanten dienen der einen vorgegebenen Inverse und sind keine
Suche nach anderen wissenschaftlichen Minoren.

## 3. Genau ein Normtest auf den unveränderten Intervallen

Berechne mit vollständigen rationalen Intervall-Dot-Summen

\[
Z=I_4-P_4B,\qquad
r_4=\max_i\sum_j\max\{|\underline Z_{ij}|,|\overline Z_{ij}|\}.
\]

Da P4 eine exakte konstante rationale Matrix ist, ist die elementare
Intervallauswertung einschließend. Zusätzliche Rundungen, Skalierungen
oder Vorkonditionierersuchen sind weder nötig noch vom Vertrag erlaubt.
Alle acht Fälle erhalten entweder den zuvor benannten Singularitätsstatus
oder genau eine Normentscheidung:

| Exakte Bedingung | Ergebnis |
| --- | --- |
| r4<1 | `UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM` |
| r4≥1 | `OPEN_NORM_BOUND` |

Eine negative Normhülle ist ein Implementationsfehler. Entscheidend ist der
exakte rationale Vergleich mit eins; eine gerundete Dezimaldarstellung darf
diese Entscheidung nicht ersetzen.

### Unabhängige Radienidentität

Aus `P4 B0=I4` folgt unmittelbar eine zweite Berechnungsform derselben
Intervallprodukte. Mit

\[
S_{ij}=\sum_k |(P_4)_{ik}|D_{kj}
\]

gilt exakt

\[
Z_{ij}=[-S_{ij},S_{ij}],\qquad
r_4=\max_i\sum_j S_{ij}.
\]

Für jedes feste Produktelement werden unterschiedliche Einträge B_kj mit
konstanten Koeffizienten linear kombiniert. Seine natürliche
Intervallauswertung ist deshalb genau die angegebene symmetrische Hülle.
Diese Identität ist ein unabhängiger Implementationsvergleich, keine neue
Norm und keine Verengung von B. Abhängigkeiten zwischen tatsächlich
realisierbaren Antwortkomponenten werden weiterhin konservativ vergessen.

## 4. Uniforme Regularität

**Satz.** Wenn der festgelegte Test r4<1 liefert, ist jede reelle Matrix
B_true mit L≤B_true≤U invertierbar. Der ursprüngliche 4×10-Zielblock hat
insbesondere an jeder stationären Lösung der benannten ursprünglichen
Parameterbox Rang genau vier.

**Beweis.** Für jede solche Matrix gilt

\[
\|I_4-P_4B_{\rm true}\|_\infty\le r_4<1.
\]

Die Neumann-Reihe von `I4−P4 B_true` konvergiert in der induzierten
Zeilensummennorm; folglich ist P4 B_true invertierbar. Wegen der
Invertierbarkeit von P4 ist auch B_true invertierbar. Der tatsächliche
stationäre Block liegt nach dem bereits geprüften Vorgängerverfahren in B.
Seine vier unabhängigen Spalten sichern Rang mindestens vier des 4×10-Blocks;
vier Zeilen begrenzen den Rang auf höchstens vier. Also ist der Rang genau
vier. □

Dieser Test ist hinreichend. `r4≥1` widerlegt weder die Invertierbarkeit
aller enthaltenen Matrizen noch diejenige der tatsächlich realisierten
stationären Antworten. In diesem Fall ist nur der vereinbarte feste
Normnachweis nicht erbracht. Insbesondere wird keine rangdefiziente Matrix
oder singuläre Parameterstelle behauptet.

## 5. Determinantenvorzeichen ohne neue Determinantenschranke

Bei erfolgreichem Normtest ist auch das Vorzeichen uniform bestimmt. Für
jedes B_true∈B und 0≤t≤1 setze

\[
B_t=B_0+t(B_{\rm true}-B_0).
\]

Dann gilt

\[
P_4B_t=I_4-t(I_4-P_4B_{\rm true}),\qquad
\|t(I_4-P_4B_{\rm true})\|_\infty\le tr_4<1.
\]

Die gesamte Strecke besteht aus invertierbaren reellen Matrizen.
Stetigkeit der Determinante ergibt

\[
\operatorname{sign}\det B_{\rm true}
=\operatorname{sign}\det B_0.
\]

Die Matrixstrecke wird ausschließlich als algebraisches Hilfsmittel benutzt.
Sie ist keine behauptete Strecke zulässiger Präparationen und kein Verlauf
einer kausalen Geschichte. Der Vertrag liefert Regularität und Vorzeichen.
Neue quantitative untere Determinantenschranken gehören nicht zu seinem
Ergebnisumfang.

### Unterschiedliche Vorzeichen an diskreten Archivgewichten

Das neue Normregister zertifiziert für N26-light bei m=20,21 ein negatives
Vorzeichen. Die Vorstudie zertifiziert für N26-light bei m=22,...,27 ein
positives Vorzeichen. Dies sind Aussagen an **verschiedenen diskreten
Terminalgewichten**. Daraus folgt ohne weitere Voraussetzungen keine
Zwischennullstelle und kein singulärer Parameterwert.

Ein Zwischenwertargument würde zunächst einen gemeinsamen kontinuierlichen
Zweig vollständiger stationärer Lösungen zwischen den betreffenden Gewichten
erfordern. Auf diesem Zweig müssten dieselben übrigen Daten- und
Variationsverträge gelten, Positivität und kausale Uhrordnung erhalten
bleiben und der innere Jacobian regulär bleiben, damit derselbe
Schur-Block kontinuierlich definiert ist. Diese Voraussetzungen werden
durch Zertifikate an getrennten Archivboxen nicht erfüllt oder bewiesen.
Selbst bei einem solchen zusätzlichen Nachweis beträfe eine Nullstelle
zunächst den ausgewählten mathematischen Mischblock und wäre nicht allein
eine physikalische Raumzeitsingularität.

Der aktuelle Vertrag berechnet weder einen Zwischenwert noch eine
Fortsetzung und sucht keine kritische Masse oder Dichte. heavy/light sind
Archivbezeichnungen. Auch ein unterschiedliches Vorzeichen zwischen N25
und N26 liefert keine Interpolation zwischen den verschiedenen Ordnungen.

## 6. Native Normierung und Skaleninvarianz des Tests

Die Vorstudie verwendet `p_y=Q_y/38`, die native Uhr ist `T=s y` bei
festem s>0. Für die vier Uhrzeilen und vier Uhrspalten folgt

\[
B_{\rm native}=s^{-2}B_{\rm raw},\qquad
\det B_{\rm native}=s^{-8}\det B_{\rm raw}.
\]

Rang und Determinantenvorzeichen sind deshalb unverändert. Auch die
Hilfsmittelpunktregel transformiert ohne Zusatzwahl:

\[
B_{0,\rm native}=s^{-2}B_{0,\rm raw},\qquad
P_{4,\rm native}=s^2P_{4,\rm raw},\qquad
I_4-P_{4,\rm native}B_{\rm native}
=I_4-P_{4,\rm raw}B_{\rm raw}.
\]

Damit bleibt auch r4 gleich. Dies ist eine analytische
Koordinatenrelation bei festem positivem s, keine zusätzliche numerische
Skalenwahl oder Optimierung. Werden später Gewichtsspalten betrachtet,
gilt diese einheitliche s^(−2)-Regel für den gesamten gemischten Block nicht;
der aktuelle Vertrag verwendet ausschließlich die vier Uhrspalten.

## 7. Was voller Rang für Randdaten tatsächlich ergibt

Dieser Abschnitt erläutert eine Folgerung für die bereits existierende
lokale stationäre Mathematik. Er führt keine neue Lösungsrechnung und
keinen Folgeversuch aus.

Schreibe den Randvektor als `(c,l)` mit
`l=(y7,y8,y9,y10)` und den übrigen 14 gehaltenen Randargumenten c.
Zu c gehören die vier frühen Uhren, die vier frühen Gewichte, die vier
späten Gewichte und die beiden Terminalargumente τ,W. Sei z der freie
Innenvektor, F(z;c,l)=0 das vollständige ursprüngliche stationäre System
und p_I(z;c,l) der Vektor der vier frühen mathematischen Uhrkovektoren.
Der originale Jacobian J=∂F/∂z ist bereits zertifiziert invertierbar.

Der reguläre Block B ist genau die Ableitung

\[
B=\frac{\partial}{\partial l}
p_I(z_\star(c,l);c,l)
\]

des stationär ausgewerteten Kovektors. Der Satz über implizite Funktionen
liefert daher **um jeden einzeln betrachteten zertifizierten Zustand**
eine lokale eindeutige Abbildung

\[
l=l(c,\bar p_I),\qquad
p_I(z_\star(c,l);c,l)=\bar p_I.
\]

Äquivalent kann man die vier späten Uhrwerte als zusätzliche Unbekannte
führen und vier mathematische frühe Kovektoren vorgeben:

\[
\mathcal G(z,l;c,\bar p_I)=
\begin{pmatrix}F(z;c,l)\\p_I(z;c,l)-\bar p_I\end{pmatrix}=0.
\]

Der zugehörige Block-Jacobian lautet

\[
\mathcal J=
\begin{pmatrix}
J&F_l\\
(p_I)_z&(p_I)_l
\end{pmatrix}.
\]

Sein Schur-Komplement ist

\[
(p_I)_l-(p_I)_zJ^{-1}F_l=B,
\qquad
\det\mathcal J=\det J\,\det B\ne0.
\]

Die Residuenordnung bleibt dabei die ursprüngliche; J darf nicht stillschweigend
durch den Hesse-Block ersetzt werden. Der neue Unbekanntenraum hätte Dimension
32 bei N25 und 34 bei N26. Diese Dimensionen zählen lediglich die angegebenen
Gleichungen und Variablen, keine physikalischen Freiheitsgrade.

Es handelt sich um eine **lokale gemischte stationäre Randkarte**.
Die späten Uhrwerte werden in ihr durch vier frühe mathematische
Kovektorangaben ersetzt; die späten Gewichte und Terminaldaten bleiben
gehalten. Daraus folgt keine Aufgabe allein mit Anfangsdaten.

Für N25 und N26 entstehen zunächst zwei getrennte lokale Karten. Dass
beide lokal regulär sind, beweist nicht, dass ihre Kovektorbildmengen sich
überschneiden. Die vier frühen Kovektorwerte an ihren archivierten
Ausgangszuständen sind nach der Vorstudie sogar getrennt. Lokale Umgebungen
um verschiedene Werte können disjunkt sein. Weder eine gemeinsame
vollständige Anfangspräparation noch eine gemeinsame gemischte Randlösung
folgt deshalb allein aus der Rangbilanz.

### Keine neue Variationsvorschrift durch einen linearen Randterm

Die gemischte Karte ist zunächst eine Umparametrisierung der vorhandenen
stationären Relation. Sie darf nicht mit einem unbegründeten neuen
Variationsprinzip gleichgesetzt werden. Insbesondere erzeugt

\[
Q-38\bar p_I\cdot y_I
\]

bei weiterhin gehaltenen frühen Uhren y_I keine neue Gleichung für p_I:
der zusätzliche Term ist bezüglich der erlaubten freien Variationen
konstant. Würde man stattdessen y_I variieren, erhielte man die Bedingung
`Q_yI=38 pbar_I`, hätte aber den Vertrag der gehaltenen frühen Koordinaten
geändert. Würde man zusätzlich die späten Uhren ohne weitere Randregel
frei variieren, entstünden zusätzliche Nullbedingungen für deren
Randkovektoren. Keine dieser Änderungen folgt aus dem geprüften Rang.

Die angegebene Gleichung `p_I(z;c,l)=pbar_I` und die zugehörige
Block-Jacobi-Identität sind die sachgerechte lokale mathematische
Formulierung. Eine physische freie Endrandbedingung müsste separat aus
einem vollständigen Variationsvertrag begründet werden.

## 8. Grenzen und notwendige Anschlussfrage

Einelementige gehaltene Parameterintervalle werden durch eine lokale
Ableitung oder einen Rangnachweis **nicht** zu neuen zertifizierten offenen
Präparationsgebieten. Die implizite lokale Fortsetzung ist eine mathematische
Aussage an der vorhandenen Wurzel; für eine endliche Bewegung müssen eigene
Domänen, positive Gewichte, kausale Uhrordnung, feste Nullstrata und eine
vollständige stationäre Existenzprüfung gesondert abgesichert werden.

Die symmetrische stationäre Schur-Antwort ist kein retardierter
Signalpropagator. Eine Abhängigkeit früher mathematischer Reaktionen von
späten Randargumenten beweist weder physikalische Rückwärtswirkung noch
deren Abwesenheit. Die sechs ursprünglichen Änderungen des Kerns
`archived_pairs` bleiben Modellannahmen; die früheren `pure_BD`-Ausschlüsse
innerhalb ihrer benannten Archivboxen bleiben erhalten.

Ein zielgerichteter späterer Auftrag müsste eine konkrete gemeinsame frühe
mathematische Datenvorgabe und einen zulässigen Bewegungsbereich der späten
Daten festlegen und darin eine gemeinsame vollständige Lösung nachweisen
oder den festgelegten Bereich ausschließen. Eine solche Rechnung wird in
dieser Theorieprüfung nicht durchgeführt. Selbst ein Erfolg wäre zunächst
ein endlicher mathematischer Konsistenzbefund; physikalische Impulse und eine
retardierte Staub-/Materiedynamik benötigten weiterhin eine eigene Herleitung.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame
vollständige physikalische Anfangspräparation NOT_PROVED.**
