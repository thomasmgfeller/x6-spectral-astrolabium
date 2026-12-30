# N882 · Zeitgleicher Vergleich von Eingang und Ausgang

[Plan](Pruefplan.md) · [Mechanik](Algebra.md) · [Rechner](motor.py) · [Daten](motor.json) · [Unabhängige Rechnung](Kontrolle.md)

## Reduktion und vollständige Abdeckung

Die Zählung übernimmt aus N872 den [Aufbau der Stammorte](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6e0e5fc33d18b0de7972dc02b4963f3b52ce6bbe/research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/pruefung/Einschluss.md). Die beiden Stammrealisierungen bleiben fest. Der Einschluss ihrer Präparation und die zugehörigen Zielgleichungen sind übernommene Voraussetzungen. Die Eindeutigkeit der zeitlichen Entwicklung gilt für jeweils feste Anfangsdaten.

Jede der 55 nichtnegativen 3×3-Matrizen mit Zeilen- und Spaltensumme drei bestimmt neun Kontakte in Zellenfolge. matrices gibt je Matrix 84 Zeichen in lexikographischer Reihenfolge der Dreiermengen an. Ein Strich markiert eine Kollision mit den beiden zusätzlichen direkten C-Anschlüssen. Die übrigen Zeichen zählen die gemeinsamen direkten Eltern. Die 72 Umbenennungen transportieren auch die C-Enden. Geprüft sind 332 640 Belegungen einschliesslich der unzulässigen. Kopien vertauschen nur gleiche Einträge.

Die drei ausgewählten X haben gleiches Startprofil und dieselben Bewegungsgleichungen. Die sechs übrigen X bleiben in Ruhe. Die Beiträge der Vorgänger zu Z und v hängen nur von den sortierten Häufigkeiten der sechs gewählten Zweigenden und den beiden C-Anschlüssen ab. Damit genügen drei dynamische Profile. Für jedes wird eine freie Bewegung und je eine Bewegung pro Vorgabe eingeschlossen. Die Klasse dient erst nach der Rechnung als Sollwert. replay baut für jede der 296 anwendbaren Eingaben den gesamten Graphen mit den Hüllen aller fünf Bewegungen auf. Die 16 Fälle mit zwei gemeinsamen Eltern gehören dazu.

Am geteilten Ort wird die Eingangsspalte am Schieber aufgebaut, seine Reaktion gesondert erhalten und das Ausgangsargument für alle Nachfolger verwendet. Parallel prüft eine zweite Spaltenauswertung die Diagnosegewichte am Ausgang. Ordnung, Impulssumme der internen Graphkräfte, Gewichte, Lasten und die 118/36/2 Abschirmungen werden am vollen Graphen überprüft. Die unveränderten Zielnullen folgen aus den Stammgleichungen und fehlenden neuen Beiträgen. Der Wandler wirkt zusätzlich nur auf W, Y und die eigenen mechanischen Koordinaten.

## Intervallrechnung mit Restglied

Die Zustandsreihen benutzen die Reihenfolge x, z, v, u, w, s, r, y relativ zu T, ihre acht Geschwindigkeiten, Gegenmassengeschwindigkeit c, Rotorfrequenz Ω und Wärme. x ist die Verschiebung eines ausgewählten X. Position der Gegenmasse und Rotorwinkel sind zyklisch und durch Integration eindeutig bestimmt. Die polynomiale rechte Seite ist lokal Lipschitz-stetig. Die Rechnung verwendet den unveränderten, nach aussen rundenden Kern auf dem Gitter 10⁻⁵².

Pro Schritt δ = 1/1600 wird jede Startkomponente um den in rad angegebenen Betrag erweitert. Für jede Zeile muss δ mal der maximale Betrag der rechten Seite auf dieser Box kleiner als die Erweiterung sein. Das schliesst einen ersten Austritt aus und erlaubt eindeutige Fortsetzung über den Schritt.

Für X′ = f(X) folgt der Koeffizient Xₙ₊₁ aus dem n-ten Koeffizienten von f durch Division durch n+1. Produkte werden gefaltet. Bis Grad sieben werden die Koeffizienten mit den jeweiligen Startintervallen gebildet. Der Koeffizient achten Grades wird auf der ganzen Box eingeschlossen. Die Autonomie der Gleichung erlaubt, diese Ableitung an jeder Zwischenstelle mit derselben Rekursion zu bestimmen. Der Taylorrest liegt daher komponentenweise im achten Koeffizientenintervall mal τ⁸. Horner-Auswertung über 0 ≤ τ ≤ δ liefert die Röhre und bei τ = δ das nächste Startintervall. Die letzten acht der 16 Schritte decken das gesamte geschlossene Messfenster ab.

Zur gemeinsamen aktiven Nullbahn werden die Koeffizienten einschliesslich der Restintervalle subtrahiert. Für die Verstärkung werden zusätzlich die Summen der beiden entgegengesetzt orientierten Differenzen vor der Intervallauswertung gebildet. Dadurch erfolgt der Vergleich zu derselben Zeit. Die Nullbahn ist exakt profilunabhängig durch die geschlossene Ausgangsgleichung. Ablesung und Versatz werden in [Referenz.md](Referenz.md) separat kontrolliert.

## Datenformat und Ergebnis

profiles steht in der Reihenfolge null, ein, zwei gemeinsame Eltern. C bezeichnet freie Bewegung, die anderen Schlüssel die Vorgabe β. signal enthält ΔZ, e_W, e_Y, e′_W, e′_Y, e_W+e_Y und e′_W+e′_Y im Fenster. tube umfasst ab Start die 19 Zustandskomponenten sowie die innere Z-Kraft, die Z-Steuerung, beide Zusatzkräfte, Gegenkraft, Rotordrehmoment und Gesamtkräfte an W und Y. end enthält die Endzustände. Wärme ist als Integral eines Quadrats nichtnegativ, auch bei leicht negativem unterem Intervallende.

| C · Eingaben | e_W in Millionsteln | e_Y in Millionsteln | Mindestzuwachs im Betrag, Millionstel |
|---|---:|---:|---:|
| 232 Nein | +2,2364 bis +35,9415 | −114,6551 bis −3,5745 | 1,3381 |
| 48 Ja | −20,6878 bis −1,2873 | +2,0577 bis +65,9972 | 0,7703 |
| 16 Ja | −45,1044 bis −2,8059 | +4,4848 bis +143,8723 | 1,6788 |

Die gleichzeitige Zunahme des Geschwindigkeitskontrasts beträgt in C überall mehr als 0,00102. Die Werte sind Betragsdifferenzen zur gemeinsamen Referenz. Sie bedeuten keine entsprechende Zunahme der mechanischen Energie. Die Belastung des Rotors lässt sich direkt prüfen. Am Ende von C gilt 10,00058 < Ω < 10,00123. Der Rotor hat netto Energie aufgenommen. Das zeigt, warum die Bilanz aller beweglichen Teile erforderlich ist.
