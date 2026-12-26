# X6-SCALE N31–N35 · Welche Fortsetzung lässt der Rand zu?

26. Dezember 2026 · **P3 HOLD · 0/60** · Interne Modellprüfung

Im reduzierten Staubmodell lassen dieselben Randlasten zwei verschiedene Ordnungen zu. Die zusätzliche Quellenwahl verändert ihre Wahrscheinlichkeiten. Ein nächster freier Schritt mit unveränderten früheren Feldern scheitert. Der physikalische Skalentest ist ausgesetzt.

[Bericht und interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/index.html) · [PDF](X6_SCALE_N31_N35.pdf) · [Offline-Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/X6_SCALE_N31_N35_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Entscheid nach N34](pruefung/Entscheidung.md)

| Untersuchung | Prüfplan | Herleitung | Programm | Ergebnis |
|---|---|---|---|---|
| N31 · Umrechnung der Gewichte | [Plan](pruefung/n31/Plan.md) | [Begründung](pruefung/n31/Herleitung.md) | [Python](pruefung/n31/test.py) | [Lauf](pruefung/n31/Lauf.txt) |
| N32 · Alte Reaktionen und neue Ereignisse | [Plan](pruefung/n32/Plan.md) | [Begründung](pruefung/n32/Herleitung.md) | [Python](pruefung/n32/test.py) | [Lauf](pruefung/n32/Lauf.txt) |
| N33 · Zusätzliche Auswahlregel | [Plan](pruefung/n33/Plan.md) | [Begründung](pruefung/n33/Herleitung.md) | [Python](pruefung/n33/test.py) | [Lauf](pruefung/n33/Lauf.txt) |
| N34 · Änderung der Geometrieverteilung | [Plan](pruefung/n34/Plan.md) | [Begründung](pruefung/n34/Herleitung.md) | [Python](pruefung/n34/test.py) | [Lauf](pruefung/n34/Lauf.txt) |
| N35 · Fortsetzung und Gruppierung | [Plan](pruefung/n35/Plan.md) | [Begründung](pruefung/n35/Herleitung.md) | [Python](pruefung/n35/test.py) | [Lauf](pruefung/n35/Lauf.txt) |
| Gegenprobe auf dem Viererkreis | [Plan](pruefung/gegenprobe/Plan.md) | [Begründung](pruefung/gegenprobe/Herleitung.md) | [Python](pruefung/gegenprobe/test.py) | [Lauf](pruefung/gegenprobe/Lauf.txt) |

[Nachrechnung](pruefung/README.md) mit Python 3.12 im entpackten Verzeichnis X6_SCALE_N31_N35 über `python3 -IBS verify.py`. Enthalten sind die Originaldaten der 22 Mittelpunkte und der N26-Test. Die Archivzahlen 25 und 26 geben die Grösse der Ausgangsordnungen an. Die neuen Schrittnummern zählen Untersuchungen. Die Gegenbeispiele mit 22 Ereignissen bleiben unverändert.

[Vorarbeit N25–N30](../x6_scale_n25_n30_v1_0/) · [Modellvertrag](../model_contract_v0_1/CONTRACT.md) · [S1](../x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md)
