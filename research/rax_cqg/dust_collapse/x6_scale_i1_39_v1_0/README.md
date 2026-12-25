# X6-SCALE I1.39 · Wo funktioniert lokales Wachstum?

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Zwei neue Ordnungen mit 27 und 28 positiv gewichteten Orten erfüllen die freien Gleichungen des reinen Staubterms. Auf den vier älteren Stämmen scheitert dieselbe Regel schon an der zweiten Schicht. Die neuen Beispiele haben eigene Randbedingungen.

[Bericht](X6_SCALE_I1_39.html) · [Rechner](X6_SCALE_I1_39.html#rechner) · [PDF](X6_SCALE_I1_39.pdf)

## Reproduktion

Prüfplan vor Auswertung festgelegt. Exakte Paarrechnung, Umbenennungen, Präfixvergleich und Wiederholung der beiden N22-Gegenbeispiele.

Im vollständig entpackten Ordner `X6_SCALE_I1_39` mit Python 3.12 ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer verwendet die Standardbibliothek, kontrolliert SHA-256 und wiederholt die Rechnungen einschliesslich der [Referenz I1.35](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/). SHA-256 des in `ref/` entpackten Referenzarchivs ist `105dcb8891b71d076627cfe6296fb3b37f086d665042b76a240dc21d142b1fff`. Externe Links im Bericht sind für die Prüfung entbehrlich. PASS bestätigt die Reproduktion einschliesslich negativer Befunde. Externe Replikation und physikalische Bestätigung stehen aus.

- [a39 · Herleitung](pruefung/a39/Herleitung.md) · [Code](pruefung/a39/test.py) · [Ausgabe](pruefung/a39/Lauf.txt)
- [Prüfplan I1.39](pruefung/a39/Plan.md)

[Gesamtprotokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)

[Prüfpaket](X6_SCALE_I1_39_Pruefpaket.zip)
