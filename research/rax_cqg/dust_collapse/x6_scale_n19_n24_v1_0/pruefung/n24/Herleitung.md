# N24 · Wie empfindlich ist die Prognose?

**Drei Zeiteinheiten nach Beginn trifft die kubische Kurve den Schrumpfweg in allen 32 Fällen bei neun Nachkommastellen. Bei fünf Stellen trifft sie keinen.** Für die Beschleunigung scheitert sie bei beiden Auflösungen in jedem Fall. Der Test nutzt dieselben Massen für beide Anzeigen.

## Vor der Zielöffnung

Der [erste Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/cf87ae144e5bbf7014c0a860abea2da345576773) enthält [Plan](Plan.md), [frühe Daten](inputs.json), [792 Vorhersagepaare](forecast.json), [Auswerter](score.py), [Generator](control.py), [Prognosecode](predict.py) und [Siegel](Prognosesiegel.txt). Erst danach wurden [späte Ziele](targets.json) erzeugt und der [Startwert](seed.txt) offengelegt. Die klassischen Kontrollen waren parallel zur Prüfung der X6-Voraussetzungen festgelegt. Die Urheber kannten Modell und Startwert. Die Trennung ist intern, Dritte können sie anhand der Fassungen nachvollziehen. Keine externe Verblindung oder Replikation.

Wie in [N18](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fe8e857eb11959234d36003211a178ef446d8d51/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/pruefung/n18/Herleitung.md) gilt ausschliesslich für die klassische Kontrolle in geometrischen Einheiten

    R(t)^(3/2) = 10^(3/2) − (3/2) t √(2M)
    Weg = 10 − R(t),    a = −R″(t) = M/R(t)².

Die Masse M liegt in 32 Bändern von 0,2 bis unter 1,8. Ein zusätzlicher Fall hat M = 0. Bis t = 6 bleibt R grösser als 2M. Newtonscher radialer Einfall mit Energie null und die marginal gebundene Einstein-Staublösung teilen hier die Bewegungsgleichung. Der Vergleich kann diese Theorien nicht unterscheiden.

Die vier Anzeigen liegen bei t = 0, 1/8, 2/8 und 3/8. G verbindet die Enden, P nutzt die Indizes 0, 1 und 3, K alle vier. Die Polynome werden zweimal abgeleitet. Y setzt die klassische Linearität von R^(3/2) voraus. Bei Sekantensteigung s ergibt die Kettenregel a = 2s²/(9R²). Der Erfolg von Y ist damit eine Prüfung unter bekannter Bahnform. Keines der Verfahren verwendet eine X6-Masse.

## Was bei 0,1 % relativem Fehler besteht

Die Zellen zählen getrennte Treffer für Weg und Einwärtsbeschleunigung unter 32 positiven Massen. Alle vier Verfahren treffen im Vakuum beide Nullwerte exakt. Für den Gesamterfolg müssen beide Grössen an allen drei Terminen stimmen.

| Stellen | Zeit | Gerade G | Parabel P | Kubisch K | Klassisch Y |
|---|---:|---:|---:|---:|---:|
| 9 | 1 | 0 / 0 | 32 / 0 | 32 / 0 | 32 / 32 |
| 9 | 3 | 0 / 0 | 3 / 0 | 32 / 0 | 32 / 32 |
| 9 | 6 | 0 / 0 | 0 / 0 | 5 / 0 | 32 / 32 |
| 5 | 1 | 0 / 0 | 32 / 0 | 16 / 0 | 32 / 32 |
| 5 | 3 | 0 / 0 | 1 / 0 | 0 / 0 | 32 / 32 |
| 5 | 6 | 0 / 0 | 0 / 0 | 0 / 0 | 32 / 32 |

Nur Y besteht durchgehend. Bei fünf Stellen und t = 6 liegt sein maximaler Beschleunigungsfehler unter 0,0093 %. Für K beträgt er rund 938,14 %. Bei neun Stellen sinkt er für K auf rund 37,56 %. Das sind Maxima einer internen Stichprobe. Die verschiedenen Zeiten und Auflösungen sind abhängig. Die Vorhersagen aus N23 bleiben für beide physikalischen Grössen offen.

## Warum eine vierte Anzeige schaden kann

Der Beitrag eines Eingabefehlers zum Polynom oder seiner Ableitung ist linear. Bei Fehlern bis ε ist die Summe der absoluten Koeffizienten mal ε die genaue obere Schranke über einem unabhängigen Fehlerquader. Die Vorzeichen lassen sich jeweils passend wählen. Die tatsächliche Rundung eines Staubprofils muss diese Kombination nicht erreichen. R(0) ist hier exakt darstellbar. Bei K und t = 6 betragen die Faktoren dann 117 736 für den Weg und 20 864 für die Beschleunigung. Bei ε = 0,000005 folgen 0,58868 und 0,10432 in den jeweiligen Einheiten, vor Ausgabe- und Modellfehler.

[Reproduktion](test.py) · [Einzelergebnisse und Maxima](Lauf.txt) · [Rationale Kontrolle](audit.py) · [Fehlerfaktoren](Kontrolle.txt) · [Rechenweg der Gegenprobe](Gegenprobe.md)

Die nachträgliche Gegenprüfung änderte keine Vorhersage. Die Dateien kodieren frühe Radien in Einheiten von 10 hoch minus der jeweiligen Stellenzahl, Massen in 10⁻¹², späte Radien, Wege und Beschleunigungen in 10⁻¹⁴. Verglichen wird mit gerundeten Zielen.
