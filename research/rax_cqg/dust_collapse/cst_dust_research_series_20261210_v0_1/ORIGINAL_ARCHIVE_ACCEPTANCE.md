# Originalarchiv-Abnahme (separates Publikationsgate)

Das kompakte Berichtspaket und die elf separaten Original-Reproduktionsarchive sind im [GitHub-Release](https://github.com/thomasmgfeller/x6-spectral-astrolabium/releases/tag/cst-dust-2026-12-10-research-series-v0.1) verfügbar. Das [Manifest](ARTIFACTS.json) gibt für jede Datei den erwarteten Namen, die Bytezahl und die SHA-256-Prüfsumme an. Der [Abnahmebericht](PUBLIC_DOWNLOADS.json) dokumentiert den vollständigen Abruf aller elf GitHub-Downloads.

## Lokale Originale prüfen

Die Original-ZIP-Dateien in einen separaten Ordner legen; der Prüfer schreibt nichts in den Quellordner:

```sh
python3 audit_original_archives.py /pfad/zu/originalen --output original_archive_audit.json
```

Exitstatus 0 bedeutet 11/11 lokale Byteprüfungen PASS. Exitstatus 1 bedeutet fehlende oder abweichende Originale. Der Ergebnisbericht hat `complete: false` bis zum letzten PASS. Bei fehlenden Archiven ist dies ein dokumentierter Blocker, **kein Beweis**, dass die Archive existieren oder bereits hochgeladen wurden.

## Externe Veröffentlichung separat bestätigen

1. Jedes **vorher lokal verifizierte** Original als eigenes binäres Asset zum bestehenden GitHub-Release hochladen. Nicht in Git commits oder ins Pages-Bundle einbetten.
2. Danach alle elf Assets von der **öffentlichen Release-Seite separat herunterladen**, in einen frischen Ordner speichern und denselben Prüfer gegen diese Downloads laufen lassen. Dokumentieren: Download-URL, Zeit, Release-Tag, Audit-JSON und unveränderliche Hashliste.
3. Erst nach 11/11 extern verifizierten Downloads `source_archives_publicly_attached` beziehungsweise den Publikationsstatus in einem separat geprüften Folgereview aktualisieren. Dieses Dokument allein ändert keinen Manifeststatus.
4. Zenodo-Archivierung für den **konkreten Release** unabhängig nachprüfen. DOI nur eintragen, wenn die reale Version und die enthaltenen Assets bestätigt sind.

**Nicht überprüft durch dieses Skript:** Echtheit einer Downloadquelle, GitHub Release API, Zenodo-Inhalt, DOI, wissenschaftliche Reproduzierbarkeit oder Physik. **P3 HOLD; acht Pilotradien und 60 Checkpoints NOT_RUN.** Arbeitsstand: [Issue #479](https://github.com/thomasmgfeller/x6-spectral-astrolabium/issues/479).
