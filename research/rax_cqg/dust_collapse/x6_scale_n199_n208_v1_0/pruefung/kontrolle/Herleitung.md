# N208 · Welche Reaktionen folgen direkt aus der Ordnung?

[Programm](test.py) · [Protokoll](Lauf.txt) · [Grundlage N198](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d319a3a19affafc011df8632141c55d3a6e710c6/research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/pruefung/kontrolle/Herleitung.md)

**Befund.** Die Gegenrechnung bestätigt die drei vorbereiteten Endzustände von N199–201. Die Arme behalten ihre bisherigen Reaktionen. In den beiden grösseren Beispielen ändert sich ausserhalb der ausgewählten Tripel keine Reaktion der ursprünglichen 77 Orte. Die zehn zuletzt hinzugefügten Orte im grössten Beispiel tragen alle weiterhin Last.

Die Gegenrechnung verwendet dieselbe reduzierte Wirkung und die Differenzenmethode der Vorserie. Sie wurde getrennt von der Hauptrechnung erstellt. Die vorgeschlagenen Elternlisten, ungefähren Zeiten und zu prüfenden Aussagen waren bekannt. Das Programm liest keine Zahlenprotokolle ein. Es benötigt weder fertige Lastpolynome noch die Formel für den Seitenort. Die zentrale Gegenprobe berechnet die Krümmungen über das charakteristische Polynom. Dies ist eine projektinterne, offene Reproduktion.

## Eingaben und Ableitungen

Die ersten fünf Zeiten sind −5/4, 0, 1, 2, 3. Beide Arme beginnen an der Gabel und tragen die Zeiten 4 bis 12. Für die Ränge 5 bis 9 der beiden Arme gibt die Matrix 00020/02002/00600/20020/02000 die Anzahl der Tripel je Elternpaar an. Die 18 e liegen bei 13 und die f bei 13 + 1/64. Die g-Zeiten folgen aus der Entlastung von e bei 77 Orten. Die sechs Tripel über A₇ und B₇ stehen in der Prüfrechnung vorn. Ein, zwei oder drei disjunkte Paare dieser Tripel erhalten je ein gemeinsames h über beiden g bei 13 + 1/4, dann k über h und ℓ über k. Ein einziges p folgt direkt auf die ersten vier, vier bzw. sechs e. Die Uhrzeiten der k sind untereinander gleich, ebenso jene der ℓ. Zwischen alten Orten ändern sich keine Relationen.

Für jeden Ort berechnet der Prüfer die strikte Vergangenheit aus den Eltern und daraus die strikte Zukunft. Die Grösse des offenen Intervalls von i nach j ist die Anzahl der gesetzten Bits im Schnitt der Zukunft von i und Vergangenheit von j. Daraus folgen die Koeffizienten c = (1, −9, 16, −8, 0, …). Die vier festen Stammgewichte gehen nicht in die geprüften Variationen oder Differenzen ein. In Einheiten des Projekts gilt für die freien Gewichte und den zeitabhängigen Teil der reduzierten Wirkung

    Mⱼ = 137/2 + Σᵢ c(nᵢⱼ) (tⱼ − tᵢ)²
    A  = −Σⱼ Mⱼ²/4
    Rᵢ = ∂A/∂tᵢ.

Auf jeder festen Ordnung ist A entlang einer Geraden höchstens quartisch. An den Verschiebungen −2, −1, 0, 1, 2 ergeben die Skalarprodukte mit (1, −8, 0, 8, −1)/12 und (−1, 16, −30, 16, −1)/12 die exakten ersten und zweiten Ableitungen im Zentrum. Die Probeauswertungen nutzen die algebraische Fortsetzung. Nur der Wurzelbereich muss physisch im Sinne der Zeit- und Gewichtsgrenzen des Modells zulässig sein. Für zwei Richtungen a und b ergibt die Hälfte der Differenz aus der Krümmung in a+b und der Summe beider Einzelkrümmungen den gemischten Eintrag.

## Gesicherte Nullstellen statt Resttoleranz

Die Reaktion am jeweiligen e vor h ist als Funktion der Zeit von g ein kubisches Polynom. Der Prüfer gewinnt seine Koeffizienten durch vier Auswertungen ab der f-Zeit. Alle nichtkonstanten Koeffizienten sind negativ. Zwischen f und 13 + 1/4 wechselt die Reaktion von positiv zu negativ. Die eindeutige Nullstelle liegt durch Bisektion bis auf 10⁻⁶⁰ fest. Identische Elternpaare ergeben identische Zeiten.

Sei F die dreikomponentige Reaktion am ersten Tripel als Funktion der drei Zeitabstände v, w, u von k, ℓ, p ab 13. Bei jeder Variation von v bzw. w verschieben sich die jeweiligen Kopien gemeinsam. F bestimmt alle ausgewählten Tripel durch deren Austauschbarkeit. Im kleinsten Beispiel bleiben die zwei zusätzlich von p erfassten e ausserhalb dieser Symmetrie. Der Prüfer startet mit v = 2,38, w = 2,53 und u = 5,2 bzw. 4,7. Fünf rationale Newton-Schritte mit Rundung auf ein Gitter der Schrittweite 10⁻⁶⁰ liefern nur die Kandidaten. Es folgt ein separater Nachweis.

Für den Würfel um das berechnete Zentrum a mit Radius ρ = 10⁻³³ in Maximumsnorm, einschliesslich der alten Zeitunsicherheit, prüft das Programm alle strikten Ordnungsvergleiche. Die Abstände vergleichbarer Orte liegen zwischen 0 und 21. Auf dem Würfel sind bei höchstens 89 Orten und |c| ≤ 16 folgende absolute Obergrenzen je Koordinateneintrag gültig.

| Grösse | Schranke | Rechnung |
|---|---:|---|
| M | 10⁶ | 137/2 + 89·16·21² |
| ∂M | 60 000 | 2·89·16·21 |
| ∂²M | 3000 | 2·89·16 |
| ∂²A | 10¹² | 89·(60 000² + 10⁶·3000)/2 |
| ∂³A | 10¹¹ | 3·89·60 000·3000/2 |

Folglich ändert sich jedes M gegenüber der rationalen Mitte um weniger als 10⁷ρ. Der Prüfer verlangt diesen Sicherheitsabstand zu beiden Gewichtsgrenzen 0 und 4096·137/1062. Für jede Reaktion genügt die Fehlerschranke 89·10¹²ρ. Alle Zeitangaben im Protokoll zu den drei neuen Abständen sind Zentren in Einheiten 10⁻⁶⁰ mit dem wesentlich grösseren garantierten Radius ρ.

Bezeichne mit F₀ die Rechnung bei den gerundeten g-Zeiten und mit C die exakte Inverse der Jacobi-Matrix von F₀ bei a. Die maximale absolute Zeilensumme von C ist kleiner als eins. Der maximal mögliche Fehler von F(a) gegenüber F₀(a) durch die alten Zeiten ist höchstens 89·10¹²·10⁻⁶⁰. Der Prüfer sichert für alle zulässigen alten Wurzeln und alle b im Würfel

    ‖F₀(a)‖∞ < 10⁻⁴⁸
    ‖C F(a)‖∞ < ρ/10
    ‖I − C F′(b)‖∞ ≤ ‖C‖∞ · 89² · 10¹¹ · ρ < 1/10.

Im letzten Schritt wird zuerst die Änderung jedes Hesse-Eintrags über alle Zeitvariablen abgeschätzt. Dann werden in einer Zeile die Einträge für die drei disjunkten Variationsgruppen summiert. Die Abbildung b ↦ b − C F(b) führt den Würfel kontrahierend in sich. Ihr Fixpunkt liefert wegen der Invertierbarkeit von C eine exakte gemeinsame Nullstelle. Die Eindeutigkeit gilt in diesem Würfel für die vorgegebenen Daten. Das Argument legt keine Regel fest, die Geburten auslöst.

## Reaktionsbilanz und Störung

| Orte | Zielnullen | Weitere belastete e | Übrige unveränderte Orte ab 77 | R am gemeinsamen p |
|---:|---:|---:|---:|---:|
| 81 | 6 | 2 | 69 | −3718,605243 |
| 84 | 12 | 0 | 65 | −3718,605243 |
| 87 | 18 | 0 | 59 | −5577,907865 |

Je Gruppe bleiben an h, k, ℓ rund −2570,709006, +160,881587 und −2213,013274. Die beiden zusätzlichen e im ersten Fall tragen je +929,651311. A₆ und B₆ bleiben bei je +22324,012998, A₇ und B₇ bei je +18043,641896. Die unveränderten alten Orte kommen in keinem neuen Summanden mit von null verschiedenem Koeffizienten vor. Die Reaktion des ersten h, das in Stand 78 schon enthalten war, ändert sich sehr wohl.

Jeder zusätzliche Summand hängt nur von Differenzen ab. Verschiebt man alle Uhren gleich, ist seine Richtungsableitung null. Die Summe aller Reaktionsänderungen einschliesslich neuer Reaktionen verschwindet daher exakt. Der Prüfer bildet diese Summe für beide Bezugsstände 77 und 78 am rationalen Zentrum auch numerisch in Bruchrechnung. Diese Identität ist keine Energie- oder Impulsbilanz eines Geräts.

Bei einer späteren p-Zeit um 1/1000 steigt jede erfasste e-Reaktion um rund 0,396536060 bei vier bzw. 0,460659481 bei sechs Eltern. Nur p und seine direkten Eltern sind von dieser Variation betroffen. Die Abstände bleiben kleiner als 21. Die Grenzen im Protokoll addieren die Fehler beider Auswertungen.

## Unabhängige Bestimmung der Trägheit

Für diese Prüfung variieren die 6, 12 bzw. 18 Zielzeiten einzeln. Alle anderen Zeiten bleiben fest und die freien Gewichte folgen ihrer stationären Gleichung. Die Hesse-Matrix H der reduzierten Wirkung am Gitterzentrum ist symmetrisch. Der Prüfer berechnet das charakteristische Polynom von 2·10¹²⁰ H mit ganzzahliger Faddeev-LeVerrier-Rekursion. Alle Nullstellen sind reell. Die Descartes-Zeichenwechselzahlen für das Polynom und sein Spiegelbild liefern obere Schranken für die positiven bzw. negativen Wurzeln. Weil ihre Summe genau der Dimension entspricht und die Konstante ungleich null ist, sind beide Anzahlen exakt.

Für Argumente vom Betrag höchstens 2·10¹²⁰ dominiert der Betrag des konstanten Terms die Summe aller anderen Beträge. Daher hat H am Zentrum keinen Eigenwert im Intervall [−1,1]. Bis zur exakten Nullstelle ist die maximale absolute Zeilensumme der Matrixänderung bei Dimension d kleiner als d·89·10¹¹ρ und damit kleiner als eins. Die gesamte Strecke ist symmetrisch und regulär. Die Trägheit bleibt somit unverändert. Die Anzahlen negativer und positiver Richtungen sind 4 und 2, 8 und 4 sowie 12 und 6. In allen Fällen liegt ein Sattel vor. Dynamische Stabilität, eine physikalische Zeitentwicklung und ein Kontinuum folgen aus dieser statischen Rechnung nicht.
