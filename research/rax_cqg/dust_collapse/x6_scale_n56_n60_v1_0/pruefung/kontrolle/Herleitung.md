# Interne Gegenrechnung · Was bleibt trotz ausgeglichener Summe?

Die Prüfung verwendet die N56-Festlegung und die neun Armgraphen aus N54. Sie importiert keinen Rechenkern der Hauptrechnung. Alle Entscheidungen fallen mit ganzen Zahlen. Nur für die Ausgabe werden die Werte auf zwölf Nachkommastellen gerundet.

## Von der Ordnung zu den Gradienten

Die Kanten der sechs Arme beginnen an der gemeinsamen Wurzel. Auf jeder Armspitze setzen die Kinder mit den entsprechenden Armpaaren auf. Jede passende Fünfergruppe erhält eine eigene Viererkette. Jede Menge strikter Vorgänger entsteht aus den unmittelbaren Vorgängern und deren Vergangenheit. Die Zahl der Zwischenorte eines Paares i ≺ j ist die Grösse des Schnitts von Zukunft(i) und Vergangenheit(j). Sie liefert für 0, 1, 2, 3 Zwischenorte die Koeffizienten 1, −9, 16, −8, sonst null.

Die Zeiteinheit ist 1/T mit T = 350000 · 2¹⁶⁰. Damit liegen die Eingaben, das Mittel m und die drei ersten Folgetermine exakt auf dem Raster. Jede entsprechende Division prüft den Rest null. Die erste Uhr erfüllt die Gleichung Σᵢ cᵢⱼ(tⱼ − tᵢ) = 0 bei ihrer Erzeugung. Hier ist t die ganzzahlige Zeit in Rastereinheiten. Der Abstand dieser Uhr zum Gruppenmittel ist d. Die zweite und dritte folgen bei m + 2d und m + 3d.

Mit U = 3528 T² und L = 4096 U erhält die Spalte j den Gewichtszähler

    Wⱼ = 531 U + 19 Σᵢ cᵢⱼ (tⱼ − tᵢ)².

Das Gewicht ist Wⱼ/L. An den 25 Eingangsstellen gilt das feste Gewicht 1/8. Die neun ursprünglichen Kinder tragen jeweils 493/4096. Das Programm prüft die freien Gewichte gegen Fⱼ = 19 + (19/U) Σᵢ cᵢⱼ (tⱼ − tᵢ)² und Wⱼ − L/8 = U Fⱼ.

## Einschliessung der frühen vierten Uhr

Für t₄ = m + z entsteht aus der vollständigen Spalte W₄ = a z² + b z + c. Die Koeffizienten aller fünf Kinder sind an jeder der vier Folgespalten jeweils gleich. Der Zähler der mittleren Reaktion ist daher

    r(z) = Σₖ₌₁³ cᵢₖ Wₖ (tₖ − m) − 8 z W₄.

Der Nenner ist P = LT. In allen Fällen gilt a < 0 und b ≤ 0. Folglich ist r streng konvex auf z > 0. Die Werte bei 3d und 4d sind positiv, jener bei 6d ist negativ. Es gibt genau eine Nullstelle zwischen 4d und 6d und keine zwischen 3d und 4d. Halbierung bis zu benachbarten Rasterpunkten liefert eine Einschliessung. W₄ fällt dort streng. Alle Zeitordnungen und 0 < Wⱼ < L gelten im gesamten eingeschlossenen Bereich.

Jedes Paar liefert an i den Beitrag cᵢⱼ Wⱼ (tⱼ − tᵢ)/P und an j dessen Negatives. Da nur die vierte, jeweils letzte Zeit ein Intervall hat, lassen sich die positiven Faktoren separat durch die unteren und oberen Grenzen einschliessen. Der Koeffizient bestimmt die Richtung der Grenzen. Die Breite jedes summierten Gradienten bleibt unter 10⁻⁴⁰. An den unteren Zeitgrenzen prüft das Programm zusätzlich exakt die Identitäten für alle Orte einschliesslich der offenen Randuhren

    Σⱼ pⱼ = 0,
    19 Σⱼ tⱼ (P pⱼ) = Σⱼ Wⱼ U (19 − Fⱼ).

Beide Identitäten gelten durch die Paaraufhebung auch an der wahren Nullstelle. Die zweite folgt aus dem Beitrag −19 cᵢⱼ Wⱼ (tⱼ − tᵢ)² zum Moment. Die Protokollspalten input und open geben die Summe an den 25 Eingängen und die Summe an den vier offenen Uhren aller Stränge am unteren Zeitende an.

## Warum der Mittelwert täuscht

Auf einem Strang g beträgt der Beitrag am Kind i bei exakter mittlerer Freigabe A_g (m_g − uᵢ). Dabei sind u und m hier in Skalenzeiten gemessen und A_g = w₁ − 9 w₂ + 16 w₃ − 8 w₄. Das Prüfprogramm schliesst in jedem Test 0,38 < A_g < 0,41 ein. Der Gesamtbeitrag über alle Kinder verschwindet. Die Projektion auf die Abweichung vom Startwert ergibt dagegen

    Σᵢ (uᵢ − 64) pᵢ = − Σ_g A_g Σᵢ∈g (uᵢ − m_g)².

Für jede der 54 Störungen liegt selbst die obere Intervallgrenze dieser Projektion strikt unter null. Somit heben sich die Reste auch nach Überlagerung der Gruppen nicht an jedem Kind auf. Die neun synchronen Kontrollen bleiben unter der Schwelle 10⁻³⁰. Der kleinste maximale Betrag unter den gestörten Fällen beträgt gerundet 0,000695042835 in Klasse 8 beim Einzelfehler 10⁻⁴. Der grösste beträgt 0,668920184624 in Klasse 1 bei der Rampe mit Schritt 10⁻². Im Protokoll bezeichnet die Zahl hinter dem Fallnamen den Schritt in Einheiten von 10⁻⁴. Das Urteil verwendet für eine Ablehnung die untere Schranke des Maximums, für die Annahme seine obere Schranke.

## Rang und Reichweite

B hat neun Zeilen und pro Gruppe eine Spalte mit fünf Einsen. Der Eintrag (i,j) der Gram-Matrix BBᵀ zählt die Gruppen mit beiden Kindern. Ganzzahlige Elimination nach Bareiss mit kontrollierter Teilbarkeit ergibt neun positive Hauptminoren pro Vertreter. Der letzte ist die protokollierte Determinante. Also hat B überall Zeilenrang neun. Das ist ein separater linearer Befund. Diese Gegenrechnung bestimmt keine global korrigierten vierten Zeiten. Die Störproben und die Ordnung sind intern vorgegeben, eine externe Replikation steht aus.
