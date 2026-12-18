# CST-DUST · Autonomie 6 · Was wissen wir vor Ereignis 21?

**18. Dezember 2026 · N25 und N26 · Offene Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/) · [Gutachten](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_6_v0_1/X6_Autonomie_6_Gutachten.html) · [Prüfpaket](X6_Autonomie_6_Pruefpaket.zip) · [Nachweis](pruefung/Nachweis.md) · [Zusatzprüfungen](pruefung/Nachweis_Zusatz.md) · [SHA-256](SHA256SUMS)

## Was lässt sich aus den Gewichten ablesen?

Bei gleichen Präparationsdaten stimmen die Zeiten in der strikten kausalen Vergangenheit von Ereignis 21 für N25 und N26 überein. Liegt für jede Ordnung eine zulässige Lösung vor, unterscheidet sich mindestens eines der Gewichte an 16 und 19 um mehr als **0,00001227**. Die Schwellen in der Tabelle gelten für die Reihe H bzw. G der [offenen Variante A](../p3_autonomie_ereignis_21_v0_1/Nachweis.md).

| Reihe | Auswertung R | Schwelle h |
| --- | --- | ---: |
| H | 0,0252 w₁₆ − w₁₉ | −0,005476 |
| G | 0,0368 w₁₆ − w₁₉ − 1,91 d | −0,009059 |

Dabei ist d = (p₂₀ − p₁₇) / 10⁻¹¹. Für eine zulässige Lösung gilt R > h bei N25 und R < h bei N26. Der [Leser](pruefung/leser.py) benötigt weder die Ordnung noch die spätere Wurzel als Eingabe. Die Konstanten entstanden mit Kenntnis beider Modellklassen. Wie die Gewichte vor der Verzweigung erzeugt werden, bleibt offen.

## Können dieselben Daten das Tripel der Reaktionen bestimmen?

Die [Vorgängerstudie](../p3_anfangsreaktionen_v0_1/README.md) schliesst ein gemeinsames stationäres Tripel für beide Ordnungen bei gleichen Vorgaben aus. Die getrennte interne [Kontrollrechnung](pruefung/Kontrollweg.md) bestätigt alle 1’408 Trennzertifikate.

In jeder Ordnung zeigt ein Gegenpaar bei H mit k = 32, dass trotz gleicher Zeiten und Gewichte in der strikten Vergangenheit von 21 alle drei Reaktionen verschieden sein können. In der offenen Randaufgabe sind die Reaktionen von der vollständigen Lösung abhängig. Eine Quelle könnte zusätzliche Bedingungen stellen. Eine gemeinsame affine Zusatzreaktion an den drei Anfangsereignissen scheitert.

Die beiden bekannten Ausgangslösungen bleiben unter kleinen gemeinsamen Änderungen von W, K und p lokal erhalten, jeweils mit eigenem festem Tripel. Eine physikalische Auswahlregel und ihre Prüfung an zurückgehaltenen Präparationen stehen aus. **P3 bleibt auf HOLD.**

## Reproduktion

Im entpackten Ordner X6_Autonomie_6 oder direkt in [pruefung](pruefung/) mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

[Anleitung](pruefung/README.md) · [Schwellen](pruefung/Schwellen.csv) · [Zertifikate](pruefung/Praefix.json) · [Herkunft](pruefung/NOTICE) · [Lizenz](pruefung/LICENSE)

~~~text
b76ce86afa19b53ff9898efa47e6cd201203afd4c7fc3f006f789140709d139e  X6_Autonomie_6_Gutachten.html
6cd0f0f7aed28f83ef7806d59384fedbf42b8ea14a3bed1aa957258627362c3c  X6_Autonomie_6_Pruefpaket.zip
~~~
