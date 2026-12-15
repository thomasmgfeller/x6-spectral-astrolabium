# CST-DUST · Was die frühe X6-Dynamik über die Gewichte bei 8 und 9 verrät

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randprognose_v0_1/) · [Prüfbericht mit Regler](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randprognose_v0_1/pruefung/X6_Randprognose.html) · [Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_randprognose_v0_1/X6_Randprognose_Pruefpaket.zip)

**15. Dezember 2026.** Die Zeitbilanz der [Randdynamik aus #536](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/536) schliesst eine positive Fortsetzung der unveränderten frühen Werte aus [#527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527) in beiden Ordnungen aus. Mit bereits auf den Rand reagierenden Ausgangszuständen lässt sich dagegen die Gewichtsänderung bei einer neuen Vorgabe W ohne erneute Anpassung vorhersagen.

## Warum die alten Werte keine positive Fortsetzung erlauben

Wenn man die Zeitgleichungen von 7 bis 10 summiert, heben sich die inneren Kräfte auf. Zusammen mit fünf früheren Gleichungen folgt R = 8 D w₈. Dabei lassen sich R und D aus der Vergangenheit bis einschliesslich 7 bestimmen. Die drei Randdaten, die Steifigkeit und die Trägheit fallen aus dieser Beziehung heraus.

| Erzwungene Werte unter der neuen Bilanz | N25 | N26 |
| --- | ---: | ---: |
| D | 0,450897304 | 0,450897199 |
| R | −0,201039295 | −0,201750253 |
| w₈ | −0,055733116 | −0,055930225 |

Die archivierten Gewichte selbst sind positiv. Selbst bei unabhängigen Änderungen der 26 variablen frühen Werte um jeweils höchstens 9,5 · 10⁻⁸ bleibt der Widerspruch bestehen. Eine zusätzliche Reaktion allein in der sechsten Bilanz müsste in der [Vorzeichenkonvention des Berichts](pruefung/Nachweis.md) grösser als 0,201 sein.

## Wann eine Vorhersage gelingt

Aus 16 Uhren und 10 Gewichten jeder der zwölf neu ausgewerteten stationären Ausgangslösungen rekonstruieren wir die drei Randdaten, die Steifigkeit und die Trägheit. Bei einer Änderung von W an Ereignis 3 bleiben diese fünf Parameter fest. Die Vergleichsrechnung löst anschliessend die vollständigen Gleichungen.

- In allen **16 zulässigen Vergleichen** stimmt das Vorzeichen von Δ = w₉−w₈. Der absolute Fehler bleibt unter 2,58 · 10⁻¹⁹. In 12 weiteren Fällen liegt die grösste Stellkraft über 10⁻⁷. Sie bleiben als verworfene Kontrollen dokumentiert.
- Bei gezielt gleichen Ausgangsgewichten für W = 2048 trägt in beiden Ordnungen bei W = 2042 Ereignis 8 mehr Gewicht und bei W = 2054 Ereignis 9.
- Die Auswertung verwendet synthetische Daten mit 30 Nachkommastellen. Die Ausgangszustände enthalten bereits die Rückwirkung des Randes. Vier Vergleichspunkte waren aus #536 bekannt. Die unabhängige Herleitung aus reinen Anfangsdaten bleibt offen. **P3 bleibt auf HOLD.**

## Nachweise und Reproduktion

Lean 4.24.0 und Mathlib prüfen 58 neue Sätze. Die ganzzahlige Kontrolle der 28 gerundeten Tabellenzeilen erfolgt im Lean-Kernel. Python prüft mit rationaler Arithmetik die konkreten Eingabedaten und die engeren numerischen Schranken.

- [Zeitbilanz und Ausschluss](pruefung/X6Prognose/Frueh.lean) · [Nebenast](pruefung/X6Prognose/Zweig.lean) · [Parameter](pruefung/X6Prognose/Parameter.lean) · [Vorhersage](pruefung/X6Prognose/Transfer.lean) · [Tabellenprüfung](pruefung/X6Prognose/Zertifikat.lean)
- [Alte Vorgeschichten](pruefung/Vorstudie.json) · [Frühe Daten](pruefung/Fruehdaten.json) · [Prognosen](pruefung/Prognosen.json) · [Vollständiger Vergleich](pruefung/Vergleich.json)
- [Prüflauf](pruefung/Prueflauf.txt) · [Axiome](pruefung/Axiome.txt) · [Anleitung](pruefung/README.md) · [Prüfsummen der Veröffentlichung](SHA256SUMS) · [Prüfsummen des Paketinneren](pruefung/SHA256SUMS)

Im Ordner `pruefung/` oder nach dem Entpacken in `X6_Randprognose/` mit Elan, Git und Python 3.12 ausführen.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

SHA-256 des Archivs `59630b9a72e8c7e14ff959b552b21c5ec1ec81b529ead1f3f23c964ab37e5168`
