# N31 · Wie weit liegt das Gewicht von einem Durchsatz entfernt?

**Ereignis 21 entscheidet die schärfste Schranke in allen 22 archivierten Lösungen.** Schon bei beliebigen kausalen Sprüngen müssten sich die örtlichen Umrechnungen in jeder dieser Lösungen um mehr als den Faktor 12 951 unterscheiden. Die Schlussfolgerung hängt von der Austrittsbedingung ab.

[Plan](Plan.md) · [Daten](Zeugen.json) · [Rechnung](test.py) · [Lauf](Lauf.txt)

## Einheiten und Vorwissen

Bei Lichtgeschwindigkeit eins ist die Dimension einer Wirkung Masse mal Länge. In [S1] ist wᵢ dimensionslos. S★wᵢ = ℓ⁴ρᵢ hat die Dimension einer Wirkung. Das Gewicht multipliziert die Uhrenbedingung. Selbst wenn Fᵢ = 0 gilt, bleibt wᵢ an den Zeitableitungen beteiligt. Die stationäre Reaktion S★Jᵢ/(19 T★) hat Massendimension und enthält vorzeichenbehaftete Beiträge cᵢⱼwⱼ(tⱼ−tᵢ). Die Summe der Jᵢ verschwindet durch paarweise Aufhebung. Die Steller und Quellen spezifizieren einzelne Lasten. Ein positiver Materietransport folgt daraus nicht.

[N2] schliesst in seinem erweiterten Randproblem beide Vorzeichen der Reaktion als Divergenz eines nichtnegativen Vorwärtsstroms aus. Schon die unvergleichbaren Orte 3 und 16 verbieten dort einen Durchsatz proportional zu w bei alleiniger Quelle 0. [N11] schliesst einen gemeinsamen Faktor im Sieben-Orte-Versuch anhand der Uhrgleichung aus. Die getrennte Ladung in [N19] erfüllt mit zwei unterschiedlichen Stromregeln exakte Schnittbilanzen. Die Wahl der folgenden Transportgraphen ist ein weiterer Zusatz. Es gelten hier die ursprünglichen A7-Ordnungen aus [N26] ohne Hilfsenden.

## Präzise Zusatzannahme

Ein Strom auf gerichteten Paaren transportiert nichtnegative dimensionslose Mengen. qᵢ ist der durch i gehende Gesamtanteil. Einzig bei 0 tritt Ladung ein. Sie verlässt das Netz nur bei 10 und e = n−1. Alle inneren Eingänge und Ausgänge gleichen sich aus. Summieren über ein Ideal ergibt daher die Einspeisung als Summe der über den Schnitt laufenden Ströme und bereits erfolgten Austritte, sofern 0 enthalten ist.

Wir prüfen wᵢ = aᵢ qᵢ mit endlichen aᵢ > 0 nach der stationären Rechnung. Nur wenn ein getrennt geeichter, mitbewegter Strom der Masse M★qᵢ für die Dauer Δτᵢ eine Zelle vollständig repräsentiert und deren integrierte Dichte M★qᵢΔτᵢ beträgt, wäre aᵢ = M★Δτᵢ/S★. Die Gleichsetzung erfordert insbesondere eine zum Strom passende Zelle und eine Dauer. Die Daten liefern diese Grössen nicht.

Die vier Nullorte 15, 17, 20 und 22 tragen damit keinen Durchsatz. Auf den ursprünglichen Links wäre 16 nur über 15 erreichbar. Dies widerspricht w₁₆ > 0. Wir vergleichen alle kausalen Paare der positiven Orte (all) mit den unmittelbaren Verbindungen der auf positive Orte eingeschränkten Ordnung (red). Beide erlauben 2 → 16.

## Scharfes Optimierungsproblem

Gesucht ist R = min(max aᵢ / min aᵢ). Eine gemeinsame Neuskalierung der Ströme ist frei. Für einen Kandidaten r ≥ 1 genügt daher genau die Prüfung wᵢ ≤ qᵢ ≤ r wᵢ. Bei gegebener Spreizung höchstens r multipliziert man hierzu q mit max aᵢ. Umgekehrt gilt dann aᵢ ∈ [1/r,1].

Jeder Strom von 21 erreicht e. Bei red muss er zuvor durch 23 oder, sofern vorhanden, 24. Setze B = {e} für all und B = {23,…,e−1} für red. Damit gilt

    w₂₁ ≤ q₂₁ ≤ Σⱼ∈B qⱼ ≤ r Σⱼ∈B wⱼ.

Die Endverbindungen stammen aus der Ordnung. Die Prüfung der Erreichbarkeit der unteren Schranke benötigt sämtliche übrigen Orte.

**Zirkulationsbeweis.** Die Ausgänge führen wir rechnerisch nach 0 zurück. Diese Rückleitungen stehen für die Randbilanz und zählen nie als Kausalrelationen. Jeder Ort erhält einen Eingang und einen Ausgang, verbunden durch eine Kante mit Untergrenze w und Obergrenze r w. Nach Vorbelegung von w verbleibt Kapazität (r−1)w. Eine Hilfsquelle sendet w an jeden Ausgang, jeder Eingang gibt w an eine Hilfssenke ab. Die Transportkanten laufen vom Ausgang des alten zum Eingang des neuen Orts. Ihre Hilfskapazität übersteigt die gesamte nötige Hilfsmenge Σw. Vollständige Sättigung der Hilfsquelle entspricht somit exakt den verlangten Bilanzen.

Bleibt nach allen möglichen Wegerhöhungen eine Lücke, bezeichnen O und I die noch von der Hilfsquelle erreichbaren Ausgänge und Eingänge im Restnetz. Alle herausführenden Kanten sind gesättigt und alle hineinführenden leer. Keine Transportkante kann den Schnitt verlassen. Die fehlende Hilfsmenge beträgt deshalb

    Σᵢ∈O∖I wᵢ − r Σᵢ∈I∖O wᵢ.

Ihr positives Vorzeichen erzwingt mindestens den Quotienten der beiden unskalierten Summen als neues r. Dieselbe Schnittschranke bleibt gültig, da die Transportkanten unverändert sind. Die Folge ab r = 1 steigt streng, mit nur endlich vielen möglichen Quotienten. Ein endlicher zulässiger Strom existiert durch positive Gleichteilung ab 0. Der Prüfer verwendet ganze Zahlen nach Nennerbeseitigung, prüft die erreichten Durchsätze einzeln und kontrolliert zusätzlich den Quotienten w₂₁ / Σⱼ∈B wⱼ. Dieser erreicht in allen 44 Mittelpunktrechnungen genau das Optimum.

## Ergebnisse und Sicherheit

Die Intervalle umfassen je elf Lösungen, nach aussen gerundet. Die letzte Spalte zählt freie Stromrichtungen bei einem strikt positiven Beispiel mit festen Durchsätzen.

| Orte | Wege | Bereich der minimalen Spreizung | Dimension |
|---|---|---:|---:|
| 25 | alle | 12 951,52 bis 13 296,85 | 110 |
| 26 | alle | 12 983,74 bis 13 329,90 | 119 |
| 25 | reduziert | 57 651,85 bis 58 069,29 | 3 |
| 26 | reduziert | 65 692,91 bis 66 768,02 | 6 |

[Zeugen] enthält die Mittelpunkte in Einheiten 10⁻⁷². Wir übernehmen den [S1-Einschluss] mit Radius 10⁻⁶⁴ als Eingang. Sei δ = (10⁸+1) geteilt durch die kleinste positive gespeicherte Gewichtszahl. Für jeden festen Strom ändert sich jeder Faktor höchstens relativ um δ. Das Optimum der wahren Gewichte liegt daher zwischen dem Mittelpunktoptimum mal (1−δ)/(1+δ) und demselben Wert mal (1+δ)/(1−δ). Die Intervallbreite liegt jeweils unter 10⁻⁴⁴. Im Protokoll stehen die Grenzen nach aussen gerundet in Einheiten 10⁻⁸. Die Spalten demand und capacity nennen die beiden Differenzmengen des letzten verletzten Schnitts. Die S1-Existenzprüfung selbst wird hier nicht wiederholt.

**Was bleibt mehrdeutig?** Die zusätzliche Gleichteilung einer Einheit ab 0 gibt jeder benutzbaren Kante eine positive Menge. Addiere auf 4 → 11 und 5 → 13 je die Hälfte der kleinsten der vier betrachteten Mengen und subtrahiere sie auf 4 → 13 und 5 → 11. Alle Durchsätze, Faktoren und die Quelle bleiben identisch. Die Zuteilung verändert sich selbst bis auf Umbenennung, denn im Ausgangsfall waren alle Ströme eines Orts gleich. Die Konstruktion beansprucht keine optimale Spreizung.

Die anschliessende Dimensionskontrolle bildet einen bipartiten Graphen aus getrennten Ausgängen und Eingängen. Stromänderungen bei festen Summen liegen im Kern seiner Inzidenzmatrix. Pro Zusammenhangskomponente ist eine Zeile abhängig und ein Spannbaum liefert durch Blattentfernung alle übrigen unabhängigen Richtungen im Bild. Die Dimension ist daher Kantenzahl minus Zahl beteiligter Knoten plus Komponentenzahl. Strikte Positivität erlaubt kleine Änderungen in beiden Richtungen.

**Grenze.** Eine zusätzliche Senke bei 21, andere Quellen oder eine andere Dichteauswertung würden das Problem ändern. Das Ergebnis misst den Aufwand einer nachträglichen Umrechnung auf bekannter Ordnung. Es liefert weder einen Mechanismus der Geburt noch eine absolute Masseneinheit. P3 bleibt gesperrt.

[S1]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md
[N2]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n2/Herleitung.md
[N11]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/pruefung/n11/Herleitung.md
[N19]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/pruefung/n19/Herleitung.md
[N26]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/pruefung/n26/test.py
[Zeugen]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/pruefung/Zeugen.json
[S1-Einschluss]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/kontrollweg.py
