# X6-SCALE N899–N908 · Offline

ZIP vollständig entpacken und in diesem Ordner mit Python ab 3.11 ohne Zusatzpakete ausführen.

    python -IBS verify.py

Der Test prüft die Prüfsummen und berechnet alle zwölf JSON-Ergebnistabellen in getrennten Prozessen neu. Bis zu drei lokale Prozesse laufen gleichzeitig. Nur ein vollständiger Durchlauf mit Exitcode 0 bestätigt die Reproduktion, einschliesslich negativer Ergebnisse. [Prüfplan](Pruefplan.md) · [Entscheid](N903.md) · [Ergebnisse](Entscheidung.md)

Extract all files, then run the command above with Python 3.11 or later. The replay checks the file list and hashes, reproduces the two independent calculations and the subsequent tests including the third-stage counterexample. A successful replay does not imply that every hypothesis passed.
