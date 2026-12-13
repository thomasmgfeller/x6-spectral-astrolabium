# Audit der tatsächlich beobachteten wissenschaftlichen Erstläufe

**PASS.** Alle sechs vorgesehenen wissenschaftlichen Prozesse haben Exitcode
0 und PASS geliefert. Ihre Ausgaben stimmen mit den tatsächlich vorhandenen
Ergebnisdateien überein. Dieser Audit liest diese Records; er führt keine
zusätzliche wissenschaftliche Konstruktion, Boxbewertung oder Reproduktion aus.

## Zeitliche Kette

Das Plansiegel bindet 334 Dateien, darunter sämtliche 310 unveränderten
Quelldateien, Plan, Inventar, Umgebung, Rechen- und Beobachtercodes sowie
Vorabaudits. Sein SHA-256 ist
`48135083116e0944398d0bd8695714e15c4457c59eb8e2de1375e4fc5d6ef287`.
Alle vier Siegel wurden vollständig gegen die aktuell vorhandenen
gebundenen Bytes geprüft.

Die tatsächlich protokollierte Reihenfolge ist streng erfüllt:
Vorabaudit, Plansiegel, beide Symbol-Erstläufe, getrenntes Symbol-Erstsiegel,
Symbolvergleich, Symbolversiegelung, beide Intervall-Erstläufe, getrenntes
Intervall-Erstsiegel, Intervallvergleich. Die beiden Implementierungen
laufen innerhalb ihrer jeweiligen Phase parallel; der nächste
abhängige Schritt beginnt erst nach beiden Abschlüssen und dem vorgesehenen
Siegel. Die UTC-Zeitstempel sind interne Prozessrecords und keine externe
Präregistrierung oder unabhängig beglaubigte Zeitquelle.

| Prozess | Start UTC | Ende UTC | Exit |
| --- | --- | --- | ---: |
| Haupt_Symbolik | 2026-12-09T12:46:16.849320+00:00 | 2026-12-09T12:46:17.029821+00:00 | 0 |
| Unabhaengige_Symbolik | 2026-12-09T12:46:16.862266+00:00 | 2026-12-09T12:46:17.049392+00:00 | 0 |
| Symbolvergleich | 2026-12-09T12:46:29.181589+00:00 | 2026-12-09T12:46:29.266428+00:00 | 0 |
| Haupt_Intervalle | 2026-12-09T12:46:34.133742+00:00 | 2026-12-09T12:46:34.368808+00:00 | 0 |
| Unabhaengige_Intervalle | 2026-12-09T12:46:34.128100+00:00 | 2026-12-09T12:46:34.350595+00:00 | 0 |
| Intervallvergleich | 2026-12-09T12:46:44.950660+00:00 | 2026-12-09T12:46:45.060260+00:00 | 0 |

## Codes, Aufrufe und Nachweise

Alle sechs protokollierten Befehle entsprechen exakt den vorab festgelegten
Defaultaufrufen mit `python3 -B`. Kein Aufruf verwendet einen
`--symbol-register`-Override oder einen `--check`-Replaymodus. Die
Implementierungshashes in den Resultaten stimmen mit den im Plansiegel
gebundenen Codes überein. Dasselbe gilt für den Prozessbeobachter.
Die Hashes der vollständigen Standard- und Fehlerausgaben stimmen;
sämtliche Fehlerausgaben sind leer. Die Ausgabehashes jedes Prozesses
identifizieren genau seine vorhandene Ergebnisdatei.

Die Siegel enthalten die vorgesehenen getrennten Ergebnisdateien und
zugehörigen beobachteten Prozessrecords. Das Symbol-Gate bindet auch den
bereits abgeschlossenen vollständigen Symbolvergleich, bevor die ersten
neuen Boxbewertungen beginnen. Bestehende überwachte Dateien wurden
während dieses Audits weder in Bytes noch Änderungszeiten verändert.

## Vollvergleich und wissenschaftliches Ergebnis

Die vollständigen sechs Polynome beider Ordnungen stimmen zwischen den
Implementierungen überein: **194 nichtverschwindende Koeffizientenzellen,
keine Abweichung**. Die gespeicherten unabhängigen Identitätszellen und
Restbedingungen sind vollständig als bestanden dokumentiert. Der Rest R
enthält in jeder Ordnung genau acht nichtverschwindende Monome. Er ist
kein Nullpolynom. A enthält sechs Monome für N25 und sieben für N26.

Die 32 vollständigen Fallrecords stimmen zwischen den Implementierungen
überein und binden jeweils denselben ursprünglichen `source_final_state`.
Je Implementierung liegen **64 Polynomrecords und 464 Monomrecords** vor.
Die Spuren enthalten 720 Potenzschritt-Records. Der Vollvergleich umfasst
**4336 Intervallfeld-Vorkommen und 8672 Endpunkt-Vorkommen**, ohne Abweichung.
Die Vorkommen enthalten wiederholte Werte innerhalb von Rechenspuren und
sind keine zusätzlichen unabhängigen wissenschaftlichen Fälle.

In sämtlichen 32 Fällen ist die untere Schranke des gespeicherten
A-Intervalls strikt positiv. Alle R-Intervalle enthalten null und sind
ungleich `[0,0]`. Der vorab festgelegte Test liefert deshalb **32-mal
UNDECIDED**, keinen Nullschluss und keinen Nichtnullschluss für delta45.
Der stationäre Gesamtrang bleibt in allen 32 Fällen **OPEN**. Ein
nullhaltiges Restintervall beweist weder eine Restnull noch ihr Gegenteil
auf der stationären Lösungsmenge.

Dieser Befund wird aus den bereits berechneten und versiegelten Records
abgelesen. Er ist kein zusätzlicher Test mit umgruppierten Polynomen,
neuen Boxen oder anderen Minoren.

## Noch ausstehender Abschluss zum Auditzeitpunkt

Die beiden vollständigen lesenden Replays des finalen Pakets, insbesondere
der Replay aus der frisch entpackten finalen ZIP-Datei, waren zum Zeitpunkt
dieses Audits noch nicht ausgeführt. Ihre tatsächlichen späteren Belege
sind getrennt auszuweisen. Der vorliegende Erstlaufaudit behauptet keinen
bereits erfolgten Gesamtreplay.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**
