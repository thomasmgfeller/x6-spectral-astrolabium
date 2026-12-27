# N80–N82 · Was kann eine Sonde mit Rückwirkung lesen?

**Ergebnis.** Mit festgehaltenen Enduhren und neu berechneten inneren Feldern gibt es für beide Sondenanschlüsse stationäre Lösungen. Im fünften Sondenereignis unterscheiden sich ihre Gewichte, obwohl in dessen Gewichtsgleichung kein alter Ort mehr direkt vorkommt. Der gewählte Zustand hängt auch vom späteren Rand ab. Die Rechnung liefert einen statischen Unterschied und lässt die kausale Erzeugung des Zustands offen.

## N80 · Ein neues Randwertproblem

Der in der Vorserie ausgelassene astronomische Fit bleibt ausgelassen. Wir wenden uns der ersten offenen Frage aus [N73–N74](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e70c39acd71102eaa864f3e387a80c7ee13d3b4e/research/rax_cqg/dust_collapse/x6_scale_n73_n79_v1_0/pruefung/n73_74/Herleitung.md) zu. Wir übernehmen die beiden Ordnungsfälle. Die früher eingesetzten äusseren Raumzeiten werden nach der Neuberechnung der Uhren nicht vorausgesetzt. Der Ausschluss aus N79 für unveränderte Takte und die dortige Staubgeometrie bleibt bestehen.

Aus [N68](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e70c39acd71102eaa864f3e387a80c7ee13d3b4e/research/rax_cqg/dust_collapse/x6_scale_n66_n72_v1_0/pruefung/n68/Herleitung.md) nehmen wir die linke Kette L mit festen Zeiten −5/4, 0, 1, 2 und Gewichten 1/8. Danach kommen die Gabel F und zwei getrennte Arme A und B mit je fünf Orten. Ohne Sonde sind F = 3 und A₁ = B₁ = 4 frei ausgeglichen. Auf beiden Armen haben die letzten vier Orte feste Zeiten 5, 6, 7, 8. Das zugehörige Gewicht jedes Armortes ist dann W = 52569/561152.

* In I ist A₁ der direkte Elternort von Y₁. In II ist es F. Danach besitzt jedes Y nur sein voriges Y als direkten Elternort. Weitere Vergleiche folgen genau aus Transitivität.
* Es gibt n + 4 neue Y, wobei n = 5 oder 6. Die letzten vier Zeiten sind 4 + j für Yⱼ. Bei einer zusätzlichen Kontrolle für n = 5 verschieben wir nur die letzte Zeit von 13 auf 13,01.
* Alle Gewichte ausser auf L und sämtliche Zeiten F, A₁, B₁, Y₁ bis Yₙ variieren gemeinsam. Die übrigen Uhren tragen offene Randlasten. Die neuen Orte, Anschlüsse und Randdaten sind Vorgaben. Vier offene Zeiten pro Ende entsprechen der Reichweite auf einer Kette. Fünf freie Sonden erlauben erstmals ein freies Y, dessen Gewicht nur Sondenuhren sieht.

Die Einzelwirkung mit z = 1062/137 und k = z/4096 ist

    Lⱼ = −wⱼ(19+zDⱼ)/2 + 1024(wⱼ−1/8)²
    Dⱼ = Σᵢ cᵢⱼ (tⱼ−tᵢ)².

Für i vor j ist cᵢⱼ der Eintrag 1, −9, 16, −8 bei 0, 1, 2, 3 strikten Zwischenereignissen, sonst null. Gewichtsvariation ergibt Uⱼ = wⱼ/k = 137/2 + Dⱼ ausser auf L. Setze eᵢⱼ = eⱼ−eᵢ für die Einheitsvektoren der Uhren, gⱼ = Σᵢ cᵢⱼ (tⱼ−tᵢ)eᵢⱼ und Kⱼ = Σᵢ cᵢⱼ eᵢⱼ eᵢⱼᵀ. Dann gilt für die vollständige Reaktion R und die auf freie Uhren eingeschränkte Gleichung f = R_frei/k

    R = (1/z) ∂S/∂t = −Σⱼ wⱼ gⱼ,
    J = ∂f/∂t_frei = −Σⱼ (2gⱼgⱼᵀ + Uⱼ Kⱼ)_frei.

Im zweiten Ausdruck können die festen linken Spalten entfallen, weil ihre Ableitungen nach freien Zeiten null sind. Der Term mit 2gⱼgⱼᵀ berücksichtigt die Änderung der stationären Gewichte. Ohne ihn wäre die Rückwirkung unvollständig.

### Existenznachweis mit rationalen Schranken

Die Suche mit numerischer Nullstellenrechnung ausgehend vom Einheitstakt war explorativ. Auch andere Sondenlängen wurden ausprobiert. Die sechs ausgewiesenen Boxen sind die geprüften Fälle. Eine numerische Nullstelle allein genügt nicht. [test.py](test.py) enthält deshalb pro Fall einen rationalen Mittelpunkt m. Jedes Zertifikat gilt auf dem abgeschlossenen Würfel mit Radius r = 10⁻⁸ um m in der Maximumsnorm. Alle folgenden Rechnungen vor der Ausgabe verwenden Brüche. Die Matrixnorm ist die maximale absolute Zeilensumme.

1. Jede gekoppelte Zeitdifferenz liegt am Mittelpunkt zwischen 2r und 5−2r. Die Ordnung bleibt im Würfel strikt. Je Spalte ist Σ|c| ≤ 34, daher |g| komponentenweise ≤ 170, |Δg| ≤ 68r und |ΔU| ≤ 34·2r·10 ≤ 681r. Die am Mittelpunkt geprüfte Schranke 1 < U < 70 sichert 0 < w < 1 im Würfel.
2. Bei höchstens 21 veränderlichen Spalten, 9 freien Uhren und |K| komponentenweise ≤ 34 gilt ‖J(x)−J(m)‖ ≤ E = 21·9·(2·68·340 + 681·34)r. Hier wird die Differenz zweier Produkte in zwei Terme zerlegt.
3. Die rationale Elimination liefert A = J(m)⁻¹. Die Pivots ohne Zeilenvertauschung sind alle negativ. Der Prüfer zeigt für jede Box q = ‖A‖E < 1/100 und b = ‖Af(m)‖ < r/100. Die Abbildung x ↦ x−Af(x) ist damit kontrahierend und bildet wegen b+qr < r den Würfel in sich ab. Der Fixpunktsatz liefert jeweils genau eine Lösung **in dieser Box**. Auf dem ganzen Würfel bleibt J regulär, da ‖I−AJ(x)‖ < 1 gilt. Die symmetrische reduzierte Hesse-Matrix bleibt negativ definit. Zusammen mit der positiven Gewichts-Krümmung 2048 ergibt sich ein Sattel der vollen Wirkung. Zeitliche Stabilität folgt daraus nicht.

## N81 · Interne Unterscheidbarkeit

Bei Y₅ lauten die einzigen direkten Terme in D die gewichteten Quadrate der Zeitabstände zu Y₄, Y₃, Y₂, Y₁. Jeder alte Vorgänger hat schon mindestens vier Y zwischen sich und Y₅. Damit ist w₅ ein lokaler Feldwert. Die Vergleichsskala W folgt aus dem vorab festgelegten Takt der Referenz. In der Tabelle stehen gerundete Mittelpunktswerte. Für F ist der Fehler höchstens 10⁻⁸ und für w₅/W einschliesslich Rundung unter 10⁻⁶.

| Sonden | letzte Zeit | F in I | F in II | w₅/W in I | w₅/W in II |
|---:|---:|---:|---:|---:|---:|
| 9 | 13 | 2,9876462300 | 3,0225799081 | 0,99971318 | 0,86934484 |
| 10 | 14 | 2,9875949765 | 3,0161219506 | 1,00042100 | 0,89586314 |
| 9 | 13,01 | 2,9876138728 | 3,0225246499 | 1,00007387 | 0,86954215 |

Auf allen geprüften Zweigen gilt w₅/W > 0,99 für I und < 0,90 für II. Eine nach Sichtung gewählte Schwelle von 0,95 trennt sie. Beide Kontrollen verschieben F gegenüber dem ersten Paar jeweils um mehr als 0,00003 und ändern w₅ nachweisbar. Damit sind die untersuchten Lösungen empfindlich gegenüber den Enddaten. Das belegt weder physische Rückwärtswirkung noch die Unmöglichkeit einer anderen kausalen Auswahlregel. Eine physische Auslesung müsste zeigen, wie ein Gerät die Lösung erreicht, den Wert speichert und die Messlast aufbringt. Globale Eindeutigkeit und die Erzeugung der Ereignisse selbst bleiben offen.

## N82 · Was ist erhalten?

Da jede Spalte nur Zeitdifferenzen enthält, ist die Wirkung unter gemeinsamer Verschiebung **aller** Zeiten einschliesslich der Ränder invariant. Daher ist Σ Rᵢ = 0. Für jede nach unten abgeschlossene Menge P erhält man durch Aufsummieren

    Σᵢ∈P Rᵢ = Σᵢ∈P,ⱼ∉P cᵢⱼ wⱼ (tⱼ−tᵢ).

Denn Beiträge innerhalb von P fallen paarweise weg. Der rechte Ausdruck ist für Schnitte konstant, die sich nur um freie innere Orte unterscheiden, jeweils in derselben stationären Lösung. Für eine Skalierung der Zeiten bei festen Gewichten gilt dagegen Σ tᵢRᵢ = −Σ wⱼDⱼ. Diese Identität ist kein zweites Erhaltungsgesetz.

Vor dem Anbau trägt L die Summe −38 W. In allen sechs Fällen ändert sich diese Last. [Lauf.txt](Lauf.txt) gibt sämtliche Reaktionen in Einheiten k am Boxzentrum an. Pro Eintrag beträgt die Abweichung von der tatsächlichen Lösung höchstens 21·(681·170+70·68)r zuzüglich Rundung. Die vier nur von L abhängigen Spalten bleiben unverändert. Der Prüfer kontrolliert ausserdem beide Summen und alle partiellen Zeit- und freien Gewichtsableitungen am Zentrum durch exakte zentrale Differenzen der ursprünglichen quadratischen Einzelvariationen.

Der Schnittwert ist eine vorzeichenbehaftete Reaktionsbilanz in Modellgrössen. Zur Deutung als physikalische Energie fehlen die geeichte Eigenzeit, eine Dynamik für die Ränder und die Zuordnung zum Messgerät. Räumliche Verschiebungsvariablen für einen entsprechenden Impuls fehlen in dieser Wirkung. Das hier geprüfte System bestimmt keine Energie des Vakuums.
