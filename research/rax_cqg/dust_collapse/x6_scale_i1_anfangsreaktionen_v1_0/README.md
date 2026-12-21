# X6-SCALE I1.3 · Gemeinsame Anfangsreaktionen und die Verzweigung bei 2

**21. Dezember 2026 · Interner Modelltest · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/) · [Interaktive Ansicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_anfangsreaktionen_v1_0/X6_SCALE_I1_Anfangsreaktionen.html) · [Bericht](X6_SCALE_I1_Anfangsreaktionen.pdf) · [LaTeX-Quelle](X6_SCALE_I1_Anfangsreaktionen.tex) · [Prüfpaket](X6_SCALE_I1_Anfangsreaktionen_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Ergebnis

Für jedes reelle d im Intervall [0,00193881, 0,00194807] gibt es in N25 und N26 stationäre Lösungen mit **J₀ = −0,187 und J₁ = 3,465**. Bei gleicher Präparation und gleichem Paar ist J₂ in N26 im untersuchten Bereich stets um mehr als 0,04237297 grösser als in N25.

| Gemeinsame Anfangsreaktionen | Zertifizierter Bereich von d | Erreichte Prüfwerte |
| --- | --- | --- |
| Konstant | 0,00193881 bis 0,00194807 | 1 von 11, optimal |
| Je Präparation gleich und affin in d | 0,001901 bis 0,002050 | 10 von 11, optimal |
| Konstant und mit einem Schalter ohne d | 0,0019409995 bis 0,001941002 | 1 von 11 |

Alle Intervalle schliessen ihre Endpunkte ein. Die optimalen Trefferzahlen beziehen sich auf die elf bisherigen Prüfwerte. Die maximalen Intervallbreiten bleiben offen. Für 0,002068 ≤ d ≤ 0,002099 ist ein gemeinsames Paar ausgeschlossen. Der Bereich zwischen 0,002050 und 0,002068 ist noch offen.

Die positiven Nachweise verwenden die offene S1-Variante A, Reihe H, k = 32, W = 2049, K = 2²² und die symmetrischen Impulse des Berichts. Die einzelne Präparation aus der [vorherigen I1-Studie](../x6_scale_i1_materie_uhr_v1_0/) liegt in Familie F mit festem Gewicht bei 10.

## Lokale Verzweigung

Das [Zweikanalmodell](pruefung/lokal.py) verteilt zwei Impulse mit einer gemeinsamen lokalen Zufallsentscheidung. Die Gleichverteilung, die Energiefreigabe und die Kopplung an J₂ sind kalibrierte Zusatzannahmen. In den Varianten L, B und U bleibt das Gewicht bei 10 frei. Zu jedem erzeugten J₂ passt genau eine der beiden Ordnungen. Die Energie- und Impulsbilanz gilt für den lokalen Schritt. Die Entstehung der übrigen Felder und die Energie des gesamten Geräts bleiben offen.

## Nachrechnung

Das [vollständige Prüfarchiv](X6_SCALE_I1_Anfangsreaktionen_Pruefpaket.zip) entpacken. Im Ordner `X6_SCALE_I1_Anfangsreaktionen` mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Zwei interne Rechenwege prüfen zehn Intervallboxen und vergleichen 219’553 Gleichungskoeffizienten. Die 1’408 früheren Zertifikate wurden nachgerechnet. Eine externe Replikation steht aus.

[Prüfprogramme](pruefung/) · [Protokoll](pruefung/Lauf.txt) · [Quellen mit Prüfsummen](pruefung/Quellen.json) · [Geprüfter Referenzstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/82a89516bcfda08b2153d061b25cdd84da9398ca)

~~~text
2af5a620e3677d54e126a3ea379d847e0012f3e673a5856fca871296e42db564  X6_SCALE_I1_Anfangsreaktionen.html
32be89b392ecb366b094166d2ab88237c4ef3bbbfa958c62f096ffab3ada1116  X6_SCALE_I1_Anfangsreaktionen.pdf
6a765be65b79f0d3c3cc598b9fdfafa41224fe4206f29cf83563f1ab1fe26333  X6_SCALE_I1_Anfangsreaktionen_Pruefpaket.zip
~~~
