# N59 · Der geordnete Strang endet vor der achten Schicht

## Annahmen

Die Kinder stehen bei 64. Der Start erfolgt wie bei N53 mit d=144/35 und x=(u−64)/d. Wir setzen das N55-Verfahren unverändert fort. Nach jeder neuen Spalte wird die älteste der vier offenen Uhren freigegeben. Gespeicherte Zeiten und Gewichte bleiben gleich. Es gibt keine Querverbindungen oder neuen Seitenäste. Alle p bezeichnen die durch d dividierten Reaktionen von N53. Gewichte liegen strikt zwischen 0 und 1. Wir prüfen die Ordnung kausal verwandter Zeiten. Das allein impliziert keine physikalische Kausalität.

## Lokale Kondition

Mit K=(19/3528)d² ist die vierte Freigabefunktion

    F(x) = w₁ − 18w₂ + 48w₃ − 8x w₄(x),
    w₄(x) = [531 + K(−32x²−2x−11)]/4096.

Bei einem kleinen additiven Fehler η in F ändert sich die einfache Wurzel von F+η=0 in erster Ordnung um −η/F′. Beide Wurzeln sind regulär und liegen im Innern des zulässigen Bereichs. Die Beträge der inversen Steigungen sind rund 1,79305 und 1,45713. Das lokale Kriterium wählt keinen Zweig. Die geringere Empfindlichkeit gegenüber dieser einen Störung tritt sogar beim grösseren Zeitwert auf. Dies ist keine Prüfung beliebig langer Störfolgen oder der vollen Hesse-Matrix.

## Vollständiger Baum bis zur ersten leeren Schicht

Für einen neuen Ort x ab dem fünften bestehen noch genau vier Kopplungen an die bisherigen Zeiten v₁ bis v₄, aufsteigend geordnet. Ihre Koeffizienten sind C=(−8,16,−9,1) mit Summe null. Für jeden konkreten Vorgängerzustand gilt

    w(x) = [531 + K Σ C_i(x−v_i)²]/4096 = a x + b,
    8(x−v₁) w(x) = p₁.

Die zweite Gleichung löscht die Reaktion der ältesten offenen Uhr. Die bislang offenen p_i erhalten jeweils C_i w(x)(x−v_i). Die neue Uhr erhält die negative Summe dieser vier Beiträge. Alle älteren Reaktionen bleiben unverändert. Die Momentbilanz folgt spaltenweise durch Multiplikation mit den zugehörigen Zeiten. In den ersten vier Spalten zählen auch Kinder und Arme, insbesondere für die Reaktion der zweiten Uhr bei ihrer Entstehung. Diese Reaktion ist im Allgemeinen ungleich null.

Für r=x−v₁ lautet die quadratische Gleichung a r²+(a v₁+b)r−p₁/8=0. Das Programm berechnet beide Wurzeln, behält alle geordneten zulässigen Lösungen und wiederholt dies mit 84 und 140 Dezimalstellen. Die Entstehungszeiten sind normiert. Im Protokoll bezeichnet jede weitere Ziffer die kleinere (1) oder grössere (2) reelle Wurzel, auch wenn diese verworfen wird.

| Schicht | Zulässige Folgen | Letzte normierte Werte, gerundet |
|---|---:|---|
| 4 | 2 | 5,26430 und 10,01465 |
| 5 | 3 | 5,96508, 1281,85880 und 414,79021 |
| 6 | 1 | 25,42978 |
| 7 | 2 | 42,42531 und 62,57737 |
| 8 | 0 | Selbst die grösseren Kandidaten 29,77808 bzw. 28,75901 liegen zu früh. |

### Rationale Absicherung

Die Dezimalrechnung liefert nur Kandidaten. Für Schichten 4 bis 8 umschliesst certify jede Kandidatenzahl in einem rationalen Intervall mit Radius 10⁻⁶⁰, 10⁻⁵⁰, 10⁻⁴⁰, 10⁻³⁰ bzw. 10⁻²⁰. Zeiten, Gewichte und Reaktionen der jeweiligen Vorgeschichte werden mit rationaler Intervallarithmetik fortgeschrieben. Beide Endpunkte jeder Klammer haben garantiert gegensätzliche Funktionsvorzeichen, auch bei Berücksichtigung sämtlicher bisheriger Einschliessungen. Die Intervalle sind disjunkt. Bei der vierten Spalte gibt es zusätzlich eine negative Wurzel zwischen −100 und 0. Damit sind alle drei kubischen und anschliessend jeweils beide quadratischen Wurzeln erfasst. Bei verworfenen Werten reicht der strikte Verstoss gegen die zeitliche Ordnung. Für die übrigen sind Ordnung und Gewichtsgrenzen im ganzen Intervall geprüft.

Wer die Fortsetzbarkeit bis zur sechsten Schicht verlangt, erhält bei diesem Start nur die kleineren vierten und fünften Wurzeln. Eine solche Forderung benutzt zusätzliche Zukunftsinformation. Bis zur achten Schicht verbleibt gar kein Zweig. Damit scheitert bereits der synchrone Referenzfall als unbegrenzt fortsetzbare Kette unter diesen Annahmen. Die fünfte Schicht aus N55 bleibt gültig. Für andere Startdaten, offene Randbreiten oder kollektive Änderungen früherer Zeiten entscheidet dieser Test nichts.
