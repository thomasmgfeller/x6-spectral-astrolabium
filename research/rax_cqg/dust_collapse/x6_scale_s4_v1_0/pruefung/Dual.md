# S4 · Wie viel vom Unterschied muss bleiben?

## Satz für die offene Variante A

Betrachtet werden N25 und N26, Reihe H, k = 32, W = 2049, K ≥ 2²¹ und |pᵢ| ≤ 10⁻⁷. Alle übrigen Vorgaben sind diejenigen von A7. Die beiden Koeffizienten c₁₇,₁₈ und c₂₀,₁₈ dürfen **unabhängig** im Intervall [1−ε,1] liegen, ε = 10⁻¹¹. Insbesondere bleibt die Summe der beiden Abzüge frei. Alle anderen Kopplungen bleiben gleich. Der Prüfer verlangt weder ein besonderes Gewicht an 16 noch die bei der Konstruktion der Zeugen gewählten Ausgangszeiten. Er lässt sämtliche zulässigen Reaktionen am Anfang und an den Ausgängen zu.

Für jede Lösung gelten t₁₈−t₁₇ < 0,145424 und die folgenden strikten Obergrenzen. Die Untergrenzen für den relativen Kopplungsunterschied λ = (c₂₀,₁₈−c₁₇,₁₈)/ε beziehen sich auf die Präparation mit d = (p₂₀−p₁₇)/ε = 0,002099.

| Ordnung | Gewicht w₁₈ | λ bei d = 0,002099 |
| --- | ---: | ---: |
| N25 | < 0,014646 | > 0,985 |
| N26 | < 0,014565 | > 0,990 |

Die Grenzen sind notwendig. Ihre Schärfe und die Existenz bei Zwischenwerten folgen daraus nicht. λ bezeichnet einen Vergleich der festen Gesetze und wird nirgends als physikalische Variable variiert.

## 1 · Unveränderte und veränderte Zeitgleichungen

Die Rechnungen verwenden ganzzahlige Zeitintervalle mit Nenner D = 6·10⁴⁰ und Kopplungen der Referenz mit Nenner C = 10¹¹. Das archivierte Programm quellen/zeiten.py liefert die unveränderte Ordnung, die Intervalle der Vorgänger und die Auswertung der Polynome. Die neue Prüfung dual.py kontrolliert die Übertragbarkeit auf das ganze Quadrat der beiden Kopplungen. Sie übernimmt keine vorselektierten Zweige aus A7.

Die direkte Änderung im Sektor der Gleichungen Fⱼ = 19 + Σᵢ cᵢⱼ(tⱼ−tᵢ)² = 0 betrifft nur F₁₈. Die Zeitgleichungen an 16, 19 und 21 enthalten weder 18 noch Nachfolger von 18. Die Ankerzeiten auf Z liegen wegen |pᵢ| ≤ 10⁻⁷ im Abstand höchstens 5·10⁻⁷/2²¹ von ihren Tabellenwerten. Die Funktion vorlauf ermittelt die Zeitkästen von 16, 19 und beide möglichen Wurzeln bei 21. Den darin für 18 berechneten Referenzwert verwendet die neue Prüfung in keiner abhängigen Gleichung. Die Variablen der anderen geprüften F-Zeilen liegen sämtlich ausserhalb der Zukunft von 18, wie der Graphentest bestätigt.

Bei 18 prüft dual.py stattdessen diese beiden Intervalle direkt.

| Zweig | unten | oben |
| --- | ---: | ---: |
| 0 | 5,02042329 | 5,02042330 |
| 1 | 5,72994294 | 5,72994295 |

An allen vier Testpunkten x liegen die Abstände zu t₁₇ und t₂₀ strikt zwischen 0 und 1. Der alternative Wert von F₁₈(x) weicht also um weniger als 2ε von seinem Referenzwert ab. In der ganzzahligen Darstellung mit Faktor CD² beträgt der erlaubte Fehler höchstens 2D². Beide Vorzeichenwechsel haben über dem ganzen Vorgängerkasten einen streng grösseren Sicherheitsabstand. Das Polynom ist für alle betrachteten Kopplungen quadratisch mit positivem Leitkoeffizienten. Die beiden Intervalle erfassen somit alle Wurzeln. Beide werden mit beiden Ästen bei 21 kombiniert.

## 2 · Steller und offene Ausgänge

Für b = t₂, z = t₃ ist F₄(x) = 3 + 8(x−2)² − 9(x−b)² + (x−z)². Für z ≥ 4 ist F₄(z) bereits negativ, da es bei z = 4 negativ ist und dann fällt. Für festes z ≥ 4 fällt F₄(x) auch in x. Die Zeitordnung erzwingt z < 4. Aus F₁₃ = 0 folgt 19 > 5(t₁₃−z)², also t₄,t₅,t₆,t₁₃ < 6. Für F₁₁ und F₂₃ sind bei 25 bzw. 30 der Polynomwert, die Steigung und der Leitkoeffizient positiv. Dies gilt für alle ihre zulässigen Vorgängerdaten und liefert t₁₁ < 25, t₂₃ < 30. In N26 hat 24 dieselbe Gleichung wie 23 und dieselbe eine zulässige Wurzel.

Aus den bei 3 ein- und ausgehenden Koeffizienten folgt |J₃| < 3·6 + 16·25 + 8·6 + 16·30 + 26·4 = 1050. Die Stellergleichung ergibt |t₃−19/6| < 1052/2²¹. Auf acht lückenlosen Teilintervallen isoliert innen die zulässigen Wurzeln an 4,5,6,11,12,13,14,23 durch Vorzeichenwechsel und Ausschluss der anderen Wurzel unterhalb der Zeitordnung. Die Rechnung wird für jede Wahl bei 21 getrennt durchgeführt, da 21 zu den Vorgängern von 23 gehört. Es ergibt sich t₂₃ > 6,35. Für t_T genügt die untere Schranke 6,35.

Mit Xᵢ = wᵢtᵢ werden die drei unveränderten Bilanzen bei 11,12,14 jeweils nach dem negativen Ausgangsterm aufgelöst. Die Beträge der eingehenden Koeffizienten summieren sich dort zu 26, 20 und 43. Weglassen weiterer negativer Summanden und wᵢ < 1 ergeben nacheinander

- 8X₈ ≤ (16 + 1 + 26 + 8)t₇ < 8·7t₇,
- 8X₉ ≤ (16·7 + 1 + 20 + 8)t₇ < 8·18t₇,
- 8X₁₀ ≤ (1 + 16·18 + 43 + 8)t₇ < 8·43t₇.

Die eingehende absolute Koeffizientensumme bei 7 ist kleiner als 120. Also |J₇| < (7 + 9·18 + 16·43 + 120)t₇ < 1000t₇ und |t₇−7| < 7000/(2²¹−1000) < 0,0034. Dies liefert 6,9966 als unteren Hilfswert für die Zeiten an 8,9,10. Die Zeitordnung und die hier verwendeten Koeffizienten sind bei der ganzen Änderung am Paar unverändert. Obere Ausgangszeiten werden an keiner Stelle vorausgesetzt.

## 3 · Acht rationale Beweiszeugen

Für jede der acht Kombinationen enthält Dual.json einen Vektor Y in Einheiten von 10⁻¹⁸. Er wurde durch numerische lineare Optimierung gesucht. Der Prüfer benötigt nur seine ganzzahligen Einträge. Die exakte Prüfung ist unabhängig vom Optimierer. Y verschwindet an 0,1,2,3,8,9,10,T. Für jede Lösung gilt mit s = 2²¹

    −w₁₈ = Σⱼ wⱼ [Σᵢ cᵢⱼ(Yᵢ−Yⱼ)(tⱼ−tᵢ) − 1{j=18}]
            − s Y₇(t₇−7) − Σᵢ∈Z Yᵢ pᵢ.

Das folgt durch Multiplikation der stationären J-Zeilen mit Y und Summation über die eingehenden und ausgehenden Flüsse. Für eine Untergrenze der rechten Seite werden gleichartige Terme innerhalb jeder freien Spalte zunächst zusammengefasst. Die Spalte 18 erhält zusätzlich einen Sicherheitsabzug ε(|Y₁₇−Y₁₈|+|Y₂₀−Y₁₈|), da beide Zeitabstände kleiner als 1 sind. Für jede freie Spalte mit unterer Schranke L ist min(0,L) ein gültiger Unterbeitrag wegen 0 < wⱼ < 1. Die festen Spalten werden samt Steller gemeinsam minimiert. Der Betrag des Impulsbeitrags ist höchstens 10⁻⁷Σᵢ∈Z|Yᵢ|.

Alle Minimierungen sind Auswertungen affiner Ausdrücke am jeweils ungünstigen Rand der Intervalle. Die vier offenen Ausgangszeiten kommen mit nichtverschwindendem Faktor nur in der eigenen Zielspalte vor. Ihre dortigen Steigungen sind strikt positiv, was dual.py direkt prüft. Dadurch genügt das Einsetzen der unteren Hilfszeiten. Das negative Vorzeichen der gesamten Untergrenze liefert die folgende obere Schranke für w₁₈, nach oben gerundet in Einheiten von 10⁻¹².

| N | Zweig 18 | Zweig 21 | Obergrenze × 10¹² |
| ---: | ---: | ---: | ---: |
| 25 | 0 | 0 | 14645602973 |
| 25 | 0 | 1 | 13993382454 |
| 25 | 1 | 0 | −62618939113 |
| 25 | 1 | 1 | −62734552320 |
| 26 | 0 | 0 | 13928470809 |
| 26 | 0 | 1 | 14564857581 |
| 26 | 1 | 0 | −62853005845 |
| 26 | 1 | 1 | −61998860819 |

Negative Grenzen widersprechen w₁₈ > 0. Somit bleibt an 18 nur die kleinere Wurzel und t₁₈−t₁₇ < 0,145424. An 21 wurde keine Zweigwahl vorausgesetzt. Die positiven Schranken belegen für sich keine Existenz.

## 4 · Konsequenz für den Kopplungsunterschied

Für die stationären Zeilen des Paars gilt mit g₂₀ = Σⱼ c₂₀,ⱼwⱼ und |g₂₀| ≤ 67

    d(1 + g₂₀/K) = λ w₁₈(t₁₈−t₁₇).

Die absolute Koeffizientensumme der Referenzzeile 20 ist höchstens 67 und kann durch die betrachtete Änderung nur abnehmen. Für d > 0 und die jeweilige grob aufgerundete Schranke U im Satz folgt

    λ > d (1 − 67/2²¹) / (U · 0,145424).

Einsetzen von d = 0,002099 liefert die behaupteten Grenzen durch rationale Division. Falls beide Ordnungen dasselbe Gesetz mit konstanten Koeffizienten verwenden, gilt die stärkere der beiden Untergrenzen. Der Befund betrifft dieses Modell mit den definierten Quellengleichungen. Allgemeinere Wirkungen mit zeitabhängigen oder nichtlinearen Kopplungen können abweichende Bilanzgleichungen haben.
