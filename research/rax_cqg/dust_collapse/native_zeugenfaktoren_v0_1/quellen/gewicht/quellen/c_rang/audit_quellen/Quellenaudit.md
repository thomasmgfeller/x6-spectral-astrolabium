# Quellenaudit vor dem vollständigen C-Ranglauf

**Status: PASS.** Dieses Gate liest und vergleicht vorhandene Quellen,
Schemata, Zertifikatsregister und tatsächliche Ausführungsbelege. Es führt
keine neue Einschränkung, Elimination, Determinante oder Intervallbewertung
aus und startet keinen wissenschaftlichen Replay.

## Gebundener Ausgangspunkt

Die Dichtestudie stammt aus PR #472, Merge-Commit
`93806d1969d8bcfeff94dd0a6914e65a9011805e`, Dateibaum
`ae1322036364a052f3d0838b22b803a6e3dd0350`.
Der ursprüngliche Anschlussvertrag hat SHA-256
`3b8ce518a3d0f78b3ec4d8544afbef62e14ffbf11eee77e77d0dd21d21c8a98c`.
Das endgültige Manifest der Dichtestudie hat SHA-256
`7f931db32234c549dff7b817d67dc620721e6719e839747b04d62998e456e1a3`.

Das Gate prüft sämtliche 423 Dateien, 422 Einträge des obersten Manifests,
alle neun verschachtelten Manifeste, elf Vertragspins und vier bestehende
Phasensiegel. Zusätzlich sind die fünf separaten Ausführungs- und
Publikationsbelege einzeln mit SHA-256 gebunden. Die 428 übernommenen
Quelldateien bleiben während der Prüfung in Mitgliedschaft, Inhalt,
Änderungszeit und Dateimodus unverändert.

## Mathematische Quellen und unveränderte Fälle

Die ursprünglichen C-Matrizen stehen im geerbten
`Abhaengigkeitsregister.json`: N25 hat 32×6 Zellen, N26 34×6. Alle 396
gespeicherten Zellen stimmen strukturell mit den entsprechenden bereits
vorhandenen Spalten von G_c überein. Die feste Spaltenfolge lautet
`w7,w8,w9,w10,tau,W`. Keine Ableitung wird im Quellengate neu ausgeführt.
Die ursprünglichen aktiven Variablenfolgen enthalten 46 beziehungsweise
48 Variablen. Alle Koeffizienten, Exponenten, Originalzeilenlabels und
Variablennamen sind geprüft; die Einschränkung y4→y5 wird hier nicht gebildet.

Für N25/N26 × heavy/light × m=20,…,27 werden alle 32 Originalzustandshashes
bis zum gespeicherten final_state zurückverfolgt. Die unveränderten Boxen,
1.504 aktiven Variablenslots, 576 gehaltenen Parameterintervalle, Terminalslots
und festen Nullgewichte sind geprüft.

Die stationäre Existenz und Wurzelerhaltung sind für dieselben 32 Zustände
an die ursprünglichen Zertifikatsregister gebunden. M-Regularität wird
getrennt anhand der vorhandenen exakten Schur-Faktorisierung und ihrer
gespeicherten J-/B-Voraussetzungen gebunden: 24 ursprüngliche nullfreie
Determinantenintervalle und acht feste Blocknormzertifikate. Es erfolgt
keine neue M-Bewertung.

Die vollständigen vorhandenen K-/E-Register beider Implementierungen
stimmen überein. Ihre Zustandsbindungen, gespeicherten strikt negativen
K-Intervalle, E=0 und die Schlussregister belegen den geerbten Status
`DELTA_ZERO_ON_STATIONARY_SET` für alle 32 Fälle. Der alte vollständige
C-Rang ist in diesen Quellen weiterhin `OPEN`.

## Tatsächliche frühere Ausführung

Das separate ursprüngliche Validierungsdokument wird als tatsächlicher
Ausführungsnachweis geprüft. Beide vollständig aufgezeichneten lesenden
Replays bestanden 12 von 12 Stufen: 141,830286 Sekunden am Original und
142,364015 Sekunden an der frischen ZIP-Entpackung. Die vollständigen
Standardausgaben sind bytegleich; alle 423 Dateimitglieder sind innerhalb
beider Läufe in Inhalt, Änderungszeit und Dateimodus erhalten. Die sechs
ersten Prozessaufzeichnungen stimmen mit den versiegelten Originalbelegen
überein. Hier werden diese Aufzeichnungen gelesen, nicht erneut ausgeführt.

Das Original-ZIP ist über seinen SHA-256 und die tatsächliche vollständige
Mitgliedsprüfung in den übernommenen Belegen gebunden. Das portable Gate
erzeugt und entpackt kein neues Archiv. Die öffentlich erfolgte Publikation
wird anhand der unveränderten PR-/Merge-/CI-/HTML-Belege geprüft; sie wird
in diesem Gate nicht erneut über das Netzwerk abgefragt.

Historische Felder wie `NOT_YET_PUBLISHED` oder ein zum Erstellungszeitpunkt
ausstehender Replay werden nicht umgeschrieben. Die getrennten späteren
Ausführungs- und Publikationsbelege erklären deren zeitliche Einordnung.

## Wiederholung

Vom Paketverzeichnis aus:

```sh
python -B audit_quellen/quellen_pruefen.py --check
```

Der Standardaufruf ist ebenfalls lesend. `--emit-json` schreibt das
deterministisch rekonstruierte Register ausschliesslich auf stdout.
`--output DATEI` ist allein für die anfängliche Registererstellung vorgesehen.
Es sind keine neuen Wurzeln, Teilboxen, Intervallschnitte, Minoren,
Polynomkonstruktionen oder wissenschaftlichen Replays Bestandteil dieses Gates.

**Keine Blocker. P3 HOLD; acht Pilotradien und 60 Checkpoints NOT_RUN.**
