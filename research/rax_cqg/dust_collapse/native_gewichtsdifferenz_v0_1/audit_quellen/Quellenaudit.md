# Quellenprüfung vor dem Fluss-/Gewichtsdifferenzversuch

**Ergebnis: PASS.** Diese Prüfung führt keine neue wissenschaftliche Polynomkonstruktion oder Intervallbewertung aus. Sie überprüft gespeicherte Quellen, deren exakte Bytes, Schemas, Herkunft und Beweisdatenbindungen. Die übernommenen mathematischen Zertifikate werden als solche gekennzeichnet; ihre vollständige Reproduktion bleibt eine gesonderte Ausführung.

## Umfang

- Alle **493 Dateien** des vollständigen C-Rangpakets bleiben unverändert. Die zehn darin enthaltenen Abschlussmanifeste stimmen jeweils mit sämtlichen zugehörigen Dateinamen und SHA-256-Werten überein.
- Der geltende Anschlussvertrag und seine **zwölf Quellenpins** sind gebunden. Alle vier übernommenen Phasensiegel stimmen mit ihren Mitgliedern überein.
- Weitere **fünf Ausführungs- und Publikationsbelege** sind gebunden. Insgesamt prüft der neue Quellenaudit **498 übernommene Dateien**. Die beiden vom aktuellen `main` abgerufenen Vertrags-/Manifestdateien stimmen bytegenau mit dem Forschungsarchiv überein.
- Für alle vier tatsächlich abgerufenen GitHub-Dateien stimmen die Git-Blob-Hashes mit den gespeicherten Bytes überein. Die abgerufene Revision ist `39ed9c195c6b1da8c4eaccdf5665dbd2e46dcd77`; die wissenschaftliche Publikation stammt aus PR #473, Merge `1e728481b329ae58b5779ddf211e6e86c881d5da`. PR #474 betrifft die anschliessende Website-Aktualisierung. Dieser lokale Prüfer macht keine neue Netzwerkanfrage und behauptet keinen neuen CI- oder Pages-Lauf.

## Bindung an die ursprünglichen Aufgaben

Die vier benötigten ursprünglichen Flusszeilen werden an `G`, `F`, ihren Labels und ihren Positionen geprüft: N25 Zeilen 12/13, N26 Zeilen 13/14, jeweils Spalte 0. Die ungekürzten Variablenfolgen enthalten weiterhin 46 beziehungsweise 48 alphabetisch sortierte aktive Namen. Es werden keine neuen Koordinaten ergänzt.

Für alle **32 Archivfälle** stimmen Zustandsobjekte, kanonische Zustandshashes, vollständige Quellenfallhashes, Variablenintervallhashes und sämtliche **1 504 aktiven Zustandszuordnungen** überein. Die **576 gehaltenen Parameterintervalle**, die ursprünglichen Terminalslots und die vier Nullgewichtsstellen bleiben erhalten. Dabei werden gespeicherte Intervallenden gelesen und auf gültige rationale Ordnung geprüft; es wird kein neues Polynom auf diesen Boxen bewertet.

Die Verweise auf die ursprünglichen Existenzbelege, die M-Regularität und die bewiesene Relation `y4=y5` werden bis zu den konkreten gespeicherten Datensätzen aufgelöst. Die Existenzbindung gilt in 32 Fällen. Die M-Regularität verwendet 24 ursprüngliche feste Determinantenintervalle und acht Blocknormzertifikate; alle zugehörigen gespeicherten Schranken und Hashbindungen passen. Die unabhängigen alten K/E-Register stimmen vollständig überein und belegen dieselbe stationäre Uhrgleichheit in allen 32 Fällen.

Die beiden vollständigen alten C-Symbolregister stimmen miteinander überein. Der gespeicherte generische Rang bleibt sechs je Ordnung. Die beiden alten C-Intervallregister stimmen für alle Fälle vollständig überein; der **exakte stationäre Rang bleibt in allen 32 Fällen OPEN**. Eine Gewichtsgleichheit wurde in diesem Vorgänger nicht vorausgesetzt oder geprüft.

## Übernommene tatsächliche Ausführungsnachweise

Der separate tatsächliche Abschlussbeleg ist an seinen vollständigen SHA-256-Wert gebunden. Beide enthaltenen vollständigen Replays des C-Rangpakets bestanden je zwölf Stufen: Original und frisch extrahierte endgültige ZIP-Datei. Ihre gespeicherten Dateimengen und Bytes entsprechen allen 493 übernommenen Paketmitgliedern. Innerhalb jedes dokumentierten Laufs stimmen die vollständigen Vorher-/Nachher-Snapshots einschliesslich Änderungszeiten und Modi überein. Die Standardausgaben beider Läufe sind byteidentisch. Die sechs ursprünglichen wissenschaftlichen Prozessbelege stimmen mit den archivierten Dateien überein.

Die Herkunftsprüfung wiederholt diese historischen Läufe nicht. Sie unterscheidet die tatsächlich dokumentierten früheren Ausführungen von der hier ausgeführten lesenden Provenienzprüfung. Historische Statusfelder werden nicht umgeschrieben. Interne Zeitangaben und Hashbindungen sind keine externe Präregistrierung, und zwei interne Implementierungen sind keine externe Replikation.

## Reproduktion und Grenzen

`python3 -B audit_quellen/quellen_pruefen.py --check` rekonstruiert den Quellenprüfbericht und vergleicht ihn bytegenau mit `Quellenaudit.json`. Der Prüfer schreibt in diesem Modus keine Datei und kontrolliert die Unverändertheit sämtlicher 498 Quellen innerhalb des Laufs.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben `NOT_DERIVED`; gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung bleiben `NOT_PROVED`. Der Quellenaudit führt weder den neuen Fluss-/Gewichtsversuch noch einen neuen C-Rangversuch aus.
