# Prüfung der versiegelten Fluss-/Gewichtsergebnisse

**Ergebnis: PASS.** Der vor Ausführung geschriebene Ergebnisprüfer wurde nach Abschluss der sechs tatsächlichen Erstprozesse einmal mit exklusivem Ausgabeziel ausgeführt. Er führt keine neue Polynom- oder Intervallrechnung aus und importiert keinen wissenschaftlichen Rechner.

## Mathematisches Ergebnis aus den vollständigen Registern

Die beiden exakten Implementierungen stimmen in ihren gesamten Familien-Payloads und sämtlichen 32 vollständigen Intervall-Payloads überein. Erfasst sind **146 gespeicherte Polynomkoeffizientenzellen**, davon 70 für N25 und 76 für N26, sowie **128 Termrecords und 128 Potenzschritte**. Je Implementierung sind genau 64 vorgeschriebene B/E-Bewertungen dokumentiert. Die beiden leeren Restpolynome werden in jedem zugehörigen Fall ausdrücklich als Bewertung `[0,0]` mit leerer Termliste geführt.

Für beide Ordnungen lautet der aus dem Register gelesene Quotient

`B_N = -8 y0 + 16 y1 - 9 y2 + y3`.

Der Rest `E_N` ist identisch null. Alle 32 gespeicherten B-Einschliessungen sind strikt positiv. Zusammen mit der geprüften Identität `T_N = B_N (w4-w5) + E_N`, der ursprünglichen Stationarität und der bereits bewiesenen Uhrgleichheit folgt in **allen 32 unveränderten Archivfällen stationär `w4=w5`**. Die eigenständige Schlussregelprüfung stimmt in jedem Fall mit dem Integrationsregister überein. Es gibt keinen unentschiedenen, widersprüchlichen oder nicht zertifizierten Fall.

Die beiden vorab erlaubten Vergleiche mit `K_N` und `-K_N` ergeben bei beiden Ordnungen jeweils `false`. Es wird daraus keine weitere Skalierungs- oder Faktorsuche abgeleitet. Die neue Gewichtsaussage trägt sich durch die vorgeschriebenen, tatsächlich ausgeführten B/E-Bewertungen.

## Quellen, Phasen und tatsächliche Prozesse

Alle **498 übernommenen Quelldateien** passen weiterhin zum vorab gebundenen Quellenregister. Die ursprünglichen Zustands- und Boxhashes sind in allen 32 Fällen durchgehend identisch. Die Existenz-, M-Regularitäts- und Uhrgleichheitsprämissen bleiben an dieselben historischen Fälle gebunden.

Alle vier Phasensiegel bestehen. Die dokumentierte zeitliche Folge ist vollständig geprüft: Plan vor den beiden Symbol-Erstläufen; Erstversiegelung vor dem Symbolvergleich; Symbolversiegelung vor den beiden Intervall-Erstläufen; Intervall-Erstversiegelung vor der Integration.

Die sechs tatsächlichen Erstprozessbelege bestehen mit Exitcode 0 und ohne Fehlerausgabe. Ihre exklusiven Startmarker, genauen Befehle, Observer-Hashes, Standardausgaben und Hashes der geschriebenen Ergebnisdateien stimmen überein. Sämtliche vorab versiegelten Dateien bleiben innerhalb jedes Prozesses in Mitgliedschaft, Bytes, Modi und Änderungszeiten unverändert. Die Python-Dateimenge ist ebenfalls unverändert. Dies sind interne tatsächliche Ausführungsbelege, keine externe Präregistrierung oder externe Replikation.

## Aussagegrenzen und Reproduktion

Die neue Gleichheit gilt auf den zugehörigen stationären Lösungsmengen. Es wird keine Gleichheit an jedem Punkt der rechteckigen Archivboxen behauptet. **Alle 32 exakten C-Ränge bleiben OPEN.** Dieser Versuch berechnet keinen neuen C-Rang, ergänzt keine physikalischen Anfangsdaten und bildet keinen Eichquotienten.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben `NOT_DERIVED`; gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung bleiben `NOT_PROVED`.

`python3 -B audit_quellen/ergebnisse_pruefen.py --check` rekonstruiert diesen Ergebnisprüfdatensatz lesend und vergleicht seine Bytes mit `ERGEBNISPRUEFUNG.json`. Dessen SHA-256 lautet `c359c7e279a56ee31d88a34c0e2d99c125cafcdb19c9846decd4a3780506d12b`.

Die beiden tatsächlichen Schlussreplays der endgültigen Paketbytes stehen zum Erstellungszeitpunkt dieses Dokuments noch aus. Sie werden vom koordinierenden Prozess ausserhalb des getesteten Pakets dokumentiert; dieser Bericht nimmt ihren Erfolg nicht vorweg.
