# Prüfplan: δ45 auf der ursprünglichen stationären Lösungsmenge

Stand: 9. Dezember 2026, Europe/Zurich. Dieser Plan wird vor der ersten
wissenschaftlichen Konstruktion mit sämtlichen wissenschaftlichen Codes,
Quellen und der dokumentierten Umgebung versiegelt. Interne Zeitstempel sind
keine externe Präregistrierung. Es gibt keine neue Fall- oder Zeugenwahl.

## Frage und unveränderte Quellen

Ausgeführt wird der unveränderte Anschlussvertrag der Faktorzeugen-Studie
`quellen/faktorzeugen/Anschlussvertrag.md`, SHA-256
`8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d`.
Die vollständigen 310 Dateien dieser Quelle bleiben byteidentisch erhalten.
Sie wurden mit PR #470 auf `main` zusammengeführt, Mergecommit
`def792efef5c3beec985bde72b56cfb244fdf294`. Das Veröffentlichungskennzeichen
ersetzt keine der im Vertrag gepinnten Quelldateien.

Die einzige neue wissenschaftliche Frage ist, ob die zwei ursprünglichen
Zeilen `flow_y4`, `flow_y5` eine Entscheidung über δ45=y4−y5 an den bereits
zertifizierten stationären Lösungen erlauben. Ausgangspunkt bleiben genau
N25/N26 × heavy/light × m=20,…,27 in dieser Reihenfolge, und in jedem Fall
das vollständig archivierte letzte `final_state`. Originalgewichte,
gehaltene Daten, Nullgewichte, Slotabbildungen, Stationaritätsgleichungen
und Kerneländerungen bleiben erhalten.

## Vorab feste Symbolik

1. `G` aus dem ursprünglichen gemischten Kartenregister lesen. Für N25 genau
   Zeilen 12 und 13, für N26 genau 13 und 14, jeweils nullbasiert und gegen
   beide gespeicherten Labelregister geprüft. Die Quellzeilen müssen pbar-frei sein.
2. Vollständige aktive Quellvariablen aus
   `family_variable_maps.active_variable_to_source_slot` lexikographisch
   sortieren: 46 in N25, 48 in N26. Vollständige Exponentenvektoren speichern.
3. Exakt rationale Polynome S=F4+F5 und H=F4−F5 bilden. H nach der im
   Originalvertrag festgelegten expandierten Monomregel in y4 durch das
   monische Polynom y4−y5 dividieren: H=Aδ45+R. R muss y4-frei sein.
4. F4,F5,S,H,A,R vollständig speichern. Der unabhängige Code verwendet
   stattdessen sparse monische Langdivision im selben Polynomring.
5. Beide Rückidentitäten, Summen- und Differenzidentität, Produktidentität
   und Restsubstitution R=H|y4=y5 exakt prüfen. Die unabhängige Rechnung
   speichert vollständige Koeffizientenzellvergleiche. Anschliessend werden
   alle sechs Polynome zwischen den Implementierungen vollständig verglichen.

Es erfolgen genau zwei wissenschaftliche Konstruktionen je Implementierung,
eine je Ordnung. Das Limit beträgt 240 Sekunden je Ordnung, mit monotoner
Zeitkontrolle und Betriebssystemalarm. Jede resultierende sparse
Polynom-Dictionary-Aktualisierung wird hinsichtlich des Limits von 200000
expliziten Monomen überwacht. Das ist eine Aussage über die im Algorithmus
explizit verwendeten Polynomcontainer, keine Gesamtprozess-Speichergrenze.
Ein Ressourcenabbruch oder verletzte Identität ergibt NOT_CERTIFIED;
es gibt keinen Ersatzalgorithmus oder Ersatzzeugen.

## Feste Intervalle und vollständige Spuren

Die Identitätsregister beider Implementierungen, ihr Vollvergleich und die
beobachteten Erstlaufbelege werden nach der Symbolik neu versiegelt, bevor
eine neue Boxbewertung beginnt. Jede Originalbox wird durch ihren originalen
`source_final_state_sha256` gebunden. Die Hashkonvention für Zustandsobjekte
ist `json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':'))`
als UTF-8 ohne abschliessenden Zeilenumbruch.

Je Fall wird genau A und danach R ausgewertet, als vollständig expandierte
Monomsumme. Exponentenvektoren sind aufsteigend lexikographisch sortiert;
Variablenprodukte verwenden die oben fixierte Variablenreihenfolge.
Rationale Intervallpotenzen berücksichtigen bei geraden Potenzen die Null.
Ein identisch nulles Polynom erzeugt den regulären Datensatz `[0,0]` mit
leerer Monomspur und zählt als eine Bewertung.

Je Implementierung gibt es genau 64 neue Polynomintervallbewertungen.
Es gibt keine gesonderten neuen Bewertungen von S, H, δ45, Zeugen oder
umgruppierten Produkten. Die vorhandenen sechs Faktorintervalle werden
ausschliesslich gelesen. In jeder Monomspur werden Koeffizient, vollständige
Exponenten, Variablenintervall, Potenzintervall, Produkt davor/danach,
Monomintervall und Summe davor/danach gespeichert und exakt verglichen.
Allgemeine A/R-Intervalle werden als Einschliessungen bezeichnet.

## Unveränderliche Schlussregeln

Auf der ursprünglichen stationären Lösungsmenge gilt H=Aδ45+R=0.

| Voraussetzung | Schluss | Rangstatus |
| --- | --- | --- |
| A-Intervall nullfrei, R-Intervall genau `[0,0]` | δ45=0, dieser feste Minor ist stationär null | OPEN |
| R-Intervall nullfrei, kein Widerspruch zur geerbten Existenz | δ45≠0, fester Minor ungleich null | Rang C=6 und unter M-Regularität Rang D_q u=6 |
| Sonst | Dieser Test entscheidet δ45 nicht | OPEN |
| Quellen-/Siegelverletzung, Ressourcenabbruch, verletzte Identität oder Zertifikatswiderspruch | Kein zertifizierter wissenschaftlicher Schluss | NOT_CERTIFIED |

Explizite Mindest-Widerspruchskontrollen: Identisch nulles A oder A-Intervall
genau `[0,0]` zusammen mit nullfreiem R widerspricht der geerbten Existenz.
Ein δ45=0-Schluss darf nicht mit einem geerbten nullfreien δ45-Intervall
einhergehen; δ45≠0 darf nicht mit einem geerbten δ45-Intervall `[0,0]`
einhergehen. Diese Prüfungen sind logische Kontrollen bereits vorhandener
Register und erzeugen keine neue Intervallbewertung.

Ein stationär verschwindender Minor beweist keinen gesamten Rangabfall.
Die geerbte generische Rangsechs-Aussage und die Regularität der anderen
Matrix M bleiben getrennte Befunde. Die Ableitung D_q u=−M⁻¹C bezieht sich
jeweils auf die lokale mathematische Karte bei ihren eigenen gehaltenen
Daten; daraus entstehen keine gemeinsamen physikalischen Anfangsdaten.

## Serialisierung, Siegel, Ausführung und Replays

Neue JSON-Register verwenden UTF-8, `ensure_ascii=False`, sortierte
Objektschlüssel, Einrückung zwei Leerzeichen und genau einen abschliessenden
Zeilenumbruch. Rationale Zahlen werden als gekürzte Fraction-Zeichenketten
gespeichert. Exponenten sind nichtnegative ganze Zahlen. Nullpolynome sind
leere Termlisten, sonst stehen keine Nullkoeffizienten in Termlisten.

Das Plansiegel bindet Prüfplan, Quelleninventar, beide Rechenprogramme,
synthetische Kontrollen, Vergleich/Klassifikation, Prozessbeobachter,
Quellenaudit, statische Vorabaudits und Laufumgebung. Vor dem Vollvergleich
werden die getrennten Symbol-Erstregister versiegelt; vor den ersten
Intervallen erfolgt die Symbolversiegelung. Vor dem Intervallvergleich
werden beide Intervall-Erstregister samt Prozessbelegen getrennt gebunden.
Erstlaufdateien werden nie überschrieben. Tatsächliche Prozesszeiten,
Exitcodes und vollständige Standard-/Fehlerausgaben stehen in eigenen
Belegen; deterministische Resultate behaupten keinen ausgeführten Replay.

Nach Abschluss folgen zwei tatsächlich beobachtete lesende Replays des
finalen Pakets, einer im Original und einer aus frisch entpacktem finalem
ZIP. Die Replays wiederholen exakt diese Auswahl und die unveränderten
Vorstudien, erzeugen keine neuen wissenschaftlichen Fälle und dürfen keine
Dateiinhalte, Mitgliedschaften oder Änderungszeiten verändern. Sie werden
getrennt vom geprüften Paket beobachtet, um eine Selbstreferenz der
Ausführungsnachweise zu vermeiden.

## Nicht ausgeführte Erweiterungen

Keine neuen Wurzeln, Parameter, Mittelpunkte, Teilboxen, Kontraktionen,
Intervallschnitte, alternative Minoren, neue Gleichungen, Gröbnerbasen,
weitere Faktorisierungen, Normierungen mit variablen Ausdrücken oder
Elimination anderer Variablen. Durch potentiell verschwindende Ausdrücke
wird nicht dividiert. y4=y5 wird nicht in eine Zustandsbox eingesetzt.

P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame
vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung NOT_PROVED.
