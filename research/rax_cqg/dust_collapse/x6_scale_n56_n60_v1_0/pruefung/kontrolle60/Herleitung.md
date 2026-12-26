# N60 · Kontrolle der gesamten Ordnungen

Diese interne Gegenrechnung verwendet die Gruppen und die transitiven Vergangenheiten von N56. Die Iteration und die fünften Uhrzeiten werden getrennt vom Hauptprogramm berechnet. Für jede Geometrie prüfen wir synchron, A und B. Die Präparationen und Abbruchregeln stehen in ../n60/Plan.md.

## Neun Summen

Mit B als Inzidenzmatrix der neun Kinder gegen die Gruppen entsteht BBᵀ durch direktes Zählen der gemeinsamen Gruppen aller Kinderpaare. Die Inverse wird durch rationale Zeilenumformung bestimmt und BQ = I für Q = Bᵀ(BBᵀ)⁻¹ exakt geprüft. Die Startuhr je Strang ist Σ cᵢ tᵢ / Σ cᵢ, aus den Kopplungen ihrer gesamten Vergangenheit. Der Abstand zum Gruppenmittel wird zweimal wiederholt. Die vierte Zeit erhält die im Plan vorgegebene gemeinsame Korrektur.

Für H = 19/3528 und jede Spalte j mit Zeit u gilt

    Fⱼ = 19 + H Σ cᵢⱼ (u−tᵢ)²
    wⱼ = 1/8 + Fⱼ/4096 ab den Kindern, davor 1/8.

Bei jedem Update bleiben die Beiträge der vorangehenden Spalten konstant. Für jede vierte Spalte wird wⱼ neu berechnet. Der Beitrag wⱼ cᵢⱼ (u−tᵢ) wird dem Vorgänger i zugerechnet und von der Uhrreaktion des neuen Ortes abgezogen. Die neun Summen R gehen mit positivem Vorzeichen in a ← a + R/0,558 ein. Nach Erreichen der Toleranz werden alle Spalten von Grund auf ausgewertet. Der Fehlervergleich verschiebt die vierte Uhr der lexikographisch ersten Gruppe um +0,01 und berechnet auch dann die Gewichte neu.

## Frühe fünfte Uhr

Die zusätzliche Spalte wird wieder durch Zählen der Zwischenorte in der Gesamtordnung aufgebaut. Nur die vier Orte desselben Strangs koppeln. Die Summe der Koeffizienten (−8,16,−9,1) verschwindet. Damit ist w₅(y) affin in der ursprünglichen Skalenzeit y. Der Rest am ersten Folgeort lautet

    f(y) = p₁ − 8(y−u₁) w₅(y).

In allen Fällen liegt u₄ unter 88. Das Programm prüft f(88)>0>f(89), negative Gewichtssteigung und f′(89)<0. Weil f′ linear ansteigt, liegt in diesem Fenster die erste geordnete Nullstelle. Acht Newton-Schritte ab 88,5 werden über die direkte Auswertung der Gewichtsgleichung kontrolliert. Für jeden Strang bleibt die Reaktionssumme der offenen Uhren numerisch unverändert, während die bisher erste Uhr einen Restbetrag unter 10⁻⁵⁰ erreicht. Die späten Wege werden hier nicht geprüft.

## Prüfungen und Ausgabe

An beiden Schnitten werden alle vergleichbaren Zeiten, die Gewichtsgrenzen, die freien Gewichtsableitungen und die Identitäten Σp = 0 sowie H Σ t p = Σ w (19−F) geprüft. Die Eingangs- und Kinderreaktionen bleiben beim fünften Schritt unverändert. Vier Uhren je Strang behalten nichtverschwindende Beiträge. Die Summen am offenen Rand und an den 25 Eingängen haben entgegengesetzte Vorzeichen. Dies sind Ableitungen der Wirkung, keine physikalische Energiebilanz.

Lauf.txt listet Fall, Klasse, Updatezahl, grösste absolute Korrektur der vierten Zeit, grössten absoluten Kinderrest vor und nach Fehlereinbau, Eingangssumme, offene Summen nach vier und fünf Schichten sowie Extremwerte der fünften Zeit. Die 18 gestörten Ordnungen benötigen jeweils neun Updates. Die grösste Änderung bleibt unter 0,000945. Alle fünften Zeiten liegen zwischen 88,54108 und 88,54279. Die numerischen Protokollgrössen stimmen bei 78 und 116 Stellen bis auf weniger als 10⁻⁶⁰ überein. Die Rechnungen sind interne numerische Kontrollen.
