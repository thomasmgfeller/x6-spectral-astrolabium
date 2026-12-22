# I1.12 · Mathematische Nachweise und Prüfprogramme

[Übersicht](../README.md) · [Bericht](../X6_SCALE_I1_Reaktionskanal.pdf) · [Impulse vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/X6_SCALE_I1_Reaktionskanal.html) · [Vollständiges ZIP](../X6_SCALE_I1_Reaktionskanal_Pruefpaket.zip)

| Frage | Nachweis | Programm |
| --- | --- | --- |
| Was liefert die ursprüngliche Randwirkung? | [Vom Schnitt zu den Impulsen](kanal.md) | [Stationäre Lösungen](kanal.py) |
| Wie viele unabhängige Antworten bleiben bei festen Endzeiten? | [D1 und D2, endliche Änderungen und Fehlerschranken](kanal.md) | [Intervallnachweis](kanal.py) |
| Welche Rolle spielen die sieben offenen Randgrössen? | [Elimination im Inneren und tatsächliche Lasten](gesamt/rand.md) | [Rang und Vorzeichen](gesamt/rand.py) |
| Genügt Rang eins zur Auswahl der Eltern? | [Klassifikation und Gegenbeispiel](spalten/rang.md) | [Alle 221 694 Paare](spalten/rang.py) |
| Was ergibt sich bei stationär nachgestellter relativer Enduhr? | [Krümmung der effektiven Wirkung](reduktion/reduktion.md) | [Zusatztests mit und ohne Geräteterm](reduktion/reduktion.py) |

Die [Prüfsummen](SHA256SUMS) erfassen diese Leseansicht einschliesslich der Unterverzeichnisse. Die Verweise auf die Vorstufen führen zum Stand von [I1.11 aus #608](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/608). Das [Prüfpaket](../X6_SCALE_I1_Reaktionskanal_Pruefpaket.zip) enthält die vollständigen Vorstufen unter **ref**. Im entpackten Hauptordner führt **python3 -IBS verify.py** die gesamte Rechnung aus.

[Rechenprotokoll](Lauf.txt) · [Referenzprotokoll](Referenzlauf.txt) · [Gesamtprüfung](verify.py) · [Teilprüfungen](pruefung.py) · [Anzeigetest](anzeige_test.py) · [PDF-Quelle](bericht.py)
