# N18 · Die Parabel verfehlt die Beschleunigung schon im kurzen Fenster

**Bei τ = 1 erreicht die Parabel in allen 24 positiven Fällen höchstens 0,1 % Fehler im Schrumpfweg. Bei der Einwärtsbeschleunigung verfehlt sie dieselbe Schwelle in allen 24 Fällen.** Bei τ = 4 und 8 überschreiten auch alle ihre Wegfehler die Grenze. Diese Korrektur der Messaufgabe trennt die Verfahren erheblich früher als ein reiner Radiusvergleich.

## Was geprüft wurde

Für eine native X6-Prognose müssten eine gemeinsame materielle Oberfläche, eine eigenständig geeichte Uhr und die dynamische Fortsetzung in derselben Historie vorliegen. Aus dem kombinatorischen Versuch folgt diese Zuordnung bisher nicht. Wie im [Plan](Plan.md) vorgesehen, prüfen wir deshalb separat eine klassische Referenz. Wir verlängern das letzte Ziel von N12 um den Faktor acht und prüfen zusätzlich die Beschleunigung. N12 und seine Ziele bleiben unverändert. Der neue Vergleich ist keine P3-Freigabe.

Die [erste Fassung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/18cc0cef5340eeb757cd3f87e8a931b4897b42c4) enthält Plan, Programme, Eingaben, Prognosen und [Siegel](Prognosesiegel.txt). Erst nach dieser Fassung wurde die Zielerzeugung mit dem vorab festgelegten Startwert ausgeführt. Die [Prognose](predict.py) liest genau die frühen Radiusanzeigen zu 0, 1/8, 1/4. Der [Referenzrechner](reference.py) liefert je eine ziehungsabhängige Masse aus 24 vorgegebenen Bändern von 0,15 bis unter 1,80 sowie eine Vakuumkontrolle. Die Trennung betrifft die Dateien und die zeitliche Reihenfolge, der Bearbeiter hatte Zugriff auf die Modellvorschrift und den gemeinsamen Speicher. Die Zielwerte waren zur Prognose noch nicht erzeugt. Es gab keine externe Verblindung oder Replikation.

## Welche Annahme den Unterschied macht

Für marginal gebundenen, kugelsymmetrischen Staub gilt entlang der Oberfläche in geometrischen Einheiten G = c = 1 die hier als Kontrollgesetz eingesetzte Gleichung

    Y(τ) = R(τ)^(3/2) = 10^(3/2) − (3/2) τ √(2M).
    dR/dτ = −√(2M/R),     a(τ) = −d²R/dτ² = M/R².

Die erste Zeile ist die [N12-Referenz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/pruefung/n12/Herleitung.md) nach [Gonçalves, Anhang A](https://arxiv.org/pdf/gr-qc/0212124#page=23). Die zweite folgt durch Differenzieren. Der Newtonsche radiale Einfall mit verschwindender Gesamtenergie hat dieselbe Gleichung. Die Auswertung trennt folglich weder Newton von Einstein noch stützt sie eine Aussage zum Verhalten an einer Singularität. Selbst für M = 1,8 ist R(8) = 10 · 0,28^(2/3) > 3,6 = 2M. Die kleineren Massen bleiben ebenfalls ausserhalb ihres Schwarzschildradius.

- **G** verlängert die Sekante von 0 bis 1/4. Die Beschleunigung bleibt null.
- **P** legt die Parabel durch alle drei Punkte und hält die gemittelte Beschleunigung A = (2R₁ − R₀ − R₂)/h² mit h = 1/8 fest.
- **D** interpretiert diese gemittelte Beschleunigung als die des Mittelpunkts, setzt M_D = A R₁² und verwendet das Kontrollgesetz mit dieser Masse.
- **Y** überträgt die Steigung der Sekante durch die erste und dritte Anzeige in der Koordinate R^(3/2). Aus der Steigung s folgt M_Y = 2s²/9. In dieser Familie genügen also zwei präzise Radien, wenn die Form der Bahn bekannt ist.

D und Y verwenden bereits die richtige Bewegungsgleichung und binden die Anfangsgeschwindigkeit an die Masse. Die enge Übereinstimmung ist eine Kontrolle der Rekonstruktion unter diesen Voraussetzungen. Die Massenschätzungen stammen aus der Bewegung selbst. Eine unabhängige physikalische Massenmessung fehlt.

## Fehler im gesamten bisherigen Weg und in der momentanen Beschleunigung

Je Eintrag stehen die **getrennten Maxima in Prozent** über die 24 positiven Massen für Weg und Beschleunigung, auf die angegebene Dezimalstelle nach oben gerundet. Die Nenner sind der gesamte Weg seit τ = 0 und die Beschleunigung am Zieltermin. Die Schwelle gilt für die gerundeten Daten. Die drei Zeiten pro Fall sind abhängig.

| Zeit | G · Weg / a | P · Weg / a | D · Weg / a | Y · Weg / a |
|---|---:|---:|---:|---:|
| 1 | 1,15768 / 100 | 0,04115 / 10,39828 | 0,001795 / 0,003761 | 0,00000057 / 0,00000110 |
| 4 | 6,33462 / 100 | 1,04439 / 43,71202 | 0,001908 / 0,004813 | 0,00000059 / 0,00000124 |
| 8 | 15,59966 / 100 | 5,74799 / 80,94787 | 0,002238 / 0,009130 | 0,00000059 / 0,00000159 |

Beide Kriterien an allen drei Terminen erfüllen G und P je in 0 von 24, D und Y je in 24 von 24 positiven Fällen. Für S01 ergeben alle vier Methoden in jedem Schritt genau 10 und null Beschleunigung. Die relativen Fehler sind dort nicht definiert. Die [Einzelwerte und Überschreitungen](Lauf.txt) werden aus den exakten Brüchen entschieden.

## Nachträgliche Erklärung für das Scheitern der Parabel

Für alle M im gesamten positiven Prüfband ist B = (3/2)√(2M/1000) > 1/40 und kleiner oder gleich 0,09. Es gilt a(τ) = (M/100)(1 − Bτ)^(−4/3). Bei ungerundeten Eingangswerten ist A das Mittel von a auf [0,2h] mit dem nichtnegativen, normierten Dreiecksgewicht (h − |τ − h|)/h². Dies folgt durch zweimaliges Integrieren. Damit ist A höchstens a(1/4). Ab τ = 1 gilt bis zum letzten Ziel

    A/a(τ) ≤ [(1 − B)/(1 − B/4)]^(4/3) ≤ 1 − 3B/4 < 0,98125.

Die Rundung der drei Radien ändert A um höchstens 2 · 10⁻⁹/h² = 1,28 · 10⁻⁷. Die Zielbeschleunigung ist mindestens 0,0015 vor Rundung auf 10⁻¹². Selbst nach beiden Rundungen ist das Verhältnis kleiner als 0,982. Damit verfehlt P die Beschleunigung um mehr als 1,8 % bereits am ersten Ziel, unabhängig von der Zufallsziehung. Diese Erklärung entstand nach der Öffnung und änderte keine Prognose.

## Reproduktion

Aufruf im Ordner mit Python 3.12 und Standardbibliothek über `python3 -IBS test.py`. Der [Prüfer](test.py) vergleicht alle sechs Prüfsummen, regeneriert die Dateien bytegenau und prüft jede Rundung unabhängig mit rationalen Einschliessungen. Quadrat- und Kubikwurzeln werden durch benachbarte Vielfache von 10⁻³² eingeschlossen. Für G und P dienen exakte Lagrange-Gewichte. Insgesamt werden 225 Referenzanzeigen und 600 Prognoseanzeigen geprüft. Der PASS-Vermerk bezieht sich auf diese Reproduktion und bleibt vom Erfolg der einzelnen Verfahren getrennt.

- [Eingaben](inputs.json) enthalten ID und drei Radien in Einheiten von 10⁻⁹.
- [Prognosen](forecast.json) enthalten ID, τ und je ein Paar aus Radius und Beschleunigung in der Reihenfolge G, P, D, Y. Die Beschleunigungseinheit ist 10⁻¹².
- [Ziele](targets.json) enthalten ID, Masse in Einheiten von 10⁻¹² und drei solche Paare für τ = 1, 4, 8. Der [Startwert](seed.txt) erlaubt die vollständige Nachrechnung.
