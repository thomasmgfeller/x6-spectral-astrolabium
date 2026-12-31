# X6-QED SW41–SW50 · Der zweite Impuls zwischen zwei Proben

**31. Dezember 2026 · SW45 STOP für A · SW50 HOLD für die experimentelle Vorbereitung**

Der Speicher erkennt bei nominellen Werten die früheren kritischen Paare. Verschiebt man beide Datenimpulse um 250 ps, bleibt der Einbruch zwischen zwei Proben verborgen. Ein weiterer Test mit zwei START-Flanken zeigt den Fehler bei intakten Zweigen. Er ist für ein ganzes Intervall von Eingaben nachgewiesen.

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw41_sw50_v1_0/index.html#de) · [PDF](X6_QED_SW41_SW50.pdf) · [Prüfpaket](X6_QED_SW41_SW50_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Status](status.json)

| Schritt | Ergebnis |
|---|---|
| [SW41](Pruefplan.md) | [Vorabplan](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/e6995c99407364bb5872638350c09927bb721fde) für lokalen Minimumspeicher A |
| [SW42](SW42.md) | Knotenlast, Puffer, endliche Abtastung, Freigabe und Rückstellung im Modell |
| [SW43](SW43.md) | Rationale Schranken für ununterscheidbare Anregungen |
| [SW44](SW44.md) | 36 000 IDs, zwei getrennte Kollisionen und [unabhängige Suche](SW44_Kritik.md). [Nachweise](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/21bc03ceb64ebbd78a4cc717fddb567c1719a72a) |
| [SW45](SW45.md) | [STOP für A](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/23ae41531ffc437b5a808f318d0492b89a6d01e9) |
| SW46 | NOT_RUN · kein weiterer Robustheitslauf |
| SW47 | NOT_RUN · keine neue statistische Fehlergrenze |
| SW48 | NOT_RUN · keine FPGA-Anbindung |
| SW49 | NOT_RUN · kein Systemblindtest |
| SW50 | HOLD · keine Laborfreigabe |

## Nächste Frage

Die temporären Proben unterscheiden sich. Der leere Konfliktspeicher verliert diese Information. Könnte eine Schaltung, die zusätzlich die Dauer des hohen Pegels als Intervall bindet, die gezeigten Serien sicher trennen und einzelne gültige Pulse weiter zulassen? Auch deren Bandbreite, Last, Ausfälle und Unsicherheiten wären zu prüfen. Der Eingabebereich bleibt unverändert.

Die Ergebnisse gelten für ein synthetisches elektrisches Modell. Sie sind keine empirischen Fehlerraten. Ein planmässiger START belegt weder einen elektrischen Impuls noch die Emission eines Photons. Die Geltungsbereiche von SW05 und SW15 sowie QEDR0001, SGNCv007, C0, CHSH und X6-SCALE bleiben unverändert.

## Offline prüfen

Im Studienordner des Repositories oder des entpackten ZIP mit Python ab 3.11 und Standardbibliothek `python3 -IBS verify.py` ausführen. Der Prüfer wiederholt die unveränderten SW24- und SW34-Abgleiche sowie alle vier neuen Programme, vergleicht die JSON-Ergebnisse und verifiziert die Hashes. Die [Referenzliste](reference.json) bindet die öffentlichen Abhängigkeiten aus [PR #704](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/3210ca42c7c1ef512c15c238df05bb5713c67dda/research/x6_qed). Die äussere Prüfliste erfasst zusätzlich das ZIP. Prüfsummen belegen keine unabhängige Authentizität.
