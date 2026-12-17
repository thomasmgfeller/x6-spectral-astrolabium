# CST-DUST · Messgrenzen am Staubball

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_messgrenzen_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_messgrenzen_v0_1/pruefung/X6_Messgrenzen.html) · [Nachweis](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_messgrenzen_v0_1/X6_Messgrenzen_Pruefpaket.zip)

**17. Dezember 2026 · Anschluss an [#541](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/541)**

Zwei zulässige Geschichten mit gleicher Ordnung, exakt gleichem w₄ bei W = 2042 und denselben acht auf 13 Nachkommastellen gerundeten Stellkräften können verschiedene Vorzeichen von w₉−w₈ bei W = 2051 haben. Für N25 und N26 liegt je ein solches Paar vor. Die exakte Gleichheit ist eine Gleichung des gemeinsam eingeschlossenen Systems.

Die Auswertung umfasst 31 ursprüngliche und acht gezielt konstruierte stationäre Modellgeschichten. Sie entscheidet nur bei eindeutigem Vorzeichen im untersuchten Gebiet. Bei ideal gerundeten Anzeigen genügen für 31 Fälle die bisherigen Stellenzahlen. Vier zusätzliche Fälle werden mit zehn Nachkommastellen von w₄ entschieden. Für die übrigen vier Fälle werden ausserdem beide Werte von P₂₂ auf 14 Nachkommastellen abgelesen. Unter den angenommenen Sondenfehlern können einzelne Entscheidungen früher fallen.

**P3 bleibt auf HOLD.** Die positive Aussage gilt für die Vereinigung der dokumentierten Suchbereiche. Die 39 Fälle bilden keine unabhängige Stichprobe. Die [aktive Modellsonde](pruefung/caltest/Nachweis.md) verlangt zusätzliche Halterungen. Eine physische Realisierung, die Abdeckung aller Zweige und eine autonome Vorhersage aus Anfangsdaten bleiben offen.

## Reproduktion

Im Verzeichnis [pruefung](pruefung/) oder nach Entpacken des unveränderten Archivs im Ordner X6_Messgrenzen mit Python 3.12 und Standardbibliothek starten.

~~~sh
python3 -I -B -S verify.py --full --jobs 4
~~~

Die Nachrechnung prüft beide Manifeste im Archiv, die 19 Ergebnisdateien der Vorstudie und die neuen Einschlussrechnungen. Für geringere Parallelität genügt `--jobs 1`. Im Studienordner lässt sich die äussere Liste mit `sha256sum -c SHA256SUMS` kontrollieren.

- [Anleitung](pruefung/README.md) · [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt)
- [Gleich gerundete Gewichte](pruefung/pair/Nachweis.md) · [Exakt gleiche Gewichte](pruefung/fixed.json) · [47 Messmeldungen](pruefung/intervalle.json)
- [Suchbereiche](pruefung/boxen.json) · [Referenzabgleich](pruefung/audit.json) · [Tabellenleser](pruefung/reader.py)
- [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des ZIP-Archivs `65db5ea4bc752418476855fc85df7ff67ac210be7fc9b0c3bd53b0e2ad2327ac`
