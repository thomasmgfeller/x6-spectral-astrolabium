# P3 · Lokale Uhren und Kopplung auf N25 und N26

**CST-DUST · Schritte 2.4.1 und 2.4.2 · 11. Dezember 2026**

In 224 der 320 Prüffälle ergeben dieselbe kausale Ordnung, dieselben Randwerte und dieselbe Kopplung mindestens zwei zulässige stationäre Lösungen. Beide liefern dasselbe Vorzeichen der Seitenbilanz. Von den beiden gefundenen Lösungen liegt jeweils eine im bisherigen Uhrfenster.

[Bericht mit allen 320 Prüffällen lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_lokale_uhren_und_kopplung_v0_1/X6_Uhren_und_Kopplung.html) · [Tabelle der Einzelfälle](X6_Kopplungsraster.csv) · [Beweis für λ = 0](ausschluss.md) · [Prüfpaket](X6_Uhren_und_Kopplung_Pruefpaket.zip) · [SHA-256-Prüfsummen](SHA256SUMS)

## Zitieren und nachprüfen

Thomas Gfeller (2026). *Local Clock Observables and Non-Uniqueness of Stationary Solutions in Finite Causal-Set Dust Models — A Reproducible Study of N25 and N26*. X6 Spectral Astrolabium, CST-DUST 2.4.1 und 2.4.2. Zenodo. [10.5281/zenodo.25094604](https://doi.org/10.5281/zenodo.25094604).

[Release mit sieben Einzeldateien](https://github.com/thomasmgfeller/x6-spectral-astrolabium/releases/tag/cst-dust-2026-12-11-local-clocks-v0.1) · [Prüfpaket, 2,4 MB](https://github.com/thomasmgfeller/x6-spectral-astrolabium/releases/download/cst-dust-2026-12-11-local-clocks-v0.1/X6_Uhren_und_Kopplung_Pruefpaket.zip) · [Englische Zusammenfassung](RELEASE_NOTES.md) · [Zitationsdatei mit DOI](CITATION.cff) · [Downloadnachweis](PUBLIC_DOWNLOAD.json)

Die DOI bezeichnet den vollständigen Softwarestand. Die Studie liegt darin unter `research/rax_cqg/dust_collapse/p3_lokale_uhren_und_kopplung_v0_1/`. Der Download von Zenodo enthält das gleiche Prüfpaket wie der GitHub-Release. Der [Downloadtest](https://github.com/thomasmgfeller/x6-spectral-astrolabium/actions/runs/48808708271/job/150066533525) prüft die Grösse und die MD5-Prüfsumme des Gesamtarchivs sowie acht Dateien anhand ihrer SHA-256-Werte. Für die Wiederholung im [veröffentlichten Studienordner](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/cst-dust-2026-12-11-local-clocks-v0.1/research/rax_cqg/dust_collapse/p3_lokale_uhren_und_kopplung_v0_1/) mit Python 3.12 wird eine Internetverbindung benötigt.

```sh
python3 -B check_zenodo.py --record 25094604
```

## Was acht Uhren erkennen

Eine lokale Regel identifiziert den Beobachtungspunkt aus seiner kausalen Vergangenheit. Bei bekannter Kopplung stimmt das aus acht Uhren ermittelte Vorzeichen der Seitenbilanz in allen 480 gefundenen zulässigen Lösungen mit der vollständigen Rechnung überein. Die Regel lässt offen, welche Lösung zum Messzeitpunkt gehört. Wie die Uhrwerte zum Beobachter gelangen, ist physikalisch noch zu begründen.

## Welche Fälle offen bleiben

Die Untersuchung variiert nur die Kopplung von 22 nach 21 gemäss c₂₂,₂₁ = 1 + λ. Der Koeffizient von 22 nach 7 bleibt −81/8. Die 32 Fälle pro λ kombinieren zwei Ordnungen, zwei Präparationen und acht Endgewichte.

| λ | Im Fenster | Bisher nur ausserhalb | Offen | Ausgeschlossen |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 32 |
| 25 | 0 | 32 | 0 | 0 |
| 50 | 32 | 0 | 0 | 0 |
| 75 | 32 | 0 | 0 | 0 |
| 90 | 32 | 0 | 0 | 0 |
| 99 | 32 | 0 | 0 | 0 |
| 100 | 32 | 0 | 0 | 0 |
| 101 | 31 | 0 | 1 | 0 |
| 110 | 17 | 0 | 15 | 0 |
| 125 | 16 | 0 | 16 | 0 |
| **Gesamt** | **224** | **32** | **32** | **32** |

Der Ausschluss bei λ = 0 gilt für die festgelegten Randmitten und den untersuchten Gewichtssektor. In den 32 offenen Fällen ist bisher keine zulässige Lösung nachgewiesen. Die 16 nachgewiesenen lokalen Maxima sind keine globalen Obergrenzen.

Die Rechnung vergleicht stationäre Randwertprobleme mit bekannten Ausgangsdaten. Eine verblindete Prüfung an neuen Präparationen und eine unabhängige physikalische Zeitreferenz stehen aus. **P3 bleibt auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

## Offline reproduzieren

Das [ZIP](X6_Uhren_und_Kopplung_Pruefpaket.zip) entpacken und im Ordner `X6_Uhren_und_Kopplung` mit Python ab 3.10 ausführen. Die Programme benötigen nur die Standardbibliothek.

```sh
python3 -B verify.py --full
```

Der vollständige Lauf prüft die Dateihashes, wiederholt die Lösungssuche und vergleicht die erzeugten Resultate bytegenau. Die separate Gegenrechnung prüft 14 472 freie Gleichungen für 499 isolierte Wurzeln. Davon verletzen 19 die Zulässigkeitsbedingungen. Die äussere CSV-Datei ist bytegleich mit `raster.csv` im Archiv.

[Verwendete Ausgangsdaten](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/0b3ca1b7f845e216af3bab6cc89518e9d82ae8b2/research/rax_cqg/dust_collapse/p3_ereignis_7_und_strombilanz_v0_1/) · [Kausalprüfung](../p3_kausalpruefung_v0_1/README.md) · [Forschungsübersicht](../README.md)
