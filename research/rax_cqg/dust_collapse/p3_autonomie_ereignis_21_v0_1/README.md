# Autonomie 5 · Die Zeit bei Ereignis 21

**X6 · CST-DUST · N25 und N26 · 14. Dezember 2026 · P3 bleibt auf HOLD**

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/X6_Autonomie_Schritt_5.html) · [Mathematischer Nachweis](Nachweis.md) · [Prüfpaket](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/X6_Autonomie_Schritt_5_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Staubkollaps](../README.md)

## Reichen die Ordnung und die Zeiten der Vorgänger aus?

In den zwei untersuchten Ordnungen hängt die zulässige Wurzel bei Ereignis 21 von den Randgleichungen ab. N25 erfordert die kleinere Wurzel, N26 die grössere. Für jedes der 76 Paare aus Reihe und k liegen die zulässigen Zeiten um mehr als 0,00002 auseinander, sofern beide Fortsetzungen existieren. Die Zeiten sind dimensionslos.

| Prüfung | Ergebnis unter den Modellannahmen |
|---|---|
| Summe der Zusatzreaktionen | S > 2,6 schliesst jede geschlossene Anfangswirkung allein auf den beiden Zeitabständen aus. |
| Innere Gleichungen | Es gelten t₁₈ < 5,037 und 0 < (p₂₀−p₁₇)/10⁻¹¹ < 0,08. Die beiden früheren Impulsvorgaben scheitern in allen 912 Kombinationen, auch bei freien Anfangsreaktionen. |
| Existenzkontrolle | Für H, k = 32, W = 2048, K = 2²¹ und d = 1/500 liegt je ein lokaler Existenz- und Eindeutigkeitsnachweis für N25 und N26 vor. |

Die beiden Lösungen haben dieselbe Vorgängerordnung und dieselben Vorgängerzeiten bei 21. Die drei Anfangsreaktionen wurden für jede Ordnung separat bestimmt. Ob beide Lösungen mit identischen sieben Eingaben möglich sind, bleibt offen. Aus den Ergebnissen des stationären Randwertproblems folgt keine physikalische Rückwärtskausalität.

[Schritt 4](../p3_autonomie_anfangsgesetz_v0_1/README.md) gab notwendige Reaktionsgrenzen für zwei Impulsvorgaben an. Schritt 5 zeigt, dass die zugehörige Lösungsmenge leer ist. Der Nachweis beschreibt den vollständigen Geltungsbereich einschliesslich der nominellen Sollzeiten und der sechs vorgegebenen Kopplungsänderungen.

## Reproduktion

Im ausgecheckten Studienordner mit CPython 3.12 oder 3.13 ausführen. Für die Mathematik genügt die Standardbibliothek. Die optionale Anzeigeprüfung verwendet Node.js 24.

```sh
sha256sum -c SHA256SUMS
python3 -B verify.py --quick
python3 -B verify.py
python3 -B verify.py --full --node
```

Der Schnelltest kontrolliert die drei veröffentlichten Dateien und die archivierten Kopien von Bericht und Nachweis. Der Standardlauf reproduziert fünf Ergebnisdateien bytegenau, einschliesslich der Gegenprüfungen mit 37’488 Eckauswertungen und der Zeittrennung bei 21. Der Volltest rechnet die Schritte 3 und 4 erneut durch. Die Option `--node` prüft unter anderem die angezeigten Intervalle für alle 76 Zeilen.

Im entpackten Ordner `X6_Autonomie_Schritt_5` laufen dieselben Python-Befehle ausser `--quick` ohne Netzwerk. Das Archiv enthält Quellcode, Eingaben, rationale Lösungszeugen, Herkunftsnachweise und Lizenz. Die Prüfungen sind intern. Eine externe Replikation steht aus.
