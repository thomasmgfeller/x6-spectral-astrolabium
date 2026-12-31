# X6-QED SW31–SW40 · Warum zwei Zähler einen zweiten Impuls übersehen

**31. Dezember 2026 · SW35 STOP für Z · SW40 HOLD für die experimentelle Vorbereitung**

Der zusätzliche Vergleich fängt die 6-ns-Lücke von SW25 ab. Beim damaligen Doppel-START sinkt die Spannung jedoch nur für 185 ps unter die Schwelle. Beide Zähler verlangen 250 ps. Eine Serie mit 36 001 elektrischen START-Flanken liefert dieselben Aufzeichnungen wie eine mit 36 000. Das Gegenbeispiel gilt bereits für intakte Geräte im Modell.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw31_sw40_v1_0/index.html#de) · [PDF](X6_QED_SW31_SW40.pdf) · [Offline-Paket](X6_QED_SW31_SW40_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

| Schritt | Ergebnis |
|---|---|
| [SW31](Pruefplan.md) | [Vorabplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/345c2d326395b4bb4bf04bbc695871906b07b422) mit zwei getrennten Zählern je Leitung |
| [SW32](SW32.md) | Belastung, Freigabe, Speicher, Auslesung und Rückstellung als Modell |
| [SW33](SW33.md) | Rationale Schranken für eine Familie unerkannter Flanken im gesamten Schwellenband |
| [SW34](SW34.md) | Vergleich vollständiger Serien und [unabhängige Suche](SW34_Kritik.md) bei unterschiedlichen Schwellen. [Nachweisstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/d4a260166cabd21523d3077dd8482e964f2ce222) |
| [SW35](SW35.md) | [Bindender STOP](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/acbf8b82c00df49cb1621368d8474f7f41a92845) |
| SW36 | NOT_RUN · keine Restfehlergrenze |
| SW37 | NOT_RUN · keine neue statistische Regel |
| SW38 | NOT_RUN · keine FPGA-Freigabe |
| SW39 | NOT_RUN · kein neuer Systemblindtest |
| SW40 | HOLD · Z für die experimentelle Vorbereitung zurückgestellt |

## Was offen bleibt

Auch eine schnellere Wiederfreigabe allein reicht bei beliebigen zulässigen Schwellen nicht. Bei 3,15 ns Ansteuerabstand kann der Pegel zwischen den Impulsen unter 250 mV fallen und oberhalb beider niedrigeren Zählerschwellen bleiben. Die nächste Frage ist, ob eine zusätzliche Messung des Spannungsminimums mit dokumentierter Unsicherheit bei solchen Grenzfällen die Freigabe zuverlässig sperren kann. Sie müsste ihre eigene Belastung, Auflösung und Ausfallarten offenlegen und eindeutige Einzelimpulse weiter zulassen.

Die Arbeit enthält synthetische Gegenbeispiele ohne Schätzung der Häufigkeit. Aktive Elektronik, physische Rückstellung und Experiment sind offen. Die Aussagen aus SW05 und SW15 bleiben auf ihre Modelle begrenzt. Kein Nachweis von Emission, kausaler Nichtseparierbarkeit oder experimentellem Quantenvorteil. SGNCv007, QEDR0001, C0, CHSH und X6-SCALE bleiben unverändert.

## Offline nachvollziehen

Im entpackten Studienordner oder im Repository mit Python 3.11 oder neuer und Standardbibliothek `python3 -IBS verify.py` ausführen. Die [Referenzen](reference.json) stammen vom [Stand nach PR 703](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d7ddf778e566cfab4ef4b9c160a7b14a1b5454ec/research/x6_qed). Der Prüfer wiederholt den unveränderten SW24-Abgleich mit SW09, SW13, SW16 und SW19 sowie die vier neuen Programme. Er vergleicht JSON-Dateien und prüft Hashes. Die externe Prüfliste erfasst zusätzlich das ZIP. Die Prüfsummen sichern den Dateivergleich, keine unabhängige Authentisierung.
