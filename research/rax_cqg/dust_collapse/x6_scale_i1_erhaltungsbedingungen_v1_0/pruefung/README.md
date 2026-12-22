# I1.9 · Beweise und Prüfprogramme

[Übersicht](../README.md) · [Bericht](../X6_SCALE_I1_Erhaltungsbedingungen.pdf) · [Interaktive Ansicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/X6_SCALE_I1_Erhaltungsbedingungen.html) · [Vollständiges ZIP](../X6_SCALE_I1_Erhaltungsbedingungen_Pruefpaket.zip)

Die Beweise verweisen hier auf die zugehörigen Dateien im Stand von [I1.8 aus #605](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/605). Das [Prüfsummenverzeichnis](SHA256SUMS) gilt für diese Leseansicht. Für die Nachrechnung enthält das ZIP die vollständige Referenz in **ref** sowie die lokalen Verweise und Prüfsummen. Nach dem Entpacken im Archivordner **python3 -IBS verify.py** ausführen.

| Fragestellung | Nachweis | Programm |
| --- | --- | --- |
| Weshalb genügen zwei Werte? | [Alle 221 694 Paare](kegel.md) | [Intervallrechnung](kegel.py) |
| Reicht ein einzelner Wert? | [Gegenbeispiele für 50 Einzelwerte](einzel.md) | [Fixpunktnachweise](einzel.py) |
| Wie kann die Prüfung einen Fehler übersehen? | [Entgegengesetzte Abweichungen bei 17 und 20](paarrest.md) | [Sechs Gegenproben](paarrest.py) |
| Hält die ursprüngliche Rechnung die schärferen Grenzen ein? | [Numerische Bedingungen](kegel.md) | [Vorlauf I1.6](vorlauf.py) |
| Was ändert eine gemeinsame Endzeit? | [Sieben Varianten D](dprobe.md) | [Vergleich](dprobe.py) |
| Was gilt bei ungleicher Teilung für die Rolle von 13? | [Drei Reaktionssummen](lokal.md) | [Lokale Prüfung](lokal.py) |

[Prüfprotokoll](Lauf.txt) · [Referenzlauf](Referenzlauf.txt) · [Gesamtprüfung](verify.py) · [Teilprüfungen](pruefung.py) · [Anzeigetest](anzeige_test.py) · [PDF-Quelle](bericht.py)
