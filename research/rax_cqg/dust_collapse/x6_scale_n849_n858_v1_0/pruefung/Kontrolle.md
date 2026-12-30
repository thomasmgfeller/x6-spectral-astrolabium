# N852 · Rationale Gegenrechnung in zehn freien Uhren

[Prüfplan](Pruefplan.md) · [Programm](gegen.py) · [Ergebnisse](gegen.json)

Ausführung mit `python3 -IBS gegen.py`. Das Programm verwendet die rationale Intervallarithmetik, die Stammkonstruktion und Teile der Aufzählung aus der [Kontrolle von N842](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5e475011e3e5facfe344539039828573497d8aeb/research/rax_cqg/dust_collapse/x6_scale_n839_n848_v1_0/pruefung/kontrolle.py). Die neue Rechnung arbeitet direkt mit den Spalten der Ordnung. Sie importiert weder den Hauptrechner noch dessen Ergebnisse. Die beiden Rechnungen teilen die Modellvorgaben und die Referenzintervalle der Stammuhren κ und ℓ. Der Existenznachweis für den Stamm im Referenzrechteck bleibt Voraussetzung. Der folgende Eindeutigkeitsnachweis gilt für jede feste zulässige Stammpräparation darin.

## Alle Eingaben und ihre Symmetrien

Die neun X verbinden die sechs Zweige zu einem bipartiten Multigraphen vom Grad drei. Je k linke Zweige haben wegen der 3k inzidenten Kanten mindestens k rechte Nachbarn. Der Heiratssatz garantiert eine vollständige Paarung. Nach Abziehen ihrer Kanten gilt dasselbe Argument bei Grad zwei und danach eins. Also erzeugen alle 6³ Summen dreier Permutationsmatrizen die vollständige Menge der 55 Tabellen. Jede geht genau einmal ein.

Bei allen 84 Dreiermengen jeder Tabelle bleiben verschiedene X derselben Zelle getrennt. Von 4 620 Eingaben scheiden genau 4 324 aus, weil ein C-Ende über ein gewähltes X bereits mittelbarer Vorgänger von Z wäre. Der gemeinsame Schnitt der drei X-Elternmengen bestimmt nur das Prüfsoll. Die Funktion solve erhält ausschliesslich die neun Elternpaare, mit den gewählten X an den ersten drei Plätzen. Diese Ordnung benennt die Eingänge um. Sie gibt den Schnitt nicht vor.

Alle 72 Kombinationen aus Zweigpermutationen und Stammtausch führen beide C-Enden mit. Das Programm prüft die Vielfachheit der ausgewählten Paarlisten unter diesen Abbildungen einschliesslich der nicht anwendbaren Gruppen. Das ergibt 332 640 Transporte. Der Tausch beliebiger Kopien innerhalb einer Zelle vertauscht lediglich identische Spalten der alten Ordnung und die zugehörigen Rollen als Eltern oder Nichteltern von Z. Die Bewegungsgleichungen gehen durch dieselbe Permutation ineinander über.

Die Rechnung baut je einen vollständigen Graphen für die 16 verschiedenen Vektoren der sechs Zweighäufigkeiten unter den drei gewählten X auf. Diese Reduktion erhält die **Intervallgrenzen** aus folgenden Gründen.

- Jedes X besitzt dieselben beiden Stammprofile und denselben Uhrenbereich. Für seine Reaktion kommt nur hinzu, ob es direkter Vorgänger von Z ist.
- Für jeden Zweig mit n ausgewählten X entstehen an früheren Orten die Beiträge von n gewählten und 3−n übrigen X. Ihre Intervalle hängen nicht vom jeweils anderen Zweig ab.
- Für die Z-Spalte zählt bei einem erreichten Zweig die Häufigkeit n als Zahl zusätzlicher Zwischenorte. Die beiden konstanten C-Enden werden unmittelbar angeschlossen. Andere Zweige ohne gewählte X bleiben ausserhalb der Z-Vergangenheit.

Die vollständigen Ordnungen müssen dazu untereinander nicht isomorph sein. Die zehn Uhrverschiebungen dürfen im Quader unabhängig voneinander variieren.

## Rechnung über das ganze Zeitintervall

Aus inklusiver Zukunft von i und inklusiver Vergangenheit von j zählt die Grösse ihres Schnitts abzüglich zwei die Zwischenorte für i ≺ j. Die Schichtkoeffizienten cᵢⱼ sind 1, −9, 16, −8, danach null. Die Rechnung bestätigt die direkten Eltern aus den leeren offenen Intervallen, 4 282 alte strikte Relationen sowie die Zeitordnung jeder Deckungsrelation.

Sei sⱼ die Startuhr, yⱼ ihre Abweichung. Wir setzen y = 0 für die 198 Stützen und verwenden den Quader |y| ≤ 1/500 für jedes X und |y| ≤ 3/200 für Z. Alle X starten bei T, Z bei T+1/2. Die Rechnung verwendet für jede freie Uhr die vollständige Entwicklung ihrer Spalte mit aⱼ = Σᵢ cᵢⱼ und Fⱼ⁰ = Σᵢ cᵢⱼ(sⱼ−sᵢ).

    mⱼ⁰ = 137/2 + Σᵢ cᵢⱼ(sⱼ−sᵢ)²
    mⱼ = mⱼ⁰ + 2Fⱼ⁰yⱼ + aⱼyⱼ² + Σᵢ cᵢⱼ[yᵢ² − 2(sⱼ+yⱼ−sᵢ)yᵢ]
    Fⱼ = Fⱼ⁰ + aⱼyⱼ − Σᵢ cᵢⱼyᵢ
    Rⱼ = −mⱼFⱼ + Σₖ mₖ cⱼₖ(sₖ+yₖ−sⱼ−yⱼ).

Die acht festgehaltenen Gewichte entsprechen m = L/8 mit L = 280576/531. Überall gilt 0 < m < L. Alle 208 Reaktionen sind auf dem ganzen Quader betragsmässig durch 22 324,0129983418 beschränkt. Keine aktive neue Spalte trifft die 118 frühen Orte, 36 Ziele oder beide p. Deren Reaktionen bleiben deshalb exakt die der Stämme. Der zusätzliche Intervalltest an den Zielen schliesst null ein und liegt in (−10⁻⁷,10⁻⁷). Die exakte Null folgt aus den Stammgleichungen und der Abschirmung. Paarweise Gegenbeiträge geben ΣR = 0.

Das polynomiale Feld ist lokal Lipschitz. Es besitzt damit für den vorgegebenen Start genau eine lokale Lösung. Bis zu einem ersten Randkontakt gilt bei Start in Ruhe

    yⱼ(λ) = ∫₀^λ (λ−u) Rⱼ(u) du.

Die Rechnung liefert |Rₓ| < 20 und |RZ| < 228. Bei λ ≤ 1/100 ergibt das |yₓ| ≤ 20/20000 < 1/500 und |yZ| ≤ 228/20000 < 3/200. Ein erster Randkontakt scheidet aus. Auch die Geschwindigkeiten bleiben durch λ mal die jeweilige Kraftgrenze beschränkt. Damit lässt sich die Lösung eindeutig bis zum Fensterende fortsetzen.

## Fenster und Anfangsgewicht

Für jeden Zeitpunkt in [1/200,1/100] ist d durch das Produkt des RZ-Intervalls mit [1/80000,1/20000] eingeschlossen. Die Ausgabedatei enthält nach aussen gerundete ganzzahlige Grenzen in Einheiten von 10⁻¹⁰. Bei Dezimalangaben der Anfangswerte stimmen beide gerundeten Intervallenden überein.

| Gemeinsame Eltern | Fälle | wZ beim Start | Untergrenze d | Obergrenze d |
|---:|---:|---:|---:|---:|
| 0 | 232 | 0,0668103605 | −0,0070302597 | −0,0015159769 |
| 1 | 48 | 0,0503209780 | 0,0013904363 | 0,0060372866 |
| 2 | 16 | 0,0338315954 | 0,0027076477 | 0,0113939066 |

Alle Fälle erfüllen die vorgegebenen strikten Schranken. Die Anfangsuhr ist einheitlich 3,1707045906 gerundet. Das Anfangsgewicht enthält bereits unterscheidbare Strukturinformation. Es wird in allen Fällen durch dieselbe Spaltenregel aus den Uhren und der Ordnung bestimmt. Das Ergebnis betrifft die Bewegung unter der angenommenen Hilfsmechanik. Es begründet weder identische vollständige lokale Anfangszustände noch eine physikalische Herstellung der Gewichte.
