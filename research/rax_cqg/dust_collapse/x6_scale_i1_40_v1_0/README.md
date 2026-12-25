# X6-SCALE I1.40 · Was lässt sich aus der Vergangenheit bestimmen?

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Die stationäre Referenz bleibt bestehen. Ein lokaler Generator kann bei identischem Eingang nicht alle verdeckt variierenden Randwerte treffen. Auch unabhängiger Zufall löst das Problem nicht. Die autonome Gesamtdynamik bleibt offen.

[Bericht](X6_SCALE_I1_40.html) · [Rechner](X6_SCALE_I1_40.html#rechner) · [PDF](X6_SCALE_I1_40.pdf)

## Reproduktion

Das Gesamtpaket wiederholt alle fünf Schritte einschliesslich Gegenrechnung, Rangtest und Wahrscheinlichkeitsgrenze.

Im vollständig entpackten Ordner `X6_SCALE_I1_40` mit Python 3.12 ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer verwendet die Standardbibliothek, kontrolliert SHA-256 und wiederholt die Rechnungen einschliesslich der [Referenz I1.35](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/). SHA-256 des in `ref/` entpackten Referenzarchivs ist `105dcb8891b71d076627cfe6296fb3b37f086d665042b76a240dc21d142b1fff`. Externe Links im Bericht sind für die Prüfung entbehrlich. PASS bestätigt die Reproduktion einschliesslich negativer Befunde. Externe Replikation und physikalische Bestätigung stehen aus.

- [a36 · Herleitung](pruefung/a36/Herleitung.md) · [Code](pruefung/a36/test.py) · [Ausgabe](pruefung/a36/Lauf.txt)
- [a36check · Herleitung](pruefung/a36check/Herleitung.md) · [Code](pruefung/a36check/test.py) · [Ausgabe](pruefung/a36check/Lauf.txt)
- [a37 · Herleitung](pruefung/a37/Herleitung.md) · [Code](pruefung/a37/test.py) · [Ausgabe](pruefung/a37/Lauf.txt)
- [a37rank · Herleitung](pruefung/a37rank/Herleitung.md) · [Code](pruefung/a37rank/test.py) · [Ausgabe](pruefung/a37rank/Lauf.txt)
- [a38 · Herleitung](pruefung/a38/Herleitung.md) · [Code](pruefung/a38/test.py) · [Ausgabe](pruefung/a38/Lauf.txt)
- [a39 · Herleitung](pruefung/a39/Herleitung.md) · [Code](pruefung/a39/test.py) · [Ausgabe](pruefung/a39/Lauf.txt)
- [a40 · Herleitung](pruefung/a40/Herleitung.md) · [Code](pruefung/a40/test.py) · [Ausgabe](pruefung/a40/Lauf.txt)
- [Prüfplan I1.39](pruefung/a39/Plan.md)
- [Rationale Grenzen](pruefung/a36/bounds.json)

[Gesamtprotokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)

[Prüfpaket](X6_SCALE_I1_40_Pruefpaket.zip)
