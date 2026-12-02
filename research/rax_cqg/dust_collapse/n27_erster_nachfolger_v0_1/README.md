# Kann Materie hinter dem schweren Empfänger weiterlaufen?

CST-DUST · 2. Dezember 2026. Vier schwere N25-Anbindungen aus PR #438 werden bei ±1/1024 zusätzlichem Spielraum der alten inneren Rohuhren geprüft. Bei den acht archivierten Randuhren und Randgewichten, unveränderten alten Positiv-/Nullsektoren und demselben Kopplungsrechteck ist jede nichtleere endliche Fortsetzung mit ausschliesslich positiven neuen Orten strikt nach dem Empfänger b ausgeschlossen. Dafür genügt die Dichtegleichung eines minimalen neuen Ortes. Die Uhr von b darf beide algebraischen Wurzeln annehmen.

Werden leere Orte mit frei variierter Uhr zugelassen, scheitern ebenfalls alle 600 N27-Anbindungen mit zwei neuen Orten. Bei drei neuen Orten bleibt als einzige interne Form eine Kette mit den Gewichten (0, positiv, positiv). Der nötige Ausgangsstrom an b ist in dieser Form negativ. Für alle 1 200 mit der alten Ordnung verträglichen Anbindungen dieser Kette sind die ersten Feldbedingungen geprüft.

| Alte Zukunft des Seitenorts a | N28-Anbindungen | Ausschluss über D₁₈ | Zusätzliche Ausschlüsse über lineare Uhrbedingungen | Weitere über Polynomtest | Offen |
|---|---:|---:|---:|---:|---:|
| 9, 10 | 300 | 0 | 283 | 2 | 15 |
| 8, 9, 10 | 300 | 0 | 276 | 3 | 21 |
| 7, 8, 9, 10 | 300 | 0 | 273 | 5 | 22 |
| 7, 8, 9, 10, 18 | 300 | 300 | 0 | 0 | 0 |
| **Gesamt** | **1 200** | **300** | **832** | **10** | **58** |

Die 58 verbleibenden Anbindungen sind einzeln im Ergebnisregister aufgeführt. Für keine davon ist eine stationäre Lösung nachgewiesen. Der vierte Ursprung scheitert bereits an einer positiven alten Dichtezeile bei 18 und damit für jede rein spätere Erweiterung. Die drei leichten Fälle waren bereits in PR #438 für beliebige rein spätere Ergänzungen ausgeschlossen. Andere N25-Ursprünge, seitlich eingefügte Orte und veränderte Randpräparationen sind eigene Fragen.

**P3 bleibt auf HOLD.** Die acht physischen Pilotradien und die 60 P3-Prüfpunkte stehen auf `NOT_RUN`.

## Nachrechnen

Python ab Version 3.10 und die Standardbibliothek genügen. Im entpackten Verzeichnis ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py --mit-vorlauf
```

Der Vorlauf prüft das unveränderte Paket aus PR #438 und dessen Vorgänger. Der neue Lauf berechnet die Intervallbeweise, die Ordnungszählungen und die Zertifikate erneut. Er vergleicht das gesamte Ergebnisregister byteweise. Die geprüften Annahmen, Beweise und Zählkonventionen stehen in der [Herleitung](Herleitung.md). Die Datei [Offene_N28.json](Offene_N28.json) gibt für jeden verbleibenden Fall die drei alten Vergangenheiten an.

[Veröffentlichter Ausgangsstand auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/438)
