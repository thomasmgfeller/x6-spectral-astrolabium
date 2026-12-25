# N11 · Wie stark hängt die gewählte Ordnung von der Zufuhr ab?

**Auf den sieben Orten von N5 ist selbst ein vollkommen erhaltener Strom mit einem einzigen Umrechnungsfaktor für alle Gewichte unvereinbar mit der inneren Uhrgleichung.** Lässt man das innere Gewicht frei, kann die Zusatzregel von N5 bei wachsender Zufuhr die Ordnung wechseln. Ein anderer Faktor am Rand beseitigt diesen Wechsel.

## Versuch und Eingriff

Wir halten die Anfangsordnung fest. Auf Ort 0 folgen die drei unvergleichbaren Orte 1 bis 3. Ihre Uhren zeigen 0 am Ursprung und 1 an den drei Nachfolgern. Ort 4 folgt k dieser Nachfolger, 5 folgt 4 und 6 folgt 5 sowie allen drei Nachfolgern des Ursprungs. Die Uhren dieser letzten drei Orte zeigen 1+x, 2 und 3. Die beiden freien Variablen sind x und w₄. Ein identischer erster Abschnitt legt weder eine räumliche Kugel noch ihren Radius fest.

Wie in N5 bezeichnet b = (1, −9, 16, −8, 0, …) den Schichtkern. Für i vor j ist cᵢⱼ der Eintrag von b am Index der Anzahl strikt dazwischenliegender Orte. Wir setzen

    D = 7 − Σ cᵢⱼ
    Fⱼ = 19 + Σᵢ cᵢⱼ (tⱼ−tᵢ)²
    I = D − Σⱼ wⱼ Fⱼ / 2.

Dies ist die reduzierte N5-Rechnung bei g = 1. Wir übernehmen die dort gewählte Auswertung des kleinsten stationären Werts nur für eine gesonderte Gegenprobe. Die nach S1 dimensionslosen Gewichte entsprechen im Dichteansatz einer Wirkung geteilt durch die Wirkungseinheit. Die separat zugeführte dimensionslose Menge Q besitzt keine Masseneichung.

**Ändern wir ausschliesslich w₀**, ist die Änderung von I genau −19 Δw₀/2 in allen Ordnungen, da F₀ = 19 konstant ist. Keine andere Feldgleichung oder Differenz der stationären Werte ändert sich dabei. Dies ist ein lokaler Eingangstest. Ein physischer Massentransport folgt daraus nicht.

## Unvereinbarkeit bei gemeinsamem Faktor

Im nächsten Test speist der Ursprung einen beliebigen nichtnegativen, an sämtlichen inneren Orten erhaltenen Strom ein. Die ganze Menge Q > 0 erreicht 6. Auch Transporte auf transitiven Paaren sind zugelassen. Für jeden Durchsatz qⱼ gilt 0 ≤ qⱼ ≤ Q, denn jeder Weg von 0 nach 6 kann j höchstens einmal treffen. Eine Zerlegung in solche Wege erhält man durch wiederholtes Abziehen des kleinsten Flusses auf einem positiven Weg.

Zuerst werden die freien Gleichungen gebildet. Erst dann prüfen wir, ob sich die Lösung als wⱼ = aⱼ qⱼ mit positiven Faktoren realisieren lässt. Ein Einsetzen vor der Variation würde die Gleichungen ändern. Die Paarzählung liefert

    F₄ = 19 + k x² + bₖ (1+x)² = 0
    L = −bₖ − (k+bₖ)x
    J₄ = ∂I/∂t₄ = L w₄ + (1−x) w₅ − 9(2−x) w₆ = 0.

Für k = 2 ist F₄ positiv. Für k = 1 und 3 fällt F₄ zwischen 0 und 1 streng durch null, und L ist positiv. Mit a = a₄ = a₅ = a₆ folgt daher

    J₄/(a Q) ≤ L + 1 − x − 9(2−x) < 0.

Die folgende Tabelle verwendet nach unten gerundete Schranken. Die Spreizung ist das Verhältnis des grössten zum kleinsten Faktor unter 4, 5, 6. Ersetzt man die beiden positiven Beiträge durch ihre oberen und den negativen Beitrag durch seine kleinste Betragsgrenze, muss die Spreizung mindestens 9(2−x)/(L+1−x) betragen.

| k | x gerundet | Mindestbetrag des Fehlers bei gemeinsamem Faktor in Einheiten a Q | notwendige Spreizung |
|---|---:|---:|---:|
| 1 | 0,461072 | > 0,622844919 | > 1,047087103 |
| 3 | 0,581742 | > 1,437348501 | > 1,126896119 |

Für die freie Wahl der Wege ist diese letzte Schranke scharf. Man leitet die ganze Menge über einen Elternort von 4 und weiter über 5 nach 6, setzt a₄ = a₅ auf das erforderliche Vielfache von a₆ und erreicht J₄ = 0. Das lässt leere Seitenzweige zu. Die Schranke bezieht sich nur auf diese innere Prüfung. Sie trifft weder unterschiedliche Verweilzeiten noch eine aus einer unabhängigen Raumzelle gewonnene Dichte allgemein.

## Bedingter Ordnungsvergleich

Wir teilen Q gleichmässig auf die Geschwister auf und benutzen ausschliesslich die unmittelbaren Verbindungen. Damit laufen r Q mit r = k/3 über 4 und 5, die übrigen Anteile direkt von ihren Geschwisterorten nach 6. Auf jedem nach unten abgeschlossenen Schnitt ergibt die Summe austretender Mengen plus der bereits an 6 angekommenen Menge genau Q, sobald 0 enthalten ist. Das Programm prüft alle 3 × 18 + 3 × 14 + 12 = 108 Ideale der sieben beschrifteten Fälle. Darin enthalten sind die drei k = 2-Fälle ohne stationäre Feldlösung. Diese Schnitte sind keine unabhängigen Beobachtungen.

Die Gewichte am Rand lauten Q, Q/3, Q/3, Q/3, an 5 dann λrQ und an 6 schliesslich Q. Das Gewicht an 4 bleibt frei. Die Lösung

    w₄/Q = [9(2−x) − λr(1−x)] / L

ergibt bei λ = 1 für w₄/q₄ rund 3,23221 und 1,13176 für k = 1 bzw. 3. Diese Faktoren werden erst aus der Lösung abgelesen. Sie sind keine Herleitung durch Transport. Innerhalb jeder Ordnung bleiben x und D bei Variation von Q gleich, w₄ und die Uhrreaktionen skalieren proportional zu Q.

Die Randreaktionen verändern sich erheblich. Bei λ = 1 betragen J₀/Q rund −2,501 und −13,321 und J₆/Q rund −23,150 und −84,236 für k = 1 bzw. 3. Das Programm bestätigt an den rationalen Intervallenden alle Uhrableitungen durch zentrierte Differenzen und prüft Σᵢ Jᵢ = 0. Diese Identität folgt aus gemeinsamer Zeitverschiebung, sie garantiert keine mechanische Versorgung der Randlasten. Gleicher Anfangsausschnitt bedeutet hier keine gleiche vollständige Präparation einschliesslich der Reaktionen.

Da F₄ = 0, ist mit Δ als Unterschied von drei zu einem Elternort

    ΔI = 1 − (Q/2) Δ[λr F₅ + F₆]
    F₅ = 19 + (1−x)² − 9k + 4bₖ₊₁
    F₆ = 32 − 9(2−x)² + 60k.

| λ | Δ[λr F₅ + F₆] gerundet | Wahl bei Q = 0,01 | Wahl bei Q = 0,10 |
|---|---:|---:|---:|
| 1 | 90,623057 | k = 1 | k = 3 |
| 4 | −7,142568 | k = 1 | k = 1 |

Für λ = 1 liegt die Schwelle zwischen 0,022069438 und 0,022069439. Dort herrscht Gleichstand. Für λ = 4 bleibt ΔI für alle Q > 0 positiv. Die Variante k = 1 umfasst drei gleichwertige Beschriftungen. Entfernt man nach der Rechnung die Beiträge der beiden letzten Randorte aus der Bewertung, bleibt in beiden Fällen ΔI = 1. Die geänderte Ordnung ergibt sich hier erst aus der Bewertung festgesetzter Randgewichte. Eine autonome Wirkung erhaltener Materie auf eine dynamisch erzeugte Geometrie ist weiterhin offen.

## Kontrolle und Quellen

Die Rechnungen verwenden rationale Zahlen und 100 Halbierungen. Das Programm rekonstruiert die Paare aus den direkten Vorgängern. Es vergleicht die geschlossenen Polynome an drei Stellen mit den Paarwerten. F₅ fällt und F₆ steigt im Wurzelintervall. Der Faktor w₄/Q ist dort gebrochen linear ohne Pol. Die Intervallgrenzen im [Protokoll](Lauf.txt) sind nach aussen gerundet. Die analytische Rechnung und der Paarvergleich sind interne Prüfungen. [Plan](Plan.md) und [Programm](test.py).

- [S1, Abschnitte 1–3 zu Gewichten und Reaktionen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/Einheiten.md)
- [N2, Schnittbilanz und Durchsatz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n2/Herleitung.md)
- [N5, Definition des Sieben-Orte-Versuchs und Auswahlgesetz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n5/Herleitung.md)
