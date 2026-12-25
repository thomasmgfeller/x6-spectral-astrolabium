# N10 · Wann lässt sich Beschleunigung erkennen?

**Bei ausschliesslicher Radiusquantisierung trennen sich alle fünf Profile bereits an der dritten Anzeige.** Diese Information steckt in den zugelieferten Radien. Das gerichtete Netz, seine Uhr und sogar die Grenzmarkierung sind bei gleicher Auflösung für alle fünf Profile gleich. Jede Funktion nur dieser drei Eingaben würde ein einziges Ergebnis liefern.

## Eine Gerade als Gegenprobe

Für h = 1/8 seien R₀, R₁ und Rₖ die Ablesungen zu 0, h und kh. Die Abweichung von der Geraden durch die ersten beiden Punkte ist

    Dₖ = k R₁ − (k−1) R₀ − Rₖ.

Ein positiver Wert bedeutet zusätzliche Einwärtsbewegung. Bei k = 2 ist D₂/h² eine gemittelte Einwärtsbeschleunigung. Für einen zweimal differenzierbaren Verlauf ist sie das Integral von −R″ mit dem Dreiecksgewicht (h−|t−h|)/h² auf [0,2h]. Dieses Gewicht folgt durch zweimaliges Integrieren. Ein punktweiser Wert erfordert weitere Glattheitsschranken. Zwei frühe Ablesungen allein legen die Krümmung nicht fest. Zum Beispiel ändert jeder Summand c t(t−h) die Beschleunigung um 2c, ohne die ersten beiden Punkte zu ändern.

| N6-Profil | D₂/h² gerundet | Fehler der Geraden beim Schrumpfweg bis 1 |
|---|---:|---:|
| Eichung | 0,002514 | 0,49470 % |
| Transfer | 0,006822 | 0,81952 % |
| Neu 1 | 0,005971 | 0,76598 % |
| Neu 2 | 0,006579 | 0,80459 % |
| Neu 3 | 0,007223 | 0,84357 % |

Die Werte gelten auf beiden Auflösungen. Die bekannte Schätzung von 0,49 bis 0,84 % bestätigt sich gerundet. Halten am Anfangswert verfehlt den gesamten Weg. Die zehn Profilpaare je Auflösung haben disjunkte Beschleunigungsintervalle, wenn nur der Radiustakt d = 2⁻³⁴ als Unsicherheit zählt. Die Daten stammen aus der klassischen Kontrolle von N6 und sind rückblickend ausgewertet.

## Wie genau müssen die Anzeigen sein?

Bei Radiusfehler d, zusätzlichem Diskretisierungsfehler e und Zeitfehler u darf sich eine Gerade mit |v| ≤ 1 je Ablesung um höchstens E = d+e+u verschieben. Wir verwenden geometrische Einheiten. Aus der Summe der Beträge der Koeffizienten folgt |Dₖ| ≤ 2kE für die lineare Hypothese. Die kleine Eichmasse setzt mit D₂/4 rund 9,82 × 10⁻⁶ die engste Grenze. Bei e = u = 10⁻⁶ sind alle fünf Signale an k = 2 auflösbar. Bei je 10⁻⁵ bleibt die Eichung offen. Bei k = 8 sind beide Fehlerbudgets ausreichend. Dies sind vorgegebene Sensitivitätsproben. Die Unterscheidung zweier beschleunigter Profile ist strenger als der Ausschluss einer Geraden.

## Zusatz nach Öffnung von N12 · Vom Lichttakt zur Prognose

Wir übertragen die Messidee von N8 als bedingte Fehlerschranke auf die zwölf positiven Testbahnen von N12. Die folgende Diagnose wurde nach der Hauptauswertung geplant. Sie verändert deren Vorhersagen nicht.

Ein geführter Lichtpuls über 1/m eines mitbewegten Grosskreises der runden Schale braucht die Zeit s. Aus dem Mittelwertsatz folgt m s = 2πR(ξ) für einen Zwischenzeitpunkt ξ. Bei R am Sendetermin höchstens 10 und |R′| ≤ 1 gilt daher s ≤ 20π/(m−2π). Die Annahmen sind in den klassischen Testfällen früh erfüllt. Für M ≤ 1,8 und t ≤ 1/4+0,26 bleibt der Referenzradius über 9 und die Geschwindigkeit unter eins. Schon m = 256 begrenzt die Laufzeit auf weniger als 0,26. Für alle bewerteten optimalen m endet die frühe Messung vor dem ersten Zieltermin. Angenommen sind ein gemeinsamer Uhrmassstab, exakte Winkel und Sendetermine, eine ideale Führung und eine auf q gerundete Laufzeit. Für die Schätzung m s_gelesen/(2π) liefert 3 < π < 22/7 den absoluten Fehler

    E ≤ 440/(7m−44) + m q/12.

Der erste Anteil fällt mit feineren Winkeln. Der zweite wächst, weil eine kurze Laufzeit stärker unter der endlichen Zeitauflösung leidet. Wir minimieren die obere Schranke unter Zweierpotenzen m von 256 bis 2³⁰. Die Gerätewahl hängt ausschliesslich von den angenommenen Grenzen ab.

| q | gewähltes m | Radiusfehler höchstens | Vorzeichen D₂ sicher | Wegfehler unter 0,1 % sicher |
|---|---:|---:|---:|---:|
| 2⁻³⁰ | 2²⁰ | 1,414 × 10⁻⁴ | 0/12 | 0/12 |
| 2⁻⁴⁰ | 2²⁵ | 4,417 × 10⁻⁶ | 12/12 | 0/12 |
| 2⁻⁴⁴ | 2²⁷ | 1,105 × 10⁻⁶ | 12/12 | 12/12 |
| 2⁻⁴⁸ | 2²⁹ | 2,761 × 10⁻⁷ | 12/12 | 12/12 |
| 2⁻⁵² | 2³⁰ | 7,841 × 10⁻⁸ | 12/12 | 12/12 |

Für die quadratische Fortschreibung verstärken sich frühe Fehler um höchstens die Summe der absoluten Interpolationsgewichte 1+2k(k−2), bei k = 8 also um 97. Die Rechnung addiert den halben N12-Radiustakt je Eingabe und Ziel und reduziert den Weg im Nenner um einen Takt. Null Treffer bedeuten, dass die Schranke keine Garantie liefert. Die Zahlen belegen weder minimale Anforderungen noch die technische Realisierbarkeit einer solchen Winkelteilung. Ein im Modell selbst erzeugtes Lichtsignal und seine Rückwirkung fehlen.
