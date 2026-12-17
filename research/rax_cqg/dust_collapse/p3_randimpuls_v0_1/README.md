# CST-DUST · Randimpuls und Antwort der Trägerkette

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randimpuls_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randimpuls_v0_1/pruefung/X6_Randimpuls.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_randimpuls_v0_1/X6_Randimpuls_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#550](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/550) · P3 HOLD**

Aus 19 frühen Zeiten, der bekannten Kausalordnung und dem Transportgesetz folgt der gesamte Randimpuls bei 7. Mit den vorab geeichten Materialgrössen κ, H und A lässt sich die unbelastete Fortsetzung an 8, 9 und 10 ohne vorgegebene Endkraft rekonstruieren. Alle 24 Zeitvergleiche sind mit den Referenzen verträglich. Keine ihrer späteren Zeiten dient der Anpassung oder als Startwert für die Vorhersage.

## Reichweite des Ergebnisses

Die vier Archivfälle aus [#549](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/549) und die vier zusätzlichen Präparationen bei W = 2045 und 2051 sind synthetische stationäre Gleichgewichte. Die frühen Daten können bereits Information über die gesamte Kette enthalten. Die obere Schranke von 4,21 · 10⁻³⁴ für den Betrag der Differenz im unbelasteten Impulsverfahren bezieht sich auf die Intervallrechnung im Modell.

Bei einem zusätzlichen Eingriff liefern zwei mögliche Regeln entgegengesetzte Vorzeichen. Der frühe Impuls hält beim nächsten Schritt die Zeitbilanz des letzten festen Ortes aufrecht. Die Endkraft ergibt sich als Ausgabe. Die zweite Regel gibt die kalibrierte Endkraft vor. Beide verwenden die bekannte restliche Kette und setzen zukünftige Zusatzlasten im jeweiligen Schritt auf null.

| Einzellast +10⁻⁶ an 8, N25 mit W = 2042 | Früher Impuls | Feste Endkraft |
|---|---:|---:|
| Δt₈ | −8,11732 · 10⁻⁷ | +7,14559 · 10⁻⁹ |
| Δt₉ | −2,44849 · 10⁻⁶ | +4,77110 · 10⁻⁹ |
| Δt₁₀ | −4,91163 · 10⁻⁶ | +2,39144 · 10⁻⁹ |

Alle 48 Lastpaare unterscheiden sich im Vorzeichen. In allen 96 Einzelstörungen bleiben frühere Einträge bytegleich, während mindestens eine ältere stationäre Gleichung verletzt ist. Die Kopplung von Endkraft und Randbewegung unter einem neuen Eingriff ist unabhängig zu bestimmen. **P3 bleibt auf HOLD.**

## Prüfung und Daten

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Randimpuls mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Der Lauf wiederholt auch #550 und #549. Im Studienordner prüft <code>sha256sum -c SHA256SUMS</code> die äussere Liste. Die beiden lokal festgehaltenen Methodenstände sind im Nachweis erklärt. Sie unterscheiden sich in einer Kontrollgleichung für das Vorzeichen der Materialreaktion.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Randgleichungen](pruefung/kern/rand.py) · [Lineare Gegenrechnung](pruefung/kern/momente.py) · [Abgleich](pruefung/abgleich.py)
- [Eingaben](pruefung/daten/Eingaben.json) · [Vorhersagen](pruefung/daten/Vorhersagen.json) · [Siegel](pruefung/daten/Siegel.json) · [Vergleich](pruefung/daten/Vergleich.json) · [Zusatzfälle](pruefung/daten/Zusatz.json)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des Archivs <code>6dd47557e3ae15c3577fe84cb34ef0c2d8be9fb32c7fc5418757b7b39da8817f</code>
