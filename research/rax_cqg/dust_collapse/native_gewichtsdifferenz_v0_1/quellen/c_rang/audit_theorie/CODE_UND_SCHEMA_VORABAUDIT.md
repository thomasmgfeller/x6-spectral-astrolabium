# Vorab-Codeaudit: ursprünglicher C-Rang unter y4=y5

**Status: PASS_PREEXECUTION_STATIC_AUDIT; GO zur Planversiegelung und anschliessenden vertragsgemässen Erstberechnung.**

Alle vier neuen wissenschaftlichen Erstregister fehlen zum Auditabschluss.
Die wissenschaftlichen Prozesse sind durch diesen Audit nicht ausgeführt.
Diese Freigabe ist kein vorweggenommener Rang- oder Ausführungserfolg.

Dieser getrennte interne Audit liest Code und vorhandene Quelldaten. Er
importiert die Rechenprogramme nicht, bildet keine neue Polynommatrix,
führt keine Elimination aus, wählt keinen Zeugen und bewertet keine
wissenschaftlichen Intervalle. Die unten genannten Kontrollen wurden von
den jeweiligen Implementierenden ausgeführt; der Theorieauditor hat ihren
Code statisch geprüft.

## Mathematischer Kern

Die Hauptimplementierung verwendet `polynome_haupt.py` und `hauptrechnung.py`.
Die getrennte Implementierung verwendet ausschliesslich ihre eigenen Module
`polynome_eigen.py`, `elimination_eigen.py`, `intervalle_eigen.py` und
`unabhaengig_pruefen.py`. Beide greifen auf dieselben gepinnten Originaldaten
zu, aber nicht auf Rechenfunktionen oder wissenschaftliche Ergebnisse der
jeweils anderen Implementierung.

Beide Implementierungen erhalten die vollständigen 46/48-dimensionalen
Exponentenvektoren. Der y4-Exponent wird zu y5 addiert und bei y4 null
gesetzt; entstehende Koeffizientenkollisionen werden exakt rational
zusammengeführt, Nullkoeffizienten entfernt. Es wird ausschliesslich das
bereits vor Stationarität abgeleitete ursprüngliche C eingelesen.

Die Elimination verwendet die sechs Originalspalten in ihrer Reihenfolge
und die erste aktuelle aktive Zeile mit nichtnull Polynom. Die Hauptrechnung
hält die ganze Stufe in `current` fest und schreibt `next_matrix`; die
Gegenrechnung hält unveränderliche Polynome in einer gesonderten Zeilenkopie
fest. Daher beeinflusst kein früher berechneter Quotient einen späteren
Zähler derselben Stufe. Die langschriftliche Polynomdivision verwendet
lexikographisch grösste Exponentenvektoren und exakte Fraction-Koeffizienten.
Jeder Rest und jede Identität d·Quotient=Zähler werden überprüft.

Zeilenpositionen und Originalzeilen werden getrennt weitergeführt. Der
Originalminor übernimmt die Auswahlfolge unverändert. Leibniz-Vorzeichen
in der Hauptrechnung und Laplace-Vorzeichen in der Gegenrechnung stimmen
mit dieser Orientierung überein. Der leere Minor wird als Eins behandelt.
Der komplette untere Restblock umfasst alle sechs Spalten, einschliesslich
früher übersprungener Spalten.

Die Intervallkerne bilden exakte rationale Potenzhüllen und alle vier
Endpunktprodukte. Gerade Potenzen nullhaltiger Intervalle erhalten null als
untere Grenze. Bewertet wird nur der vorher feste expandierte Zeuge, auf
den unveränderten ursprünglichen Variablenintervallen und in fester
Variablen-/Monomfolge. Eine zusätzliche Auswertung von C-Zellen, Pivots
oder früheren Faktoren ist im Code nicht vorhanden.

## Serialisierung und vollständiger Vergleich

`Serialisierung.md` definiert SHA-256-Schlüssel für vollständige kanonische
Polynomtermlisten. Die Referenzierung ist eine verlustfreie Speicherung,
keine Approximation. `integration_pruefen.py` prüft die exakte Menge aller
referenzierten Schlüssel, die Hashes, kanonische rationale Koeffizienten,
vollständige nichtnegative ganzzahlige Exponenten und strenge Termreihenfolge.
Unreferenzierte und fehlende Tabellenpolynome werden abgelehnt.

Beide vollständigen Familienpayloads müssen exakt übereinstimmen. Der
Vergleicher prüft darüber hinaus jede Stufe: Kandidatenliste, erste
nichtnull Zeile, Zeilenfolge, Quellreferenzen jedes Updates, Divisor,
Zähler-/Identitätsreferenz, Nullrest, alle Zwischenmatrizen, Pivotfolge,
vollständige Endmatrix und Restnullblock. `selected_position` bezeichnet
ausdrücklich die absolute aktuelle Matrixzeile, keinen relativen Index
innerhalb der Kandidatenliste.

Der Vergleicher führt keine dritte Polynomrechnung durch. Die algebraischen
Zähler-/Divisions-/Determinantenidentitäten werden von den beiden
eigenständigen Rechenprogrammen erzeugt und geprüft; der Vergleicher prüft
ihre vollständige Übereinstimmung und die Struktur des Zertifikats.

Entsprechend werden die vollständigen Intervallpayloads miteinander und
mit den gepinnten Quellboxen verglichen. Das umfasst sämtliche Monom- und
Potenzschritte, Koeffizientenintervalle, Produktintervalle und laufenden
Summen. Geprüft werden auch Quellzustands- und Variablenintervallhashes.

## Schlussregeln

Die Integration trennt alten freien generischen Rang sechs, neuen
eingeschränkten Bruchkörperrang und tatsächlichen stationären Rang.
Ein nullfreies Zeugenintervall ergibt den exakten Rang r. Ein nullhaltiges
Intervall, ausdrücklich auch [0,0] bei r>0, ergibt nur die obere Schranke
r und den Status `UPPER_BOUND_ONLY_EXACT_RANK_OPEN`. Für r=0 ist der
vollständige Nullmatrixnachweis zusammen mit dem Einszeugen erforderlich.

Die Übertragung auf D_q u bindet die bereits zertifizierte M-Regularität
und Existenz an genau dieselben ursprünglichen Zustände. Die Kerndimension
6−r wird nur bei exakt zertifiziertem Rang ausgegeben und ausdrücklich als
infinitesimal bezeichnet. Es werden keine einzelnen q-Argumente entfernt,
keine physikalischen Freiheitsgrade gezählt und keine gemeinsame
N25-/N26-Bildmenge behauptet. P3 und die bestehenden physikalischen Grenzen
bleiben unverändert.

## Vor der ersten wissenschaftlichen Ausführung behobene Punkte

- Die Bedeutung von `selected_position` wurde im Schema präzisiert.
- Die Familienzeitgrenze umfasst den gesamten mathematischen Payload; beide
  Implementierungen besitzen einen abschliessenden Zeitcheck und SIGALRM.
- Wissenschaftliche Schreibaufrufe verlangen feste Ausgabepfade und lehnen
  existierende Erstregister beziehungsweise das finale Studienmanifest
  bereits vor der Rechnung ab. Das Dateischreiben erfolgt exklusiv.
- Zustands- und Boxhashes werden in beiden Quelladaptern nachgerechnet;
  die unabhängige Intervallphase verlangt einen Vergleich mit null Differenzen.
- Optimiertes Python mit deaktivierten Assertions wird abgelehnt.
- Die Integration prüft ausdrücklich den erfolgreichen Quellenaudit,
  428 gebundene Quellen und je 32 geerbte Existenz-, M- und Gleichheitsbelege.
- Ein während dieser Vorabprüfung gefundener Schemafehler (`len` auf der
  ganzzahligen Quellanzahl 428) wurde vor jeder neuen wissenschaftlichen
  Rechnung korrigiert.
- Laufzeitwerte stehen in beobachteten Prozessbelegen; die Replay-Stdouts
  sind paketrelativ und enthalten keine wechselnden Timingzeilen.

Diese Änderungen betreffen die Umsetzung und Integritätsbindung des bereits
festgelegten Vertrags. Es wurde kein Pivot, Minor, Parameter, Zustand oder
Intervall anhand wissenschaftlicher Ergebnisse verändert.

## Ausführungsprotokoll, Siegelgraph und Replays

Die exklusive Startmarke wird vor dem jeweiligen subprocess angelegt; bereits
vorhandene Marken oder Ergebnisdateien sperren einen stillen Erstlauf-Neustart.
Wissenschaftliche Modi verlangen das Plansiegel. Der Beobachter prüft die
gebundenen Dateien vor und nach dem Prozess einschliesslich Bytes, mtime und
Modus sowie die tatsächlich vorhandenen Quellen- und Pythoncode-Mitgliedschaften.
Stdout, Stderr, Exitcode und tatsächliche Gesamtlaufzeit werden erhalten.

Jede spätere Siegelphase validiert die vorausgesetzten früheren Siegel gegen
deren Dateien. Damit kann ein früherer Siegelbruch nicht durch Neuhashing im
Folgesiegel verdeckt werden. Beide symbolischen Erstregister und Prozesse
werden vor dem Vergleich gebunden; der komplette Vergleich und feste Zeuge
werden vor Intervallen gebunden; beide Intervall-Erstregister vor der Integration.

Der vollständige Replay kontrolliert alle finalen Dateien und die vier
Phasensiegel, führt genau zwölf benannte Prüfphasen einschliesslich des
vollständigen geerbten Dichtepakets aus und verwendet ausschliesslich lesende
Check-Modi. Er vergleicht das ganze Dateiinventar mit Bytes und Metadaten
vor/nach. Der äussere Beobachter schreibt ausschliesslich ausserhalb des
geprüften Pakets, reserviert jeden tatsächlichen Replay exklusiv und verlangt
Exitcode null, leeres Stderr, zwölf bestandene Phasen und unverändertes Inventar.

Der Paketbauer erzeugt das vollständige Manifest exklusiv, danach das ZIP mit
fester Mitgliederfolge, festen Archivzeiten und erhaltenen Quelldaten. Er
prüft eindeutige ZIP-Mitglieder, CRC und alle entpackten Bytes gegen die
Originaldateien. Die Mode-/mtime-Aussage der Replays gilt jeweils innerhalb
des Originals beziehungsweise der frischen ZIP-Extraktion; identische
Dateisystemzeitstempel zwischen beiden Verzeichnissen werden nicht behauptet.

## Ergebnisbericht ohne vorgezogene Ergebnisse

Der Berichtbauer liest ausschliesslich bestehende Register und tatsächliche
Prozessbelege. Er berechnet keine neuen Polynome oder Intervalle. Er trennt
den eingeschränkten generischen Oberrang, die 32 stationären Befunde und die
physikalischen Grenzen. Fehlende oder nicht erfolgreiche Nachweise ergeben
NOT_CERTIFIED; Begründungen sind dann ausdrücklich konditional.

Die Feldnamen start_utc/finish_utc entsprechen dem Prozessbeobachter. Die
HTML-/README-/JSON-Ausgaben sind deterministisch; Replays hängen nicht von
neuen Erstellungszeiten, späteren Manifestdateien oder temporären Verzeichnissen
ab. Der Bericht kennzeichnet seinen Stand vor den beiden finalen Replays und
vor GitHub-Publikation. Tatsächliche spätere Abschlussbelege gehören in den
separaten äusseren Liefernachweis; ein Selbstbezug auf die eigene spätere
Dateiprüfung wird nicht vorgetäuscht.

Die konkret geprüften 14 neuen Pythondateien und Plan-/Schemapins sind in
`CODE_UND_SCHEMA_VORABAUDIT.json` an ihre vorliegenden SHA-256-Werte gebunden.
Der Quellenauditcode wurde vom getrennten Quellenagenten erstellt und
geprüft; der vorliegende Theorieaudit prüfte seine tatsächlichen Eingangsdaten
und die bindenden Adapter/Integrationsgates. Keine offenen mathematischen
oder protokollbezogenen Blocker verbleiben für den deklarierten Lauf.

## Grenzen des Audits

Es handelt sich um einen internen statischen Code-/Theorieaudit und zwei
interne rationale Implementierungen. Gemeinsame Originalquellen und die
Python-Standardbibliothek bleiben gemeinsame Abhängigkeiten. Eine externe
Replikation oder eine formale Beweisassistentenverifikation wird nicht
behauptet. Erst tatsächlich beobachtete, versiegelte wissenschaftliche
Prozesse und die anschliessenden lesenden Replays können Ausführungserfolg
und die konkreten Rangbefunde belegen.
