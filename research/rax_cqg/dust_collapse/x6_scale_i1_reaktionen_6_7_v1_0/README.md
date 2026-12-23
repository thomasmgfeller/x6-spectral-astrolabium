# X6-SCALE I1.16 · Reaktionsbedingungen bei 6 und 7

**23. Dezember 2026 · Offene Variante A · Interne mathematische Prüfung · P3 HOLD**

Die frühe Präparation bestimmt bei freier Wahl der Endanschlüsse die beiden erforderlichen Flusssummen nicht eindeutig. Bei Ereignis 6 reichen selbst alle Felder seiner vier Vorgänger nicht aus, um sein Gewicht festzulegen. Für Ereignis 7 genügt eine schwächere Voraussetzung als die vollständige [Paarregel aus I1.15](../x6_scale_i1_autonome_gewichte_v1_0/README.md).

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/) · [Zehn Fälle vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/X6_SCALE_I1_16.html) · [Forschungsbericht](X6_SCALE_I1_16.pdf) · [Prüfpaket](X6_SCALE_I1_16_Pruefpaket.zip) · [Beweise und Rechenprogramme](pruefung/README.md)

## Was ist früh bekannt?

Die Präparation umfasst Modus, D, a, Signal s, den bei 2 festgelegten Stellwert W sowie die Reaktionsvorgaben für 0, 1 und 2. Die tatsächlichen Felder der Vorgänger kommen erst im Wachstum hinzu. Mit der vorzeichenbehafteten Ausgangssumme $A_i$ und dem Eingangsbeitrag $w_i G_i$ lautet die Reaktion $J_i=A_i-w_iG_i$. Stationarität erfordert

$$
A_6=w_6G_6, \qquad A_7=w_7G_7+2^{21}(t_7-7).
$$

**Bei 6.** Zwei Fortsetzungen besitzen dieselben Felder an 0, 1, 2 und 3 und dieselbe Uhr bei 6. Nur die Verbindung von 13 zu A kommt in V1 hinzu. Die Enden tragen je das Gewicht $2^{-21}$ und können unterschiedliche Uhren haben. Beide Lösungen erfüllen alle 35 stationären Gleichungen.

| Fall | Direkte Eltern von A | Direkte Eltern von B | Gewicht bei 6, gerundet |
|---|---|---|---:|
| V0 | 12, 23, 24 | 14, 23, 24 | 0,031161228668 |
| V1 | 12, 13, 23, 24 | 14, 23, 24 | 0,031142672475 |

Die [Gegenprobe](pruefung/Sechs.md) schliesst den Abstand der Gewichte nach unten durch 1,8556 · 10⁻⁵ und den der Ausgangssummen durch 2,1646 · 10⁻⁵ ein. Die Reaktion $J_6$ bleibt exakt null.

**Bei 7.** Die 18 strikten Vorgänger und die frühen Angaben $s,j_2,W$ liefern auf den gewählten Zeitästen die Uhr und den Flussbedarf, sofern die Enden nichts zu den Reaktionen an 2, 3 und 15 beitragen. Die [Herleitung](pruefung/Projektion.md) zeigt auch den Korrekturterm bei Verletzung dieser Bedingung. Unter der festen Paarregel folgen zusätzlich die [Uhren und Gewichte der Ausgänge 8 bis 10](pruefung/Sieben.md). Der Vorbereich von 7 enthält bereits 6, 16 und 19. Zur erstmaligen Bestimmung dieser Gewichte würde die Rechnung also ihre eigenen Eingaben voraussetzen.

## Zwei weitere Versuche

- Im [interaktiven Vergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/X6_SCALE_I1_16.html) haben die Enden innerhalb jeder Lösung dieselbe Uhr und dasselbe Gewicht. Die [zehn Ordnungen](pruefung/Abschlussprobe.md) ergeben 45 Paarvergleiche. Schon die Uhr bei 3 wechselt. Die Fälle V0 und V1 sind ein separater Versuch.
- Bei festen, untereinander verschiedenen Endanschlüssen und frei veränderlichen Enduhren und Anteilen ist das [ganze Rechteck](pruefung/Freiheit.md) von −0,036298 bis −0,036278 für $A_6$ und 0,285434 bis 0,287434 für $A_7$ erreichbar. Die beiden Summen können in dieser Klasse unabhängig variieren.

Der Vorwärtslauf unter der festen Paarregel prüft 216 Fälle mit 7 344 Gleichungen. Alle Restbeträge liegen unter 8,09 · 10⁻⁹⁰. An sechs Kontrollpunkten bestätigt die Rechnung die schrittweise Bilanz auf 3 072 abgeschlossenen Teilmengen und 9 462 zulässigen Übergängen.

Der Vergleich stationärer Lösungen belegt keine physikalische Rückwirkung aus der Zukunft. Die Herleitung einer Wachstumsregel für die Gewichtsaufteilung an 4, 5 und 6 und eine unabhängige Replikation bleiben offen.

## Reproduktion

Das [Prüfpaket](X6_SCALE_I1_16_Pruefpaket.zip) vollständig entpacken und im Ordner **X6_SCALE_I1_16** mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Prüfer kontrolliert 387 SHA-256-Werte und vergleicht den neuen Lauf und die vollständige I1.15-Referenz mit den beigelegten Protokollen. Optional prüft **python3 -IBS ansicht.py --node** die Ausgabe von 800 Differenzen mit Node.js.

| Datei | SHA-256 |
|---|---|
| [X6_SCALE_I1_16.html](X6_SCALE_I1_16.html) | `b990830ca5c4f1364dde0f875bf795a2160a428bbc1c7c29bf85a67a03154db1` |
| [X6_SCALE_I1_16.pdf](X6_SCALE_I1_16.pdf) | `90f83a14f92adc7af1c05995263eccb276ded91a010046e03dfced8740dbffc4` |
| [X6_SCALE_I1_16_Pruefpaket.zip](X6_SCALE_I1_16_Pruefpaket.zip) | `eb7628dfb1f368bba45e2c06f6367aec7e42db597a5fd129da6395ac2c88bc51` |

[Prüfprotokoll](pruefung/Lauf.txt) · [Prüfsummen der Studie](SHA256SUMS) · [Prüfsummen der Leseansicht](pruefung/SHA256SUMS) · [Lizenz](../../../../LICENSE) · [Hinweis](../../../../NOTICE)
