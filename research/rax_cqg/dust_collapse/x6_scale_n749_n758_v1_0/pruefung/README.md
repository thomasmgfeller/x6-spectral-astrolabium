# N749–N758 nachrechnen

Das ZIP entpacken und im Verzeichnis X6_SCALE_N749_N758 ausführen

    python3 -IBS verify.py

CPython 3.12.16 unter Linux, nur Standardbibliothek, kein Netzwerk oder Zufall. Der Prüfer kontrolliert die Dateiliste, SHA-256 und die Abschnitte N749 bis N758. Er kopiert den Code in ein temporäres Verzeichnis, erzeugt fünf Datensätze neu und vergleicht die unabhängigen Zählungen. Ein PASS betrifft die Reproduktion. Die physische Entscheidung steht in [Entscheidung.md](Entscheidung.md).

| Programm | Daten | Zweck |
|---|---|---|
| [ordnung.py](ordnung.py) | [ordnung.json](ordnung.json) | Bijektion und statische Modellwerte auf dem unveränderten [Kern](kern.py) aus [N748](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f5dd61689c4d89b02dd0c7d5e39f49d9b8ccd6ad/research/rax_cqg/dust_collapse/x6_scale_n739_n748_v1_0/pruefung) |
| [symmetrie.py](symmetrie.py) | [symmetrie.json](symmetrie.json) | Erzeuger, obere Schranken und Einbettungen der Vergangenheit |
| [runden.py](runden.py) | [runden.json](runden.json) | Mengen von Paarungen, Stabilisatoren, Zählung erfolgreicher Bündel und Schnitte |
| [kontrolle.py](kontrolle.py) | [kontrolle.json](kontrolle.json) | Direkte Prüfung aller 9! Einfügungen, Tausche und Zähler |
| [schnitt.py](schnitt.py) | [schnitt.json](schnitt.json) | Freie Zwischenklassen und Multimengen der Tripel |

Indizes in den Ordnungen beginnen bei null. Die Tauschgrenzen im Protokoll zählen ab eins. Der Code eines Zwischenstands enthält neun Ziffern in Zeilenfolge. Die ASCII-Buchstaben der Paarungen und die Konditionierung auf den gemeinsamen Abschluss sind in der [Herleitung](Herleitung.md) erklärt.

[Prüfplan](Pruefplan.md) · [Laufdaten](lauf.json) · Code unter Apache-2.0, siehe [LICENSE](LICENSE) und [NOTICE](NOTICE).
