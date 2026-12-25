# X6-SCALE I1.36 · Welche Daten fehlen bei Ereignis 16?

25. Dezember 2026 · Interne Modellprüfung · **P3 HOLD**

Bei gleichem Schalter und identischer lokaler Vorgeschichte verlangen zwei zulässige Einstellungen der Hilfsuhren verschiedene Gewichte bei 16. Für 19 kann das Gewicht von 16 die fehlende Angabe liefern. Die Aussage gilt bei bekannter Präparation und festem Zweig.

[Bericht](X6_SCALE_I1_36.html) · [Rechner](X6_SCALE_I1_36.html#rechner) · [PDF](X6_SCALE_I1_36.pdf)

## Reproduktion

Rationale Schranken für 35 bzw. 37 Gleichungen. Eine zweite Newtonrechnung an 30 Punkten liefert Residuen unter 10⁻⁶⁰. Beide Verfahren nutzen dieselben Ausgangsgleichungen.

Im vollständig entpackten Ordner `X6_SCALE_I1_36` mit Python 3.12 ausführen

```sh
python3 -IBS verify.py
```

Der Prüfer verwendet die Standardbibliothek, kontrolliert SHA-256 und wiederholt die Rechnungen einschliesslich der [Referenz I1.35](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7288be71c7bfac1b40a574c1db7093c71d047368/research/rax_cqg/dust_collapse/x6_scale_i1_35_v1_0/). SHA-256 des in `ref/` entpackten Referenzarchivs ist `105dcb8891b71d076627cfe6296fb3b37f086d665042b76a240dc21d142b1fff`. Externe Links im Bericht sind für die Prüfung entbehrlich. PASS bestätigt die Reproduktion einschliesslich negativer Befunde. Externe Replikation und physikalische Bestätigung stehen aus.

- [a36 · Herleitung](pruefung/a36/Herleitung.md) · [Code](pruefung/a36/test.py) · [Ausgabe](pruefung/a36/Lauf.txt)
- [a36check · Herleitung](pruefung/a36check/Herleitung.md) · [Code](pruefung/a36check/test.py) · [Ausgabe](pruefung/a36check/Lauf.txt)
- [Rationale Grenzen](pruefung/a36/bounds.json)

[Gesamtprotokoll](pruefung/Lauf.txt) · [Prüfsummen](SHA256SUMS)

[Prüfpaket](X6_SCALE_I1_36_Pruefpaket.zip)
