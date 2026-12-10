# Sechs späte Argumente: Theorie der Abhängigkeit und Rangzertifikate

Stand: 9. Dezember 2026, Europe/Zurich. Getrennter interner Theorieaudit.

**Ergebnisgrenze des vorliegenden Versuchs:** Die beiden exakten
Polynommatrizen haben generischen Rang sechs. Die 32 vorab festgelegten
expandierten Zeugenintervalle enthalten sämtlich null und bleiben
stationär **OPEN**. Damit sind weder sechs unabhängige stationäre
Restabhängigkeiten noch ein stationärer Rangabfall nachgewiesen.
Die Herleitung erklärt die gültigen Wenn-dann-Schlüsse; Abschnitt 11 ordnet
den tatsächlich vorliegenden Hauptbefund ein.

## 1. Festgelegter Gegenstand

Untersucht wird das bereits abgeleitete stationäre `archived_pairs`-System

\[
G_N(u;a,q)=0,\qquad N=25,26,
\]

mit

\[
u=(z,l),\quad l=(y_7,y_8,y_9,y_{10}),\qquad
q=(w_7,w_8,w_9,w_{10},\tau,W).
\]

Das festgehaltene frühe mathematische Paket lautet

\[
a=(y_0,y_1,y_2,y_3,w_0,w_1,w_2,w_3,
\bar p_0,\bar p_1,\bar p_2,\bar p_3).
\]

Bei N25 hat u 32, bei N26 34 Komponenten. Die vier frühen
Gewichtskovektoren sind bereits Polynome der frühen Uhren und werden nicht
als weitere unabhängige Argumente eingeführt. Die Terminaluhr τ und die
späte Uhr y7 bleiben verschiedene Plätze. Die vier festen Nullgewichte
bleiben unverändert; ihre Uhren bleiben frei.

Ausgangspunkt ist PR #468, Merge-Commit
`c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970`.
Der veröffentlichte Anschlussvertrag hat SHA-256
`31ee4add196cbae9c900788141a6f5e674711fd00b984fc106ae8a59943bf08f`.
Der vor dem neuen Ranglauf fixierte Prüfplan hat SHA-256
`3632297809c18425298e7b62fe323fc9e0053bd792a67db58ae183cdb12c59ac`.
Der vollständige ursprüngliche gemischte Polynomregister hat SHA-256
`56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881`.
Die lokale zeitliche Festlegung ist keine externe oder blinde Präregistrierung.

Die Wirkung, ihre sechs deklarierten Kerneländerungen, Residuenordnung und
32 Archivfälle bleiben erhalten. Die bisherige Regularität der gemischten
Innenmatrix an den tatsächlich stationären Lösungen ist eine übernommene
Voraussetzung. Sie wird hier nicht durch eine neue Vollinversion ersetzt.

## 2. Richtige partielle und totale Ableitung

Definiere vor jeder stationären Einsetzung

\[
M=\frac{\partial G}{\partial u}\bigg|_{a,q},\qquad
C=\frac{\partial G}{\partial q}\bigg|_{u,a}.
\]

Die ursprüngliche Normierung bleibt in G erhalten:

\[
G=(F,Q_e/38-\bar p),\qquad F=LQ_z.
\]

Damit bleiben die Zeilenabbildung L und der Faktor 1/38 an ihren bisherigen
Stellen. Die neue Ableitung entfernt oder ergänzt keine dieser Faktoren.
Die Matrix C hat sechs Spalten und wird aus den letzten sechs Spalten des
bereits gespeicherten G_c-Blocks entnommen. Eine direkte Ableitung der
vollständigen ursprünglichen G-Polynome muss genau denselben Block ergeben.

Der getrennte Theorieprüfer bestätigt diese Übereinstimmung in allen
**396 Einträgen**: 32×6 bei N25 und 34×6 bei N26. Er prüft zusätzlich die
disjunkte Argumentpartition sowie die exakte Unabhängigkeit von pbar.
Deshalb benötigt die anschliessende Zeugenbewertung keine erfundenen
Punktwerte für die frühen Kovektoren.

Die partielle Ableitung C ist nicht die totale Ableitung der bereits
gelösten Gleichung. Auf dem impliziten Zweig gilt

\[
G(u(a,q);a,q)=0.
\]

Bei festem a führt deren **totale** Ableitung zu

\[
M D_q u+C=0.
\]

Eine vorherige Einsetzung von G=0 und anschliessende Gleichsetzung der
totalen Nullableitung mit C wäre falsch: Sie würde den Term M D_q u
verlieren. Bei invertierbarem M folgt korrekt

\[
\boxed{D_q u=-M^{-1}C}.
\]

Diese Identität wird im Theorieprüfer mit beiden tatsächlichen Matrixgrössen
als nichtkommutative Matrixgleichung kontrolliert. Es wird keine numerische
M-Inverse erzeugt.

## 3. Warum der Rang von C genügt

Für jede Richtung h∈R⁶ gilt

\[
(D_q u)h=-M^{-1}Ch.
\]

Weil M invertierbar ist,

\[
Ch=0\quad\Longleftrightarrow\quad(D_q u)h=0.
\]

Die beiden linearen Abbildungen haben denselben Kern im sechsdimensionalen
Argumentraum. Der Rangsatz liefert daher

\[
\boxed{\operatorname{rank}(D_q u)=\operatorname{rank}(C)}.
\]

Weder das Minuszeichen noch die linke Multiplikation mit der invertierbaren
Matrix ändern den Rang. Die im wissenschaftlichen Versuch ausgewählten
Zeilen eines C-Minors sind Gleichungszeilen. Sie sind nicht automatisch
diejenigen u-Komponenten, die eine lokale Umkehrkarte liefern würden:
M^(−1) mischt diese Zeilen.

Der Schluss gilt an den tatsächlichen stationären Lösungen, an denen M
regulär ist. Ein C-Minor kann auf einer gesamten rechteckigen Zustandsbox
nullfrei sein. Das bedeutet nicht, dass D_q u an jedem nichtstationären
Punkt dieser Box als Ableitung eines stationären Zweigs definiert wäre.
Die Box liefert eine uniforme Einschliessung für die darin liegenden
bereits zertifizierten stationären Lösungen.

Bei einer festen invertierbaren Änderung von Einheiten oder Koordinaten
bleibt dieser Rang erhalten. Beispielsweise ergibt eine feste positive
native Uhrskala eine linke und rechte invertierbare Diagonalskalierung
von D_q u. Eine numerische Skala und eine physische Interpretation werden
durch diese algebraische Invarianz nicht festgelegt.

## 4. Generischer Rang ist eine obere Schranke für die stationären Werte

Alle C-Einträge sind Polynome mit rationalen Koeffizienten. Sei r der Rang
über dem rationalen Funktionenkörper der vorhandenen Argumente. Dann
verschwinden sämtliche (r+1)×(r+1)-Minoren als Polynome identisch. Folglich
gilt an jeder reellen Argumentbelegung

\[
\operatorname{rank}C\le r.
\]

Für r=6 folgt diese obere Schranke bereits aus den sechs Spalten. Für
r<6 muss die exakte symbolische Rangrechnung die kleinere obere Schranke
wirklich begründen. Eine bloss ausgewählte r×r-Unterdeterminante zeigt
für sich nur eine generische untere Schranke.

Ein nicht identisch verschwindender r-Minor kann auf dem stationären
Lösungszweig trotzdem null sein. Daher liefert generischer Rang allein
keine stationäre Unabhängigkeit. Eine numerische Stichprobe, ein Mittelpunkt
oder ein nicht eingeschlossener angenäherter Nullpunkt ersetzt diese
fehlende Aussage nicht.

Die deterministische Bareiss-Rechnung arbeitet im Polynomring. Jede Division
durch den vorherigen Pivot muss dort restlos sein. Nachgewiesene exakte
Elimination über dem Funktionenkörper und ein direkt nachgerechneter
Originalminor trennen die beiden Aufgaben: generische obere Ranggrenze
und expliziter Zeuge für die mögliche untere Ranggrenze.

Die Zeilenfolge des ausgewählten Originalminors muss der protokollierten
Pivotfolge entsprechen. Eine nachträgliche Sortierung von Originalzeilen
kann das Determinantenvorzeichen ändern und wäre gesondert zu berücksichtigen.
Die vorab festgelegten Zeilen- und Spaltenfolgen bleiben für die
wissenschaftliche Auswertung unverändert.

## 5. Symbolische Hilfsnenner und der endgültige Polynomzeuge

Ein Bareiss-Hilfspivot muss als Polynom nicht identisch null sein. Für die
generische Rechnung wird damit im Funktionenkörper gearbeitet. Ein solcher
Pivot kann an besonderen reellen Punkten verschwinden, ohne dass daraus
ein Widerspruch zur generischen Algebra folgt.

Wenn der endgültige Zeuge als vollständiges Polynom vorliegt und direkt
mit dem Originalminor verglichen wurde, wird er ohne variable Nenner
ausgewertet. Die eliminierten Hilfsnenner benötigen dann keine zusätzlichen
Nullfreiheitstests auf den Zustandsboxen. Die globale obere Ranggrenze folgt
aus polynomialen Identitäten und bleibt auch an Nullstellen solcher
Hilfspivots gültig.

Anders wäre eine tatsächlich beibehaltene rationale Funktion oder ein
nachträglich zur Interpretation dividierter variabler Faktor zu behandeln.
Dessen Nenner müsste im verwendeten Bereich gesondert nullfrei sein. Der
festgelegte Versuch vermeidet diese zusätzliche Annahme durch seinen direkt
nachgerechneten expandierten Polynomzeugen.

## 6. Stationärer Nachweis mit den eingefrorenen Boxen

Der eine Zeuge je Ordnung wird vor jeder neuen Intervallbewertung festgelegt
und gehasht. Seine Bewertung verwendet ausschliesslich die 32 bereits
archivierten `final_state`-Boxen, ihre ursprünglichen gehaltenen Argumente
und die protokollierte Zuordnung zum jeweiligen Terminalplatz.
Die Quellhashes und Fallzuordnungen sind Eingangsgates.

Der vollständig expandierte Zeuge wird als kanonische Monomsumme mit
exakter rationaler Intervallarithmetik ausgewertet. Bei einer geraden
Potenz eines nullhaltigen Intervalls ist die untere Grenze null. Alle
anderen Endpunkte und Produkte bleiben einschliessend. Die gemeinsame
Abhängigkeit verschiedener Einträge von denselben Zustandsvariablen darf
konservativ vergessen, aber nicht durch unbegründete Punktersetzungen
entfernt werden.

Eine Faktorisierung nach Sichtung breiter Grenzen, neue Teilboxen, weitere
Kontraktionen oder ein anderer Minor wären andere Versuche. Der aktuelle
Vertrag schliesst diese Anpassungen aus.

Ist das vorab feste Zeugenintervall nullfrei, so ist der Minor an jeder
darin eingeschlossenen stationären Lösung ungleich null. Mit der globalen
oberen Schranke folgt dort exakt Rang r von C und damit von D_q u.
Ein nullhaltiges Intervall bleibt **OPEN**. Es beweist weder einen Rangabfall
noch einen physikalischen Singularitätspunkt.

## 7. Bedeutung eines zertifizierten vollen Spaltenrangs

Falls r=6 an einem Ausgangszustand stationär zertifiziert ist, gilt für
jede nichtverschwindende infinitesimale Änderung der sechs Argumente

\[
h\ne0\quad\Longrightarrow\quad(D_q u)h\ne0.
\]

In den gewählten Koordinaten gibt es dort keine nichttriviale Kombination
der sechs Änderungen, die alle u-Komponenten in erster Ordnung unverändert
lässt. Der vorhandene implizite Zweig und die stetigen Ableitungen liefern
eine hinreichend kleine formale Umgebung, in der der Rang sechs bleibt.
Die Abbildung q→u ist dort eine lokale Immersion und nach weiterer lokaler
Einschränkung injektiv. Eine passende Auswahl von sechs u-Komponenten
existiert hierfür mathematisch; sie wird in diesem Versuch nicht neu
ausgewählt oder numerisch bestimmt.

Damit wären bei festem frühen Paket a lokal verschiedene vollständige
stationäre Lösungen durch unterschiedliche q möglich. Das wäre eine
präzise mathematische Restabhängigkeit im untersuchten Randvertrag.
Es wäre kein Nachweis, dass eine physikalische Anfangswerttheorie
grundsätzlich unmöglich ist: Eine solche Theorie könnte zusätzliche,
hier noch nicht hergeleitete Regeln zur Auswahl von q enthalten.

Der Rang betrifft die gewählten u-Koordinaten. Er ist keine Zählung von
physikalischen oder bereits eichreduzierten Freiheitsgraden und kein Beweis
unabhängiger gemessener Observablen. Insbesondere ist eine stationäre
Abhängigkeit von späten Vorgaben kein retardierter Signaltransfer und
kein Nachweis rückwärts gerichteter physikalischer Wirkung.

## 8. Ein kleinerer Rang und seine korrekte Reichweite

Falls eine stationäre untere Schranke r<6 den globalen generischen Rang r
erreicht, ist der Rang in einer genügend kleinen formalen Umgebung
konstant. Der Satz vom konstanten Rang liefert lokale Niveaufasern der
Abbildung q→u mit Dimension 6−r.

Dieser Schluss benötigt sowohl die gesicherte obere Schranke als auch
einen örtlich nichtverschwindenden r-Minor. Ein isolierter Rangbefund
ohne diese Voraussetzungen würde zunächst nur infinitesimale Nullrichtungen
geben. Auch mit konstantem Rang wird kein bestimmtes ursprüngliches
q-Argument ohne Weiteres redundant; eine Faser muss keine gerade Linie
in den ursprünglichen sechs Koordinaten sein. Quantitative Faserdomänen,
ein physischer Eichquotient und Auswirkungen auf andere Randobservablen
würden einen gesonderten Auftrag benötigen.

## 9. Eigenständige Prüfbilanz

Der beigefügte Theorieprüfer erzeugt keine neuen Rangzeugen und bewertet
keine Zustandsintervalle. Er prüft:

| Gegenstand | Umfang |
| --- | ---: |
| Direkte G_q-Ableitungen gegen die alten G_c-Spalten | 396 |
| Abstrakte implizite und Kernidentitäten | 6 |
| Tatsächliche Variablenpartitionen | N25 und N26 |
| Exakte pbar-Unabhängigkeit | beide vollständigen C-Blöcke |
| Neue Rangwahlen | 0 |
| Zustandsintervallbewertungen | 0 |
| Numerische Vollinversen | 0 |

Seine Eingaben sind der neue eingefrorene Plan und die gepinnten
**ursprünglichen** gemischten Polynome. Neue Hauptresultate und neue
wissenschaftliche Implementierungen werden nicht als Berechnungsgrundlage
verwendet. Die Rekonstruktion ist ein getrennter interner symbolischer
Prüfweg, keine externe Replikation oder Beweisassistentenverifikation.

Nach Einordnung in `audit_theorie/` lautet der lesende Aufruf

```sh
python3 -B audit_theorie/theorie_pruefen.py --check
```

Die zugehörigen Register sind `Theorieregister.json` und `Quellen.json`.
Ein Schreibmodus ist nach Vorhandensein des Studienmanifests `SHA256SUMS`
vor dem Rechnen und nochmals vor jedem Dateischreiben gesperrt.

Die tatsächliche Rang- und Intervallbilanz des Hauptversuchs wird in
Abschnitt 11 gesondert eingeordnet. Die vorstehenden Wenn-dann-Aussagen
nehmen keinen erfolgreichen Intervalltest vorweg. Das Theorieprogramm
verwendet auch nach dieser redaktionellen Ergebniseinordnung keine neuen
Hauptresultate als Berechnungsgrundlage.

## 10. Unveränderte physikalische Grenzen

Einelementige archivierte Parameterdomänen bleiben unverändert. Der
implizite Funktionensatz liefert keine numerisch zertifizierte Grösse
eines neuen physikalischen Präparationsfensters. Zwischen den diskreten
Gewichten wird kein neuer stationärer Zweig konstruiert. Eine gemeinsame
N25-/N26-Kovektorbildmenge wird nicht nachgewiesen.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung NOT_PROVED.**

## 11. Einordnung des tatsächlich versiegelten Hauptbefunds

Die folgenden Angaben wurden aus den versiegelten Ergebnisdateien gelesen.
Sie sind von den eigenen Quellableitungen aus Abschnitt 9 getrennt:

| Gegenstand | N25 | N26 |
| --- | ---: | ---: |
| Form der partiellen Matrix C | 32×6 | 34×6 |
| Generischer Rang über dem rationalen Funktionenkörper | 6 | 6 |
| Festgelegte 6×6-Polynomzeugen | 1 | 1 |
| Monome im expandierten Zeugen | 32 | 32 |
| Gesamtgrad des Zeugen | 6 | 6 |
| Ausgeführte Bewertungen auf unveränderten Archivboxen | 16 | 16 |
| Nullfreie Zeugenintervalle | 0 | 0 |
| Null enthaltende Zeugenintervalle, Status OPEN | 16 | 16 |

Die ausgewählten ursprünglichen Gleichungszeilen lauten bei beiden
Ordnungen in genau dieser Pivotfolge:
`flow_y6, flow_y11, flow_y12, flow_y14, flow_y4, flow_y5`.
Die sechs Spalten behalten die festgelegte q-Reihenfolge.

Die gelesenen Belege sind:

- `Abhaengigkeitsregister.json`, SHA-256
  `6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938`;
- `Zeugenversiegelung.json`, SHA-256
  `7f3bbb666268460d26f96f420d43003d970d4c4c4e85486712439b534e6f497d`;
- `Zeugen_Intervallregister.json`, SHA-256
  `0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952`;
- `Erstversiegelung_Intervalle.json`, SHA-256
  `03b557687e6457bceeeb615905975273521e3d1b0d2691e6a8bf564f265233a2`.

Der Status `execution_status: PASS` bezeichnet die ordnungsgemässe
Reproduktion des festgelegten Verfahrens und seiner Register. Er macht
aus den 32 fachlichen OPEN-Ergebnissen keine erfolgreichen
stationären Rangzertifikate. Eine spätere unabhängige Intervallreproduktion
kann die Ausführung und die exakten Grenzen bestätigen; sie ändert die
logische Aussage eines nullhaltigen Intervalls nicht.

Die Zahl null ist in jedem der berechneten einschliessenden Intervalle
enthalten. Das allein besagt nicht, ob der betreffende Minor an der
tatsächlichen stationären Lösung null oder ungleich null ist.
Die Unentschiedenheit kann durch konservative Intervallüberabschätzung,
durch wirkliche Nullstellen des Zeugen oder durch beide Umstände bedingt
sein. Keine dieser Ursachen ist mit dem vorliegenden Ergebnis entschieden.
Insbesondere wird weder eine rein numerische Auslöschung noch ein
strukturelles stationäres Verschwinden behauptet.

Selbst wenn ein künftiger gesonderter Beweis diesen einen 6×6-Minor als
stationär null identifizierte, wäre damit der Rang der gesamten Matrix
C noch nicht kleiner als sechs bewiesen. Ein anderer 6×6-Minor könnte
ungleich null sein. Der aktuelle Vertrag prüft keine solche Alternative.
Der Eintrag `certified_rank_lower_bound: 0` ist deshalb lediglich die
triviale untere Schranke dieses fehlgeschlagenen Zeugenversuchs, keine
Feststellung des tatsächlichen Rangs null.

Die Regularität von M und die 32 bereits etablierten lokalen gemischten
Karten werden durch diesen offenen C-Rangtest nicht widerrufen. Die
Identität D_q u=−M^(−1)C bleibt an ihren stationären Ausgangszuständen
gültig. Offen bleibt, ob die sechs weiter vorgegebenen Argumente dort
sechs unabhängige Richtungen in u erzeugen. Es wurden keine dieser
Argumente entfernt und keine zusätzlichen Randgleichungen eingeführt.

## 12. Enger Anschluss: dieselben Zeugen in kanonischer Faktordarstellung

**Empfehlung, nicht ausgeführt; Status `NEXT_CONTRACT_NOT_RUN`.**

Der nächste begrenzte Auftrag sollte ausschliesslich klären, welche
zusätzliche Einschliessung eine eindeutig festgelegte exakte
Faktordarstellung der beiden vorhandenen Zeugen auf denselben 32 Boxen
liefert. Die heutige Bilanz von 32 OPEN-Fällen bleibt dabei unverändert
archiviert. Der Anschluss ist ein neuer, offen deklarierter Test einer
algebraisch identischen Darstellung, keine nachträgliche Änderung des
jetzigen Versuchs.

Vor der neuen Intervallphase sollte der Folgeplan Folgendes festlegen:

1. Die beiden Zeugen werden ausschliesslich anhand ihrer bereits
   versiegelten vollständigen rationalen Termlisten und Hashes ausgewählt.
   Zeilen, Spalten, Vorzeichen und Variablenbedeutungen bleiben gleich.
   Es wird kein Faktor abgestrichen und kein neuer Minor gesucht.
2. Pro Zeuge erfolgt eine exakte vollständige Faktorisierung über Q in
   einem vorab geordneten Polynomring. Eine eindeutige Normalform sind
   primitive ganzzahlige irreduzible Faktoren mit positivem führendem
   Koeffizienten in der festgelegten Monomordnung, positiven ganzzahligen
   Vielfachheiten und einer einzigen von null verschiedenen rationalen
   Gesamtkonstanten. Die Faktoren werden nach ihren kanonischen
   expandierten Koeffizientenlisten sortiert. Werkzeugversion,
   Variablenordnung, Zeit- und Grössenbudget werden vorher fixiert.
3. Das vollständige Produkt muss bei exakter Expansion mit jedem
   Koeffizienten des ursprünglichen Zeugen übereinstimmen. Dafür ist keine
   stationäre Einsetzung nötig. Produktidentität und kanonische Darstellung
   werden getrennt geprüft und zusammen mit Code und Eingaben gehasht,
   bevor neue Faktorintervalle angesehen werden. Die Irreduzibilität dient
   der eindeutigen Darstellungsregel; für die Gültigkeit der anschliessenden
   Einschliessung ist die exakt geprüfte Produktidentität entscheidend.
4. Jeder Faktor wird einmal je zugehöriger Box als kanonische expandierte
   Monomsumme mit denselben exakten rationalen Intervalloperationen
   bewertet. Vielfachheiten werden durch die bereits festgelegte exakte
   Intervallpotenz berücksichtigt. Das Produkt einschliesslich rationaler
   Gesamtkonstante liefert genau ein neues Zeugenintervall pro Fall.
   Die Reihenfolge sämtlicher Summen, Potenzen und Produkte bleibt fixiert.
5. Die ursprünglichen `final_state`-Boxen, terminalen Zuordnungen,
   gehaltenen Punktargumente und Zustandsprüfsummen werden unverändert
   wiederverwendet. Neue Wurzeln, neue Parameterpunkte, zusätzliche
   Kontraktionen, Teilboxen, andere Einsetzungen, neue Antwortblöcke und
   alternative Minoren bleiben ausgeschlossen. Eine gezielte weitere
   Umformung nach Sichtung einzelner Faktorintervalle ist ebenfalls
   ausgeschlossen.

Als endliches Budget sind zwei symbolische Faktorisierungen, je höchstens
240 Sekunden und 200000 Monome in einem Zwischenpolynom, sowie genau
32 anschliessende Zeugenbewertungen ausreichend präzise. Die Zahl der
Faktorbewertungen wird durch die vorab versiegelten beiden Faktorisierungen
bestimmt. Ein Ressourcenabbruch oder eine nicht reproduzierte Produktidentität
bleibt offen; es folgt kein Ersatzalgorithmus im selben Auftrag.

Die Entscheidung muss Zeugen- und Matrixaussage unterscheiden:

| Befund der Faktordarstellung | Zulässige Aussage |
| --- | --- |
| Produktintervall ist nullfrei | Derselbe 6×6-Minor ist auf der ganzen unveränderten Box ungleich null; bei der übernommenen M-Regularität gilt stationär Rang(D_q u)=6. |
| Das Produktintervall ist exakt [0,0] | Dieser festgelegte Minor ist auf der gesamten Box null. Der Gesamtrang von C bleibt durch diesen Test offen. |
| Sonstiges Intervall enthält null | Der Zeuge bleibt OPEN; weder Überabschätzung noch tatsächliche Nullstelle ist damit entschieden. |
| Symbolische Darstellung, Quelle oder Integrität nicht gesichert | NOT_CERTIFIED beziehungsweise deklarierter Ressourcenabbruch; keine Ersatzdaten. |

Eine andere Darstellung eines Polynoms kann bei Intervallarithmetik andere
Grenzen liefern, obwohl die reellen Funktionswerte exakt gleich sind.
Daraus folgt keine Zusage, dass die Faktordarstellung engere oder nullfreie
Intervalle liefern wird. Erst ihre regelgemässe Ausführung kann dies klären.

Eine zusätzliche Prüfung von Q_q=0 oder die Wahl neuer Randbedingungen
gehört nicht in diesen Anschluss. Solche Gleichungen wären ein neuer
mathematischer Randvertrag und müssten von der hier untersuchten
Abhängigkeit der bereits vorhandenen Karten getrennt begründet werden.
