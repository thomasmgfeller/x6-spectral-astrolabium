# N178 · Kann der nächste Anbau die alte Spitze frei lassen?

[Quellcode](test.py) · [Rationale Einschliessungen](Lauf.txt) · [Ausgangsdaten N159/N160](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d11444de98324a612299c38a67e45fc31792ce2c/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/reaktion/Herleitung.md)

Die interne Gegenrechnung benutzt die Ordnung und die Wirkung der Vorserie. Sie verwendet keine Resultatdateien der anderen Rechnungen. Die beiden Werte für x und die Fragestellung waren bekannt. Jede Kette wird separat geprüft, da die anderen Spitzen und ihre getrennten Fortsetzungen mit ihr unvergleichbar sind.

## 1 · Ableitung aus fünf Auswertungen

Die ersten 23 Orte bilden die N160-Gabel. An den Armen sitzen die Eltern von e bei den Rängen 10−a und 10−b mit a,b aus 1 bis 5. Nach e bei Zeit 13 folgen f,g,h,k als reine Kette. In dieser Reihenfolge ergeben sich die Zeitabstände zu e als x, y, q, v. Wir setzen d = y−x und r = q−y. Die transitive Hülle der direkten Kanten liefert alle strikten Intervalle. Bei n Zwischenorten ist c(n) gleich 1, −9, 16, −8 für n von 0 bis 3 und sonst null. Die Auswertung bis zu einer bestimmten Stufe lässt spätere Orte weg. Ein neuer maximaler Ort kann kein früheres Intervall ändern.

Mit z = 1062/137 und s = z²/4096 berechnet der Test je neuem Ort j das stationäre Gewicht in Einheiten z/4096,

    Mⱼ = 531/z + Σᵢ c(nᵢⱼ)(tⱼ−tᵢ)².

Er prüft 0 < Mⱼ < 4096/z für die jeweils zugelassenen Lösungen. Die reduzierte Wirkung S*/s beträgt bis auf additive Konstanten −Σⱼ Mⱼ²/4. Alte Orte vor e tragen zur Ableitung nach tₑ nichts bei. Wegen der Stationarität in den Gewichten liefert die Ableitung der reduzierten Wirkung dieselbe Zeitreaktion wie die partielle Ableitung bei festen stationären Gewichten.

Wir verschieben nur die Uhr e um u und nennen den so erhaltenen Ausdruck P(u). Er hat höchstens Grad vier. Mit δ = 1/1024 gilt daher exakt

    Rₑ/s = [P(−2δ)−8P(−δ)+8P(δ)−P(2δ)]/(12δ).

Bis einschliesslich g ist dies höchstens kubisch in d, da die Ableitung einen Grad der quartischen Zeitabhängigkeit entfernt. Der Prüfer gewinnt die Koeffizienten aus den vier Werten bei 0, 1, −1, 2. Auswertungen ausserhalb der strikten Ordnung dienen nur zur Interpolation des Polynoms mit festgehaltenen Intervallzahlen.

Für x = 1/64 und 1/128 scheiden jeweils drei Paare durch negatives Gewicht an f aus. Die übrigen 22 haben einen positiven konstanten und drei negative höhere Koeffizienten der Reaktion in d. Die Reaktion fällt streng für d ≥ 0. Bis y = 1/4 wechselt sie das Vorzeichen bei zulässigen Gewichten. Jede Zeile mit Kennung N178 enthält den Nenner von x, a, b, zwei aufeinanderfolgende ganze Zahlen L und U sowie die Zulässigkeit von h als 0 oder 1. Die eindeutige Lösung erfüllt

    L/10¹⁵ < y < U/10¹⁵.

Alle 44 Intervalle bestehen die direkte Gegenprobe mit der Fünfpunktformel. Bei einer Verschiebung von g um −1/1024 oder +1/1024 bleibt die Ordnung strikt und die Reaktion ist positiv bzw. negativ. Die beiden x-Werte liefern für jedes Paar disjunkte y-Intervalle.

## 2 · Einzelanbau an g

Sei H = Mₕ. Die Auswertung der quadratischen Form in d,r ergibt

    H = 137/2 − 8(a²+b²) − 16(a+b)x
        − 16(a+b)d − 9d² − 16(a+b)r − 18dr − 8r².

Die Koeffizienten aller nichtkonstanten Terme sind negativ. Bei 19 der 22 Paare ist schon der obere Grenzwert bei r = 0 und der unteren d-Schranke negativ. Nur (1,1), (1,2), (2,1) lassen ein positives H zu. Dafür liefert r = 1/1024 einen Zeugen, während r = 2 das Gewicht bereits negativ macht. Diese Aussage gilt jeweils für beide untersuchten x-Werte.

Zwischen e und h liegen f und g. Die Zusatzreaktion an e ist deshalb ΔRₑ/s = 16qH. Sie ist bei jedem zulässigen h strikt positiv. Das Nullgewicht und q = 0 scheiden durch die Voraussetzungen aus. Die Fünfpunktformel bestätigt diesen Term an beiden Intervallenden für beide Testabstände.

## 3 · Doppelanbau als Grenztest

Wir verlangen nun das Gleichgewicht an e nur nach **beiden** Anbauten h und k und behalten alle früheren Zeiten bei. Mit K = Mₖ liefern die Intervalle

    ΔRₑ/s = 16qH − 8vK,
    ΔR_f/s = −9(q−x)H + 16(v−x)K.

Für (a,b) = (1,1) und q = 1/4 lässt sich e tatsächlich wieder entlasten. Der Test prüft für beide x-Werte und beide y-Intervallenden die Koeffizienten von

    K = 137/2 + q² − 9y² + 16x² + (18y−2q−32x)v.

Konstantes Glied und Steigung sind positiv. Der konstante Term ist in y konkav und die Steigung affin, daher gilt die Positivität im ganzen Intervall. Bei v > q steigt K mit y und H fällt bei festem q mit y wegen des Terms (q−y)². Die Tests an den Intervallenden schliessen daher alle Zwischenwerte ein. Die Gewichte bleiben zulässig, und vK wächst von unterhalb 2qH bei v = 3/10 auf oberhalb 2qH bei v = 1/3. Genau ein v dazwischen stellt die Nullreaktion an e wieder her.

Für **jedes** zulässige Paar mit ΔRₑ = 0 gilt allerdings vK = 2qH. Wegen v > q > x > 0 folgt

    ΔR_f/s = [−9(q−x) + 32q(1−x/v)] H > 23(q−x)H > 0.

Schon vor diesem Doppelanbau war R_f/s = M_f(a+b+x) + M_g(y−x) > 0 nach N160. Somit kann der Doppelanbau e und f nicht zugleich freigeben. Er muss auch die Zwischenstufe mit belastetem e überbrücken. Die Rechnung vergleicht stationäre Zustände mit vorgegebenem Anbau. Eine dynamische Auswahl, eine Haltekraft oder eine Energiebilanz folgt daraus nicht. Andere Verzweigungen und bewegliche alte Uhren sind von diesem Ausschluss ausgenommen.
