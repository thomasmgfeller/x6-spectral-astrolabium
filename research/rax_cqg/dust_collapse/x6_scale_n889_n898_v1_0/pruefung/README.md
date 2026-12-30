# N889–N898 · Reproduktion ohne Netzwerk

Das Archiv in ein leeres Verzeichnis entpacken. Im Ordner X6_SCALE_N889_N898 mit Python ab 3.11 und eingeschalteten Assertions ausführen.

    python -IBS verify.py

Standardbibliothek, keine Installation. Der Lauf kann mehrere Minuten dauern. PASS bedeutet erfolgreiche Reproduktion des STOP-Befunds. Die Argumente zu Symmetrie, Eindeutigkeit, Symmetriereduktion und Einhüllung sind zusätzlich im Text zu prüfen.

* [Plan](Pruefplan.md), [frühere Fehler](Rekonstruktion.md), [Mechanik](Algebra.md)
* [Taylorverfahren](Einschluss.md), [zweite Rechnung](Probe.md), [Fachprüfung](Fachpruefung.md)
* [N893](N893.md) und [N898](Entscheidung.md)

Die unveränderten Dateien kern.py sowie motor, kontrolle, fehler und dritte mit ihren JSON-Daten stammen aus [N879–N888](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/ede11a0331ef4ed4cf12a2391cbaf8dbcd655aae/research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/pruefung). Die neuen Programme alt, paar, probe, folge und zeugen geben ihre Referenzdaten jeweils als JSON aus. abgleich.py vergleicht die Zahlen. lauf.json hält Dateien und Beschlussfolge fest.

English. Extract into an empty directory and use the command above. Successful verification reproduces the negative result. No network or third-party dependencies are needed.
