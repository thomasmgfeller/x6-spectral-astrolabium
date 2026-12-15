# CST-DUST · Gewichtsunterschied zwischen Ereignis 8 und 9

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhrenkontrast_8_9_v0_1/) · [Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhrenkontrast_8_9_v0_1/pruefung/X6_Uhrenkontrast.html) · [Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_uhrenkontrast_8_9_v0_1/X6_Uhrenkontrast_Pruefpaket.zip)

**15. Dezember 2026.** Die [Randstudie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533) fand eine offene Reaktion auf den Gewichtstausch zwischen 8 und 9. Wie lässt sich dieser Unterschied aus der markierten X6-Dynamik rekonstruieren, wenn die beiden Gewichte unbekannt sind?

Auf dem isolierten Weg 7–8–9 liefern die beiden positiven Mischantworten der Wirkung Leitwerte. Ihre Kehrwerte sind additive Widerstandslängen. Der [Übereinstimmungssatz](pruefung/X6Mess/Modell.lean) verknüpft den Längenkontrast mit einer Auslese aus acht Wirkungswerten und einer Rekonstruktion aus Uhrzeiten. Für die Zeitmessung benötigt man die Kopplungen, die Bedingungen an den Bezugsuhren und einen regulären Gleichungsblock.

$$
C_{89}=\frac{\ell_{89}-\ell_{78}}{\ell_{89}+\ell_{78}}
=\frac{w_8-w_9}{w_8+w_9}.
$$

| Referenz | Kontrast aus den Uhrzeiten | Mehrgewicht bei 9 gegenüber 8 |
| --- | ---: | ---: |
| N25 | −0,09777940 | 21,68 % |
| N26 | −0,11022787 | 24,78 % |

## Gegenproben und Grenzen

In allen 47 zulässigen Fällen des [Tauschversuchs](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhrenkontrast_8_9_v0_1/pruefung/X6_Uhrenkontrast.html#s5) stimmen beide Uhrenauslesen und die Wirkungsprobe mit der Vorgabe überein. 18 Lösungen haben das grössere Gewicht bei 9, 16 zeigen Gleichstand, 13 das grössere Gewicht bei 8. Sieben weitere lokale Lösungen haben negative Gewichte und sind in den [Rohdaten](pruefung/Stationaer.json) ausgewiesen.

Die Modellzeiten bei 17 und 20 fallen in beiden Referenzen bei Rundung auf 20 Nachkommastellen zusammen. Der reine Uhrenleser sperrt dann die Ausgabe. Mit dem zusätzlichen exakten Verhältnis w₇/w_T genügen acht Nachkommastellen für die Zuordnung auf dem geprüften Raster. Eine unabhängige physikalische Eichung fehlt.

**P3 bleibt auf HOLD.** Die zusätzliche direkte Kopplung 7→9 macht die Dreierform indefinit. Die lokale Widerstandsmetrik liefert damit noch keine Raumzeitmetrik. Der reine Uhrenleser benötigt die ganze Geschichte. Bei identischen Gewichten können ausserdem unterschiedliche Gegenreaktionen am Rand erforderlich sein.

## Prüfung und Reproduktion

- [Elf neue Lean-Module](pruefung/X6Mess/) mit 109 Sätzen, darunter die [Wegmetrik](pruefung/X6Mess/Laenge.lean), die [Zeitrekonstruktion](pruefung/X6Mess/Volumen.lean) und die [Zertifikate der gerundeten Referenzen](pruefung/X6Mess/Zertifikat.lean).
- [Axiomenprotokoll](pruefung/Axiome.txt) · [Prüflauf](pruefung/Prueflauf.txt) · [Anleitung](pruefung/README.md). Python prüft die Lösungsintervalle, die Fehlerschranken und die [Ergebnistabelle](pruefung/Tausch.json) mit ganzen Zahlen und Brüchen.
- [Prüfsummen der Veröffentlichung](SHA256SUMS) · [Prüfsummen des Pakets](pruefung/SHA256SUMS). Das ZIP enthält das unveränderte Ausgangsarchiv aus [#533](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533). Die Referenzlösungen stammen aus [#527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527).

Für den vollständigen Lauf mit Elan, Git und Python 3.12 oder 3.13 im Verzeichnis `pruefung/` oder im entpackten Ordner `X6_Uhrenkontrast/` starten.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

SHA-256 des Prüfpakets ist `0a3aa87ecf495b7c0e850a639821ffe31db8459a36a8512d129836ec72c0521c`.
