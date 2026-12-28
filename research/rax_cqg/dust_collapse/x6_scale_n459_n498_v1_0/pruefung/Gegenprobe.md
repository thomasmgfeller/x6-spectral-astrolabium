# N478 · Kann ein zweiter Zugang den Leser entlasten?

**Ergebnis.** Wenn die bisherigen Zeiten den Referenzwerten aus N428 entsprechen, reicht auch jede Kombination aus X und weiteren freien r-Anschlüssen als Eltern des letzten Lesers Y für dessen innere Zeitstationarität nicht aus. Der Ausschluss gilt sogar, wenn die Uhr von X extern vorgegeben wird. Die Zahl der Anschlüsse und die Ordnung der beiden Stämme bleiben hier vorgegeben.

## 1. Direkter Leser bei beweglichen älteren Uhren

Mit den Zeiten x von X und y von Y sei Y maximal und nur an X angeschlossen. Jeder der n ausgewählten Zweige liefert beim Übergang von X zu Y je einen zusätzlichen Zwischenort. Die Koeffizienten von r, q, den beiden ℓ und den beiden k wechseln damit von (1, −9, 16, 16, −8, −8) zu (−9, 16, −8, −8, 0, 0). Frühere Vorfahren tragen null bei. Mit λ als Index der beiden ℓ je Zweig i ergibt sich

    (∂m_Y/∂y)/2 = (y−x) − 9 Σᵢ(y−rᵢ) − 8 Σᵢ,λ(qᵢ−ℓᵢλ)
                < −(9n−1)(y−x) < 0.

Es genügen n ≥ 1 und strikte Ordnung y > x > rᵢ > qᵢ > ℓᵢλ. Daher gilt R_Y > 0 für positive innere Modellmasse. Die entsprechende Teilableitung der Wirkung müsste auch dann verschwinden, wenn alle anderen Uhren gleichzeitig frei sind. Auf einer Zwangsfläche, die y nicht einzeln variieren lässt, entfällt dieses Argument. Die am k-Ort bei gleicher Präparation zusätzliche Reaktion −8m_X(x−vᵢλ) bleibt nach dem Anbau des Lesers bestehen. Bei Neuoptimierung der alten Zeiten muss auch deren eigener Ausgangsbeitrag neu berechnet werden.

## 2. Zusätzliche Eltern bei festen N428-Vorzeiten

Als Widerlegungsversuch erhält Y ausser X noch j einzelne r-Orte, die nicht bereits Vorfahren von X sind. Keine weiteren Elemente oder Kanten. Für n = 2,…,5 und 0 ≤ j ≤ 6−n definieren wir

    s = (r−9q+32ℓ−16v)/8,   d = x−s,   z = y−s,
    B(t) = (t−r)²−9(t−q)²+32(t−ℓ)²−16(t−v)²,
    C(t) = −9(t−r)²+16(t−q)²−16(t−ℓ)²,
    f = 137/2 + n C(s) + j B(s),
    α = 1−9n+8j,   β = n[9(s−r)+16(q−ℓ)].

In diesem Abschnitt ist s die stationäre X-Zeit ohne Leser. Der Leser sieht je unmittelbar angeschlossenem Zweig B und je mittelbar angeschlossenem Zweig C. Zwischen gemeinsamen tieferen Vorfahren und Y liegen bereits mindestens vier Orte. Quadratische Entwicklung ergibt exakt

    m_Y = f + d² + α z² − 2(β+d) z.

Bei z ≤ 0 ist die halbe Steigung aus Abschnitt 1 zuzüglich 8jz weiterhin strikt negativ. Bei z > 0 erfordert Stationarität αz = β+d. Weil x > r und 0 < s−r < 1, gilt d > −1. Zudem β > 17. Also ist α positiv. Nur zwei Paare bleiben.

| n | j | α | Obergrenze f | Obergrenze f − β²/α |
|---:|---:|---:|---:|---:|
| 2 | 3 | 7 | 15 | −27 |
| 2 | 4 | 15 | 2 | −18 |

An der stationären Stelle wäre m_Y = f + d² − (β+d)²/α.

* Für −1 < d ≤ 0 folgt m_Y < f + 1 − 256/α < 0 in beiden Zeilen.
* Für d > 0 folgt aus z > d die Schranke (α−1)d < β. Folglich ist d² − (β+d)²/α < −β²/α, wiederum m_Y < 0.

Das widerspricht der positiven Modellmasse. Die Nullstelle bei m_Y = 0 wäre ein Randfall mit verschwindendem Gewicht. Sie gehört ebenso wenig zum Versuch wie x = y. Eine Lösung mit äusserer Kraft auf Y bleibt möglich. Für j > 0 erstreckt sich der Beweis weder auf veränderte Vorzeiten noch auf andere Elternklassen. Ein späterer Nachfolger von Y könnte dessen Reaktionsgleichung ebenfalls ändern.

## 3. Was die unabhängige Rechnung prüft

Das Skript gegenprobe.py verwendet ausschliesslich rationale Arithmetik und die Modellparameter der Referenz. Es liest kontakt.json, importiert aber weder das Kontaktprogramm noch den Intervallkern. Die 48 Masken verteilen sich auf 9, 18, 15 und 6 Fälle für n von 2 bis 5. Die Ablesung nach 0,01, bei 4,81 und nach Neueinstellung von X wird jeweils gegen die gespeicherten Spalten geprüft. Es gibt pro Aufbau 13 verschiedene Eingaben, da bei nur einem beteiligten r ausschliesslich die entkoppelte Kontrolle vorliegt. Die Rechnung für die 39 Paare von Spalten benutzt die Mittelpunkte von ℓ und v, eine unabhängige rationale Bisektion und absolute Vergleichstoleranz 10⁻⁸. Frühere Reaktionen und Lastspitzen werden durch diese Gegenrechnung nicht vollständig reproduziert.

Für die Schranken in Abschnitt 2 verwendet das Skript getrennt die ganzen Eingabeintervalle der Referenz mit Radien 4·10⁻²³ bei ℓ und 10⁻²³ bei v. Jeder positive Summand in B und C wird nach oben und jeder abgezogene Betrag nach unten abgeschätzt. Die obere Schranke für f und die untere für β ergeben die angegebenen strikten rationalen Schranken. Die kontinuierliche Aussage folgt aus dem Beweis unabhängig von der Anzahl geprüfter Zeitpunkte. Alle Rechnungen sind projektintern.
