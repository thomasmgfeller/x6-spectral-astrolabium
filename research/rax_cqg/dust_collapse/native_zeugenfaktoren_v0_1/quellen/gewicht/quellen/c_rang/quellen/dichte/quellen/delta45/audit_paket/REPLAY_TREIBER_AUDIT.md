# Statischer Audit des Vollreplay- und Archivtreibers

**PASS im geprüften Treiberumfang.** Dieser Audit liest und parst den
Code; er startet keinen Replay, keine zusätzliche wissenschaftliche
Rechnung und keinen Archivbau.

Die zwölf festgelegten Replaystufen umfassen den Quellenaudit, die
vollständige unveränderte Faktorzeugen-Studie mit ihren Vorstudien,
drei synthetische Kontrollaufrufe, beide Symbolreproduktionen, den
Symbolvergleich, beide Intervallreproduktionen, den vollständigen
Intervallvergleich mit Klassifikation und die Berichtsreproduktion.
Die Argumentlisten wurden gegen diese feste Liste abgeglichen.

Sämtliche neuen wissenschaftlichen und Vergleichsaufrufe verwenden
`--check`, die ursprünglichen Ergebnisdateien und den unabhängigen
Default-Symbolpfad. Es gibt keinen `--symbol-register`-Override.
Der geerbte Treiber leitet sein eigenes absolutes Arbeitsverzeichnis
aus seinem Dateipfad ab; die Verschachtelung aus dem neuen Paket ist
somit mit seinem ursprünglichen ROOT-/cwd-Verhalten vereinbar.

Alle Unterprozesse laufen mit demselben Python-Interpreter, `-B`,
unterdrückten Bytecode-Dateien und festem Python-Hashseed. Ein Fehlercode
oder eine unerwartete Fehlerausgabe beendet den Ablauf. PASS wird erst
nach allen Stufen und dem abschliessenden Unverändertheitsvergleich
ausgegeben. Vorher und nachher werden Dateimitgliedschaft, SHA-256,
Bytes, Nanosekunden-Änderungszeiten und Dateimodi geprüft. Das endgültige
Paketmanifest sowie die vier wissenschaftlichen Siegel werden zusätzlich
an beiden Grenzen kontrolliert.

Der ZIP-Bau verlangt ein neues Ziel ausserhalb des Studienverzeichnisses.
Er archiviert die vollständige Manifestmenge in fester Reihenfolge mit
festen Datums- und Moduswerten. Anschliessend prüft er CRC, Mitgliedschaft
und jede enthaltene Datei byteweise. Der Archivbau behauptet keinen
wissenschaftlichen Vollreplay.

Der Berichtsgenerator ist **kein Gegenstand dieses Treiberaudits**.
Seine Vorhandenheit und tatsächliche Reproduktion werden durch den
abschliessenden `report_reproduction`-Schritt gefordert. Die tatsächlichen
Replays im Original und einer frisch entpackten finalen ZIP-Kopie müssen
separat mit realen externen Prozessbelegen dokumentiert werden.

| Gelesener Code | SHA-256 |
| --- | --- |
| `alles_pruefen.py` | `641895f061a0c9a654456ad52d25b92b55da6609cb714d531749fae33df264da` |
| `paket_bauen.py` | `434d7db580ef0f1c8729eb11a9033fb562a7f95a8661514c4abe55a9b41701a1` |
| `quellen/faktorzeugen/alles_pruefen.py` | `2afa26f412b9885b78f5770e2eac2f40d45a6f5ae7a8cbc2834b54b15f4c93c1` |
