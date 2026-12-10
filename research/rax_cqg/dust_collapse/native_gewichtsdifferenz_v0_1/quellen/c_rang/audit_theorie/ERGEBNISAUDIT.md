# Ergebnisaudit: vollständiger C-Rang unter y4=y5

**Status: PASS_STORED_RESULT_AUDIT. Fachlicher Befund: beide eingeschränkten
Polynommatrizen haben generischen Rang sechs; alle 32 stationären Ränge bleiben OPEN.**

Stand: 9. Dezember 2026, Europe/Zurich. Getrennter interner Leseaudit der
vorhandenen wissenschaftlichen Register, Quellenbindungen, Siegel und
beobachteten Erstprozesse. Dieser Audit führt keine neue Matrixeinschränkung,
Elimination, Minorwahl, Polynomexpansion oder wissenschaftliche
Intervallbewertung aus. Vorhandene rationale Endpunkte werden ausschliesslich
auf ihre gespeicherten Schlussbedingungen geprüft.

## 1. Was der Versuch jetzt tatsächlich entscheidet

Die vollständige ursprüngliche Matrix C=∂G/∂q wurde erst nach ihrer
ursprünglichen Ableitung mit der bereits bewiesenen Relation y4=y5
eingeschränkt. Für diese Polynommatrix Ĉ ergibt der feste Lauf:

| Gegenstand | N25 | N26 |
| --- | ---: | ---: |
| Vollständige Matrixform | 32×6 | 34×6 |
| Rang über dem rationalen Funktionenkörper | 6 | 6 |
| Monome im festen expandierten Zeugen | 48 | 48 |
| Vollständig gespeicherte Eliminationsidentitäten | 445 | 475 |
| Koeffizientenzellen in eindeutigen Tabellenpolynomen | 14083 | 13552 |
| Zellen im vollständigen Restnullblock | 156 | 168 |
| Nullfreie stationäre Zeugenintervalle | 0 | 0 |
| Offene stationäre Ränge | 16 | 16 |

Die alten und neuen generischen Aussagen betreffen unterschiedliche
Polynommatrizen. Der neue nichtnull 6×6-Zeuge zeigt: **y4=y5 allein erzwingt
im untersuchten Polynommodell keinen globalen C-Rangabfall.** Diese eine
Relation reicht also nicht aus, um alle 6×6-Minoren identisch verschwinden
zu lassen. Die obere Schranke sechs ist zugleich bereits durch die sechs
Spalten gegeben und daher keine verbesserte stationäre obere Schranke.

Die neue feste Zeilenfolge ist bei beiden Ordnungen
`flow_y6, flow_y11, flow_y12, flow_y14, flow_y4, flow_y13`.
Die Spaltenfolge bleibt `(w7,w8,w9,w10,tau,W)`.
Die Auswahl stammt aus dem vorab gebundenen Eliminationsalgorithmus und
wurde nicht nach Sichtung der Intervalle verändert. Im älteren Zeugen stand
an letzter Stelle `flow_y5`; dessen stationäres Verschwinden bleibt ein
separater, unverändert geerbter Befund.

Der neue generisch nichtnull Zeuge beweist **keinen Rang sechs an einer der
32 stationären Lösungen**. Alle 32 gespeicherten Intervalle enthalten null
im Inneren. Sie entscheiden nicht, ob der tatsächliche Zeugenwert dort null
oder ungleich null ist. Möglich bleiben weitere stationäre Relationen,
konservative Intervallüberabschätzung oder beide Ursachen. Der Versuch
unterscheidet diese Möglichkeiten nicht.

## 2. Richtige stationäre Schlussfelder

Sämtliche 32 Fälle tragen
`UPPER_BOUND_ONLY_EXACT_RANK_OPEN`. Die Felder für exakten C-Rang,
exakten Rang von D_q u und eine daraus abgeleitete infinitesimale
Kerndimension sind jeweils null. Es wird weder Rangabfall noch Rang sechs
an den tatsächlichen Lösungen zertifiziert.

Die geerbte Existenz, M-Regularität und Gleichheit y4=y5 sind in jedem Fall
an denselben ursprünglichen `source_final_state_sha256` und dieselben
Variablenintervalle gebunden. Unter diesen Voraussetzungen bleibt
`D_q u=−M⁻¹C` gültig. Eine neue inverse Matrix wurde nicht berechnet.
Der offene C-Rang widerruft diese geerbte lokale Regularität nicht.

Eine Gleichheit w4=w5 wurde in diesem Versuch weder angenommen noch
geprüft. Der generische Rang ist keine Zählung physikalischer oder
bereits eichreduzierter Freiheitsgrade. P3 bleibt HOLD, acht Pilotradien
und 60 Checkpoints bleiben NOT_RUN. Physikalischer Randimpuls,
Materietransfer und retardierte Dynamik bleiben NOT_DERIVED; eine
vollständige gemeinsame physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben NOT_PROVED.

## 3. Vollständiger gespeicherter Abgleich

Der Leseaudit bestätigt die exakte Gleichheit beider vollständiger
symbolischer Familienpayloads und beider vollständiger Intervallpayloads.
Alle gespeicherten Polynomtabellen stimmen mit ihren SHA-256-Schlüsseln
überein. Die bestehenden Vergleichsregister dokumentieren:

- 396 ursprüngliche und 396 eingeschränkte C-Zellen;
- 920 Eliminationsidentitäten;
- 27635 Koeffizientenzellen in den eindeutigen gespeicherten Polynomen;
- 32 Zeugenintervallbewertungen je Implementierung;
- 1536 Monomdatensätze und 9216 Potenzschritte;
- 32288 Intervallfeld-Vorkommen beziehungsweise 64576 Endpunkt-Vorkommen;
- null symbolische und null Intervallabweichungen.

Die genannten Koeffizientenzellen zählen eindeutige Tabellenpolynome, keine
angenommene Zahl aller Referenzvorkommen. Beide Implementierungen melden
maximal 1389 Monome in einem expliziten Polynom-Dictionary. Die festgelegte
Grenze betrug 200000; der gesamte Prozessspeicher wird damit nicht begrenzt.

## 4. Quellen, Siegel und tatsächlich beobachtete Prozesse

Das vor der ersten Rechnung erstellte Plansiegel bindet 461 Dateien und hat
SHA-256 `35ff8ee9f933f590a5fea149afbfd5c84655e0728d1f2f26d39ccaaea24b2643`.
Alle 14 neuen Pythondateien stimmen weiterhin mit den Hashes des
Vorab-Codeaudits überein. Alle vier Phasensiegel wurden gegen ihre aktuell
vorhandenen gebundenen Dateien gelesen und bestätigt; kein gebundener
Dateiinhalt wurde verändert.

Die sechs tatsächlich beobachteten ersten Prozesse sind vollständig belegt:

| Prozess | Status | Beobachtete Sekunden |
| --- | --- | ---: |
| Hauptsymbolik, beide Ordnungen | PASS | 1.858169 |
| Unabhängige Symbolik, beide Ordnungen | PASS | 2.052302 |
| Vollständiger Symbolvergleich | PASS | 0.892272 |
| Haupt-Intervallphase, 32 Fälle | PASS | 0.744326 |
| Unabhängige Intervallphase, 32 Fälle | PASS | 0.706912 |
| Vollvergleich und stationäre Schlussregeln | PASS | 0.641121 |

Jeder Prozess besitzt Exitcode null, kein Timeout, leeres Stderr, einen
passenden exklusiven Startbeleg und einen zum tatsächlichen Register
passenden Ausgabehash. Die gebundenen Dateien sind vor und nach jedem
Prozess byte- und metadatengleich. Die tatsächliche Mitgliedschaft der
428 übernommenen Quellen und sämtlicher Pythondateien ist ebenfalls
unverändert. Die gespeicherte zeitliche Reihenfolge von Erstläufen,
Erstversiegelungen, Vergleichen und Intervallfreigabe ist konsistent.
Interne Zeitstempel sind keine externe Präregistrierung.

**Die beiden abschliessenden Replays des endgültigen neuen Pakets sind
nicht Gegenstand dieses vor dem Paketabschluss erstellten Ergebnisaudits.**
Deren tatsächliche Durchführung wird anschliessend separat beobachtet.
Dieser Audit ersetzt diese späteren Ausführungsbelege nicht.

## 5. Bewertung des festgelegten nächsten Vertrags

Der neue [Anschlussvertrag](../Anschlussvertrag.md), SHA-256
`6dce3b5ad00608d735e934bad04f9936c376be6ae83d83295bd8db600f74ff1e`,
ist logisch konsistent; alle zwölf Quellenpins stimmen. Er ist weiterhin
**NEXT_CONTRACT_NOT_RUN**. Die vollständigen ursprünglichen G-Labels und
Zeilenpositionen `flow_y4`/`flow_y5` sind vorhanden: bei N25 die nullbasierten
Zeilen 12/13, bei N26 die Zeilen 13/14. Damit ist der nächste Gegenstand
konkret und quellengebunden.

Die vorgeschlagene Reihenfolge ist sachlich passend:

1. Die feste Differenz der beiden ursprünglichen G-Flusszeilen bilden.
2. Erst danach die bereits bewiesene Relation y4=y5 anwenden.
3. Das entstehende T eindeutig als Polynom in w4 durch das monische
   lineare Polynom w4−w5 teilen: T=B(w4−w5)+E, E frei von w4.
4. Die vollständige Identität, den festen Rest und die vorgegebenen
   Vergleiche B=K beziehungsweise B=−K unabhängig prüfen und vor
   Intervallen versiegeln.
5. Genau die festgelegten 64 B/E-Bewertungen je Implementierung auf
   denselben ursprünglichen Boxen durchführen; kein weiterer C-Ranglauf.

Diese Frage verwendet eine konkrete zusätzliche Stationaritätsbedingung.
Ein weiterer generisch nichtnull Minor würde für sich erneut keine
stationäre untere Schranke garantieren. Der Flussvertrag untersucht daher
eine logisch begründete verbleibende Gleichungsinformation. Er verspricht
weder Gewichtsgleichheit noch einen späteren stationären Rangabfall.

Die monische Division ist eindeutig und benötigt keine variable punktweise
Inversion. An derselben stationären Lösung gilt T=0. Daher folgt aus E=0
und nullfreiem B die Gleichheit w4=w5. Aus nullfreiem E folgt hingegen
w4−w5≠0, sofern kein Quellen-/Existenzwiderspruch vorliegt; hierfür wird
nicht durch B dividiert. Ein exakt verschwindendes B-Intervall bei
nullfreiem E wäre gerade ein solcher Widerspruch und hat im Vertrag
Vorrang als NOT_CERTIFIED. Nullhaltige Intervalle ohne entsprechende
exakte Schlussbedingung bleiben UNDECIDED.

Ob E identisch null ist oder ob B gleich ±K ist, wurde in diesem Audit
nicht berechnet oder behauptet. Der spätere Test darf diese Möglichkeiten
nicht als Eingabe voraussetzen. Ebenso wenig darf er Gewichtsintervalle
schneiden, neue Punkte suchen oder vorab die C-Matrix um w4=w5 reduzieren.

## 6. Gesamteinordnung

Der jetzige Versuch schliesst eine konkrete algebraische Möglichkeit aus:
Die alleinige Relation y4=y5 verursacht keinen globalen Rangabfall der
vollständigen ursprünglichen C-Matrix. Die tatsächlichen stationären Ränge
bleiben unverändert offen. Die vorhandenen Ausführungs- und Vergleichsbelege
tragen genau diese begrenzte Aussage. Für eine stärkere Aussage fehlt
weiterhin entweder ein gültiger stationärer Unterrangzeuge oder ein
vollständiger Oberrangnachweis unter weiteren zuvor bewiesenen Relationen.

Die Studie und dieser Audit sind interne exakte Prüfungen, keine externe
Replikation oder Beweisassistentenverifikation. Es wurden keine neuen
physikalischen Resultate oder erfolgreichen P3-Läufe abgeleitet.
