# N1 · Kann ein Zeiger das Gewicht bei 16 unterscheiden?

**Befund.** Die skalare Probe von S1 reagiert bei unveränderter Ordnung und festen eigenen Randdaten nicht direkt auf das Gewicht. Eine zusätzliche Kopplung erlaubt eine ideale Anzeige. Schon eine kleine Last am Zeiger stört die ursprüngliche Gleichung. Der Test zeigt genau, welche Annahme eine solche Unterscheidung ermöglichen würde.

## Was bezeichnet eine Messgrösse?

| Grösse | Rolle und unabhängige Kontrolle |
|---|---|
| Uhr t | Das Feld wird mit T = T₀ + T⋆ t in eine Zeit umgerechnet. Eine mitbewegte Vergleichsuhr müsste den Gang entlang derselben materiellen Bahn bestätigen. |
| Gewicht w | S⋆ w = ℓ⁴ ρ hat die Einheit Wirkung. Die Variation eines freien Gewichts erzwingt die Uhrnorm. Die Form als Multiplikator allein beweist weder Unmessbarkeit noch eine Eichfreiheit. |
| Ruhemasse | Benötigt den Fluss der Materie durch einen räumlichen Schnitt. Ein Vierervolumengewicht allein genügt nicht. |
| Gravitationsmasse | Benötigt eine unabhängig geeichte geometrische Antwort, etwa die Bewegung von Aussensonden. Der klassische Vergleich mit 32 Schalen und die native P3-Massenprobe liefern verschiedene Befunde. |
| Reaktion J | Ableitung der Staubwirkung nach der Uhr. Ein belastbarer Leser braucht ein definiertes Gegenstück an der Schnittstelle. Die Integrationsprüfung schliesst die direkte Deutung von ±J als Divergenz eines positiven Stroms unter den dortigen Annahmen aus. |
| Hilfsgrösse | Der Versatz der beiden Hilfsuhren ist hier ein Randdatum. Seine Wahl ist am Ereignis 16 nicht vorausgesetzt. |
| Anzeige | Ein gesonderter Zeigerstand mit definiertem Anfangszustand, Wechselwirkung und Fehlerschranke. Ein Ausdruck im Lösungsprotokoll ersetzt keine Ablesung. |

Im Kontinuum kann mitbewegter Staub eine Zeit und räumliche Bezeichnungen liefern. [Brown und Kuchař, 1995](https://arxiv.org/abs/gr-qc/9409001) untersuchen diesen Zusammenhang mit dynamischer Metrik. Seine Realisierung auf denselben diskreten Ereignissen ist hier eine offene Bedingung.

## Nullversuch auf der festen Ordnung

Der S1-Term der skalaren Probe hängt von Ordnung, festem Volumenelement ℓ⁴, Probenmasse und Feld Φ ab. Der Staubterm enthält kein Φ. Die gemischten Ableitungen nach Φ und einer Staubzeit oder einem Gewicht verschwinden identisch. Der Code kontrolliert dies an Paartermen. Allein aus der skalaren Gleichung folgen somit in beiden Versatzfällen dieselben zulässigen Anzeigen. Bei Mehrdeutigkeit gilt diese Aussage für die Lösungsmenge. Eine davon abhängige Auswahl müsste gesondert erklärt werden. Der Befund setzt identische Probenpräparation und dieselbe Messvorschrift voraus.

## Eine bewusst zusätzliche Wechselwirkung

Wir nehmen an, dass am Ort 16 der stationäre Wert w = w₁₆ tatsächlich als lokale Kopplung zur Verfügung steht. Über ein extern definiertes Einheitsintervall bleibt er konstant. Für Anfangslage q₀ = 0, Endlage q₁, Impuls p und Trägheit m > 0 laute die zusätzliche dimensionslose Wirkung

$$
I_Z=p(q_1-q_0-w)-p^2/(2m)-Lq_1.
$$

L ist die Last am Ende. Die Variation von p und q₁ liefert nacheinander q₁ = q₀ + w + p/m und p = L. Die freie Vorbereitung p = 0 stimmt nur bei L = 0 mit dem Randwertproblem überein. Bei vorgegebenem Anfangsimpuls null und von null verschiedener Endlast gibt es keine unveränderte Messbahn. Die Rechnungen mit Last prüfen die dazu erforderliche Änderung der Randdaten.

Durch Elimination von p erhält man m(q₁ − q₀ − w)²/2 − Lq₁ mit positiver Krümmung m in der Verschiebung. Bei unabhängiger Variation sind die Zusatzantworten an q₀ und w jeweils −p. Die Uhrantworten verschwinden, weil die Zeitspanne hier extern vorgegeben ist. Am unbelasteten Ende gilt q₁ = w. Der Zusatzwert und sämtliche ersten Antworten verschwinden. Die gemischte zweite Ableitung der reduzierten Wirkung nach q₁ und w ist dennoch −m.

Bei L = ±10⁻⁶ wird aus der alten Bedingung −F₁₆/2 = 0 die Bedingung −F₁₆/2 − L = 0. Der alte Zustand verfehlt sie um den Betrag 10⁻⁶. Ein Abzug der Lagenverschiebung L/m am Lesegerät würde diese Rückwirkung bestehen lassen. Die Prüfung umfasst drei Trägheiten und drei Lasten. Die belasteten neuen Vollsysteme werden nicht als gelöst ausgegeben.

Für das konstante Einheitsintervall entspricht der unbelastete Term dem Hamiltonian p²/(2m) + wp. Er ist bei festem w nach unten durch −mw²/2 beschränkt. Bei p = 0 ist die Zeigergeschwindigkeit w und der Hamiltonwert null. Das ist keine Bilanz der Energie für das Anlegen oder Abschalten der Wechselwirkung, die Bereitstellung der Zeitbasis, das Ablesen oder die Rückstellung. Die Konstruktion bleibt eine klassische Modellsonde.

## Trennschärfe

Die Rechnung wiederholt die rationalen Einschliessungen von I1.36 für D = 1941, a = 0, W = 2049 und die normierten Versatzenden η = −1 und +1 innerhalb jedes Stamms. Für den unbelasteten Zeiger mit kanonischem Impuls p = 0 ergeben sich die Abstände der beiden idealen Endlagen.

| Stamm | Untere und obere Grenze für den Abstand |
|---|---|
| N25 | 8,4716596 × 10⁻⁷ bis 8,4716597 × 10⁻⁷ |
| N26 | 8,5736019 × 10⁻⁷ bis 8,5736020 × 10⁻⁷ |

Bei symmetrischem Ablesefehler ε sind die beiden Bereiche für einen bekannten Stamm genau dann getrennt, wenn ihr Abstand grösser als 2ε ist. Das gelingt bei 4 × 10⁻⁷ und scheitert bei 5 × 10⁻⁷. Die Werte gelten für die beiden Extreme und eine reine Ableseunsicherheit nach der Wechselwirkung. Sie lösen keine kontinuierliche Gewichtsbestimmung mit Fehler 10⁻¹¹.

Die zusätzliche Sonde liest einen angenommenen Zustand. Sie erzeugt ihn nicht. Die Wahl zweier Randlösungen ist kein Eingriff in die Zukunft einer unverändert protokollierten frühen Messung. P3 bleibt auf HOLD.

## Quellen und Reproduktion

[Wirkung S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5409fff1758a3cc0a5fc31907f1779421f7a6949/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) · [Integrationsprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5409fff1758a3cc0a5fc31907f1779421f7a6949/research/rax_cqg/dust_collapse/x6_scale_integrationspruefung_v1_0) · [P3-Massenprobe](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5409fff1758a3cc0a5fc31907f1779421f7a6949/research/rax_cqg/dust_collapse/p3_native_massenreferenz_v0_1). Das lokale Programm test.py nutzt box und point aus ref/a36/test.py. Die erneute Ausführung mit Python 3.12 ist eine interne Kontrolle.
