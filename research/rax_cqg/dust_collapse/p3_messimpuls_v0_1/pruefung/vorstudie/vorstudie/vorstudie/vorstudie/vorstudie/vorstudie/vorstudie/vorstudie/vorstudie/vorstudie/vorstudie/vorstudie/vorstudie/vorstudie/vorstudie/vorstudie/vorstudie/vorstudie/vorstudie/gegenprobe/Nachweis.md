# Gleicher Zeitkontrast bei verschiedenem Vorzeichen

Im stationären Modell aus #543 seien bei W = 2051

    A = (t₉ − t₈) − (t₈ − t₇),    D = w₉ − w₈.

Für jede Ordnung gibt es zwei zulässige Geschichten mit denselben Materialkonstanten κ und m, identischem A und unterschiedlichem Vorzeichen von D. Alle acht frühen Kräfte und die Zeit an 3 liefern in der feinsten Stufe d dieselbe Meldung wie das V-Paar der jeweiligen Ordnung. Die Parameter und Anzeigen werden jeweils innerhalb einer Ordnung verglichen.

| Ordnung | A exakt | D im Minusfall | D im Plusfall |
|---|---|---|---|
| N25 | 0,012985886031669277825939 | −1,7761712 · 10⁻¹⁸ | +1,7761839 · 10⁻¹⁸ |
| N26 | 0,012847354999793324866985 | −1,8605460 · 10⁻¹⁸ | +1,8605318 · 10⁻¹⁸ |

Die beiden Spalten für D sind gerundet. Für jedes Paar gilt auf beiden Seiten |D| > 1,776 · 10⁻¹⁸. Die drei Präparationswerte a, b, c unterscheiden sich. Innerhalb jeder Geschichte bleiben sie für alle vier Stellungen konstant.

## Konstruktion

Aus den gespeicherten Zentren von V⁻ und V⁺ wird je Ordnung der komponentenweise Mittelwert gebildet. Die auf 35 Nachkommastellen gerundeten Mittelwerte von κ und m werden als exakte Zahlen festgehalten. Aus dem mittleren Zustand stammen drei Vorgaben. A wird auf 24 Stellen, P₁₅ bei W = 2042 auf 17 Stellen und P₂₂ bei W = 2042 auf 14 Stellen gerundet. Nur die Vorgabe von P₂₂ wird anschliessend verschoben, um +4,9 · 10⁻¹⁵ im Minusfall und −4,9 · 10⁻¹⁵ im Plusfall. Beide Werte bleiben in derselben Zelle. Die drei freien Quellen a, b, c werden diesen drei Bedingungen angepasst. Die Konstruktion ist ein gezielter Existenztest unter Verwendung bekannter Grenzfälle.

## Einschluss

Das System G hat vier freie Zustandsvektoren in der Reihenfolge W = (2042, 2054, 2051, 2048) und die drei gemeinsamen Quellen als Unbekannte. Zu allen stationären Gleichungen kommen die drei exakten linearen Vorgaben für A, P₁₅ und P₂₂ hinzu. Die Dimension beträgt 167 bei N25 und 175 bei N26. Nach dem Newton-Vorschlag werden in der Maximumsnorm und der zugehörigen Zeilensummennorm für das Zentrum x, die Näherungsinverse R und den Radius ρ = 10⁻³⁸ rational geprüft

    ‖I − R G′(x)‖ < 10⁻⁴⁵,
    c = ‖I − R G′(x)‖ + ‖R‖ L ρ < 10⁻¹²,
    ‖R G(x)‖ + cρ < ρ.

Bei festem Material treten die Quellen affin auf. Nur der quadratische Volumenterm trägt zur Änderung von G′ bei. Für jede betroffene Zeile genügt wie in #541 die Summe von 4|Cᵢⱼ| über die beteiligten Kanten. Die vier Zustandsblöcke haben getrennte Zeilen. Damit gilt L < 640. Die erste Ungleichung liefert die Invertierbarkeit von R. Die übrigen garantieren durch Kontraktion von x ↦ x − R G(x) genau eine Lösung im jeweiligen Würfel. A und P₁₅ sind deshalb **exakt** gleich. Die Differenz D hat einen Fehler von höchstens 2ρ gegenüber dem jeweiligen Zentrum.

Die Zeitordnung, Gewichte, Kraftgrenzen und Zugehörigkeit zum Suchgebiet aus #542 werden mit Radien geprüft. Alle sechs passiven Stufen a, b, c, d, p und q stimmen jeweils mit den beiden V-Meldungen aus #543 überein. Der Abstand eines Messwerts zur nächsten Zellgrenze übersteigt stets 0,009 Rasterschritte. Zusätzlich stimmen die Zeiten an 3 bei allen vier Stellungen auf 17 Nachkommastellen mit V⁻ und V⁺ überein. Zwischen den beiden neuen Geschichten unterscheiden sich die ungerundeten t₃-Werte jeweils um mehr als 2,7 · 10⁻²⁰ und weniger als 2,9 · 10⁻²⁰.

Die Gegenpaare schliessen eine garantierte Vorzeichenentscheidung aus den genannten Anzeigen, Material, Ordnung und A allein aus. Weitere unabhängige Zeitwerte, ungerundete Kräfte oder bekannte Präparationen können zusätzliche Information liefern. Die Fälle liegen gezielt nahe D = 0 und erlauben keine Aussage über die Häufigkeit solcher Mehrdeutigkeit.

## Prüfung

Vom Paketverzeichnis aus führt der Befehl die Konstruktion und die rationale Prüfung aus und vergleicht die Ergebnisdatei byteweise.

    python3 -I -B -S gegenprobe/contrast.py

In contrast.json sind die Materialwerte und die drei Messvorgaben exakt. Die Quellen und Zustände sind Zentren der Einschliessungen. t3_17 enthält die mit 10¹⁷ multiplizierten gerundeten Zeitangaben.
