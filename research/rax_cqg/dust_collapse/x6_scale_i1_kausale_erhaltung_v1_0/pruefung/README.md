# I1.10 · Mathematische Nachweise und Prüfprogramme

[Übersicht](../README.md) · [Bericht](../X6_SCALE_I1_Kausale_Erhaltung.pdf) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/X6_SCALE_I1_Kausale_Erhaltung.html) · [Vollständiges ZIP](../X6_SCALE_I1_Kausale_Erhaltung_Pruefpaket.zip)

Diese Leseansicht verweist auf die Vorarbeiten im Stand von [I1.9 aus #606](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/606). Die [SHA-256-Werte](SHA256SUMS) gelten für diesen Ordner. Für die Nachrechnung das vollständige ZIP entpacken und im entpackten Ordner **python3 -IBS verify.py** ausführen. Das Archiv enthält alle Vorstufen im Ordner **ref** und eigene Prüfsummen.

| Frage | Nachweis | Programm |
| --- | --- | --- |
| Warum bleiben die beiden Aufzeichnungen bei später Wahl erhalten? | [Wirkung und kausale Bedingung](kausal.md) | [Exakte Identitäten](antwort.py) |
| Stimmen die Rechnungen für einen und zwei Ausgänge überein? | [Vorwärtsversuch](kausal.md) | [168 Eingaben, 504 Abschlüsse](versuch.py) |
| Welche Rolle spielt die ursprüngliche Regel für einen Ausgang? | [Grundform und Paarregel](kausal.md) | [Alle drei Bereiche in N26](grund.py) |
| Was erlauben die stationären Gleichungen allein? | [V0 und V1](zeugen.md) | [Vier Existenznachweise](zeugen.py) |
| Welche Angaben fehlen an 3? | [Uhr und Ausgangsflüsse](uhr.md) | [Uhrprüfung](uhr.py) |
| Was lässt sich bei 19 aus den Flüssen ablesen? | [Zerlegung und Informationsbedarf](fluss.md) | [Gewichtsprüfung](fluss.py) |

[Rechenprotokoll](Lauf.txt) · [Referenzprotokoll](Referenzlauf.txt) · [Gesamtprüfung](verify.py) · [Teilprüfungen](pruefung.py) · [Anzeigetest](anzeige_test.py) · [PDF-Quelle](bericht.py)
