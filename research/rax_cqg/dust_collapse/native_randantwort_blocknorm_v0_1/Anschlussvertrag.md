# Anschlussvertrag: gemischte mathematische Randkarte

**Status: NEXT_CONTRACT_NOT_RUN.** Stand: 9. Dezember 2026, Europe/Zurich.

Dieser nächste Auftrag ist vorbereitet und nicht ausgeführt. Er enthält
keine neue numerische Lösung, Parameterbox oder physikalische Anfangsregel.
Seine Aufgabe ist die explizite symbolische Ableitung der durch den
vorliegenden Rangnachweis ermöglichten lokalen Randkarte und eine genaue
Bilanz ihrer weiterhin benötigten Daten.

## 1. Ausgangspunkt und begrenzte Frage

Die vorherige Leibniz-Auswertung zertifizierte den festgelegten 4×4-Block in
24 von 32 Archivfällen. Der jetzt ausgeführte feste Blocknorm-Test ergänzt
acht weitere uniforme Zertifikate. Damit ist derselbe Block in allen
32 benannten stationären `archived_pairs`-Fällen invertierbar. Die
ursprünglichen vollständigen Innen-Jacobians sind ebenfalls invertierbar.

Das beantwortet noch nicht die Frage nach gemeinsamen vollständigen frühen
Daten. Der nächste Auftrag fragt ausschließlich:

> Können an jedem dieser vorhandenen Zustände vier frühe mathematische
> Uhrkovektoren die vier späten Uhrvorgaben als lokale Koordinaten ersetzen,
> und welche frühen, späten und terminalen Daten bleiben dabei erforderlich?

Die Aussage betrifft die formale lokale Fortsetzung des bestehenden
stationären Problems. Weder eine gemeinsame physische Anfangspräparation
noch eine retardierte Entwicklung wird vorausgesetzt.

## 2. Unveränderte Quellen und feste Variablenordnung

Verwendet werden die vollständige bisherige Wirkung Q_N, ihre tatsächlich
aufgebauten Polynomblöcke, die ursprünglichen Masken und Residuenreihenfolgen
sowie die 32 bereits vorhandenen Regularitätszertifikate. Die Quellen werden
vor der symbolischen Ausführung durch ihr vollständiges SHA-256-Inventar
gepinnt. Die relevanten aktuellen Register sind
`Blocknormregister.json` und
`quellen/vorstudie/audit_intervalle/Antwortregister.json`; die tatsächlichen
Hesse-Blöcke stehen im Theorieregister der Vorstudie.

Für beide Ordnungen wird exakt folgende Aufteilung benutzt:

| Symbol | Argumente | Anzahl |
| --- | --- | ---: |
| e | y0,y1,y2,y3 | 4 |
| l | y7,y8,y9,y10 | 4 |
| c | w0,w1,w2,w3,w7,w8,w9,w10,τ,W | 10 |
| z_N25 | ursprüngliche freie Uhren, danach freie Gewichte | 28 |
| z_N26 | ursprüngliche freie Uhren, danach freie Gewichte | 30 |

Die frühen Uhren e bleiben gehaltene Eingaben der lokalen Karte. Die vier
späten Uhren l werden für diese Karte als zusätzliche Unbekannte geführt.
Die vier Nullgewichte `w15,w17,w20,w22` bleiben feste Stratumdaten;
ihre zugehörigen Uhren bleiben in z frei. τ und y7 bleiben verschiedene
Argumentplätze. Die bisherigen sechs Änderungen von `archived_pairs`
gegenüber `pure_BD` werden weder verändert noch neu physikalisch begründet.

## 3. Tatsächliche Gleichungen der gemischten Karte

Die ursprünglichen freien Residuen lauten unverändert

\[
F_N(z;e,l,c)=L_N\nabla_zQ_N,
\qquad
J_N=(F_N)_z=L_NH_{zz}.
\]

L_N ist die ursprüngliche invertierbare Zeilenabbildung zwischen
Gradienten- und Residuenordnung. Der frühe mathematische Uhrkovektor ist

\[
p_I(z;e,l,c)=\frac1{38}(Q_N)_e.
\]

Für eine formal vorgegebene Vierergruppe \(\bar p_I\) definiert der Auftrag
die algebraische Relation

\[
\mathcal G_N(z,l;e,c,\bar p_I)=
\begin{pmatrix}
F_N(z;e,l,c)\\
p_I(z;e,l,c)-\bar p_I
\end{pmatrix}=0.
\]

Es werden die **tatsächlichen** 32 beziehungsweise 34 Gleichungen und ihre
vollständigen polynomiellen Jacobi-Blöcke aus der vorhandenen Wirkung
abgeleitet und in ihrer Variablenordnung dokumentiert. Es erfolgt keine
Lösung dieser Systeme an einem neuen Datenpunkt.

Der Jacobian bezüglich `(z,l)` muss genau die Form

\[
\mathcal J_N=
\begin{pmatrix}
J_N&L_NH_{zl}\\
H_{ez}/38&H_{el}/38
\end{pmatrix}
\]

haben. Insbesondere bleibt der bisher exakt bewiesene direkte Block
`H_el=0` erhalten. Sein Schur-Komplement ist trotzdem im Allgemeinen
nicht null, sondern genau der bereits zertifizierte stationäre Block

\[
B_N=\frac1{38}
\left(H_{el}-H_{ez}J_N^{-1}L_NH_{zl}\right),
\qquad
\det\mathcal J_N=\det J_N\det B_N\ne0.
\]

Die vollständige ursprüngliche Wirkung und die richtige Residuenordnung
sind verbindlich. `J_N=H_zz` ist keine zulässige Abkürzung.

## 4. Genau festgelegte symbolische Prüfungen

Der Auftrag umfasst zwei tatsächliche Ordnungen, N25 und N26, und folgende
Kontrollen:

1. **Gleichungs- und Datenbilanz:** Die angegebenen Gleichungen, Variablen
   und Masken werden vollständig aus den gepinnten Quellen rekonstruiert.
   Direkte Ableitung der gemischten Relation und Zusammensetzung aus den
   vorhandenen Hesse-Blöcken müssen eintragsweise exakt übereinstimmen.
2. **Schur-Identität und lokale Regularität:** Blockelimination leitet das
   Schur-Komplement B_N und die Determinantenfaktorisierung exakt her.
   Die 32 vorhandenen Zertifikate dienen nur als Regularitätsvoraussetzungen;
   es wird kein neuer Minor oder numerischer Test ausgewählt.
3. **Implizite Ableitungen:** Bei festgehaltenem `(e,c)` werden die formalen
   Identitäten
   `∂l/∂pbar_I=B_N^(-1)` und
   `∂z/∂pbar_I=−J_N^(-1)(F_N)_l B_N^(-1)` hergeleitet.
   Bei festem `(pbar_I,c)` gilt
   `∂l/∂e=−B_N^(-1)R_II`, wobei R_II aus derselben vollständigen
   stationären Randantwort stammt. Diese Formeln dürfen als exakte
   Blockausdrücke bleiben; große neue symbolische oder numerische
   Vollinversen sind nicht erforderlich.
4. **Frühe Gewichtskovektoren:** Die vorhandene exakte Abhängigkeit der
   vier frühen Gewichtskovektoren ausschließlich von den frühen Uhren
   wird für beide Ordnungen geprüft. Ihre Werte sind dadurch bei gemeinsamen
   frühen Uhren bereits festgelegt. Sie sind keine vier zusätzlichen,
   unabhängig frei vorzugebenden Daten.
5. **Variations- und Geltungsprüfung:** Die getrennte Theorieprüfung
   kontrolliert Faktoren, Vorzeichen, Argumentplätze und die in den
   folgenden Abschnitten aufgeführten Aussagegrenzen. Der unabhängige
   symbolische Vergleich verwendet die ursprünglichen Quellen und nicht
   nur das neue Ergebnisregister.

Ein Ergebnisregister enthält die vollständige Datenzuordnung, die tatsächlichen
Polynome und Matrixblöcke, die exakten Vergleichsergebnisse und die Verweise
auf die unveränderten Regularitätsnachweise. Ein lesender Prüfer und eine
getrennte frisch entpackte Reproduktion prüfen dieses Ergebnis. Dieser
Auftrag verlangt keine numerischen Intervallschranken für B_N^(-1) und
keine normierte physikalische Skalenwahl.

## 5. Bedeutung der lokalen Umparametrisierung

Bei erfolgreicher symbolischer Prüfung ergibt der Satz über implizite
Funktionen um jeden vorhandenen stationären Zustand eine eindeutige lokale
Karte

\[
(e,c,\bar p_I)\longmapsto(z,l).
\]

Damit können **lokal vier frühe mathematische Uhrkovektoren vier späte
Uhrvorgaben ersetzen**. Dies ist eine Umparametrisierung der vorhandenen
stationären Relation. Es ist weder eine globale Umkehrabbildung noch eine
Vorschrift allein aus frühen Daten.

Die Bilanz der 18 Kartenargumente bleibt ausdrücklich:

| Rolle | Eingaben | Anzahl |
| --- | --- | ---: |
| Frühe Koordinaten | vier frühe Uhren und vier frühe Gewichte | 8 |
| Frühe mathematische Kovektoren | vier Uhrkovektoren | 4 |
| Weiterhin gehaltene späte Daten | w7,w8,w9,w10 | 4 |
| Weiterhin gehaltene Terminaldaten | τ,W | 2 |

Die vier frühen Gewichtskovektoren werden aus den frühen Uhren abgeleitet.
Die vier späten Uhrwerte l sind nun Ausgaben. Die späten Gewichte und die
Terminaldaten bleiben Eingaben; ihre Entfernung oder Bestimmung aus frühen
Daten gehört nicht zum Auftrag. Diese Aufzählung zählt mathematische
Argumente, keine bereits identifizierten physikalischen Freiheitsgrade.

Für N25 und N26 sind zunächst getrennte lokale Karten gegeben. Ihre
Kovektorbildgebiete sind durch die Rangzertifikate nicht als überlappend
bewiesen. Die vorherige uniforme Trennung der frühen Kovektorwerte bei
denselben archivierten späten Uhrwerten bleibt gültig. Daher wird weder
ein gemeinsamer Wert von pbar_I gewählt noch dessen Erreichbarkeit in
beiden Ordnungen behauptet. Ein späterer gemeinsamer Lösungsnachweis müsste
zulässige endliche Domänen und deren Überlappung gesondert zertifizieren.

## 6. Keine stillschweigende Änderung des Variationsprinzips

Die Funktion

\[
Q_N-38\bar p_I\cdot e
\]

erzeugt bei gehaltenem e keine neue Gleichung für den frühen Kovektor;
der Zusatz ist bezüglich der erlaubten freien Variationen konstant.
Würde man stattdessen e variieren, hätte man den bisherigen
Anfangskoordinatenvertrag verändert. Würde man l zusätzlich ohne einen
anderen Randvertrag variieren, entstünden weitere Nullbedingungen für die
späten Randkovektoren. Diese Aufgaben folgen nicht aus dem Rangnachweis.

Die hier zulässige Formulierung ist deshalb die oben erklärte algebraische
gemischte Relation und ihre lokale Umparametrisierung. Es wird kein neues
Wirkungsprinzip, keine physische Legendre-Transformation und kein
kanonischer Signalpropagator eingeführt.

## 7. Endliches Budget und Grenzen

Das Budget umfasst zwei symbolische Systeme mit 32 beziehungsweise
34 Unbekannten, ihren vollständigen Matrixvergleich und die benannten
allgemeinen Blockidentitäten. Vorhandene Daten dürfen lesend reproduziert
werden. Ausgeschlossen sind neue Wurzelsuchen, neue Antwortintervalle,
weitere Bildschnitte, neue Parameterpunkte, numerische Skalen, andere
Minoren und eine Verbreiterung der archivierten Parameterdomänen.

Auch einelementige Parameterintervalle bleiben unverändert. Eine formale
lokale Existenzumgebung ist kein neu zertifiziertes physikalisches
Präparationsfenster. Die unterschiedlichen Vorzeichen bei N26-light an
verschiedenen diskreten Gewichten werden nicht durch Interpolation zu
einer Singularitätsbehauptung gemacht; ein gemeinsamer kontinuierlicher
stationärer Zweig wurde nicht nachgewiesen.

Das Ergebnis darf als lokale mathematische gemischte Randkarte bezeichnet
werden. Gemeinsame vollständige N25-/N26-Anfangspräparation, physikalische
Impulse und eine retardierte gemeinsame Staub-/Materiedynamik bleiben
eigene offene Aufgaben. Die reinen BD-Ausschlüsse behalten ihren bisherigen
genau benannten Geltungsbereich.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte
NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation
NOT_PROVED.**
