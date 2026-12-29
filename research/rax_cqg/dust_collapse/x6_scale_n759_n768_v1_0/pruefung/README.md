# N759–N768 reproduzieren

Das ZIP entpacken und im Verzeichnis X6_SCALE_N759_N768 ausführen

    python3 -IBS verify.py

CPython 3.12.16 auf Linux. Standardbibliothek, keine Netzwerkzugriffe, kein Zufall. Der Prüfer validiert die Dateiliste und SHA-256, kopiert den Code in ein temporäres Verzeichnis, erzeugt die vier JSON-Datensätze neu und vergleicht sie byteweise sowie inhaltlich. Die äussere SHA256SUMS im Studienordner sichert zusätzlich das ZIP und den PDF-Bericht.

| Code | Ergebnis | Inhalt |
|---|---|---|
| [kegel.py](kegel.py) | [kegel.json](kegel.json) | Vergangenheiten und Zeitschwellen |
| [wirkung.py](wirkung.py) | [wirkung.json](wirkung.json) | Intervallrechnung auf 512 Teilmengen und Antwort |
| [polynom.py](polynom.py) | [polynom.json](polynom.json) | Rationale Koeffizienten und unabhängige Matrixkontrolle |
| [kontrolle.py](kontrolle.py) | [kontrolle.json](kontrolle.json) | Externe Zählerfolgen, Ablesungen, Kanäle und Umbenennungen |

[kern.py](kern.py) ist unverändert aus PR #679 übernommen. Nur die importierten Gleichungen werden verwendet. Alle Kennzahlen beziehen sich auf die in der [Herleitung](Herleitung.md) angegebenen Bedingungen. Ein bestandener Test bestätigt die Reproduktion.

[Prüfplan](Pruefplan.md) · [Laufdaten](lauf.json) · [Entscheidung](Entscheidung.md) · Apache-2.0 mit [LICENSE](LICENSE) und [NOTICE](NOTICE).
