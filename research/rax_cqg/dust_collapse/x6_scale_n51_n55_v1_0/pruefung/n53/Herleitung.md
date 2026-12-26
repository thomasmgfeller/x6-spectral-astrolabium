# N53 · Vier Nachfolger statt sofortiger Freigabe

N52 erzwingt eine Änderung der Fragestellung. Die 25 Eingangsorte bleiben präpariert, alle Reaktionen werden bilanziert. Der folgende Test lässt die Uhr eines Kindes vier weitere Schichten offen. Ihr gespeicherter Wert bleibt 64. Nur ihre Wirkungsableitung p = (∂I/∂u)/H mit H=19/3528 wird weitergeführt. Ab dem fünften Nachfolger auf derselben Kette liegen vier Zwischenorte vor. Für solche Intervalle ist c=0. Neue Seitenäste bleiben ausgeschlossen. Ohne diese Annahme wäre ein Abschluss nicht garantiert.

## Ein Strang über r Kindern

Bezeichne die sortierten Anzahlen beteiligter Kinder je Arm mit g. Sie summieren sich zu 2r. Der k-te Folgeort hat jedes beteiligte Kind mit Koeffizient C[k−1] in seiner Vergangenheit, C=(1,−9,16,−8,0,…), ab Index 0. Am Arm mit n>0 Beteiligungen zählen die früheren Orte 56,48,32 ab Index n+k−1 aufwärts. Von den früheren Folgeorten j kommt C[k−1−j]. Die gemeinsame Wurzel und die Armzeit 17 tragen hier null bei. Diese Zählung berücksichtigt mehrfach verwendete Armpaare.

Rechne relativ zu 64. Aus der freien Uhrgleichung der ersten Spalte folgt d=Σct/Σc über die dortigen Vorgänger mit relativen Zeiten t. Keine Nennernullstelle im Test. Wir benutzen diesen Wert nur zur Initialisierung. Die nächsten zwei Zeitabstände bleiben per Zusatzannahme gleich d. Alle drei Orte gehören weiter zum offenen Rand. Bei jeder Spalte mit Zeit y gilt aus freier Gewichtsvariation

    w(y) = (531 + H Σ c(y−t)²)/4096.

Das vierte Gewicht W ist eine Funktion des Verhältnisses x=(u₄−64)/d. Es gilt mit x>3

    W(x) = [531 + H d² (8(1−r)x² − 2x − 11)]/4096,
    p_Kind/d = w₁ − 18w₂ + 48w₃ − 8x W(x).

Der ursprüngliche Gradient des Kindes ist null. Die letzte Zeile ist daher dieselbe Abschlussbedingung für alle r Eingänge. Wir lösen sie erst beim vierten Schritt, ohne frühere Uhren zu ändern. Die entgegengesetzten Reaktionen werden am offenen Rand mitgeführt. Für jede neu hinzugenommene Spalte beträgt der Zuwachs bei i genau w cᵢ(y−tᵢ), am neuen Ort minus die Summe. Das ist eine Auswertung auf wachsender Vergangenheit. Die Reaktion ist eine Ableitung im erweiterten Gebiet, kein rückwärts laufendes physikalisches Signal. Eine lokale Übertragung der Bilanz über einen realen Träger wurde nicht modelliert.

## Ausschluss und Existenz

Für alle nach den ersten drei Schritten verbliebenen Profile gilt r≥2 und P=(w₁−18w₂+48w₃)/8>0. Die kubische Funktion f=xW−P ist rechts von 3 streng konkav und fällt schliesslich gegen minus unendlich. Bei f(3)<0 sind zwei einfache Wurzeln rechts von 3 genau dann möglich, wenn f′(3)>0 und die Diskriminante positiv ist. Denn der linke Extrempunkt liegt bei negativem x, das positive Maximum dann rechts von 3. Bei f(3)>0 gäbe es eine Lösung. Grenzfälle wurden durch rationale Einsetzung ausgeschlossen. test.py schliesst alle Treffer durch Vorzeichenwechsel ein und prüft W auf den Intervallen. Die getrennte Gegenrechnung nutzt Sturm-Folgen.

Von 4’599 Gruppen scheitern 1’060 beim Start, 840 bei den Gewichten und 2’234 bei der vierten Zeit. Die 465 erfolgreichen Gruppen besitzen genau das Profil (1,1,2,2,2,2). Also r=5 und d=144/35. Die Zeitwurzeln liegen bei x≈5,2642987 und x≈10,0146491. Die kleinere ist die vorab festgelegte Konvention. Die Wahl ist durch die Gleichungen allein offen.

Diese Zuordnung wurde im kleinen endlichen Test entdeckt. Die Gruppen sind Alternativen und keine Zufallsstichprobe. Die 25 alten Randorte und die vier neuen Zeitargumente je Strang bleiben Randdaten. Die Nachrechnung aller Spalten und Bilanzen steht in ../kontrolle. Die hier verwendete Gewichtskorrektur, der Start und die Strangform sind Zusatzannahmen. Aus der Bilanz ergibt sich weder eine physikalische Energie noch ein geschlossener Materiestrom.
