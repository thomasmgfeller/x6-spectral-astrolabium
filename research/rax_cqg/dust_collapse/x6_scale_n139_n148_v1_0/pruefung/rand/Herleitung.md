# N146 · Lassen sich beide Erweiterungen durch die Randlast unterscheiden?

Explorative Verschärfung nach Kenntnis des Zweierbeispiels. Vor dieser Zusatzrechnung legen wir die Kontrolle fest. Die beiden Vorzeichenanteile von (x−1)²(y−1)²(x−y)² sollen auf je neun Armorten zwei verschiedene, unter Armtausch stabile Mengen neuer Maxima ergeben. Die Koeffizienten zählen Vielfachheiten, die Exponenten verschieben die Elternränge ab 5. Prüfe bei neuer Zeit 13 die vollständige Wirkung, freie Variationen, sämtliche alten und nach Gewicht sortierten neuen Zeitreaktionen und die Nichtisomorphie. Scheitert eine Gleichheit, entfällt die entsprechende Verschärfung. Mehrere Orte mit identischer Vergangenheit sind zugelassen.

## Konstruktion

Die [N80-Wirkung und die Stammpräparation](../geburt/Herleitung.md) bleiben gleich. Die Zeiten von F, A₁ und B₁ sind frei, die übrigen vorgegeben. Ausser am viergliedrigen Stamm variieren alle Gewichte. Auf beiden Armen befinden sich neun Orte bei 4 bis 12. Jedes neue Maximum hat die direkten Eltern Aᵢ und Bⱼ. Sei Cᵢⱼ der Koeffizient von x^(i−5) y^(j−5) in

    P(x,y) = (x−1)²(y−1)²(x−y)².

In Variante I entstehen max(Cᵢⱼ,0) solche Orte und in II max(−Cᵢⱼ,0). Die [Matrizen](Lauf.txt) sind symmetrisch. Das Verfahren ist unabhängig von der Benennung der Arme. Alle alten Orte haben Nachfolger. Die grösste Klasse von Maxima mit derselben strikten Vergangenheit hat in I zwei und in II sechs Elemente. Diese Zahl ist unter jeder Umbenennung invariant. Damit sind die beiden 41-Orte-Ordnungen verschieden, auch ohne Markierungen.

## Warum die Gleichheit exakt ist

1. Am neuen Ort ist D = −34 − 2(10−i + 10−j) = 2(i+j)−74. Die letzten vier Beiträge je Arm liefern diese Identität durch Ausmultiplizieren. Ältere Beiträge verschwinden. Es folgt w = z[2(i+j)−11/2]/4096 mit z = 1062/137. Alle Gewichte sind positiv und kleiner als eins.
2. Weil P(t,t) identisch verschwindet, sind die Anzahlen für jede feste Summe i+j gleich. Somit stimmen Anzahl, Gewichtsverteilung und Wirkungszuwachs überein. Die neue Zeitableitung ist 2zw, denn je Arm ist die gewichtete Summe der Zeitabstände mit Koeffizienten 1, −9, 16, −8 gleich −1. Wir ordnen die neuen Stellen nach ihrer Rangsumme einander zu.
3. P(x,1) und die erste y-Ableitung bei y=1 verschwinden. Für jede Zeile verschwinden daher die Summe der Cᵢⱼ und die Summe der j Cᵢⱼ, ebenso spaltenweise. Am alten Aₖ trägt eine neue Spitze bei i ≥ k genau z w c(i−k)(10−k) zur Zeitableitung bei. Für festes i ist dieser Ausdruck affin in j. Jede Zeile löscht die Differenz. Dasselbe gilt für B. Die freien Uhren erhalten keine Zusatzlast, weil i,j ≥ 5. Die alten Gewichtsableitungen bleiben unverändert. Das Programm baut alle Intervalle aus den direkten Eltern auf und prüft die Gleichheiten mit Brüchen.
4. Beide Varianten ergeben ΔS = 39088750887/153755648. Am kleineren Beispiel mit sieben Orten je Arm unterscheiden sich zwölf alte Zeitreaktionen. Für den Test gleicher Vergangenheiten zählen wir unter den neuen Orten. Ein erster Test am kleineren Beispiel bezog irrtümlich die beiden alten ersten Armorte in den Vergleich mit der neuen Gruppe ein. Die Begrenzung auf die neuen Orte behebt diesen Kontrollfehler. In der Neunerprobe sind dies genau die Maxima.

## Woran sich die Fälle doch unterscheiden

Zusatzprüfung nach dem Gleichheitsbefund. Verschiebe bei festgehaltenen Gewichten beide alten Enduhren gemeinsam um ε und lies die Summe der Zeitableitungen jener neuen Orte mit i+j=14 aus. Diese Gruppe ist am Ausgangsgewicht W = z(45/2)/4096 erkennbar. Die Ableitung dieser Summe nach ε, geteilt durch zW, zählt direkte Elternkontakte mit den alten Enden. Variante I hat (9,5) und (5,9) je einmal, Variante II keinen solchen Kontakt. Damit ergibt sich 2 gegenüber 0. Diese gemischte zweite Ableitung setzt einen kontrollierten Eingriff voraus. Eine Neuberechnung der Gewichte oder eine dynamische Messung wäre ein anderer Test.

Der Ausschluss betrifft die Rekonstruktion aus dem gemeinsamen Anfang, dem skalaren Wirkungswert, den Zeiten, Gewichten und ihren ersten Wirkungsableitungen am angegebenen Punkt. Eine zusätzliche Auswahlregel, Zwischenzustände, Verbote mehrfacher Vergangenheiten oder andere Randdaten können mehr Information liefern. Die nachträgliche Konstruktion ist keine statistische Stichprobe.
