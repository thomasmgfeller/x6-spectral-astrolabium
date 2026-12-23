# I1.15 · Ein eindeutiger Abschluss in allen sechs Parameterbereichen

Der Beweis ergänzt die [Elimination](Auswahl.md). Er verwendet keine Feldpolynome oder Lösungen als Eingabe. [monoton.py](monoton.py) setzt die Modellregel und die frühe Präparation ein. Die drei Modusintervalle für D lauten [1938,81 bis 1948,07] in L, [1901 bis 2050] in B und [1940,9995 bis 1941,002] in U. Dazu kommen je beide Vorzeichen s, |a| ≤ 1,5 · 10⁻⁹ und |W − 2049| ≤ 0,01. Die Aussagen gelten auf den festgelegten Wurzelästen und für die vorgegebene Paarregel.

## Einschluss auf jedem Teilintervall

Jeder Bereich wird mit elf geschlossenen Intervallen der Breite 6 in Z kombiniert. Sie überdecken [−32,34] lückenlos. Zusätzlich wird Z = 0 separat eingeschlossen. Nenner und Wurzeln werden rational geprüft. Die Intervallarithmetik schliesst positive Quadratwurzeln über die ganzzahlige Quadratwurzel ein und rundet äussere Grenzen nach aussen.

1. Für die nächste Zeitgleichung sei q eine Näherung aus den Mittelpunkten der Vorgängeruhren auf dem gewählten Ast. Bei festgehaltenen Vorgängern beträgt die Ableitung nach der neuen Uhr 2G. Setze g = inf(σG(q)) und ρ = sup|F(q)|/g. Geprüft werden g > 0 und g > 2|A|ρ, wobei A die Summe der Eingangskoeffizienten ist. Auf dem Intervall q ± ρ hat die Ableitung das gewählte Vorzeichen und Betrag grösser als g. Somit wird die Nullstelle eingeschlossen. Der Fall ρ = 0 ist direkt gelöst. Der Mittelwertsatz schärft den Einschluss durch q − F(q)/(2G(q ± ρ)).
2. Aus F = 0 folgt für die Ableitung nach Z die Formel t′ⱼ = Σᵢ cᵢⱼ(tⱼ − tᵢ)t′ᵢ / Gⱼ. Die Quellen sind bei fester Präparation konstant, t′₃ = 1/S. Alle Nenner bleiben von null getrennt.
3. Schreibe das verbleibende lineare System ohne R₇ als A v = b. Hier bezeichnet A die ganze Koeffizientenmatrix. Die Zeile 20 wird wie in der Elimination durch die normierte Reaktionsdifferenz ersetzt. Die Abhängigkeit der rechten Seite vom normierten D-Wert u wird in den Zeilen 0, 1, 2 und 20 als gemeinsamer Vektor l mal u herausgezogen. Andere Unsicherheiten werden unabhängig eingeschlossen. Das gemeinsame Vorzeichen in diesen vier Zeilen verhindert eine unnötig breite Schranke.
4. P ist eine mit ganzen Zahlen angenäherte Inverse der Mittelpunktmatrix. Für einen festen Näherungsvektor x berechnet der Prüfer komponentenweise C ≥ |I − PA| und h ≥ |P(b − Ax)|. Im zweiten Ausdruck wird der gemeinsame Beitrag durch |P l| beschränkt. Er sucht positive Radien r, die h + Cr < r erfüllen. Das ist ein direkter Kontraktionsbeweis für v ↦ v + P(b − Av) auf x ± r in der mit r gewichteten Maximumsnorm. Insbesondere ist PA und damit A invertierbar. Die Ableitung folgt aus A v′ = b′ − A′v mit demselben Test und der bereits eingeschlossenen Lösung. Die Rundung von P und des Näherungsvektors ist durch den Resttest erfasst.
5. Einsetzen in R₇ mit der Produktregel für wⱼ t₇ liefert die folgenden äusseren ganzzahligen Grenzen. Die zweite Spalte gilt bei Z = 0, die dritte über das ganze Z-Intervall.

| Familie | R₇(0) | dR₇/dZ |
|---|---:|---:|
| L N25 | [57 813, 59 943] | [14 679, 26 779] |
| L N26 | [56 923, 58 983] | [14 044, 25 628] |
| B N25 | [58 953, 60 502] | [14 696, 26 764] |
| B N26 | [58 020, 59 524] | [14 060, 25 613] |
| U N25 | [58 220, 58 678] | [14 719, 26 739] |
| U N26 | [57 318, 57 757] | [14 083, 25 588] |

## Schluss und Geltungsgrenze

Wegen R₇(−5) < 61 000 − 5 · 13 000 < 0 und R₇(−2) > 56 000 − 2 · 27 500 > 0 existiert genau eine Nullstelle auf [−32,34]. Dieselbe Iteration ab Z = 0 funktioniert für alle sechs Bereiche. Die Hilfswerte während der Suche sind keine zusätzlichen physikalischen Ereignisse. Die Elimination erlaubt Zwischenwerte ausserhalb der Gewichtsschranken. Die Existenz einer zulässigen Lösung im ganzen Bereich folgt ergänzend aus der älteren, im Archiv erneut geprüften I1.6-Rechnung auf denselben Ästen. Jede ihrer Lösungen muss diese Nullstelle treffen. Unabhängig davon werden 216 einzelne Lösungen im ursprünglichen System eingeschlossen.

[Zurück zur Übersicht](README.md)
