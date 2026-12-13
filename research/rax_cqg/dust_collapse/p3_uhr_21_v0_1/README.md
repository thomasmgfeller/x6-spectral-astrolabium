# Von den Nullknoten zur lokalen Uhr bei Ereignis 21

X6 · CST-DUST · N25 und N26 · 13. Dezember 2026 · **P3 bleibt auf HOLD**

[Alle Berichte und Downloads](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/) · [Vorarbeit zu Kapitel I und II](../kapitel_i_v1_2/README.md) · [Staubkollaps](../README.md)

Bei unveränderten früheren Eingaben darf eine retardierte Uhr bei 21 weder auf eine spätere Endvorgabe noch auf eine isolierte Zustellungsänderung bei 3 reagieren. Die Ereignisse 3 und 21 sind in beiden untersuchten Ordnungen unvergleichbar. Für die Vorwärtsrechnung verwenden wir eine gespeicherte Kalibrierung mit vier zusätzlich festgehaltenen Zeiten und einer vorgegebenen Wurzelwahl. Wie diese Information vor Ort entsteht, bleibt offen.

## Lesereihenfolge und Daten

| Untersuchung | Befund und Reichweite | Originalarchiv |
|---|---|---|
| [1 · Nullknoten und NQK](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/X6_Nullknoten_und_NQK.html) | In allen 256 Bereichen hat der diagonale Block an 15, 17, 20 und 22 die Vorzeichen (+, −, −, +). Die historischen Kontrollpaare bleiben lokal ununterscheidbar. | [ZIP](X6_Nullknoten_und_NQK_Pruefpaket.zip) |
| [2 · Herkunft und Präparation von y₃](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/X6_Y3_Praeparation.html) | 1’440 stationäre Lösungen. Bei gleichen Randvorgaben gibt es 480 Paare mit gegensätzlichen Fensterurteilen. | [ZIP](X6_Y3_Pruefpaket.zip) |
| [3 · Präparation und Empfang](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/X6_Praeparation_und_Empfang.html) | Bei korrektem Wort entscheidet die vorab festgelegte Regel 1’392 von 1’536 Fällen sicher. Die nachträgliche Verschärfung lässt 47 offen. | [ZIP](X6_Praeparation_und_Empfang_Pruefpaket.zip) |
| [4 · Retardierte Uhr bei 21](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/X6_Retardierte_Uhr_21.html) | 96 Kalibrierungen, 1’152 Vergleiche mit je zwei Lösungen und 1’536 erneute Lösungen auf dem früheren Raster. Alle 4’608 geprüften Restwerte der vier ausgelassenen Gleichungen in den 1’152 Vergleichen schliessen null aus. | [ZIP](X6_Retardierte_Uhr_21_Pruefpaket.zip) |

Die [Fenster-Gegenprobe](X6_Fenster_Gegenprobe.py) vertauscht die Komponenten 3, 7 und 21 formal in jeweils acht Kombinationen je Paar. Für alle 1’024 Kombinationen folgt das Urteil dem Ursprungsfeld von y₃. Die Rechnung prüft weder die stationäre Zulässigkeit der Mischungen noch die physische Durchführbarkeit der Vertauschungen.

Für die vier festgehaltenen Zeiten 15, 17, 20 und 22 ändert sich der zulässige Variationsraum. Die Vorwärtsrechnung belegt deshalb nur eine bedingte Lösung. Auf dem älteren Raster ändert sich bei einer von 1’536 Neulösungen sogar das Fensterurteil. Die ursprüngliche freie Aufgabe und eine autonome Erzeugung der Uhr bleiben offen. Es liegt eine interne Modellprüfung vor. Eine unabhängige externe Replikation steht aus.

## Reproduktion

Für einzelne Arbeiten genügt das jeweilige ZIP mit seiner README. Für die Gesamtprüfung dieses Verzeichnis vollständig übernehmen und hier mit Python 3.12 ohne Optimierung starten. Die Standardbibliothek genügt. Es werden keine Daten nachgeladen. Die vier Archive bleiben unverändert.

```sh
python3 -B verify.py
python3 -B verify.py --full
```

Der erste Aufruf prüft [SHA256SUMS](SHA256SUMS), alle 158 inneren Dateieinträge der vier Hashlisten, die vier bytegleichen Lesefassungen und die im vierten Paket eingebettete Vorarbeit. Er führt ausserdem die Gegenprobe aus. Die zweite Variante schliesst diese Schritte ein und startet die archivierten Prüfer nacheinander in temporären Verzeichnissen. Sie kontrolliert auch die Übernahme der Eingaben und des Lösers aus Paket 2 in Paket 3. Die vier Rechnungen müssen 5, 16, 19 und 19 Ergebnisdateien bytegleich reproduzieren. Bei einem Widerspruch bricht die Prüfung ab.

Getestet unter Linux mit Python 3.12.16. Die Eingaben und gegebenenfalls die Startwerte sind in den Archiven dokumentiert. Die Zahl der Lösungen zählt Modellrechnungen. Kalibrierungen und frühere Fälle werden erneut verwendet. Die Fallzahlen sind daher keine unabhängigen Stichproben. Die Quellen und Lizenzhinweise liegen in den Originalpaketen.

Grundlage sind die zusammengeführten Beiträge [#514](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/514) und [#515](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/515).
