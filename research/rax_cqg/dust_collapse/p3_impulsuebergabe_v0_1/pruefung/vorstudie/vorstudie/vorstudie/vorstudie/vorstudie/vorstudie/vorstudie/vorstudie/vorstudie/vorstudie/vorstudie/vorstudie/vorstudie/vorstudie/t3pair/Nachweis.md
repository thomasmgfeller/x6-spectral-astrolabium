# Zwei Uhrenablesungen mit derselben Kraftmeldung

Prüfung im unveränderten stationären Modell #542 mit W⁻ = 2042, W⁺ = 2054, Zielstellung 2051 und Kontrollstellung 2048. Für beide Ordnungen N = 25 und 26 gibt es je drei neue Gegenpaare T, U und V. Jede Geschichte hat eigene Material- und Präparationswerte. Innerhalb jeder Geschichte gelten die fünf Werte gemeinsam für alle vier Stellungen. Die Grundannahmen von #542 über die zugelassenen Parameter, Gewichte, Kräfte, die Kausalordnung und die festgehaltenen Koordinaten gelten weiter.

## Welche Daten sind gleich?

Alle sechs neuen Geschichten einer Ordnung haben mathematisch exakt dieselben beiden Zeiten t₃⁻, t₃⁺ und dasselbe Kraftwort aus acht auf 13 Nachkommastellen gerundeten Kräften. Das Wort entspricht jeweils dem Fall N25 oder N26 aus #542. Die Zeiten sind Eingaben der Gleichungen und werden innerhalb der Paare nicht durch numerische Näherung gleichgesetzt.

| N | t₃⁻ | t₃⁺ |
|---|---|---|
| 25 | 3.1666619765962153561024987 | 3.1666676986349402332308557 |
| 26 | 3.1666619765020739514345986 | 3.1666676985408006664415068 |

Die Suche nach stationären Lösungen aus den fünf exakten Vorgaben und der Existenzbeweis kommen ohne eine Messung von w₄ aus. Die Wahl der schwierigen Ausgangslage stützt sich auf bekannte Versuchsdaten aus #542. Die Gegenpaare sind gezielt konstruiert. Die Häufigkeit dieser Konstellation in einer Grundgesamtheit folgt daraus nicht.

Im Paar T werden P₁₅⁻, P₁₇⁻, P₂₂⁻ und die beiden Zeiten exakt vorgegeben. Die ersten drei Eingaben liegen jeweils in den ursprünglichen Kraftzellen. Die Zeiten wurden aus lokalen Anpassungen nahe der Nullstelle des Ziels gewählt. Die Verschiebung der ersten drei Eingaben ist die in t3.py angegebene Richtung mit beiden Vorzeichen. Die beiden exakten Ziele haben unterschiedliche Vorzeichen mit |D| > 2.426·10⁻¹⁵. Der Abstand aller Kräfte zu den nächstgelegenen Zellgrenzen übersteigt 9.95·10⁻¹⁶.

Im Paar U werden P₁₅⁻, P₂₂⁻, P₂₂⁺ und die beiden Zeiten exakt vorgegeben. P₂₂⁺ wurde aus einer mittleren Lösung nahe D = 0 korrigiert. Nur P₁₅⁻ unterscheidet sich zwischen den fünf exakten Vorgaben eines Paares. Die Zeitwerte und die beiden P₂₂-Werte stimmen mathematisch exakt überein. Dennoch sind die Vorzeichen verschieden mit |D| > 9.78·10⁻¹⁸ und einem Kraftabstand zur Zellgrenze über 9.74·10⁻¹⁶. Auch eine beliebige Verfeinerung allein dieser zwei P₂₂-Messungen trennt dieses Paar nicht.

## Gegenprobe mit der feinsten kombinierten Anzeige

Die zusätzlichen V-Paare behalten exakt die beiden Zeiten und die beiden P₂₂ aus U. Statt der Verschiebung von P₁₅⁻ um ±1,5·10⁻¹⁴ wird um ±4·10⁻¹⁸ gegenüber dem Mittelpunkt der Zelle mit 13 Stellen verschoben. Beide Eingaben liegen damit im Inneren derselben Zelle mit 17 Nachkommastellen. Der Abstand zur Zellgrenze beträgt 10⁻¹⁸. Die übrigen fünf Kraftwerte werden mit 13 Nachkommastellen gemeldet. Die gemeinsame Meldung aller Stufen wird in t3/interval.py unabhängig von der Vorzeichenprüfung gebildet und verglichen.

| Fall | P₁₅⁻ im Minusfall | P₁₅⁻ im Plusfall | D im Minusfall, gerundet | D im Plusfall, gerundet |
|---|---|---|---|---|
| V25 | −1,4860800004·10⁻⁸ | −1,4860799996·10⁻⁸ | −2,6883·10⁻²¹ | +2,7010·10⁻²¹ |
| V26 | −1,4732900004·10⁻⁸ | −1,4732899996·10⁻⁸ | −2,6171·10⁻²¹ | +2,6029·10⁻²¹ |

Die Vorzeichen sind mit |D| > 2,5·10⁻²¹ abgesichert. Der Unterschied ist sehr klein. Das Beispiel widerlegt eine uneingeschränkte Vorzeichengarantie, selbst bei bekannter Ordnung. Bei einer fachlich begründeten Toleranzzone für D könnten beide Geschichten als Gleichstand gelten. Eine solche Zone wird hier nicht vorgegeben.

## Mathematische Prüfung

In der Reihenfolge W = (2042, 2054, 2051, 2048) werden vier vollständige freie Zustandsvektoren und fünf gemeinsame Parameter z = (κ,h,ha,hb,hc) mit h = κm gelöst. Neben den vier stationären Systemen enthält das quadratische Gleichungssystem G genau die fünf linearen Messbedingungen. Seine Dimension ist 169 für N25 und 177 für N26. Die numerische Konstruktion dient als Vorschlag. Die Dezimalwerte in p und X in den Dateien sind Zentren. Die Einschliessung der Parameter bezieht sich auf z(p), nicht direkt auf p.

Mit vorgeschlagenem Zentrum x, der auf das Raster 10⁻⁶⁵ gerundeten Näherungsinversen R und dem Radius ρ = 10⁻³⁸ prüft das Programm über rationalen Zahlen

    ‖I − R G′(x)‖∞ < 10⁻⁴⁵,
    c = ‖I − R G′(x)‖∞ + ‖R‖∞ · 10⁶ · ρ < 10⁻¹²,
    ‖R G(x)‖∞ + cρ < ρ.

Die Lipschitzschranke für G′ ist die aus #542/fixed.py. Für den Volumenteil reichen 640. Die gemischten Produkte der vier Feldstufen mit κ und h tragen höchstens 2·4·(2²+3²+256²) bei. Die vier Zustandsblöcke haben getrennte Zeilen und die Messgleichungen sind linear. Daher reicht 10⁶ für die maximale absolute Zeilensumme. Die erste Ungleichung impliziert die Invertierbarkeit von R. Der Fixpunktsatz liefert für x ↦ x − R G(x) genau eine Nullstelle von G innerhalb des jeweiligen kleinen Würfels. Damit gelten alle exakten Messvorgaben für die Lösung. Für die gerundeten Kräfte wird zusätzlich mit Fehler 2Kρ gerechnet, für das Ziel mit 2ρ.

## Abgleich mit #542

Die zwölf Einschlüsse liegen in den alten Suchboxen. Bei N25 gibt es je drei und bei N26 je vier nachgewiesene Zugehörigkeiten. Der frühere Leser verlangt in allen Fällen erst w₄ mit zehn Stellen und danach P₂₂ mit vierzehn Stellen. Danach enthält er sich bei allen zwölf neuen Meldungen. Die alte Tabelle bleibt gültig. Im U-Paar wäre eine zwingende Vorzeichenentscheidung mit diesen Daten selbst bei Kenntnis der beiden exakten Zeiten unmöglich.

Das nachträglich geprüfte w₄ stimmt bei idealer Rundung auf zwölf Nachkommastellen überein und auch auf zehn Stellen unter dem angenommenen Eichfehler. Die erreichbare physische Auflösung der Zeiten ist hier keine Voraussetzung, weil die Gleichheit exakt ist. Für die vier Fälle T und U je N unterscheidet die Messung P₁₅⁻ mit 15 Nachkommastellen die Fälle paarweise. Dies ist kein Nachweis allgemeiner Eindeutigkeit. Bei 14 Nachkommastellen liegt P₁₅⁻ im U-Paar genau auf einer Rundungsgrenze.

## Reproduktion

Die unveränderte entpackte Grundlage #542 liegt neben diesem Verzeichnis unter ../basis. Die vier Programme benötigen nur die Python-Standardbibliothek.

    python3 -I -B -S t3.py
    python3 -I -B -S tight.py
    python3 -I -B -S edge.py
    python3 -I -B -S review.py

Die ersten drei Programme berechnen die Einschliessungen erneut. Das vierte kontrolliert die Suchboxen, den bisherigen Leser und die weitere Kraftmessung. Alle vier vergleichen die Ergebnisse byteweise mit den gleichnamigen JSON-Dateien.
