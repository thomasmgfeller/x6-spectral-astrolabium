# X6-SCALE N819–N828 · Prüfarchiv

**N823 STOP.** Für zwei verschiedene Überlappungen fehlen zulässige, unterscheidbare Werte von Uhr und Gewicht am gemeinsamen Ort Z bei gleicher Anschlussvorschrift. [Einzelstatus](Entscheidung.md) · [Beschluss](N823.md) · [Herleitung](Herleitung.md)

## Wiederholung

Im entpackten Verzeichnis unter Linux mit Python 3.12 und Standardbibliothek ausführen. Keine Netzverbindung oder Installation nötig. Für jeden Rechenweg gilt eine Frist von 600 Sekunden.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

Ein PASS des Verifizierers bestätigt die Reproduktion einschliesslich des wissenschaftlichen STOP. Der Verifizierer prüft Dateibestand, SHA-256 und Laufdaten, berechnet die drei JSON-Befunde neu und vergleicht sie mit den gespeicherten Resultaten. Änderungen und eigene Auswertungen bitte ausserhalb des Prüfverzeichnisses speichern.

- [Prüfplan](Pruefplan.md) und [Laufdaten](lauf.json) dokumentieren Eingaben, Grenzen und Basisrevision.
- [leser.py](leser.py) zählt die Anschlüsse und prüft die vollständigen Gleichungen mit [kern.py](kern.py).
- [kontrolle.py](kontrolle.py) liefert unabhängige rationale Zertifikate. [Kontrolle](Kontrolle.md) und [Fachprüfung](Fachpruefung.md) erläutern die Gegenproben.
- [transport.py](transport.py) prüft die Symmetrien. [abgleich.py](abgleich.py) vergleicht beide Rechnungen und die Multiplizitäten.
- [Referenzen](Referenzen.md) dokumentiert die separat ausgeführten Tests der Vorgängerarchive. Sie sind für die Wiederholung dieses Pakets nicht erforderlich.

**English.** The verifier reproduces a STOP. None of the 1,980 direct pairs admits a stationary Z. All 2,232 admissible controls share exactly one parent. Changing the auxiliary connections changes the problem. The counts carry no probability measure.
