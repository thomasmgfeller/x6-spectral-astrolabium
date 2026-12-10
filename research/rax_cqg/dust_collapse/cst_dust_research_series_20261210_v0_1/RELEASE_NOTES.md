# Release- und Archivierungsplan (bezüglich binärer Anhänge noch offen)

Geplanter GitHub-Release-Tag: `cst-dust-2026-12-10-research-series-v0.1`.

Die elf Original-ZIP-Dateien sind absichtlich **nicht** Teil dieses Git-Commits. Die Originale liegen separat vor und sind im maschinenlesbaren `ARTIFACTS.json` mit Namen, Bytezahl und SHA-256 eingefroren. Keine erneute Verschachtelung von Vorstudien in die Git-Historie.

## Notwendige Schritte für vollständige Reproduktionsveröffentlichung

1. Nach Merge von Forschungsregister und Website den endgültigen `main`-Commit feststellen.
2. GitHub Release am festgelegten Tag anlegen.
3. Die elf **byteidentischen ursprünglichen** ZIP-Dateien als Release-Assets über die Upload-API/Browser/geeignetes GitHub Actions Artefakt veröffentlichen. **Vor und nach Upload SHA-256 prüfen.** Kein Ersatz durch nur umbenannte oder neu gepackte ZIP-Dateien ohne eigene neue Prüfsumme.
4. Den Release-Download und alle elf Hashes automatisiert mit einem frischen Download gegen `ARTIFACTS.json` verifizieren.
5. In Zenodo die tatsächliche Archivierung und die neue versionsspezifische DOI kontrollieren. GitHub/Zenodo archiviert je nach Integration nur den Repository-Snapshot; Release-Assets **nicht als automatisch DOI-archiviert behaupten**. Ggf. eigener Zenodo-Datensatz für die Pakete.
6. Die Veröffentlichung des Git-Registers und die binäre Archivvollständigkeit separat protokollieren.

**Status dieses Dokuments:** Forschungsregister publizierbar; die externen Release-Assets bleiben `PENDING_UPLOAD`, sofern ein finaler Upload mit SHA-256-Verifikation nicht dokumentiert ist.
