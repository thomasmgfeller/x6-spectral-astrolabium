# X6-SCALE I1.5 · Endverknüpfung und frühe Flussvorhersage

**22. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/X6_SCALE_I1_Endverknuepfung.html) · [Bericht](X6_SCALE_I1_Endverknuepfung.pdf) · [LaTeX-Quelle](X6_SCALE_I1_Endverknuepfung.tex) · [Prüfpaket](X6_SCALE_I1_Endverknuepfung_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Was die frühen Daten entscheiden

Die [Referenz I1.4 aus #601](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/0f910660ca92315a80f67fafd9fb1c1bf7c957b1/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/) bestimmt die stationären Gewichte bei vorgegebener Ordnung. I1.5 lässt zusätzliche Vorgänger des letzten Ereignisses zu. Alle früheren Ordnungsrelationen und die Kopplungen aus dem Ideal {0, 1, 2, 15, 16, 19} bleiben gleich.

In N26 kann das Endereignis 25 zusätzlich entweder 11 oder 13 als Vorgänger erhalten. Beide Varianten haben die gleiche Zahl von Relationen und direkten Vorgängern von 25. Der Eingang bei 16 ist identisch. Sind beide Lösungen zulässig, unterscheiden sich ihre Gewichte bei 16 um mehr als 8,40 · 10⁻⁹. Der maximale Fehler einer gemeinsamen Vorhersage übersteigt damit 4,20 · 10⁻⁹. Die bisherige Toleranz beträgt 2,2 · 10⁻⁹. Bei 19 allein überschreitet der Abstand dieses Paars die doppelte Toleranz von 2 × 5,3 · 10⁻¹¹ nicht.

Der Ausschluss setzt eine freie, bei 16 unbekannte Endwahl voraus. Die stationären Felder können an anderen Orten bereits voneinander abweichen, etwa bei der Zeit an Ereignis 3. Aus dem Vergleich folgt keine physikalische Rückwirkung. Eine vorab festgelegte gemeinsame Wachstumsregel für Gewichte und Endverknüpfung bleibt offen.

## Geprüfte Ordnungen und Informationsbedarf

Je Grösse wurden alle 512 Teilmengen von neun möglichen zusätzlichen Vorgängern untersucht. Je 18 ergeben eine transitiv abgeschlossene Ordnung. Mit unveränderten Kopplungen aus dem Ideal verbleiben einschliesslich der Grundformen sieben Varianten in N25 und vierzehn in N26.

| Ergebnis für die Kombination aus Ordnung und Modus | Anzahl |
| --- | ---: |
| Im gesamten geprüften Bereich zulässig | 12 |
| Von einer Schwelle abhängig | 3 |
| Im gesamten geprüften Bereich ausgeschlossen | 48 |

In N25 bleibt nur die Grundform zulässig. Bei D = 1941 sind in N26 die Grundform, der Zusatz 11, der Zusatz 13 und der gemeinsame Zusatz 11 und 13 zulässig. Sind alle übrigen Eingaben bekannt, benötigen die vier verschiedenen exakten Lösungen zwei Bit fester Länge zur Auswahl. Für die beiden Fehlertoleranzen ist genau ein Bit erforderlich. Es gibt an, ob allein 13 hinzukommt. In den anderen drei Fällen reicht die Grundform als Schätzung. Diese Nachricht muss rechtzeitig verfügbar sein.

## Beweise und Nachrechnung

Die [Schwellen und Differenzen](pruefung/differenzen.md) sowie die [globale Eindeutigkeit](pruefung/sekanten.md) betreffen die erweiterte Endwahl. Die [lokale Aufteilung](pruefung/basisfall.md) zeigt, wie sich zwei bekannte Eingangsgrössen unter Erhalt ihrer Summe verteilen lassen. Die Herkunft der beiden Grössen bleibt offen. Die [Steifigkeitsprobe](pruefung/steifigkeit.md) variiert K getrennt bei ursprünglicher Ordnung.

Das [vollständige Prüfarchiv](X6_SCALE_I1_Endverknuepfung_Pruefpaket.zip) entpacken und im Ordner `X6_SCALE_I1_Endverknuepfung` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Die Hauptprüfung benötigt nur die Standardbibliothek. Sie prüft die SHA-256-Werte und wiederholt die Rechnungen einschliesslich der Referenz I1.4 und ihrer Vorstudie. Die [Leseansicht der Programme](pruefung/) enthält die [zwölf Beispiele](pruefung/Beispiele.json) und das [Prüfprotokoll](pruefung/Lauf.txt). Der für die Reproduktion erforderliche Ordner `ref` liegt im ZIP-Archiv. Die optionale Anzeigeprüfung mit Node.js und `python3 -IBS anzeige_test.py` kontrolliert 48 gerichtete Vergleiche und 96 Tauschvorgänge. Eine externe Replikation steht aus.

~~~text
95775602cbd9525d0e221815baccef7913e63be15b368cff21c704efe308669b  X6_SCALE_I1_Endverknuepfung.html
2638b57b8608f0145ff83776c4122dcdd17ec42b5ee557618faf4ddde3f5e5c8  X6_SCALE_I1_Endverknuepfung.pdf
d0c7fd08642469c707bc9ad1e16bb14689ba13dc7aaa1e36cc505caa960cf30c  X6_SCALE_I1_Endverknuepfung_Pruefpaket.zip
~~~
