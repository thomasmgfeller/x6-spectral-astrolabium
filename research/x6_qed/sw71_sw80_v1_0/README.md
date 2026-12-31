# X6-QED SW71–SW80 · Was zwei Speicher nicht erkennen

**SW75 STOP für Entwurf F. SW80 HOLD für die Umsetzung.** Alle 74 Taktmeldungen können zulässig sein, obwohl C das Zeitbudget verletzt. Getrennt davon können zwei übereinstimmende Speicher ein vor der Aufteilung verlorenes Bit nicht erkennen. Die elektrische Belegung bleibt in den gezeigten Beispielen korrekt.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw71_sw80_v1_0/index.html#de) · [PDF](X6_QED_SW71_SW80.pdf) · [Offline-Prüfpaket](X6_QED_SW71_SW80_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS) · [Status](status.json)

| Schritt | Nachweis |
|---|---|
| [SW71](Pruefplan.md) | [Vorabplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/0fe5cee50e56816de5dd99287a64f33e350b4ee9) für F nach #707 |
| [SW72](SW72.md) | 50,999750 ps bei 40 µs Abstand, 142 000 Überschreitungen pro Serie |
| [SW73](SW73.md) | 51 von 64 Plätzen bei 200 ns Anfangspause, 49 nachgelagerte Störungen gesperrt |
| [SW74](SW74.md) | [Gegenprobe](SW74_Kritik.md) mit identischen Aufzeichnungen, drei vollständige Serien, [Nachweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/dace53706ed8ff4ac913b378db1b49eed87e0e16) |
| [SW75](SW75.md) | [Bindendes STOP](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/ab1a032ee34460758208f72a9f2e00eac4a9de45) für F |
| SW76 | NOT_RUN · Robustheit |
| SW77 | NOT_RUN · Lastgrenzen |
| SW78 | NOT_RUN · FPGA-Umsetzung |
| SW79 | NOT_RUN · neuer Blindtest |
| SW80 | Abschluss und HOLD für Hardware und Labor |

## SW80 · Was offen bleibt

Welche unabhängige Beobachtung kann die Übernahme des Komparatorbits schon **vor** der ersten gemeinsamen Speicherstufe bestätigen, ohne den belasteten Knoten unzulässig zu verändern? Der nächste Entwurf müsste zugleich die zeitliche Reserve belegen. Bei den bisherigen Fehlergrenzen lässt höchstens 38 µs Markenabstand die kontinuierliche Hülle bei 50 ps enden. Genau 38 µs bietet dabei keine zusätzliche Reserve und beseitigt den Bitverlust nicht.

Alle Zahlen stammen aus Rechnung und deterministischer Simulation. Die 49 Sperrungen gelten für die ausgewählten Tests. Die Versuche liefern keine Ausfallwahrscheinlichkeit. Ein gemeinsamer A/B/C-Ersatz vor dem Binden und ein unbeschränkter Gleichlauf von Referenz und Messuhr bleiben ausserhalb der Garantie. SW65 und die frühere Teilsynthese SW68 bleiben unverändert. Keine neue Synthese, Laufzeitqualifikation, Messung von Photonen oder QKD-Freigabe.

## Reproduktion

Im Checkout oder im entpackten ZIP unter research/x6_qed/sw71_sw80_v1_0 mit Python ab 3.11, hier 3.12.16, ohne Zusatzpakete. Die Testfolgen sind durch die öffentlichen Laufnummern 6901–6903 festgelegt.

- `python3 -IBS verify.py` wiederholt alle neuen Rechnungen sowie serien64 und blind69 und vergleicht die JSON-Ausgaben bytegenau nach Zeilenendennormalisierung.
- `python3 -IBS verify.py --quick` berechnet Zeit und kurze Gegenprobe erneut und prüft die archivierten langen Läufe.
- Im Checkout wurde zusätzlich im Vorgängerordner `python3 -IBS verify.py --history` ausgeführt. Die historischen Komplettpakete sind separat erhältlich.

Die innere SHA256SUMS deckt die Studie ab. reference.json bindet die für diese Reproduktion beigefügten Vorgängerdateien. Die äussere SHA256SUMS umfasst zusätzlich das ZIP. Der Abgleich setzt einen vertrauenswürdigen Vergleichsstand voraus.
