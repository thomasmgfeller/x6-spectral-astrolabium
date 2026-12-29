# X6-SCALE N739–N748 · Zwei Wege oder eine umbenannte Ordnung?

29. Dezember 2026 · Variante II, Λ = 0 vorgegeben · endliches Modell · P3 HOLD

Die Signatur der Paarungen trennt im untersuchten Quadrat die beiden Ausgänge. Sie trennt innerhalb eines Ausgangs keinen der beiden Wege. Bei Y gibt es trotzdem zwei Möglichkeiten, die gemeinsame Vergangenheit im Endzustand wiederzufinden. Dafür muss die Zugehörigkeit zur Vergangenheit als Datum erhalten bleiben.

## N739 · Was ist dieselbe Geschichte?

Der [Modellvertrag CST-DUST-MC-001, Abschnitt 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5681cdecfc0559a87a5055481d0a829b9cc38049/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) lässt Historienträger, markierte Randdaten, Mass, Zustand und relationale Auslese offen. Er entscheidet nicht, ob eine Folge mathematischer Einfügungen eine Geschichte ist. [N689–690](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5681cdecfc0559a87a5055481d0a829b9cc38049/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/pruefung/Herleitung.md) fixiert für diese Probe unterscheidbare Seiten und unabhängige Umbenennungen ihrer Zweige. Das ist eine lokale Modellannahme. Bei unmarkierten Kausalsets ist jede bijektive Erhaltung und Reflexion der Kausalrelation zulässig. Bei Zusatzdaten muss dieselbe Abbildung auch diese respektieren.

Wir prüfen die [Konstruktion aus N715–718 und N736–738](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5681cdecfc0559a87a5055481d0a829b9cc38049/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/pruefung/Herleitung.md) in fünf Lesarten.

| Vergleich | Was muss die Abbildung mitnehmen? |
|---|---|
| Freies Ende | Ganze Endordnung, ohne Rundenfarben |
| Eingebettete Vergangenheit | Zusätzlich die Teilordnung W als Menge, innere Symmetrien erlaubt |
| Fest identifizierte Vergangenheit | Jeden einzelnen Ort von W auf sein Gegenstück |
| Mit Zwischenstufe | W und die nach drei Runden erreichte Teilmenge, jeweils als Menge |
| Physische Aufzeichnung | Im Modell begründete, am Ende erhaltene Daten und ggf. eine zugängliche Auslese |

Die letzten beiden mathematischen Bedingungen an W und die Zwischenstufe sind unterschiedliche Verfeinerungen. Eine Abbildung pro Zeitschnitt allein belegt keine gemeinsame Abbildung der Einbettungen. Die Vergleichszeit ist hier nur die Zahl eingefügter Dreier. Es gibt kein kalibriertes Zeitfenster, Raumgebiet oder Verfeinerungsexperiment.

Eine Paarung nennt der Reihe nach die rechten Partner zu den linken Zweigen A, B und C. Wir verwenden I = ABC, T = ACB, S = BAC, C = BCA, D = CAB, R = CBA. Buchstaben in einer Folge bezeichnen Matrizen. IT bedeutet erst I, dann T. Beim Vergessen der Reihenfolge werden ihre Einträge addiert. W = I + T, A = W + I, B = W + S. X und Y bezeichnen Klassen nach **vier** Runden. Die Spalten im folgenden Schema nennen die zwei letzten Schritte ab W.

| Ausgang | über A | über B | Matrix links | Matrix rechts |
|---|---|---|---|---|
| X | IS | SI | 310 / 121 / 013 | 310 / 121 / 013 |
| Y | IC | ST | 310 / 022 / 112 | 310 / 112 / 022 |

Jede Dreiergruppe zwischen Schrägstrichen ist eine Zeile. Die Referenzrechnung wurde vor der neuen Enumeration mit dem unveränderten verify.py aus PR 677 wiederholt. Das reproduziert auch das damalige konstruierte Minuszeichen und den Gegenfall reiner Endpunktphasen. [Prüfplan](Pruefplan.md)

## N740 · Wie viel der vollständigen Ordnung erfasst die Matrix?

Wir verwenden die symmetrische Präparation aus N719–N725 ohne Zeitstörung und die unvergleichbaren Kontakte aus N679–N681. Die in [kern.py](kern.py) erzeugten beiden Stämme besitzen je 99 Orte. Ein Kontakt hat je einen unmittelbaren Vorgänger r pro Stamm. Er hat keine Nachfolger. Jede ganze Runde fügt drei solche maximalen Orte hinzu. Wir betrachten hier ausschliesslich vollständige Runden ohne weitere Leser.

In den alten Stämmen haben alle Orte höchstens 31 strikte Vorfahren. Ein Kontakt hat die beiden r und ihre jeweils 31 Vorfahren, zusammen 64. Das identifiziert die Kontakte allein durch die Ordnung. Entfernt man sie, bleiben zwei getrennte Stämme mit je einem minimalen Ort. Die beiden unmittelbaren Vorgänger jedes entfernten Kontakts lassen sich über diesen Ursprung den Stämmen zuordnen. Da jeder Zweig vorkommt, gewinnt man alle sechs r und durch Auszählen der Vorgängerpaare die Matrix zurück. Jeder Isomorphismus mit unterschiedenen Seiten wirkt darauf somit durch unabhängige Zeilen- und Spaltenpermutationen. Ohne Seitenmarken kann er zusätzlich die Stämme vertauschen und damit die Matrix transponieren.

Umgekehrt besteht jeder Zweig aus zwei gleich aufgebauten e-f-g-Ketten und sieben weiteren Orten bis r. Der Anschluss am gemeinsamen Stamm ist identisch. Jede der 36 Zweigumbenennungen lässt sich daher auf diese Bündel ausdehnen. Auch der Austausch der beiden vollständigen Stämme ist bei freier Ordnung möglich. Anschliessend ordnet man die Kontakte mit gleichem abgebildetem Vorgängerpaar beliebig bijektiv einander zu. Damit ist die Reduktion in dieser Familie in beiden Richtungen begründet. Weitere innere Symmetrien der Stämme beeinflussen die Matrix nicht.

[ordnung.py](ordnung.py) kontrolliert die 36 Abbildungen und den Stammaustausch auf den 198 Ausgangsorten. Für die folgenden Bijektionen prüft es an jedem Ort die Gleichheit der vollständigen strikten Vergangenheiten nach Abbildung sowie der Intervallgrenzen von Zeit t, Gewicht w und Reaktion R. Die Übereinstimmung der symmetrisch zugeordneten Modellwerte folgt aus identischen Eingaben und denselben Gleichungen, auch ohne numerische Rundung. Insbesondere besitzen alle Kontakte dieselbe Zeit (r − 9q + 32ℓ − 16v)/8 ≈ 2,670704591 und dasselbe Gewicht ≈ 0,081734120. Eine Geburtsnummer geht in keine dieser Formeln ein. Die [Zertifikate](ordnung.json) verwenden Indizes ab null und geben für jeden Quellort seinen Zielindex an.

## N741 · Was bleibt von den beiden Wegen nach X?

Wir schreiben I = ABC, T = ACB, S = BAC, C = BCA in der Reihenfolge der linken Zweige. W besteht aus I und T, mit 204 Orten. A fügt I und B fügt S hinzu. Jeweils 207 Orte liegen dann vor. Für X lauten die vollständigen Folgen I,T,I,S und I,T,S,I. In beiden Fällen entstehen 210 Orte und 4 474 strikte Ordnungsrelationen.

Fixiere jeden Ort von W. Schicke die drei Kontakte der dritten Runde auf die der vierten und die der vierten auf die der dritten, jeweils mit gleichem linken Zweig. So bleibt bei jedem Kontakt das gesamte Vorgängerpaar erhalten. Das ist ein Isomorphismus sogar bei punktweise festgelegter Vergangenheit W.

Eine ausgezeichnete Zwischenstufe von 207 Orten würde diese Abbildung verhindern. Gruppiere die Kontakte nach **identischer Menge** strikter Vorfahren und zähle Gruppen der Grösse drei. A hat eine, B keine. Folglich kann auch kein anderer Isomorphismus die Zwischenstufe von A auf die von B schicken. Eine solche Auszeichnung der Zwischenstufe muss gesondert gerechtfertigt werden.

## N742 · Was bleibt von den beiden Wegen nach Y?

Die Folgen I,T,I,C und I,T,S,T ergeben erneut je 210 Orte und 4 474 strikte Relationen. Vertausche links B und C mit ihren ganzen Zweigbündeln und lasse den rechten Stamm fest. I wird T, T wird I und C wird S. Ordne den Quellrunden 1, 2, 3, 4 die Zielrunden 2, 1, 4, 3 zu und verwende überall die abgebildeten linken Zweige. W bleibt als Menge erhalten. Diese Identifikation funktioniert bereits mit unterschiedenen Seiten.

Bleibt W **punktweise** fest, trennt dagegen eine Bedingung die beiden konkreten Erweiterungen. Ausserhalb von W gibt es auf dem Weg über A genau einen Kontakt mit den unmittelbaren Vorgängern 90 und 189 (BB), auf dem Weg über B keinen. Ein Isomorphismus, der beide Vorgänger und die Menge W festhält, ist ausgeschlossen. Die Indizes benennen hier den Beweiszeugen in einer vorgegebenen Einbettung. Als physikalische Referenzpunkte sind sie in der symmetrischen Präparation nicht ausgezeichnet. Bei ausgezeichneter Zwischenstufe trennt wiederum die Invariante aus N741.

X und Y selbst bleiben auch ohne jede Seitenmarke verschieden. Bei X gibt es zwei Dreiergruppen identischer Vergangenheit, bei Y nur eine. Der Unterschied ist eine Eigenschaft der fertigen Ordnung. Er identifiziert den Ausgang und liefert für sich keine Spur des Weges dorthin.

## N743 · Alle Fortsetzungen derselben Vergangenheit

Nach jeder vollständigen erfolgreichen Paarung sind sämtliche Zähler gleich. Damit sind im Rahmen der N616-Regel alle sechs vollständigen nächsten Paarungen bis einschliesslich Runde vier zulässig. Teilausfälle und die autonome Erzeugung sind nicht Gegenstand dieser Enumeration.

[wege.py](wege.py) fixiert W = IT. Es prüft alle 36 geordneten Zweierfolgen. Für die freie Matrixklasse minimieren wir die zeilenweise gelesene Matrix über alle 36 Zeilen- und Spaltenumbenennungen. Für W als Menge verwenden wir die vier W erhaltenden Vertauschungen (links und rechts B und C unabhängig). Für die erhaltene Zwischenstufe minimieren wir das Paar aus Zwischen- und Endmatrix unter **derselben** Vertauschung. Jede zulässige Umbenennung von Zweigen kann auf dem ganzen Stamm ausgeführt werden, gleiche Kontakte lassen sich innerhalb ihrer Gruppe bijektiv zuordnen. Die Tabelle zählt Matrixklassen mit getrennten Seiten. Die konkreten Ordnungszeugen stehen in N740–742.

| Erhaltene Information | gesamt | davon X | davon Y |
|---|---:|---:|---:|
| beide Schritte mit Zweignamen | 36 | 8 | 12 |
| feste Zweige, nur Summe | 21 | 4 | 8 |
| W und Zwischenstufe als Mengen | 10 | 2 | 3 |
| W als Menge | 8 | 1 | 2 |
| freie Endmatrix | 6 | 1 | 1 |

Erlauben wir zusätzlich den Stammaustausch, so ändert die Transposition bei allen untersuchten Matrizen bis Runde vier die freie Klasse nie. Bei W als Menge sinkt die Zahl der Klassen von acht auf sieben, bei W und Zwischenstufe von zehn auf neun. Der Unterschied der beiden Y-Einbettungen bleibt erhalten.

Kontrolle der 21 Summen bei festen Zweignamen. Die Summe zweier verschiedener Paarungen hat neben gemeinsamen Kanten genau einen alternierenden Zyklus auf vier oder sechs Zweigorten. Dessen zwei Färbungen vertauschen nur die Paarungen. Zusammen mit sechs Wiederholungen ergibt das 15 + 6. Die Zahlen sind keine Geburtswahrscheinlichkeiten.

## N744 · Die zusätzliche Unterscheidung in Y

Die Liste enthält jede Fortsetzung zu X und Y bei festem W genau einmal. A und B sind hier Klassen der Zwischenmatrix.

| Ende | Zwischenklasse | Fortsetzungen | Produkt der letzten zwei Signaturen |
|---|---|---|---:|
| X | A | IS, IR, TC, TD | −1 |
| X | B | SI, CT, DT, RI | −1 |
| Y | A | IC, ID, TS, TR | +1 |
| Y | B | ST, CI, DI, RT | +1 |
| Y | B | SS, CC, DD, RR | +1 |

IC und CI sind sogar bei festen Zweigen dieselbe Summe. IC und ST werden durch den linken Tausch B ↔ C identifiziert, der W als Menge erhält. SS liefert dagegen 220 / 211 / 013. Auch dies gehört zu Y. Eine freie Abbildung von ITIC auf ITSS schickt die linken Zweige auf CAB, die rechten auf CBA und ordnet Kontakte nach gleichen abgebildeten Vorgängern zu. [ordnung.json](ordnung.json) gibt die volle Bijektion an. Werden die alten Kontakte von W mitgeführt, haben die sechs **neuen** Kontakte bei SS drei Paare gleicher Vergangenheit, bei IC und ST keines. Diese Zahl bleibt unter jeder W erhaltenden Umbenennung gleich. Sie trennt zwei Einbettungen auch ohne Seitennamen. Eine einzige freie Endklasse kann also mehr als eine Einbettung enthalten. Zugleich hat die zweite Y-Gruppe dieselbe Signatur wie die erste.

Im freien Endzustand fehlt die Einteilung in alte und neue Kontakte. Die gezählte Grösse ist eine Invariante des Paars (Ende, W). Um sie physikalisch zu nutzen, müsste der Rand eine solche Einbettung spezifizieren oder die Zugehörigkeit dynamisch gespeichert und ausgelesen werden. Auch ein als Randdaten fixiertes W würde den Unterschied IC gegenüber CI nicht retten.

## N745 · Was beim Umbenennen mit der Signatur geschieht

Die Inversionszahlen in der Reihenfolge I, T, S, C, D, R sind 0, 1, 1, 2, 2, 3. Dies setzt geordnete Namen auf jeder Seite voraus. CBA ist R. Die Paarung T im Y-Weg ST ist ACB. Eine Transposition kann drei Inversionen haben. Eine gezeichnete Kreuzung ist keine definierte Eigenschaft der kausalen Ordnung.

Bei aktiver Umbenennung links r und rechts c wird die Zuordnung p zu c p r⁻¹. Also gilt

    sgn(c p r⁻¹) = sgn(c) sgn(r) sgn(p).

Die Rechnung kontrolliert alle 216 Fälle. Ein linker Tausch B ↔ C lässt W fest und sendet die gerade Paarung I auf die ungerade T. Von 36 Umbenennungen kehren 18 das einzelne Vorzeichen um. Diagonale Umbenennungen erhalten die Signatur. Unter einer gemeinsamen Wahl der Namen auf allen Stufen bleibt das Produkt zweier Schritte invariant, ebenso das relative Zeichen gleich langer Wege. Das beweist keine eindeutige Zuordnung eines Einzelzeichens zu einer Kante zwischen Klassen. Schon für W → [A] kommen beide Zeichen vor. Eine Verwendung als Amplitude wäre eine zusätzliche dynamische Regel. Die konstante Abbildung auf +1 wäre ebenfalls multiplikativ.

## N746 · Test des vorgeschlagenen Minuszeichens

Auf den vier konkreten letzten Kanten von N716 tragen die Zeilen X und Y und die Spalten A und B bei gleichen Beträgen folgende Werte.

    K = (1/√2) [ −1  +1 ]
                [ +1  −1 ]

Die Spalten sind entgegengesetzt. Das Skalarprodukt ist −1, sein geforderter Wert wäre null. Das Produkt K_XA K_YB conj(K_XB K_YA) ist +1/4. Für orthogonale Spalten dieses Quadrats müsste es −1/4 sein. Die ersten Schritte I und S liefern die Zeichen + und −. Einschliesslich dieser Schritte sind beide Wege zu X negativ und beide zu Y positiv. Die relativen Phasen sind beide null modulo 2π. Direkt angewendet auf die normierte Eingabe (1,−1)/√2 ergäbe K den Vektor (−1,1) der Norm zum Quadrat zwei. Damit liefert dieser Ansatz keine normierte 100/0-Prognose. Auch unterschiedliche positive Beträge können zwei gleichgerichtete Terme im Spaltenskalarprodukt nicht aufheben.

Der Hinweis zu zwei Dreien gilt bei **drei** vollen Runden. Das hier geprüfte X hat Zeilen- und Spaltensumme vier und genau zwei Dreien. Weder deren Anzahl noch eine einzelne Drei legt eine Reihenfolge fest.

## N747 · Wann die Gesamtparität durch die Matrix festliegt

In jeder Zelle (i,j) trifft genau eine gerade Paarung g auf genau eine ungerade h. Jedes solche Paar trifft sich in genau einer Zelle, denn die Relativpermutation ist eine Transposition mit einem Fixpunkt. Bezeichne die Häufigkeiten in einer Zerlegung mit e_g und o_h. Die neun Zellwerte sind daher sämtliche neun Summen e_g + o_h. Für zwei Zerlegungen derselben Matrix gilt für jedes g,h

    Δe_g = −Δo_h = k.

Alle Unterschiede sind durch eine einzige ganze Zahl bestimmt. Eine Nullzelle erzwingt k = 0, weil die beiden beteiligten Häufigkeiten in beiden Zerlegungen null sein müssen. Auch umgekehrt gilt bei lauter positiven Zellen, dass wenigstens eine der beiden Dreiergruppen überall positiv ist. Diese Gruppe kann man einmal gegen die andere austauschen. Die Parität wechselt dabei um (−1)³. Beispiel ist die Einsmatrix J = I+C+D = T+S+R. Das Beispiel beginnt am leeren Start.

X und Y besitzen Nullzellen. Das Gesamtzeichen ihrer Zerlegungen ist bei festen Namen eindeutig, bei vier Schritten auch unter Umbenennung. Das gemeinsame Präfix IT hat Zeichen −1. Daher kehren sich gegenüber N744 beide absoluten Zeichen um. Die relativen Zeichen bleiben erhalten.

| Runden | Folgen | benannte Matrizen | freie Matrixklassen | benannte Matrizen mit beiden Zeichen |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 0 |
| 1 | 6 | 6 | 1 | 0 |
| 2 | 36 | 21 | 3 | 0 |
| 3 | 216 | 55 | 5 | 1 |
| 4 | 1 296 | 120 | 9 | 6 |

Unter den 1 296 Folgen ab leer ergeben 216 den Ausgang X (alle positiv) und 432 den Ausgang Y (alle negativ). Nur die sechs Matrizen J+P bilden eine Klasse mit beiden Vorzeichen. Je Matrix gibt es 12 positive und 24 negative Folgen. Bei einem Austausch der geraden und ungeraden Dreiergruppe entsteht auf einer Seite eine Wiederholung von P, auf der anderen sind alle vier verschieden. Das erklärt 4!/2 und 4!. Eine Paritätsdifferenz bei gleicher Matrix ist also möglich, liefert für sich noch keine physische Spur. [Vollständige Folgen und Klassen](wege.json) · [Unabhängige Kontrolle](kontrolle.py)

## N748 · Entscheidung und Zeitkontrolle

Im symmetrischen Versuch aus N719–728 sind ABC und CBA wirkungsgleich, ihre Signaturen aber verschieden. Schon deshalb erzeugt keine gemeinsame endliche, von null verschiedene Wirkungsskala aus der Differenz null eine Phase π. Bei den vorgegebenen bilateralen Verschiebungen ±0,001 beträgt die Differenz bei fester Zeit rund −8,898 × 10⁻⁸ und bei stationärer Zeit +6,942 × 10⁻⁸. Der Vergleich setzt unterschiedliche Randbedingungen ein. Es gibt keine unabhängige Kalibrierung einer X6-Wirkungsskala für diesen Versuch. Eine nach dem Ergebnis festgelegte Skala wäre eine Anpassung.

Im konstruierten, bereits orthogonalen Modell N717 liefert das Streichen der beiden Kreuzterme bei gleich grossen Beiträgen 1/4 + 1/4 = 1/2 pro Ausgang. Eine feste Zeitverschiebung allein streicht keinen Kreuzterm. Auch ein fester Phasenwert π/2 kann dort dieselben Anteile liefern. Der Wert 1/2 belegt daher weder die Signaturregel noch eine Ursache der Dephasierung.

**Entscheidung.** Die zwei ausgewählten Wege je Ausgang sind ohne Zwischenmarken und mit W als Menge isomorph. Der grössere Suchraum enthält bei Y zwei verschiedene W-Einbettungen. Das Modell hat für diese Unterscheidung keine erhaltene, zugängliche Markierung nachgewiesen. Die S₃-Regel scheitert im untersuchten Quadrat sogar schon an der relativen Parität. Kein allgemeiner Ausschluss weiterer Historienträger. Physische Auslese, dynamische Phasenerzeugung und geschlossener Wachstumslauf NOT_RUN. P3 HOLD.
