# N178 · Welche Elternmengen erlauben ein positives Gewicht?

[Prüfer](test.py) · [Vollständige Zählung nach Grösse](Lauf.txt) · [Drei Elternmatrizen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d11444de98324a612299c38a67e45fc31792ce2c/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/code/Lauf.txt)

Die Gegenrechnung zu N175 arbeitet auf der tatsächlichen Ordnung. Jede Variante hat 23 alte Orte, 18 Spitzen e und je eine private Kette e ≺ f ≺ g. Für x = 1/64 schliesst der Prüfer jede Zeit von g über die Reaktion an e zwischen zwei benachbarten Vielfachen von 10⁻¹² ein. Er zählt die Schichten aller Vorgänger neu. Die eindeutige Nullstelle im offenen Intervall folgt aus der Monotonie in N170.

Der zusätzliche Ort h hat die vorgegebene Zeit 13 + 1/4. Wir zählen jede nichtleere Teilmenge M der 18 konkreten g als eigene Wahl. Ihre Vereinigung der inklusiven Vergangenheiten ist die strikte Vergangenheit P von h. Für jeden Ort p aus P ergibt die Schnittmenge von P mit der strikten Zukunft von p auf den 77 Orten genau das offene Intervall (p,h). Gemeinsame Vorfahren gehen dabei einmal in die Summe ein. Die Rechnung benutzt für jede Menge eine Bitmaske und für jedes Intervall seine tatsächliche Elementzahl n.

Für D = 10¹² und z = 1062/137 wird das Gewicht mit dem positiven Faktor 4096 D²/z skaliert. Zu prüfen ist der Wert

    (137/2) D² + Σ über p in P von c(n) [D(t_h−t_p)]²

gegen null und 4096 D²/z. Dabei gilt c = (1, −9, 16, −8), danach null. Alle Abstände sind positiv, sodass die beiden Enden jedes Zeitintervalls die beiden Extremwerte seines Terms liefern. Der Prüfer addiert pro Term den kleineren bzw. grösseren Wert und vergleicht die Summen exakt. Keine Einschliessung berührt eine der Entscheidungsgrenzen.

| Variante | 0 < w_h < 1 | w_h < 0 | w_h > 1 | Zulässige Zweiermengen |
|---|---:|---:|---:|---:|
| I | 260330 | 1813 | 0 | 58 |
| II | 259829 | 2314 | 0 | 57 |
| III | 260074 | 2069 | 0 | 56 |

Pro Variante wurden 262143 konkrete Elternmengen ausgewertet. Keine Einzelwahl besteht. Ab elf Eltern bestehen alle Wahlen. Die Zählung trifft allein die Gewichtsgleichung für h bei den genannten Eingangsdaten. Sie liefert weder einen Wahrscheinlichkeitsansatz für M noch den Nachweis, dass die übrigen Uhren nach dem Anfügen stationär bleiben.
