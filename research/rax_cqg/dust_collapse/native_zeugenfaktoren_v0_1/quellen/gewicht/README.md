# CST-DUST: Stationäre Gewichtsdifferenz nach y4 = y5

Der festgelegte Fluss-/Gewichtstest ist abgeschlossen. In 32 von 32 unveränderten Archivfällen ist w4 = w5 auf der jeweils geerbten stationären Lösungsmenge bewiesen. 0 Fälle beweisen eine Gewichtsdifferenz; 0 bleiben unentschieden. Der genaue stationäre C-Rang bleibt in allen 32 Fällen OPEN; P3 bleibt HOLD.

## Exakte Identität

Nach der bewiesenen stationären Relation y4=y5 gilt `T_N = B_N (w4-w5) + E_N`.

| Ordnung | B | E |
| --- | --- | --- |
| N25 | `y3 − 9 y2 + 16 y1 − 8 y0` | `0` |
| N26 | `y3 − 9 y2 + 16 y1 − 8 y0` | `0` |

Die Identität und die nullfreien B-Einschliessungen beziehen sich auf die ursprünglichen stationären Lösungen. Keine Box wurde verändert. Der Vergleich mit K und −K steht im [Symbolvergleich](Symbolvergleich.json).

## Exakter Vollvergleich

146 Polynomkoeffizientenzellen; 64 B/E-Bewertungen je Implementierung; 128 Termrecords; 128 Potenzschritte; 960 Intervallfelder und 1920 Endpunkte. Null Abweichungen. Alle 498 Quellen bleiben unverändert.

Die beiden Programme besitzen getrennte rationale Arithmetik. Vier Phasensiegel und sechs tatsächliche erste wissenschaftliche Prozesse belegen den vorab festgelegten Ablauf. Der [Prüfplan](Pruefplan.md) und der [Serialisierungsvertrag](Serialisierung.md) beschreiben die Grenzen. Je symbolischer Familie gelten 240 Sekunden und 200000 Monome je explizitem Dictionary; das begrenzt nicht den Gesamtprozessspeicher.

## Stationärer Rang und Physik

Der vorab lesende Theorieaudit aller 396 ursprünglichen C-Zellen bestätigt die Abwesenheit von w4/w5. Eine Gewichtsgleichheit verändert C nicht. Alle 32 genauen stationären C-Ränge bleiben OPEN; es fand kein neuer Ranglauf statt. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED. Acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN.

## Reproduktion und Ausführungsstand

`python3 -B alles_pruefen.py` führt den vollständigen lesenden Zwölf-Stufen-Replay einschliesslich der geerbten C-Rangstudie aus. `SHA256SUMS` bindet das endgültige Paket. Dieser Bericht wird nach den sechs beobachteten wissenschaftlichen Erst-/Vergleichsprozessen und vor den zwei abschliessenden lesenden Wiederholungen des finalen Pakets erstellt. Er behauptet deren spätere Durchführung nicht. Die tatsächlichen letzten Läufe werden separat im äusseren Validierungsnachweis dokumentiert; der Bericht bleibt danach bytegleich. Diese neue Studie ist zum Berichtszeitpunkt noch nicht auf GitHub publiziert.

Interne Siegel sind keine externe Präregistrierung; die zwei Implementierungen sind keine externe Replikation und keine Beweisassistenten-Verifikation.

[HTML-Bericht](CST_DUST_Stationaere_Gewichtsdifferenz.html) · [Alle 32 Fälle](Integrationsregister.json) · [Quellenaudit](audit_quellen/Quellenaudit.md) · [Theorieaudit](audit_theorie/ERGEBNISAUDIT.md) · [Nächster Vertrag — NOT_RUN](Anschlussvertrag.md)
