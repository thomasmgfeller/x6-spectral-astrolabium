# X6-SCALE I1.17 · Gewichtsaufteilung bei 4, 5 und 6

**23. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

Wenn die späteren Anschlüsse offenbleiben, bestimmen die frühe Präparation und die vier gemeinsamen Vorgänger die Aufteilung der Gewichte bei 4, 5 und 6 nicht eindeutig. Gegenüber [I1.16](../x6_scale_i1_reaktionen_6_7_v1_0/README.md) halten wir in der Hauptprobe auch die Summe M dieser drei Gewichte exakt fest.

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/) · [Interaktiver Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/X6_SCALE_I1_17.html) · [Forschungsbericht](X6_SCALE_I1_17.pdf) · [Prüfpaket](X6_SCALE_I1_17_Pruefpaket.zip) · [Beweise und Rechenprogramme](pruefung/README.md)

## Zwei stationäre Lösungen mit identischer Summe

Für N26 im Modus L fixieren wir D = 1941, a = 0, s = +1, W = 2049 und die zugehörigen frühen Sollreaktionen. Beide Enden tragen je das Gewicht 2⁻²¹. Ihre direkten Eltern sind in der Tabelle vollständig aufgeführt. Die Gewichte sind gerundet.

| Lösung | Eltern von A | Eltern von B | Gewichte bei 4 und 5, je | Gewicht bei 6 |
|---|---|---|---:|---:|
| P | 11, 23, 24 | 11, 13, 23, 24 | 0,034261357476 | 0,031131698946 |
| Q | 12, 23, 24 | 14, 23, 24 | 0,034243618856 | 0,031167176186 |

Die [gemeinsame Rechnung](pruefung/Paar.md) umfasst zweimal 35 stationäre Gleichungen und die Gleichheit der Uhr bei 3 und des Gewichts bei 16. Keiner der beiden gemeinsamen Zahlenwerte wird vorgegeben. Aus den Gleichungen folgt in beiden Fällen dieselbe Summe M ≈ 0,099654413898. Auch das Gewicht bei 19, die Uhr bei 7 und das Mittel der Enduhren sind exakt gleich. Das Gewicht bei 6 steigt von P zu Q um mehr als 0,00003547723975732.

## Was bestimmt die Vorgeschichte?

Die drei Geschwister haben dieselben vier strikten Vorgänger und dieselbe Uhr. Ihre Beiträge zu den frühen Reaktionen hängen nur von M ab. Bei gleichen ausgehenden Kopplungen von 4 und 5 gilt $w_4=w_5$. Mit $\Delta=w_4-w_6$ folgt

$$
w_4=w_5=(M+\Delta)/3, \qquad w_6=(M-2\Delta)/3.
$$

Die Einzelrolle von 6 und der Betrag von Δ sind zwei verschiedene Angaben. Die [Symmetrieprüfung](pruefung/Symmetrie.md) zeigt, warum eine unmarkierte, deterministische und umbenennungskovariante Regel bei gegebener Summe nur die Gleichteilung liefern kann. An keinem der 216 Referenzpunkte unter der festen Paarregel passt diese Aufteilung. Im kontinuierlichen Bereich L/N26 gibt es für jedes zugelassene feste Paar a, W genau eine Gleichteilungsstelle in D.

In einer [eingeschränkten Klasse](pruefung/Lokal.md) folgt die Aufteilung bei gegebener Uhr von 3, bekannten Rollen und Zeitästen sowie den weiteren Modellgleichungen. Vorausgesetzt wird eine zulässige Fortsetzung. Die Rekonstruktion aller 648 Gewichte weicht von den numerischen Vergleichswerten um weniger als 10⁻⁸⁵ ab. Woher die Uhr bei 3 und die Rollen kommen, bleibt offen.

## Grenzen und Erweiterungen

- Bei [sechs festen Enden](pruefung/Sechsenden.md) mit beiden Hauptkindern lässt sich die Verteilung durch Verschieben der Enduhren stetig verändern. Die Summe und alle übrigen inneren Felder bleiben gleich. Der Regler verwendet diese eigene Ausgangslösung.
- Wenn einzelne Enden weder 23 noch 24 empfangen, können sich [auch die Gewichte bei 4 und 5 unterscheiden](pruefung/Asymmetrie.md). In einer Erweiterung auf fünf Enden sind bei fester Summe zwei unabhängige Variationen möglich.

Die Mehrdeutigkeit der offenen Variante belegt keine physikalische Rückwirkung aus der Zukunft. Eine zusätzliche kausale Wachstumsregel könnte die zulässigen Fortsetzungen einschränken. Die unabhängige Replikation steht aus.

## Reproduktion

Das [Prüfpaket](X6_SCALE_I1_17_Pruefpaket.zip) vollständig entpacken und im Ordner **X6_SCALE_I1_17** mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer kontrolliert 408 SHA-256-Werte im Archiv sowie die Daten der Ansicht. Er wiederholt I1.17 und die enthaltene Referenz I1.16 und vergleicht beide Ausgaben mit den Protokollen. Optional prüft **python3 -IBS ansicht.py --node** mit Node.js die Berechnung beider Lösungen und der 2 501 Reglerstellungen mit 15 006 Enduhren.

| Datei | SHA-256 |
|---|---|
| [X6_SCALE_I1_17.html](X6_SCALE_I1_17.html) | `5717fa456016bfc143bfb69f1e703363b82bfd41da7015ac282767ef3da14471` |
| [X6_SCALE_I1_17.pdf](X6_SCALE_I1_17.pdf) | `b00b6f1efa9e3694f2e9c2fed44e16f7938f5b132f1c93193983871fd0de88ad` |
| [X6_SCALE_I1_17_Pruefpaket.zip](X6_SCALE_I1_17_Pruefpaket.zip) | `43d1a2bfd85ab1b80a910521b56654269ca55823d801808d7aa0f49da9355641` |

[Prüfprotokoll](pruefung/Lauf.txt) · [Prüfsummen der Studie](SHA256SUMS) · [Prüfsummen der Leseansicht](pruefung/SHA256SUMS) · [Lizenz](../../../../LICENSE) · [Hinweis](../../../../NOTICE)
