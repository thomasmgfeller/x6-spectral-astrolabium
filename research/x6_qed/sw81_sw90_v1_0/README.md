# X6-QED SW81–SW90 · Zwei Register am Komparator

**SW85 STOP für G. SW90 HOLD für die experimentelle Vorbereitung.** Der Abstand von 32 µs hält die Zeitgrenze im Modell ein. Beim Übergang des Signals kann Q noch den alten Wert sehen, während P bereits den neuen übernehmen müsste. Hält P genau dann den alten Wert, stimmen beide Aufzeichnungen überein. Ein einziger Haltefehler genügt.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw81_sw90_v1_0/index.html#de) · [PDF](X6_QED_SW81_SW90.pdf) · [Offline-Prüfpaket](X6_QED_SW81_SW90_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

| Schritt | Befund |
|---|---|
| [SW81](Pruefplan.md) | [G vorab festgelegt](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/7ed4559b2d26131b7f1f58f68f278bd6d50a6b65) auf Basis von #708 |
| [SW82](SW82.md) | 49 ps Obergrenze bei höchstens 2 ps Zusatz, 1 ps Reserve |
| [SW83](SW83.md) | Einzelnes Halten an Adresse 25 erkannt, bei Versatz an 24 oder 27 übersehen |
| [SW84](SW84.md) | [Gegenprobe](SW84_Kritik.md), drei öffentliche Serien, gesonderte Variante mit 36 000 IDs, [Nachweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/d19c68f50faa7f0a382da44f1aab19081456e540) |
| [SW85](SW85.md) | [STOP](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/2cdb2c45cfead0fb9d59ede06566ac3118d41e06) wegen Verletzung der Bitpflicht |
| SW86 Robustheit | NOT_RUN |
| SW87 Lastgrenzen | NOT_RUN |
| SW88 FPGA | NOT_RUN |
| SW89 Blindtest | NOT_RUN |
| SW90 | HOLD für Hardware und Labor |

## SW90 · Was muss die nächste Kontrolle unterscheiden?

Die beiden Abtastzeiten können eine Flanke einschliessen. Zu prüfen wäre ein unabhängiger Hinweis auf einen Übergang im gesamten Unsicherheitsfenster um die P-Probe. Kann er vor Freigabe alle zweideutigen Fälle sperren und dabei die isolierten Kontrollimpulse von SW61 im gesamten Toleranzband erhalten? Dazu müssen auch Last, Auflösung, Erholung und gemeinsame Ausfälle dieser Beobachtung berücksichtigt werden. Eine weitere Kopie derselben gespeicherten Folge liefert keinen solchen Hinweis.

Die Ergebnisse betreffen ausschliesslich elektrische Modelle und deterministische Simulationen. Die 20 gefundenen Beispiele tragen keine Wahrscheinlichkeitsaussage. Es wurde keine falsche elektrische Zuordnung oder falsche SW16-Wertung nachgewiesen. Die frühere Teilsynthese SW68 bleibt unverändert. Keine neue Synthese, Laborprüfung, Photonenaussage oder QKD-Freigabe.

## Reproduktion

Im Studienordner des Checkouts oder des entpackten ZIP mit Python 3.12.16 und Standardbibliothek. Öffentliche Vorgaben 6901–6903, keine Zufallsauswahl. Der Prüfer vergleicht die neu erzeugten Ergebnisse nach Normalisierung der Zeilenenden bytegenau.

- `python3 -IBS verify.py` rechnet SW82–84 samt Serien und kurzen F-Kontrollen erneut.
- `python3 -IBS verify.py --quick` verwendet die archivierten langen Serien und wiederholt Zeit, Flanken, Register und Suche.
- Zusätzlich im vollständigen Checkout im Vorgängerordner sw71_sw80_v1_0 mit `python3 -IBS verify.py` und in sw61_sw70_v1_0 mit `python3 -IBS verify.py --history` geprüft.

Die innere SHA256SUMS bindet die Studiendateien und reference.json mit den benötigten Vorgängern. Die äussere Liste enthält zusätzlich den ZIP-Hash. Ein vertrauenswürdiger Vergleichsstand ist erforderlich.
