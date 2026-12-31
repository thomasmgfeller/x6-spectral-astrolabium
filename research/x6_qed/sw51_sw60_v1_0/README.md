# X6-QED SW51–SW60 · Pulsverlauf und unabhängige Breitenmessung

**SW55 PASS im elektrischen Modell D. SW60 HOLD für Hardware und Labor.** Eine zulässige stille Verfälschung eines beliebigen Zweigs ändert die freigegebene Belegung nicht. Gemeinsamer Austausch der beiden neuen Messketten kann das Ergebnis verfälschen.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw51_sw60_v1_0/index.html#de) · [PDF](X6_QED_SW51_SW60.pdf) · [Prüfpaket](X6_QED_SW51_SW60_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

| Schritt | Ergebnis |
|---|---|
| [SW51](Pruefplan.md) | [Vorabplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/83b0fcafd00396bdb86e59b18748b5def4939bbf) für fünf Leitungen und sechs Fehlerpfade |
| [SW52](SW52.md) | Abtastung, Flankenpaare und Laständerung modelliert |
| [SW53](SW53.md) | Unabhängige Schranken über kontinuierliche Eingaben |
| [SW54](SW54.md) | [Kritische Suche](SW54_Kritik.md), historische STOP-Fälle reproduziert, vollständige Serien geprüft. [Nachweise vor SW55](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/1635a23c326dbd1cac0d3740b30cb4c186740d8f) |
| [SW55](SW55.md) | [PASS](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e2b9e7d41d1cd579c3d3e199b3384bffc47cfd6e) für die elektrische Belegung unter SW51 |
| [SW56](SW56_SW58.md) | 6 144 Einzelkontrollen angenommen und 6 144 Paare gesperrt |
| [SW57](SW56_SW58.md) | Statistische Grenze unter Unabhängigkeitsannahmen, reale Fehlerrate offen |
| [SW58](SW56_SW58.md) | 68 500 760 Byte für vier Bänke über fünf Leitungen. FPGA-Umsetzung offen |
| [SW59](SW59.md) | [Blindplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/6fdb3fd43eb28f05d9e130e8a21f0dee1e93c31f) erfüllt, 108 000 von 108 000 Werten korrekt |
| SW60 | Abschluss mit HOLD für Hardware und Experiment |

## Nächste Forschungsfrage

Wie lassen sich gemeinsame Fehler von A und B mit einer unabhängigen Diagnose der Versorgung, Epoche und Speicherwege vor Bindung erkennen? Der wichtigste Gegenversuch bleibt der gleichzeitige Ersatz beider Aufzeichnungen bei zwei elektrischen Querungen. Die Annahme fester Rechteckquellen bei definierter Last ist gesondert zu überprüfen. Vom Soll-START über die elektrische Anregung bis zur Emission und zur Detektion bleiben weitere Übergänge unbelegt. SW05, SW15, SGNCv007, QEDR0001, C0, CHSH und X6-SCALE behalten ihre bisherigen Geltungsbereiche.

## Offline prüfen

Im Studienordner oder im entpackten ZIP mit Python ab 3.11 und Standardbibliothek `python3 -IBS verify.py` ausführen. Der Prüfer wiederholt sechs Programme, vergleicht die JSON-Ergebnisse bytegenau und kontrolliert alle Prüfsummen. Mit `python3 -IBS verify.py --history` zusätzlich die unveränderten SW24-, SW34- und SW44-Serien erzeugen. Die [Referenzliste](reference.json) bindet die Abhängigkeiten auf dem Stand von [PR #705](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/006f45d82794950c357a48c38de32ea9d1ed8763/research/x6_qed). Die äussere Liste erfasst zusätzlich das ZIP. Prüfsummen sichern den Vergleich mit einem bekannten Stand. Die externe Verwahrung bleibt eine Vertrauensannahme.
