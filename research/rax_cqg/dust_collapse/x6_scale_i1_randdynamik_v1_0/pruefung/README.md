# I1.11 · Mathematische Nachweise und Prüfprogramme

[Übersicht](../README.md) · [Bericht](../X6_SCALE_I1_Randdynamik.pdf) · [Vier Uhren ausprobieren](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/X6_SCALE_I1_Randdynamik.html) · [Vollständiges ZIP](../X6_SCALE_I1_Randdynamik_Pruefpaket.zip)

Diese Leseansicht verlinkt die Vorarbeiten im Stand von [I1.10 aus #607](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/607). Für die vollständige Nachrechnung das ZIP entpacken und im entpackten Ordner **python3 -IBS verify.py** ausführen. Dort sind alle Vorstufen im Ordner **ref** enthalten. Die [Prüfsummen](SHA256SUMS) dieser Leseansicht schliessen auch die Unterverzeichnisse ein.

| Frage | Nachweis | Programm |
| --- | --- | --- |
| Wo ist eine späte Wahl möglich? | [Wege und Symmetrien](orte/schalterorte.md) | [Schaltorte](orte/schalterorte.py) |
| Welche Eltern sind mit einem einzigen veränderlichen Eingang vereinbar? | [Antwort der Randwirkung](rand.md) | [Alle Vorgängermengen](antwortkanal.py) |
| Wie viele Uhren braucht der gemeinsame Test? | [Vier Uhren bei verschiedenen Anregungen](rand.md) | [Auswahl und Minimalität](vier.py) |
| Können alle vorbereiteten Fälle fortgesetzt werden? | [Mechanischer Teiler](rand.md) | [Drehung und Vorwärtsversuch](teiler.py) |
| Kann ein Bit die Abweichung anzeigen? | [Kalibrierter Zeiger](leser/leser.md) | [Rückwirkung](leser/leser.py) |
| Was folgt aus der Wirkung allein? | [Symmetrisches Gegenbeispiel](mass/endmass.md) | [Normierung](mass/endmass.py) |

[Rechenprotokoll](Lauf.txt) · [Referenzprotokoll](Referenzlauf.txt) · [Gesamtprüfung](verify.py) · [Teilprüfungen](pruefung.py) · [Anzeigetest](anzeige_test.py) · [PDF-Quelle](bericht.py)
