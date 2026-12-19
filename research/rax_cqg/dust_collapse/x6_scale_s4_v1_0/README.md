# X6-SCALE S4 · Braucht A7 ungleiche Kopplungen?

**19. Dezember 2026 · Version 1.0 · CST-DUST · Stationäre Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/) · [Interaktiver Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/X6_SCALE_S4_A7.html) · [PDF, 6 Seiten](X6_SCALE_S4_A7.pdf) · [Reproduktionspaket](X6_SCALE_S4_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Was erzwingen die vorgegebenen Impulse?

Die Quellen 17 und 20 haben gleiche Sollzeiten und verschiedene Impulse. Bei festen Kopplungen verlangt ihre Bilanz einen Unterschied zwischen den beiden Eingängen am Leser 18. Die Uhrenregel aus [S2](../x6_scale_s2_v1_0/) kann diese Antwort ohne feste Bevorzugung der Quelle 17 liefern. S4 führt keine neuen Felder ein.

| Versuch mit den ursprünglichen Impulsen | Ergebnis für N25 und N26 |
| --- | --- |
| Beide Linkwerte gleich und nichtnegativ | Alle 22 Fälle ausgeschlossen |
| 99,3 % der A7-Differenz bei offenen Ausgängen | Lösungen in allen 22 Fällen |
| 99,999 % der A7-Differenz bei zusätzlich festgehaltenen t₉, t₁₀ und w₁₆ | Lösungen in allen 22 Fällen |

Die Prozentangaben beziehen sich auf den Abstand ε = 10⁻¹¹ der beiden A7-Werte. Bei d = 0,002099 und K = 2²² sind im Bereich [1−ε, 1] für beide konstanten Koeffizienten mehr als 98,54 % des Abstands in N25 und mehr als 99,09 % in N26 erforderlich. Der genaue Grenzwert bleibt offen. Bei 99,3 % durften auch die offenen Ausgangszeiten und in drei Fällen w₁₆ wechseln. In beiden alternativen Rechnungen weichen die Endreaktionen der konstruierten Lösungen von der jeweiligen Referenz ab.

[Einzelfälle vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/X6_SCALE_S4_A7.html#test) · [Schranken](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/X6_SCALE_S4_A7.html#starke) · [Tabelle der Endreaktionen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s4_v1_0/X6_SCALE_S4_A7.html#matrix)

Bei einer geänderten Präparation mit Nullimpulsen sind zwei gleiche Grundkopplungen möglich. Dann fällt eine unabhängige Gleichung weg. Die Herkunft des vorgegebenen Impulsunterschieds und die erreichbare Zeitauflösung bleiben offen. Beide Ordnungen teilen dieselbe Gerätegeometrie.

## Offline nachrechnen

Das ZIP entpacken und im Verzeichnis X6_SCALE_S4 oder direkt im [Prüfverzeichnis](pruefung/) mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer kontrolliert 24 Dateiprüfsummen, die 22 S1-Referenzen und acht rationale Schrankenbeweise. Er berechnet 44 alternative Lösungen und 44 Intervallnachweise neu. Die Prüfung ist intern. Eine externe Replikation steht aus.

[Anleitung](pruefung/README.md) · [Beweis der Schranken](pruefung/Dual.md) · [Ergebnisse](pruefung/Ergebnisse.json) · [Prüftabelle](pruefung/Pruefungen.csv) · [Quellen](pruefung/Quellen.json) · [S1](../x6_scale_s1_v1_0/) · [S2](../x6_scale_s2_v1_0/) · [S3](../x6_scale_s3_v1_0/)

## SHA-256 der Forschungsdateien

~~~text
984c143ef7789efddbde036b8cf9531c3890b60ed29216c86c4ee90dd9f2246a  X6_SCALE_S4_A7.html
94c76383a67acb43648c3616af209bf9068770f8595a4327244b2b7e461f3332  X6_SCALE_S4_A7.pdf
43612b534b80287992dc6fe28a70eda55f90406eda41be45778395c8e83270f8  X6_SCALE_S4_Pruefpaket.zip
~~~
