# CST-DUST · Transfer der Randsteuerung und Messauflösung

Der Versuch prüft, wie genau der lokale Staubstrom bekannt sein muss, damit beide Empfängeranschlüsse den vorgegebenen Skalarfeldwert erreichen. 16 neue stationäre Präparationen wurden auf denselben beiden Grundgeometrien wie bei der Eichung berechnet. Vor jedem Test wurden die jeweilige Leserregel und ihre Eichdaten per SHA-256 festgehalten.

| Leser und Testserie | Zielwert am Nennwert | Garantiert bei Fehler bis 1/1024 pro normierter Messgrösse |
| --- | ---: | ---: |
| Bisherige Eichung auf Serie 21, Testserie 22 | 1 von 4 | 0 von 4 |
| Bisherige Eichung auf Serie 21, Testserie 23 | 0 von 4 | 0 von 4 |
| Richtung des frühen Staubstroms, Testserie 24 | 4 von 4 | 4 von 4 |
| Richtung des frühen Staubstroms, Testserie 25 | 4 von 4 | 2 von 4 (beide `light`) |

In der nachträglichen Auslegung ist die Steuerung bei einem absoluten Fehler bis 0,000493 für alle 26 katalogisierten Präparationen, alle sieben geprüften Parameter und beide Empfängeranschlüsse garantiert. Bei 0,000494 können N23-heavy und N26-heavy aus Testserie 25 an allen 18 Stellplätzen dieselben Werte melden und benötigen dennoch unvereinbare Befehle. Der genaue optimale Grenzwert zwischen den beiden geprüften Zahlen ist offen.

**P3 steht auf HOLD.** Die acht Pilotradien und 60 P3-Prüfpunkte stehen auf `NOT_RUN`.

[Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/transfer_und_messaufloesung_v0_1/CST_DUST_Transfer_und_Messaufloesung.html) · [Auflösungsregister](Aufloesungsregister.json.gz) · [Offline-Prüfpaket](../packages/CST_DUST_Transfer_und_Messaufloesung_Pruefpaket.zip) · [Vorherige Randpräparation](../randpraeparation_aus_staubstrom_und_uhr_v0_1/)

## Reproduktion

Im entpackten ZIP oder in diesem Verzeichnis ausführen. Der Prüflauf wurde mit Python 3.12, SymPy 1.14 und mpmath 1.3 durchgeführt.

```sh
python3 -B wiederholen.py
```

Das Programm prüft die SHA-256-Summen und berechnet die sechs Rechenschritte sowie die Ergebnisregister offline erneut.
