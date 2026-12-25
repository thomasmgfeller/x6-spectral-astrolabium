# X6-SCALE I1.37 · Wie viele Bit braucht die Vorhersage?

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Bei bekanntem Quellenanteil genügen 16 Bit für beide Gewichte mit einem absoluten Fehler von höchstens 10⁻¹¹. Fehlt der Quellenanteil bei 19, braucht der Leser trotz exaktem Gewicht bei 16 noch vier Bit. Die beiden Versuche haben verschiedene Eingaben.

[Bericht](X6_SCALE_I1_37.html) · [Rechner](X6_SCALE_I1_37.html#rechner) · [PDF](X6_SCALE_I1_37.pdf)

## Reproduktion

Die Schranken folgen aus den Ableitungen über beide Parameterbereiche. Zusätzlich prüft der Code 131 072 Codierzellen für die gemeinsame Übermittlung.

Im vollständig entpackten Ordner `X6_SCALE_I1_37` mit Python 3.12 ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer verwendet die Standardbibliothek, kontrolliert SHA-256 und wiederholt die Rechnungen einschliesslich der [Referenz I1.35](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/). SHA-256 des in `ref/` entpackten Referenzarchivs ist `105dcb8891b71d076627cfe6296fb3b37f086d665042b76a240dc21d142b1fff`. Externe Links im Bericht sind für die Prüfung entbehrlich. PASS bestätigt die Reproduktion einschliesslich negativer Befunde. Externe Replikation und physikalische Bestätigung stehen aus.

- [a36 · Herleitung](pruefung/a36/Herleitung.md) · [Code](pruefung/a36/test.py) · [Ausgabe](pruefung/a36/Lauf.txt)
- [a37 · Herleitung](pruefung/a37/Herleitung.md) · [Code](pruefung/a37/test.py) · [Ausgabe](pruefung/a37/Lauf.txt)
- [a37rank · Herleitung](pruefung/a37rank/Herleitung.md) · [Code](pruefung/a37rank/test.py) · [Ausgabe](pruefung/a37rank/Lauf.txt)
- [Rationale Grenzen](pruefung/a36/bounds.json)

[Gesamtprotokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)

[Prüfpaket](X6_SCALE_I1_37_Pruefpaket.zip)
