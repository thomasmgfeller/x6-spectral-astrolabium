# X6-SCALE I1.38 · Was gleicht ein Randterm aus?

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Eine freie Achse überträgt einen vorbereiteten Wert. Eine gemeinsame Randfunktion hebt den Wirkungsbeitrag und alle ersten Antworten auf der Bahn auf. Die Energie muss ein Geber bereitstellen. Die mechanische Präparation bleibt offen.

[Bericht](X6_SCALE_I1_38.html) · [Rechner](X6_SCALE_I1_38.html#rechner) · [PDF](X6_SCALE_I1_38.pdf)

## Reproduktion

Exakte Variation vor dem Einsetzen der Bahn. Sechs Umbenennungen der markierten Kette und Kontrolle beider Referenzstämme.

Im vollständig entpackten Ordner `X6_SCALE_I1_38` mit Python 3.12 ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer verwendet die Standardbibliothek, kontrolliert SHA-256 und wiederholt die Rechnungen einschliesslich der [Referenz I1.35](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/). SHA-256 des in `ref/` entpackten Referenzarchivs ist `105dcb8891b71d076627cfe6296fb3b37f086d665042b76a240dc21d142b1fff`. Externe Links im Bericht sind für die Prüfung entbehrlich. PASS bestätigt die Reproduktion einschliesslich negativer Befunde. Externe Replikation und physikalische Bestätigung stehen aus.

- [a38 · Herleitung](pruefung/a38/Herleitung.md) · [Code](pruefung/a38/test.py) · [Ausgabe](pruefung/a38/Lauf.txt)

[Gesamtprotokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)

[Prüfpaket](X6_SCALE_I1_38_Pruefpaket.zip)
