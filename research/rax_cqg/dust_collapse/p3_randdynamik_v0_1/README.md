# CST-DUST · Dynamischer Rand für die Gewichts- und Zeitgleichungen

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randdynamik_v0_1/) · [Prüfbericht mit Regler](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randdynamik_v0_1/pruefung/X6_Randdynamik.html) · [Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_randdynamik_v0_1/X6_Randdynamik_Pruefpaket.zip)

**15. Dezember 2026.** Die [Vorstudie #535](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/535) beschreibt, welche Reaktion ein Gewichtstausch an 8 und 9 erfordert. Hier variieren wir Zeit, Gewicht und ein neues skalares Feld gemeinsam. Die sieben offenen Gleichungen der beiden Ausgänge werden in jeder Ordnung zusammen mit den inneren Gleichungen und den vier freien Feldwerten gelöst.

## Wie der Ausgleich entsteht

Auf der Kette 7 → 8 → 9 → 10 beschreiben e und r den relativen Takt und die Gewichtsabweichung. Ein Glied der zusätzlichen Wirkung lautet

$$
L_i = \frac{\kappa}{2} \left[m(q_i-q_{i-1})^2-(q_i-e_i)^2-(q_i-r_i)^2\right].
$$

Am Ende der Kette erzwingen die beiden Kopplungskräfte im untersuchten Zeitbereich einen positiven Impulsunterschied. Die Variante mit m = 0 ist für dieses Gesetz ausgeschlossen. Am zweiten Ausgang T wird dasselbe Glied für eine zusammengefasste Stufe mit vorgegebenem Endgewicht verwendet.

| Hauptrechnung bei κ = 128, m = 4 und W = 2048 | N25 | N26 |
| --- | ---: | ---: |
| Freie Variablen und Gleichungen | 41 | 43 |
| Gewicht bei 8 | 0,0038722835 | 0,0038737983 |
| Gewicht bei 9 | 0,0039143039 | 0,0039133021 |
| Mehrgewicht von 9 gegenüber 8 | 1,0852 % | 1,0198 % |
| Impulsunterschied am Kettenende | 1,600354 | 1,599468 |

**Grenzen des Ergebnisses.** Drei Randdaten werden je Ordnung bei W = 2048 kalibriert und anschliessend festgehalten. Für alle reellen Werte 2035 ≤ W ≤ 2061 erfüllen die eingeschlossenen Lösungen die Grenze der vier Stellerkräfte. Bei 2034 und 2062 überschreitet Steller 22 die Grenze. Das Vertauschen der Präparationen scheitert ebenfalls. Bei κ = 64 und neuer Kalibrierung kehrt sich die Reihenfolge der Gewichte um.

**P3 bleibt auf HOLD.** Die Studie belegt die lokale Existenz unter einem zusätzlichen elastischen Gesetz. Die Herleitung der Materialkonstanten und der Präparation aus früheren X6-Daten, die Stabilität der vollständigen Rückkopplung und die Identifikation mit einer physikalischen Oberfläche bleiben offen.

## Nachweise und Reproduktion

- [Acht Lean-Module](pruefung/X6Dynamik/) mit 69 neuen Sätzen. [Variation](pruefung/X6Dynamik/Kette.lean) · [Impulsunterschied](pruefung/X6Dynamik/Ende.lean) · [Rekonstruktion mit 14 Uhren](pruefung/X6Dynamik/Auslese.lean) · [Lokale Eindeutigkeit](pruefung/X6Dynamik/Einschluss.lean)
- [Ganzzahlige Prüfung](pruefung/X6Dynamik/Zertifikat.lean) der 84 Gleichungsreste unter 10⁻³⁰ für zwei gerundete Zeugen. Python prüft die konkreten numerischen Einschliessungen mit exakten Brüchen. [Ergebnisse](pruefung/Befund.json) · [18 Lösungen mit acht verworfenen Kontrollen](pruefung/Zustaende.json)
- [Prüfprotokoll](pruefung/Prueflauf.txt) · [Axiome](pruefung/Axiome.txt) · [Anleitung](pruefung/README.md) · [Prüfsummen der Veröffentlichung](SHA256SUMS) · [Prüfsummen des Paketinneren](pruefung/SHA256SUMS)

Im Ordner `pruefung/` oder nach dem Entpacken in `X6_Randdynamik/` mit Elan, Git und Python 3.12 oder 3.13 ausführen.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

SHA-256 des Archivs `9ca6af674334251064e6da1719f69a69b37c7e1e7a225d8a036eeba3bf63a363`
