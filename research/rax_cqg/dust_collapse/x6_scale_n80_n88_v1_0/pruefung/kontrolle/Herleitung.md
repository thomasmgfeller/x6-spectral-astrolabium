# Gegenrechnung zu N80 und N81 · Differenzen der gesamten reduzierten Wirkung

**Umfang.** Dieselben sechs gerundeten Zentren und derselbe feste Rand wie im [Haupttest](../n80_82/test.py) sind Eingaben. Die Gegenrechnung verwendet getrennten Code und eine andere Auswertung der Wirkung. Sie ist eine interne Prüfung. Sie erzeugt keine neuen Startwerte aus einer lokalen Messvorschrift.

## Ganze Zahlen vor der Differentiation

Die drei Wege zum Ende der beiden Arme und zum Ende der Sonde legen für jedes Ereignis die letzten vier Vorfahren fest. Gemeinsame Vorfahren werden in der Wirkung nur einmal gezählt. Für eine freie Gewichtskomponente j ≥ 4 ist

    Sⱼ = 1024 wⱼ² − (531 + Z Dⱼ) wⱼ / 2 + 16,
    Uⱼ = wⱼ / k = 137/2 + Dⱼ,   k = Z/4096,   Z = 1062/137.

Nach stationärer Elimination erhalten wir Sⱼ/(Zk) = Konstante − Uⱼ²/4. Alle vier früheren Terme sind hinsichtlich der untersuchten freien Uhren konstant. In Einheiten L = 10¹⁰ für die ganzzahligen Uhren x = Lt werten wir daher die Summe der negativen Quadrate von 137L² + 2Dⱼ(x) aus. Der Skalierungsfaktor für diese Summe gegenüber der normierten Wirkung beträgt 16L⁴.

Für jede Koordinatenrichtung und für die Summe zweier verschiedener Richtungen wird die ganze Wirkung bei Verschiebungen −2h, −h, 0, h, 2h mit h = 10⁻⁷ ausgewertet. Die Ableitungsgewichte (1, −8, 0, 8, −1)/(12h) und (−1, 16, −30, 16, −1)/(12h²) sind für Polynome vom Grad höchstens vier exakt. Die gemischten Ableitungen folgen aus der zweiten Richtungsableitung entlang der Summe durch Abzug der beiden Diagonalbeiträge und Halbieren. Die Auswertung nutzt die feste polynomiale Ordnung auch ausserhalb der kleinen Prüfbox.

## Einschluss der Lösungen

Sei J die Hesse-Matrix der normierten reduzierten Wirkung am Mittelpunkt. Wir invertieren −J durch sukzessive Erweiterung von rechts unten. Positive Schurkomplemente garantieren positive Definitheit von −J. Das Matrixprodukt wird exakt geprüft. A sei die maximale absolute Zeilensumme der Inversen.

Innerhalb der Box vom Maximumradius r = 10⁻⁸ ist jede relevante Uhrdifferenz zwischen null und fünf. Da die Summe der absoluten vier Koeffizienten 34 beträgt, gilt für g = ∇Dⱼ/2 und K = ∇g komponentenweise

    |g| ≤ 170,   |K| ≤ 34,   |Δg| ≤ 68r,   |ΔUⱼ| ≤ 680r.

Die letzte Schranke folgt durch Integration der Ableitung entlang der Strecke. Der Beitrag −2ggᵀ − UⱼK ändert sich je Eintrag um höchstens (4 · 170 · 68 + 680 · 34)r. Für jede Zeile zählen wir über alle diese Zeile berührenden Terme jeweils die Zahl der beteiligten freien Uhren. Sei M der grösste dieser Zähler. Dann beschränkt q = A M (4 · 170 · 68 + 680 · 34)r die Lipschitzkonstante der Fixpunktabbildung mit eingefrorener inverser Hesse-Matrix. Die erste Verschiebung ist höchstens b = A mal der Maximumsnorm des Gradienten am Zentrum.

Über alle sechs Boxen gilt q < 0,000123 und b/r < 0,706283. Diese Abschätzung des ersten Schritts ist gröber als im Haupttest. Da b/r + q < 1, existiert in jeder Box genau eine stationäre Lösung. Die Schranke für U₅ der Sonde bestätigt auch dort w(Y₅)/W > 0,99 beim Anschluss an A₁ beziehungsweise < 0,90 beim Anschluss an F. Das ist eine Trennung in den vorgelegten Boxen. Weder globale Eindeutigkeit noch eine zeitlich gerichtete Informationsübertragung folgt daraus. Auch die Vorzeichen der reduzierten Hesse-Matrix belegen keine dynamische Stabilität.

[Programm](test.py) · [Prüfprotokoll](Lauf.txt)
