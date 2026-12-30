# Kritische Prüfung vor N913 · 30. Dezember 2026

**Empfehlung PASS für die phasengebundene Dreifachentscheidung mit idealen lokalen Abgriffen.** Massgebend sind [Prüfplan](Pruefplan.md) und [Schwellenwahl](Norm.md). Die Entscheidung über Folgeversuche erfolgt gesondert.

## Prüfung der Voraussetzungen

Die unabhängige [Residualrechnung](Zeuge.md) bestätigt die strikte Kollision aus [Taylor](Taylor.md) im alten Fenster. Beim neuen Entwurf begrenzt die lokale Rotorphase die zulässigen Zeiten. Hinzu kommen eine geänderte Norm für alle drei Anschlüsse und ein anderer Schwellenfaktor. Ein ausschliesslicher Effekt der Phase lässt sich daraus nicht ableiten.

Die beiden N912-Verfahren teilen Mechanik und Voraussetzungen. Die Taylorrechnung verwendet 16 Schritte mit Faltungen und einem Restglied achter Ordnung. Die [Integralrechnung](Integral.md) ersetzt diese durch 160 Schritte, Ableitungshüllen und Integration über Bernstein-Koeffizienten. Für jede Zeit u im normierten Schritt gilt x(u) ∈ (1−u)X + u(X+hF) mit dem Startintervall X und einer Feldhülle F. Die Koeffizientenintervalle dürfen unterschiedliche Realisierungen für jedes u erfassen. Die positive Bernstein-Basis gestattet trotzdem die Integration mit den jeweiligen Intervallgrenzen. Die Kurve zwischen den Schrittenden wird dadurch mitgeprüft.

Die beiden Rechnungskerne enthalten getrennte Gegenkörper und Gegenkräfte an beiden Stufen. Die Geschwindigkeit des mittleren Empfängers tritt sowohl in der Rückwirkung des ersten als auch in der Eingangsbewegung des zweiten Wandlers auf. Gegenüber dem symmetrischen Nullzeugen erweitern beide Verfahren den Vergleich auf zwei getrennte Arme und eine bewegliche Mitte. Verschiedene Startwerte innerhalb einer Dreiergruppe bleiben durch Intervallsummen abgedeckt. Ein gemeinsames Intervall für jeden Summanden erzwingt keine Gleichheit der Summanden. Die sechs ungewählten X haben in [graph.py](graph.py) eine zusätzliche Lagehülle mit Radius 2·10⁻⁶. Die dortige Schranke aus zweimaliger Integration ihrer Einzelkraft bleibt strikt im Radius.

Der gemeinsame Graphprüfer wertet beide Hüllen aus. Die 55 Matrizen ergeben 4 620 Auswahlen, davon 296 anwendbare mit 16 Häufigkeitslisten. Beide Verfahren liefern dieselbe Aufteilung in 232, 48 und 16. Die 72 Umbenennungen erhalten die Kontaktstruktur und transportieren die Sperren. Die Ordnung, der Schutz 118/36/2 und die Lastprüfung verwenden den gemeinsamen Ordnungskern. Die höchste Graphlast liegt unter 22 325, die zusätzlichen Lasten werden separat begrenzt. Die gemeinsame Graphimplementierung begrenzt die Unabhängigkeit der Prüfung.

## Zeit und Anzeige

Die gemeinsame Anfangsphase pro Abgriffspaar verschiebt beide Zeiten. Für deren Versatz zählt die Differenz der lokalen Markenfehler plus der Unterschied der Nachläufe. Das Verfahren verlangt keine Synchronität zwischen beiden Rotoren. Aus beiden Rechnungen zusammen liegen die Abgriffe an W und Y innerhalb [0,007499818 bis 0,007500321], an L innerhalb [0,007500448 bis 0,007501372]. Die Berechnung des Versatzfehlers verwendet die absolute Beschleunigung des Plusarms. In der Integralrechnung umfasst das Ereignisfenster beide Abgriffe samt Zeiten dazwischen. In der Taylorrechnung gilt die Beschleunigungshülle über die ganze Bewegung. Beide Vergleiche von +100 mit +50 bei gleicher Signalzeit ergeben nach allen Lesefehlern strikt positive Abstände.

Zur Gegenkontrolle von [norm.py](norm.py) wurden die mechanischen Wirkungen A und A² auf die fünf Einheitsvektoren angewandt. Für die quartische Funktion f(t) = rᵢ(t) M⁻¹ rᵢ(t)ᵀ liefert die Boole-Regel den Mittelwert exakt als gewichtete Summe an den Stellen jH/4 mit Gewichten (7,32,12,32,7)/90. Alle drei rationalen Quadrate stimmen exakt mit [norm.json](norm.json) überein. Für jede der beiden [Taylor-](taylor.json) und [Integralrechnungen](integral.json) wurden aus allen 15 Betriebs- und Profilpaaren die grössten Nullbeträge N und kleinsten gerichteten Nichtnullwerte S neu bestimmt. Die direkte Prüfung in Millionsteln ergibt an jeder Stelle

    (10⁶ N + 1)² < 199² gᵢ²
    10⁶ S > 1 und (10⁶ S − 1)² > 201² gᵢ².

| Ort | N höchstens | S mindestens | Reserve mindestens |
|---|---:|---:|---:|
| W | 0,000089159 | 0,003391659 | 0,000108855 |
| Y | 0,000890328 | 0,009523046 | 0,000934822 |
| L | 0,005029728 | 0,019857619 | 0,006513709 |

Die Reserve enthält die Schwellentoleranz von ±0,5 %. Die Schranken gelten in rohen Impulseinheiten. Die minimale geforderte Reserve 0,000001 wird strikt übertroffen.

Die fünf Programme zeuge, taylor, integral, norm und graph reproduzierten ihre JSON-Ausgaben bytegleich unter Python mit den Optionen -IBS. Diese Wiederholung ist eine Reproduktionskontrolle. Offen bleiben die Rückwirkung einer realen Markenerkennung, die Übertragung auf ein genau genug auflösendes Gerät und die physische Erneuerung des Symbols. Eine neutrale Anzeige allein unterbricht den mechanischen Fluss nicht. N893 STOP und N906 negativ bleiben für die damaligen Regeln gültig.
