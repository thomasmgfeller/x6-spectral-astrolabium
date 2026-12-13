# Unabhängiger Audit der mathematischen Randantwort

**Befund: 24 Fälle `UNIFORM_RANK_FOUR`, acht Fälle `OPEN`.** Alle 32
vorgegebenen Fälle wurden mit demselben festgelegten Verfahren ausgewertet.
Der Befund betrifft den einen vorab benannten 4×4-Minor des 4×10-Antwortblocks.
Ein offenes Intervall beweist keinen Rangdefekt.

## 1. Eingaben und Unabhängigkeit

Ausgangspunkt sind die unveränderten 102 Dateien der veröffentlichten
Vorstudie aus PR #465, Commit
`c33e9d85711ee13654dcc49cbf4957b2d3f1df43`, unter `quellen/vorstudie/`.
Der vorher veröffentlichte Anschlussvertrag wird durch den internen
Prüfplan und die vor Ergebnissichtung festgelegte rationale
Implementationskonvention konkretisiert:

| Festlegung | SHA-256 |
| --- | --- |
| Prüfplan | `318099ba239af992ecaca7f957e287261664759b90bc923dcfb66081fcf4f257` |
| Feste 256-Bit-Einschließungsarithmetik | `08d694af1a467b2db2564347fcf9873523aee32e122c635a0a165772c9fd2792` |

Der unabhängige Prüfer verwendet keine neue wissenschaftliche Implementierung
der Theorie- oder Hauptnumerik als Rechenbasis. Er darf und verwendet
ausdrücklich den zuvor veröffentlichten unabhängigen Kovektorprüfer,
dessen SHA-256
`8b314bcf7ad56b1358a918347b17176817cc17d105be93ae94769ac9a0fbfbc9`
vor dem lesenden Import geprüft wird. Wiederverwendet werden dessen
Fraction-Intervallarithmetik, elementare Polynomoperationen, Eingabeleser
und der ursprüngliche Fünf-Schritte-Zertifikatsreplay.

Die neuen vollständigen Hessianblöcke, die Zuordnung des Original-Jacobians,
die gerichtete dyadische Matrixarithmetik, der Neumann-Rest und die
Determinantenrechnung sind separat implementiert. Die neuen Ergebnisse
der anderen Rollen werden erst nach der eigenen Berechnung zum Vergleich
gelesen. Gemeinsame Quellen und gemeinsame Standardbibliotheken bleiben eine
Abhängigkeit; dies ist keine externe personelle Replikation und keine
Prüfung durch einen Beweisassistenten.

## 2. Wirkung, freie Variablen und Originalresiduen

Die vollständige skalierte Wirkung wird aus den tatsächlichen archivierten
Paarkoeffizienten neu zusammengesetzt:

```text
Q = 19 Σ_j w_j + Σ_(a≺b) κ_ab w_b (y_b−y_a)².
```

Die vier festen Nullgewichte werden dabei als Stratumwerte null eingesetzt.
Ihre Uhren bleiben freie Variablen. Die Terminalplätze heißen separat `tau`
und `W`; insbesondere wird `tau` vor der Differentiation nicht mit `y7`
identifiziert.

Der freie Vektor ist `z=(freie Uhren,freie Gewichte)`, mit 28 Komponenten
für N25 und 30 für N26. Die 18 Randplätze lauten

```text
y0,y1,y2,y3,w0,w1,w2,w3,y7,y8,y9,y10,w7,w8,w9,w10,tau,W.
```

Die ursprünglichen Residuen stehen in einer anderen Reihenfolge und haben
andere Faktoren: zuerst die freien Gewichtszeilen `D=Q_w`, danach die
freien Uhrzeilen `G=−Q_y/2`. Mit der expliziten invertierbaren
Zeilenabbildung `L` gilt daher

```text
F = L ∇_z Q,       J = L H_zz,       H_zz^(-1) = J^(-1)L.
```

Diese Gleichungen werden nicht nur durch Benennung der Blöcke übernommen.
Ein unabhängiger endlicher Polynomalgebra-Code baut die ursprünglichen
Dichte- und Flussresiduen aus den Paarkoeffizienten auf, differenziert sie
und vergleicht alle Koeffizienten mit `L H_zz`. Zusätzlich werden auf den
32 ganzen Endboxen **26.944 Intervallmatrixeinträge** verglichen.

Die bisher zertifizierte Invertierbarkeit von J und die invertierbare
Zeilenabbildung sichern die Invertierbarkeit von H_zz. Der symmetrische
Hessian wird folglich nicht mit dem im Allgemeinen unsymmetrischen
Original-Jacobian gleichgesetzt.

## 3. Vollständige Strukturkontrollen

Die formale volle Variablenzahl ist 46 für N25 beziehungsweise 48 für N26:
freie Variablen plus 18 Randargumente. Alle Einträge des vollen Hessians
werden als rationale Polynome aus Q abgeleitet. Geprüft werden:

- Eintragsweise Symmetrie des vollständigen Hessians.
- Die vollständige gemeinsame Uhrverschiebung: Einsen in allen freien und
  gehaltenen Uhrplätzen, Nullen in allen Gewichtsplätzen. Die entsprechende
  Hessian-Vektormultiplikation ist das Nullpolynom.
- Die Nullblöcke `H_wI,z=0` und `H_wI,B=0` für die vier frühen Gewichte und
  die zehn späteren beziehungsweise terminalen Argumente.

Aus dem symmetrischen H und invertierbaren H_zz folgt die Symmetrie des
Schur-Operators

```text
R = (H_bb−H_bz H_zz^(-1) H_zb)/38.
```

Schreibt man den vollen Uhrverschiebungsvektor als `(u_z,u_b)`, ergeben
die beiden blockweisen Identitäten

```text
H_zz u_z + H_zb u_b = 0,
H_bz u_z + H_bb u_b = 0
```

den exakten Randnullvektor `R u_b=0`. Der Randvektor `u_b` besitzt neun
Einsen: an den acht alten gehaltenen Uhren und an `tau`. Ein Gewichtseintrag
oder das Weglassen der Terminaluhr würde eine andere Richtung darstellen.
Die Nullblöcke der frühen Gewichte ergeben unabhängig davon exakt
verschwindende Ableitungen nach allen zehn späteren/terminalen Argumenten.

Dies sind formale Strukturbeweise. Numerisch wird ausschließlich der
vereinbarte 4×10-Block ausgewertet, nicht eine zusätzliche volle
18×18-Antwortmatrix.

## 4. Unveränderte Originalboxen, A, D und q

Für jeden der 32 Fälle werden die ursprünglichen vollständigen
Kontraktionszertifikate sowie genau die bisherigen fünf Bildschnitt-Schritte
reproduziert. Die daraus entstandenen ganzen y-/w-Boxen stimmen exakt mit
der veröffentlichten Vorstudie überein. Insgesamt sind dies 160 alte
Bildschritte. Es werden keine weiteren Bildschnitte ausgeführt.

Der rationale Vorkonditionierer A wird aus dem ursprünglichen Zertifikatsregister
übernommen und nicht neu erzeugt. `D=diag(r0)` verwendet die **ursprünglichen**
Radien, nicht die Radien nach den fünf Schnitten. q ist die ursprüngliche
nach außen auf 18 Dezimalstellen zertifizierte radiusgewichtete
Kontraktionsschranke. Ihre Gleichheit mit dem in der Vorstudie übernommenen
Wert wird geprüft.

Auf den vorhandenen Endboxen werden J und die vollständigen benötigten
Hessianblöcke neu eingeschlossen. Die exakte rationale Zeilennormschranke
von `D^(-1)(I−AJ)D` ist höchstens q. Die gerundete Intervallmatrix darf
wegen ihrer bewusst konservativen Verbreiterung einen anderen Normwert
haben. Ihre Norm wird protokolliert, ersetzt aber in dieser Auswertung
nicht die festgelegte ursprüngliche Restnorm.

## 5. Gerichtete Arithmetik und feste neun Neumann-Terme

Das Gitter ist durchgehend `h=2^(-256)`. Die Implementierung speichert
dyadische Intervalle als Paare ganzer Gitterkoordinaten. Beim Produkt zweier
Matrixeinträge werden alle vier Endpunktprodukte exakt gebildet; die
Dot-Summe wird exakt in ganzen Zahlen addiert. Erst die fertige Summe wird
mit ganzzahligem floor beziehungsweise ceil nach außen auf h gerundet.
Negative Zahlen werden ausdrücklich gerichtet gerundet; es wird keine
Gleitkommaarithmetik als Beweis verwendet.

Für die vier frühen Uhrzeilen I und zehn Zielspalten B gelten

```text
M = round(D^(-1)(I−AJ)D),
C = round(H_Iz D),
V = round(D^(-1) A L H_zB),
B0 = round(H_IB).
```

Die ursprüngliche Residuenreihenfolge wird in `L H_zB` beibehalten. Der
Vorkonditionierer A steht auf der rechten Seite des Neumann-Faktors in
`J^(-1)=D (I−M_true)^(-1) D^(-1) A`.

Es werden genau die neun Terme `T0=V`, `Tk=round(M T(k−1))` für k=1,...,8
gebildet. Ihre Summe S8 erfolgt durch exakte dyadische Addition. Der Kern ist

```text
K = round((B0−round(C S8))/38).
```

Für jedes tatsächliche `M_true` der zertifizierten Box gilt
`||M_true||_infinity ≤ q < 1`. Deshalb besitzt der ausgelassene Rest die
Schranke

```text
r = q^9/(1−q).
```

Die Rundungen verbreitern die neun ausgewerteten Terme lediglich; sie
rechtfertigen keine Änderung der Potenz oder der Termzahl. Mit den
Intervallnormen von gerundetem C und V gilt komponentenweise

```text
eps_ij = ceil_grid(||C_i,:||_1 r ||V_:,j||_infinity /38),
R_IB,ij ∈ K_ij + [−eps_ij,+eps_ij].
```

Diese Abschätzung behandelt die Abhängigkeiten konservativ. Es wird keine
statistische Unabhängigkeit von Matrixeinträgen, stationären Variablen oder
gehaltenen Parametern vorausgesetzt. Jeder tatsächliche stationäre Zustand
mit seinem Parameter-Tupel ist in der ausgewerteten gemeinsamen Box enthalten.

## 6. Fester Minor und Ergebnis

Die vier Zielzeilen sind `p_y0,...,p_y3`; die zehn Spalten stehen in der
Reihenfolge

```text
y7,y8,y9,y10,w7,w8,w9,w10,tau,W.
```

Der einzige ausgewertete Minor verwendet die ersten vier Spalten. Seine
Determinante wird mit allen 24 Permutationen des festen Leibniz-Ausdrucks
berechnet. Die fertigen dyadischen Antwortintervalle werden dabei exakt
multipliziert und addiert, ohne weitere Rundung oder Pivotwahl.

| Archivfälle | Anzahl | Ergebnis des festen Minors |
| --- | ---: | --- |
| N25/N26, heavy/light, m=22,...,27 | 24 | `UNIFORM_RANK_FOUR` |
| N25/N26, heavy/light, m=20,21 | 8 | `OPEN` |

Ein nullfreier Determinantenbereich beweist Rang vier des 4×10-Blocks für
jedes gehaltene Parameter-Tupel in der jeweiligen ursprünglichen Box, auf
dem dazugehörigen vollständigen stationären Zweig. Die acht nullhaltigen
Bereiche beweisen weder Rangminderung noch das Vorkommen einer singulären
Matrix. Für sie werden weder neue Terme noch neue Minoren oder Verengungen
nachgeschoben.

Die getrennten Implementierungen stimmen exakt überein in allen
**1.280 Antwortintervallen**, **32 Determinanten**, **288 Neumann-Termhashes**,
**224 Matrixhashes**, **1.280 gerundeten Restzugaben** und **32 Restnormen**.
Auch A, D, q und sämtliche C-/V-Normschranken stimmen überein. Die vollständigen
rationalen Antwort- und Determinantenendpunkte stehen im
[unabhängigen Register](Unabhaengiges_Register.json).

## 7. Gezielte negative Strukturkontrollen

Die Kontrollen verwenden dieselben formalen Quellpolynome und ursprünglichen
Vorkonditionierer; sie erzeugen keine zusätzlichen wissenschaftlichen Fälle
oder Parameterpunkte.

1. **Fehlender Faktor 1/38:** Die nichtverschwindende exakte frühe
   Gewicht-Uhr-Ableitung `H_w1,y1` unterscheidet sich von der normierten
   Antwortableitung `H_w1,y1/38`.
2. **Falsche Residuen-Hessian-Zuordnung:** Die ursprünglichen
   Residuen-Jacobians sind nicht die unpermutierten H_zz-Matrizen; die
   vollständige richtige Zuordnung wird eintragsweise bestätigt.
3. **A auf falscher Seite:** Ein exakter rationaler Polynomvergleich findet
   für beide Ordnungen einen nichtverschwindenden Eintrag von `AJ−JA` mit
   dem eingefrorenen ursprünglichen A. Die Faktoren können daher nicht als
   allgemeine Identität vertauscht werden.
4. **Falsche Uhrverschiebungsrichtung:** Das Weglassen der Terminaluhr aus
   dem vollständigen Verschiebungsvektor ergibt ein nichtverschwindendes
   Hessian-Vektorpolynom. Die vollständige Richtung ergibt exakt null.

Diese algebraischen Gegenzeugen kontrollieren konkrete fehlerhafte
Implementationskonventionen. Sie werden nicht als zusätzliche physikalische
Versuche oder als neue stationäre Lösungen ausgegeben.

## 8. Nativeinheiten und zulässige Interpretation

Die gemeinsame positive Skala s wird während der Variation festgehalten.
Für native frühe Uhrreaktionen und native späte Uhrargumente ist der
Zielblockeintrag durch `s²` zu teilen, bei einer Gewichtsspalte durch `s`.
Der ausgewertete 4×4-Uhrminor skaliert deshalb mit `s^(-8)`. Bei `s>0`
bleiben Nullfreiheit und Rang erhalten. Es wird keine numerische Skala
gewählt und kein physikalischer Impuls gemessen.

Die Ableitungen betreffen die lokale formale offene Fortsetzung des
vollständigen stationären Problems. Einelementige gehaltene Intervalle
werden dadurch nicht zu zulässigen physikalischen Variationsbereichen.
Ein Rangbefund erlaubt insbesondere keine sechsdimensionale physikalische
Lösungsfamilie allein durch Subtraktion 10−4. Auch ein symmetrischer
Schur-Operator mit Verschiebungsnullvektor beweist keine Retardierung,
physikalische Rückwärtswirkung oder ein physikalisches Skalarprodukt.

Die Resultate beziehen sich ausschließlich auf die benannten
`archived_pairs`-Archivzweige; die alten reinen BD-Ausschlüsse und die
Modellannahmen der sechs geänderten alten Koeffizienten bleiben erhalten.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED. Gemeinsame
vollständige physikalische Anfangspräparation NOT_PROVED.**

## 9. Lesende Reproduktion

```sh
python3 -B audit_unabhaengig/unabhaengig_pruefen.py --check
```

Der gewöhnliche Aufruf prüft die eingefrorenen Hashes, wiederholt die
vorhandenen Zertifikate und fünf Bildschritte und berechnet das festgelegte
Antwortregister neu. Ohne `--write` werden keine Dateien erzeugt oder
überschrieben. Assertions müssen aktiv bleiben.
