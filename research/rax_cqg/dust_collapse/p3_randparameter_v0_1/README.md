# CST-DUST · Frühe Messung der Randparameter

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randparameter_v0_1/) · [31 Fälle vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randparameter_v0_1/pruefung/X6_Randparameter.html) · [Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_randparameter_v0_1/X6_Randparameter_Pruefpaket.zip)

**15. Dezember 2026.** Im stationären Feldmodell aus [#540](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/540) werden die Kräfte an den Ereignissen 15, 17, 20 und 22 bei W = 2042 und 2054 gemessen. Gesucht ist das Vorzeichen von w₉−w₈ bei W = 2051. Bei fester Ordnung hat die Ableitung nach Steifigkeit, Trägheit und drei Präparationswerten an allen 31 Referenzpunkten Rang fünf. Die Eindeutigkeit ist lokal.

Zwei zulässige N26-Geschichten melden dieselben acht auf 13 Nachkommastellen gerundeten Kräfte und liefern entgegengesetzte Vorzeichen. Eine zusätzliche Messung des Gewichts an Ereignis 4 bei W = 2042 trennt das Paar. Die gezielt gewählten Modellfälle ergeben 28 von 31 richtigen Vorzeichen mit den Kräften allein und 31 von 31 mit w₄. Die Wahl von w₄ folgte auf die erste Auswertung. Bei den acht anschliessend hinzugefügten Grenzfällen steigt die Trefferzahl von sechs auf acht.

**P3 bleibt auf HOLD.** Die frühen Messwerte enthalten bereits stationäre Rückwirkung. Die physikalische Eichung von w₄ und die Vorhersage aus unabhängigen Anfangsdaten bleiben offen.

## Reproduktion

Im Ordner `pruefung/` oder nach Entpacken des ZIP im Ordner `X6_Randparameter/` mit Python 3.12 und der Standardbibliothek starten.

```sh
python3 -I -B -S verify.py --jobs 2
```

Der erneute Lauf aus dem Originalarchiv hat alle 49 inneren Prüfsummen bestätigt und die 19 Ergebnisdateien bytegleich reproduziert. Die neue Studie umfasst 124 rational eingeschlossene Referenzgleichgewichte und 3950 Ableitungsvergleiche. Die frühere Lean-Datei dient als Quelle der Koeffizienten.

- [Anleitung und Quellen](pruefung/README.md) · [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt)
- [Erster Versuchsplan](pruefung/Plan.json) · [Gegenproben](pruefung/daten/Gegenproben.json) · [Zusatzplan](pruefung/Zusatzplan.json) · [Zusatzvergleich](pruefung/daten/Zusatzvergleich.json)
- [Lokale Zertifikate](pruefung/daten/Zertifikate.json) · [Prüfsummen der Veröffentlichung](SHA256SUMS) · [Prüfsummen im Archiv](pruefung/SHA256SUMS)

SHA-256 des Archivs `feb24ca1c65e8e7f0cb53ec519c42795c059861d5c06de2cbfecc09222da43c1`
