# Unabhängiger Nachaudit: stationäre Gewichtsgleichheit

**Status: PASS.** 10. Dezember 2026. Dieser Nachaudit liest die vorhandenen Erstregister und tatsächlichen Prozessbelege. Er führt keine neue wissenschaftliche Konstruktion, keine Intervallbewertung und keinen Replay aus.

## Vollständiger Registervergleich

Beide vollständigen Familien-Payloads stimmen exakt überein: 146 gespeicherte Polynomkoeffizientenzellen, 20 Identitätsprüfungen und die ursprünglichen Variablen- und Zeilenfolgen. Zusätzlich sind sämtliche 74 gespeicherten Koeffizientenzellen der unabhängigen Identitätsprotokolle gleich auf beiden Seiten, mit Differenz null. Die 32 ganzen Intervallfälle stimmen ebenfalls überein: 64 B/E-Records je Implementierung, 128 Termrecords, 128 Potenzschritte, 960 Intervallfeld-Vorkommen und 1920 Endpunkte.

B besitzt in beiden Familien vier Terme. E ist jeweils das leere Nullpolynom. Alle 32 B-Intervalle sind strikt positiv; alle 32 E-Records sind [0,0] mit leerer Termliste. Die beiden erlaubten Vergleiche B=K und B=−K sind in beiden Familien falsch. Dieser Nachaudit führt keinen weiteren Vergleich oder Faktortest zwischen B und K durch. Eine logische Abkürzung über die alten K-Intervalle wird nicht benutzt.

## Stationäre Aussage und Grenze

Jeder Fall ist an genau denselben Originalzustands- und Originalboxhash sowie an die geerbte Existenz, M-Regularität und Uhrgleichheit gebunden. Auf dieser stationären Lösungsmenge gilt T=0 und die gespeicherte exakte Identität T=B(w4−w5)+E. Da E identisch null ist und die zugehörige B-Einschliessung strikt positiv bleibt, folgt w4=w5 in allen 32 Fällen. Diese Schlussfolgerung betrifft die stationären Lösungen, nicht jeden Punkt der rechteckigen Archivboxen.

Kein neuer C-Ranglauf wurde ausgeführt. Alle 32 exakten stationären C-Ränge bleiben OPEN. P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalische Randimpulse, Materietransfer, retardierte Dynamik und eine physikalische Freiheitsgradzählung folgen aus diesem Ergebnis nicht.

## Quellen, Ressourcen und zeitliche Einordnung

Alle vier Phasensiegel sind vollständig nachgerechnet und chronologisch an die sechs tatsächlichen Erstprozesse gebunden. Alle sechs Prozesse haben Exitcode 0 und Status PASS; ihre Quelldateien und Codes blieben laut Belegen in Mitgliedschaft, Bytes, Änderungszeiten und Modi erhalten. Auch die während dieses Nachaudits gelesenen versiegelten Dateien bleiben byte- und metadatengleich.

Die unabhängige Symbolrechnung beobachtete maximal 21 Monome für N25 und 23 für N26 pro explizitem Polynom-Dictionary bei 204 beziehungsweise 220 Wächterbeobachtungen. Beide Familien blieben innerhalb der 240-Sekunden-Grenze. Der beobachtete gesamte unabhängige Erstprozess benötigte 0,579251292 Sekunden, seine Intervallphase 0,605472579 Sekunden. Dies sind Erstprozesszeiten; sie werden nicht als Laufzeiten der späteren endgültigen Replays bezeichnet. Das Monomlimit ist keine prozessweite Speichergrenze.

Die beiden vollständigen endgültigen Replays des Originals und einer frischen ZIP-Extraktion sind zum Zeitpunkt dieses Nachaudits noch ausstehend und werden von der Koordination gesondert belegt. Zwei interne Implementierungen sind keine externe Replikation; interne Siegel sind keine externe Präregistrierung und kein Beweisassistent.
