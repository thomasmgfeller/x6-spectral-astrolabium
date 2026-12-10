# CST-DUST · Forschungsserie N25/N26 (10. Dezember 2026)

**Publikationsgegenstand:** elf nach der Veröffentlichung der fünf Rangzeugen erstellte Studien zum endlichen, stationären N25/N26-Modell. Diese Version verbindet **elf unveränderte HTML-Originalberichte** und ein SHA-256-Dateiregister, ohne die verschachtelten 14–35-MB-Reproduktionsarchive erneut in Git zu speichern.

**Wissenschaftliche Grenze:** Mathematische Lokalsätze unter festgehaltenen frühen Daten, auf je 16 N25- und N26-Archivboxen. Weder physikalisch messbare Staubgewichte noch positive physikalische Massenströme, gemeinsame zwei-Massen-Vorbereitung oder die Singularitätsauflösung sind damit nachgewiesen. **P3 = HOLD; acht Pilotradien und 60 Checkpoints = NOT_RUN.**

## Studien und Originalberichte

| Originalbericht | Gesicherte bzw. untersuchte Aussage | Klassifikation |
|---|---|---|
| [Stationäre Dichtegleichungen 5/6](studies/01_dichtetest/index.html) | In 32 stationären Archivboxen folgt y5=y6; die ausgewählten alten Rangminoren verschwinden. | MATHEMATICAL_PASS |
| [Vollständiger C-Rang unter stationären Gleichheiten](studies/02_c_rang/index.html) | Die ursprünglichen vollständigen N25/N26-C-Matrizen besitzen an den 32 geprüften stationären Zuständen Rang 6. | MATHEMATICAL_PASS |
| [Rang der vier späten Uhren](studies/03_uhrenprojektion/index.html) | Rang 4 für vier Uhren und ein zweidimensionaler infinitesimal unsichtbarer Unterraum (32 Fälle). | MATHEMATICAL_PASS |
| [Erstes inneres Auslesepaar y6/w5](studies/04_innenpaar_y6_w5/index.html) | y6 fügt keinen unabhängigen Kanal hinzu; w5 hebt den Rang auf 5. | MATHEMATICAL_PASS |
| [Sechsdimensionale Rekonstruktion durch w5/w6](studies/05_gewichtspaar_w5_w6/index.html) | Die lokale sechs-komponentige modellinterne Auslese (vier Uhren,w5,w6) hat Rang 6. | MATHEMATICAL_PASS |
| [Komponentenweise Rücksensitivität](studies/06_ruecksensitivitaet/index.html) | 1'152 komponentenweise Jacobi-Einträge haben eingeschlossene Vorzeichen und lokale Schranken. | MATHEMATICAL_PASS |
| [Endliche Störungen: ursprünglicher Nachweis](studies/07_endliche_stoerungen/index.html) | Endliche lokale Existenz/Eindeutigkeit bei gemeinsamer relativer Störungsstufe 2^-40 für 32/32 Archivboxen. | MATHEMATICAL_PASS |
| [Verbesserte endliche Störungsgrenze](studies/08_stabilitaet_fortsetzung/index.html) | Erweiterung auf gemeinsame Störungsstufe 2^-33 (Faktor 128) mit lokalem Kontraktionsnachweis. | MATHEMATICAL_PASS |
| [Intrinsische Ereignisrollenauslese](studies/09_intrinsische_auslese/index.html) | Ereignisrollen intrinsisch unterscheidbar; das Paar 4/5 ist kausal austauschbar, die symmetrische Auslese kovariant. | CONDITIONAL_MATHEMATICAL_PASS |
| [Stationärer Uhr-Verschiebungsstrom](studies/10_wirkungsstrom/index.html) | Aus einer endlichen stationären Wirkung folgt ein vorzeichenbehafteter Paarstrom und eine exakte Schnittbilanz. | ALGEBRAIC_PASS_PHYSICAL_HOLD |
| [No-go für positive Umdeutung der Schnittladung](studies/11_positiver_strom_no_go/index.html) | Für die geprüfte Wirkungsstromladung verbieten negativ signierte Schnitte jede überall positive Umverteilung mit unveränderten Schnittladungen. | CONDITIONAL_NO_GO_PHYSICAL_HOLD |

## Unveränderliche Quellen und Wiederholbarkeit

- `ARTIFACTS.json` dokumentiert für jeden Bericht SHA-256 und Git-Blob-ID sowie den Namen, die ursprüngliche Bytezahl und SHA-256 seines **separat aufbewahrten** ZIP-Reproduktionsarchivs.
- Der **HTML-Bericht ist exakt aus dem zugehörigen Original-ZIP kopiert** und durch identische Git-Blob-SHA verifiziert. Sein Inhalt wurde wissenschaftlich nicht nachträglich ergänzt.
- Alle elf Original-Reproduktionsarchive sind über den [GitHub-Release](https://github.com/thomasmgfeller/x6-spectral-astrolabium/releases/tag/cst-dust-2026-12-10-research-series-v0.1) und den [Zenodo-Datensatz für die Reproduktionsarchive](https://doi.org/10.5281/zenodo.25063022) einzeln abrufbar. Der [Downloadnachweis](PUBLIC_DOWNLOADS.json) verzeichnet UTC-Prüfzeit, Quellen, Bytezahlen und SHA-256 je Datei.
- Der [Software-Snapshot](https://doi.org/10.5281/zenodo.25061313) archiviert den Stand des Repositorys zum Release-Tag. Für den Datensatz mit den elf Archivdateien gilt die oben verlinkte eigene DOI.
- Zentrale Vorstudie: [Fünf Rangzeugen](../native_zeugenfaktoren_v0_1/README.md), zusammengeführt per [PR 476](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/476).
- Interpretationsgrenzen und Folgegates: [LIMITATIONS.md](LIMITATIONS.md). Archivierungsnachweis: [RELEASE_NOTES.md](RELEASE_NOTES.md).

## Website und Lizenz

[Interaktiver Einstieg](index.html). Bestehende Repository-Lizenz Apache-2.0 / historische Paketlizenzen und Quellenhinweise gelten fort. Fachliteratur wird referenziert, nicht in den Archiven vervielfältigt.
