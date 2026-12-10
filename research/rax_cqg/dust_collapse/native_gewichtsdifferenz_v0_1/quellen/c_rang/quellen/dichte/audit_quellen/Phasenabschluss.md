# Abschlussaudit der ersten wissenschaftlichen Phasen

**PASS. Keine Blocker in den gespeicherten Erstlauf-, Siegel- und Umfangsbelegen. Die zwei abschliessenden Vollreplays sind zu diesem Auditzeitpunkt noch nicht ausgeführt.**

Der begrenzte Audit liest nur bestehende Dateien. Er startet weder einen wissenschaftlichen Rechenkern noch ein Replay. Vorab versiegelte Dateien bleiben unverändert. Die Aussage zur Chronologie beruht auf den intern gespeicherten UTC-Zeitstempeln und den gebundenen Dateihashes; sie ist keine externe Präregistrierung oder unabhängige Zeitstempelbeglaubigung.

## 1. Vollständige Siegelkette

Das Plansiegel bindet **395 Dateien**, darunter alle **369** unveränderten Vorstudien-Dateien, den vollständigen Vertrag, die Quellengates und Herkunftsbelege, beide Rechencodes, Vergleichs-/Schlussregeln, Beobachter, Umgebung, Kontrollen und statische Vorabaudits. Alle eingetragenen Hashes stimmen weiterhin. Die 369 Quellen entsprechen zusätzlich exakt dem bereits geprüften Quelleninventar aus PR #471 und Commit `bf51cabad93f304cd58778ef061b40206838c30c`.

| Siegel | Gebundene Dateien | Zeit am 9. Dezember 2026, UTC |
| --- | ---: | --- |
| Planversiegelung.json | 395 | 13:58:56.059022 |
| Symbol_Erstversiegelung.json | 5 | 13:59:31.195429 |
| Symbolversiegelung.json | 8 | 13:59:31.320035 |
| Intervall_Erstversiegelung.json | 6 | 13:59:31.742790 |

Das Plansiegel liegt vor beiden Symbol-Erstläufen. Das Symbol-Erstsiegel bindet beide getrennten Register samt tatsächlichen Prozessbelegen vor deren Vergleich. Das folgende Symbolsiegel bindet die verglichenen Identitäten und tatsächlichen Symbolbelege vor jeder neuen Boxbewertung. Das Intervall-Erstsiegel bindet beide getrennten Intervallregister und ihre Prozesse vor dem Schlussvergleich. Alle notwendigen strikten Zeitrelationen bestehen.

## 2. Sechs tatsächlich beobachtete Erstprozesse

| Prozess | Beginn UTC | Ende UTC | Monotone Dauer, s | Exitcode |
| --- | --- | --- | ---: | ---: |
| Haupt_Symbol | 13:58:56.101242 | 13:58:56.294510 | 0.193249208 | 0 |
| Unabhaengig_Symbol | 13:58:56.339697 | 13:58:56.539564 | 0.199850160 | 0 |
| Symbolvergleich | 13:59:31.219845 | 13:59:31.314039 | 0.094176802 | 0 |
| Haupt_Intervalle | 13:59:31.343202 | 13:59:31.525907 | 0.182688313 | 0 |
| Unabhaengig_Intervalle | 13:59:31.552218 | 13:59:31.736642 | 0.184408702 | 0 |
| Intervallvergleich | 13:59:31.763010 | 13:59:31.843324 | 0.080297914 | 0 |

Alle Prozesse besitzen Exitcode null, keinen Timeout und leeres stderr. Die vollständigen stdout-/stderr-Hashes stimmen. Jede stdout-Ergebnishashangabe bindet genau die gespeicherte Ergebnisdatei und den richtigen Phasenmodus. Die Befehle verwenden den dokumentierten Python-Interpreter mit `-B`, die festen relativen Skript-/Ausgabepfade und keinen Check- oder Symbolpfad-Override. Beobachtercode, Rechencodes, Vergleichscode und Quellenprüfer stimmen mit dem Plansiegel und dem statischen Vorabaudit überein. Die wissenschaftlichen Ergebnisregister binden zusätzlich ihre Implementationshashes.

Die Ausgabeprüfung auf Nichtexistenz erfolgt im gebundenen CLI-Code vor Rechnung bzw. Vergleich; die Dateien werden exklusiv mit `xb` geöffnet. Plan und statischer Vorabaudit dokumentieren, dass vor der ersten Konstruktion keine neuen wissenschaftlichen Register vorhanden waren. Ein historischer vorab korrigierter Quellpin ist im Vorabaudit ausdrücklich dokumentiert; der korrigierte Codehash liegt vor dem Plansiegel, und alle tatsächlichen wissenschaftlichen Prozesse benutzen dessen gebundene Fassung.

Der Beobachter speichert Befehl, Arbeitsverzeichnis, die beiden Umgebungsüberschreibungen, UTC-Zeiten, monotone Dauer und vollständiges stdout/stderr. stdin wird nicht gesondert protokolliert; die inspizierten wissenschaftlichen CLI-Pfade lesen die festgelegten Dateien und keinen stdin-Kanal. Absolute Interpreter- und Arbeitsverzeichnisangaben in den Records sind historische Ausführungsmetadaten.

## 3. Vorab festgelegter Umfang

Die gespeicherten Register enthalten je Implementierung genau zwei Konstruktionen, N25 vor N26, aus `density_w4`/`density_w5` an Indizes 0/1. Beide Variablenfolgen sind die gebundenen 46-/48-Namensfolgen. Alle sechs vorgesehenen Polynome sind gespeichert. Die Ressourcenmonitore weisen je Ordnung 240 Sekunden und 200000 Monome als Grenzen aus; das grösste beobachtete Ergebnis-Dictionary besitzt 13 Monome. Die tatsächlichen gesamten wissenschaftlichen Einzelprozesse liegen jeweils deutlich unter 240 Sekunden. Dies ist keine Aussage über den gesamten Prozessspeicher.

Beide Intervallregister enthalten genau dieselben **32 Fälle**, ausschliesslich K und E und damit **64 Polynomdatensätze je Implementierung**, einschliesslich der regulär gezählten Nullpolynom-Bewertungen. Gespeichert sind **128 Monomdatensätze je Implementierung**. Alle Fallhashes stimmen mit dem vorab geprüften vollständigen final_state überein. Die Schlussregister übernehmen Existenz und M-Regularität als getrennte gebundene Felder.

Die versiegelten Vergleichsergebnisse melden **86 Koeffizientenzellen**, **960 Intervallfeld-Vorkommen**, **1920 Endpunktvorkommen** und **null Abweichungen**. Dieser Phasenaudit verifiziert deren Prozess-/Dateibindung und strukturellen Umfang; er führt keine algebraische Konstruktion, erneute Polynomintervallbewertung oder unabhängige Neuberechnung dieser Vergleichsergebnisse aus.

## 4. Aufgezeichneter Schluss und verbleibender Abschluss

Das tatsächliche Integrationsregister enthält **32 DELTA_ZERO_ON_STATIONARY_SET**. Alle 32 Rangstatus bleiben **OPEN**; C-Rang, abgeleiteter D_q-u-Rang und zertifizierter exakter Rang werden nicht neu vergeben. Eine Gleichheit der Gewichte wird nicht behauptet. Die bestehenden wissenschaftlichen und physikalischen Geltungsgrenzen bleiben erhalten.

Alle **411** überwachten vorhandenen Dateien bleiben während dieses Audits in Bytes, Änderungszeiten und Modi unverändert; ihre festgelegte Mitgliedschaft bleibt erhalten. Für die früheren einzelnen Erstprozesse liegen keine gesonderten vollständigen Vorher-/Nachher-Dateisnapshots des Prozessbeobachters vor. Dort wird die Code-/Quellenbindung durch die Phasensiegel, internen Gateprüfungen und Ergebnis-/Beobachterhashes belegt. Eine stärkere Behauptung wird daraus nicht abgeleitet.

**Noch ausstehend:** die beiden tatsächlich beobachteten lesenden Vollreplays des finalen neuen Pakets, einmal im Original und einmal aus dem frisch entpackten endgültigen ZIP. Kein Erfolg dieser späteren Läufe wird hier behauptet. Der Rootprozess führt sie nach dem Paketabschluss aus; ihre tatsächlichen Belege müssen separat entstehen.

Der Audit selbst führt **0** wissenschaftliche Konstruktionen, **0** Polynomintervallbewertungen und **0** Vollreplays aus. P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.
