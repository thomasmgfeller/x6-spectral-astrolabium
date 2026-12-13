# Unabhängiger Quellen- und Slot-Audit

**PASS.** Dieser Audit liest bestehende Quellen, ihre Hashketten und ihre
bereits archivierten Zertifikatsdaten. Er konstruiert weder S, H, A noch R
und führt keine neue Polynomintervallbewertung aus.

## Gebundene Quellen

Alle 310 Dateien der übernommenen Faktorzeugen-Studie unter
`../quellen/faktorzeugen` sind in Mitgliedschaft und Bytes unverändert.
Der gesonderte `QUELLEN_KOPIERNACHWEIS.json` vergleicht die vollständige
Kopie mit dem zuvor entpackten Original. `source_audit.py` prüft im portablen
Paket alle verschachtelten SHA256SUMS-Manifeste sowie die beiden unmittelbar
vorangehenden Quelleninventare mit 252 beziehungsweise 197 Dateien.

Der Vertragsdigest lautet
`8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d`;
der Manifestdigest der Faktorzeugen-Studie lautet
`d1537338399b4e288ce75379c1471ec39eec3940020530d5e85e06ccbb5d047e`.
Alle sieben im Anschlussvertrag einzeln gebundenen Quellen werden
hashgenau geprüft. Die sechs weiteren Quellenverweise des vorhandenen
Eingabenregisters werden in Pfad, Bytes und SHA-256 kontrolliert.

## Stationäre Archivfälle

Die Fallfolge ist unverändert N25, N26; jeweils heavy, light; jeweils
m=20,...,27. Geprüft werden 32 vollständige `final_state`-Hashketten und
32 vollständige ursprüngliche Fallhashes. Die vollständigen Zustände
stimmen mit dem archivierten Kovektorregister überein. Das Antwortregister,
das vorhandene Eingabenregister und die Faktorintervalle binden dieselben
Hashwerte.

Der Audit kontrolliert sämtliche 1632 Zustandsintervallpaare und 1504
aktive Variable-Intervallpaare. Alle 576 gehaltenen Parameterpaare und
128 Nullgewichtspaare bleiben unverändert. Die Zuordnung jedes aktiven
Variablennamens zu seinem ursprünglichen `y`-/`w`-Slot ist vollständig,
injektiv und ohne künstliche pbar-Intervalle. Die Terminalslots sind 24
für N25 und 25 für N26; `y4` und `y5` behalten die verschiedenen Slots
4 und 5.

Die 160 bereits archivierten Bildschritte werden als vorhandene Records
auf Verkettung, positive verschachtelte Radien und gespeicherte
Wurzelerhaltung geprüft. Es wird kein neuer Bildschritt erzeugt. Die
Zuordnung zwischen letztem Archivradius und vorhandenen Endpunkten wird
exakt geprüft. Ebenso werden die gespeicherten ursprünglichen
Existenzzertifikate, ihre Anwendbarkeit auf `archived_pairs`, die gehaltenen
Daten und die ursprünglichen freien Koordinatenmasken abgeglichen.
Dies ist eine Konsistenzprüfung vorhandener Nachweise; deren vollständige
wissenschaftliche Reproduktion bleibt Aufgabe des geerbten Vollreplays.

Die vier festgelegten Gleichungszeilen stimmen zwischen ursprünglichem F
und G byteweise als JSON-Daten überein: N25-Indizes 12/13 und N26-Indizes
13/14 tragen die Labels `flow_y4`/`flow_y5`. Ihre vorhandenen rationalen
Koeffizienten sind kanonisch und ihre Variablen vollständig den Quellslots
zugeordnet. Beide Zeilen sind in beiden Ordnungen pbar-frei. Eine
algebraische Kombination oder Division dieser Zeilen findet hier nicht statt.

Die 192 bereits gespeicherten Faktorrecords werden gelesen. Sie haben in
jedem Fall allein den nullhaltigen Faktor f4. Keine erneute Faktor- oder
Zeugenintervallrechnung findet statt.

## GitHub-Herkunft und Grenzen

`GITHUB_QUELLEN_LESENACHWEIS.json` enthält den tatsächlich beobachteten
Zustand von PR #470 vor dem vom Hauptagenten separat ausgeführten Merge
und die 14 erfolgreichen Check-Runs am damaligen Head. Drei direkt
abgerufene Dokumentationsblobs (Vertrag, README und Theorieherleitung)
stimmen anhand ihrer Git-Blob-Hashes exakt mit den lokalen Quellen überein.
Dieser begrenzte Vergleich behauptet keinen gesonderten Vollvergleich
aller 310 Dateien mit dem entfernten Git-Tree. Der historische offene
PR-Status im Lesebeleg ist kein aktueller Merge-Status.

## Reproduktion

```bash
python -B audit_paket/source_audit.py --check
```

Der Prüfer schreibt dabei keine Daten und vergleicht Quelleninventar,
Bytes und Änderungszeiten vor und nach seiner Arbeit. Er rekonstruiert
`QUELLEN_AUDIT.json` deterministisch im Speicher. Die ursprüngliche
Herstellung des Auditprogramms enthielt eine behobene Schemaannahme zum
historischen Quelleninventar (`source_directory` war dort nicht vorhanden);
der betroffene erste Auditlauf endete vor einer Ergebnisausgabe mit
`NOT_CERTIFIED`. Es wurden keine Quellen verändert und keine neuen
wissenschaftlichen Konstruktionen oder Bewertungen ausgeführt.

**Keine neue physikalische Aussage. P3 HOLD; acht Pilotradien und
60 Prüfpunkte NOT_RUN.**
