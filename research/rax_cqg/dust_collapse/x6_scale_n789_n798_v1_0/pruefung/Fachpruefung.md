# Gegenprüfung N789–N792 · Auswahl und Mass

29. Dezember 2026 · [Prüfplan](Pruefplan.md) · [Ausgangsstand N788](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/pruefung)

## Welche Ordnung wird ausgewählt?

Wir prüfen nur die strikte Kausalordnung. Das endliche Ereignis E prüft die gesamte Struktur. Für die Erkennung werden genau neun maximale Orte mit je 64 strikten Vorfahren entfernt. Der Rest muss im ungerichteten Vergleichbarkeitsgraphen aus zwei Komponenten bestehen, jede isomorph zum 99er-Stamm von [Order.stem(6)](kern.py). Die drei Zweigenden r je Komponente sind dort genau die Orte mit 31 strikten Vorfahren, dem Maximum im Stamm. Jeder entfernte Ort muss als unmittelbare Eltern genau je ein solches Ende aus beiden Komponenten haben. Jedes Ende tritt dreimal auf. Diese Tests bestimmen auch die ganze Vergangenheit jedes Kontakts, weil sie in einer endlichen Ordnung der Abschluss seiner unmittelbaren Eltern nach unten ist. Die beiden Eltern haben disjunkte Vergangenheiten und tragen zusammen 2·(31+1) = 64 Orte bei. Kontakte können identische Eltern haben. J bedeutet, dass sich keine Elternmenge wiederholt.

Die Zerlegung ist bis auf Symmetrien eindeutig. Sie setzt keinen Zeitpunkt voraus, zu dem beide Stämme vollständig und noch alle Kontakte ungeboren waren. Innerhalb einer einzelnen 207er-Ordnung sind E und J invariant. Eine beliebige Umnummerierung einer unendlichen natürlichen Geschichte kann jedoch die Menge ihrer ersten 207 Orte ändern, auch wenn die neue Nummerierung natürlich ist. Man kann etwa einer Ordnung aus E einen unverbundenen unendlichen Kettenanteil hinzufügen und das erste Kettenelement vor den letzten Kontakt schieben. Das ändert die Komponentenstruktur des endlichen Präfixes. Die Existenz eines isomorphen Anfangsideals in der unendlichen Ordnung ist eine andere Frage. Siehe [Brightwell et al., §§2–3, S. 5–7](https://arxiv.org/pdf/gr-qc/0210061#page=5) und [Varadarajan und Rideout, §II A, Fn. 3](https://arxiv.org/pdf/gr-qc/0504066#page=4).

## Isomorphismen und Faktoren

Bei benannten Zweigen sind die Kontaktzahlen eine nichtnegative ganzzahlige Matrix M der Grösse 3×3 mit allen Rändern drei. Die drei neuen Kontakte einer abgeschlossenen X6-Runde bilden jeweils eine Permutationsmatrix. Umgekehrt ist jede zulässige M Summe dreier solcher Matrizen. Bei gemeinsamem positivem Rand d erreichen s linke Zweige mit ihren sd Kanten mindestens s rechte Zweige. Der Heiratssatz liefert eine perfekte Paarung, nach Abzug wiederholt man das Argument. Jede dieser Matrizen ist auch als fertige klassische Ordnung möglich, etwa für die unten genannte positive Kopplung.

Eine Stammkomponente bei fixierten r-Enden hat genau K = 2¹³ Automorphismen. Das lässt sich direkt aus der Konstruktion ablesen.

* Die Orte, deren strikte Vergangenheit eine Kette bildet, sind die gemeinsame Fünferkette und die beiden Neunerarme. Die Arme sind als Ganzes austauschbar. Die sechs Arten alter Elternpaare sind unter diesem Tausch abgeschlossen. Nach Festlegung der Arme bleiben je Elternpaar zwei gleiche e-f-g-Ketten vertauschbar, also sechs binäre Entscheidungen.
* Die sechs besonderen e-f-g-Ketten erkennt man am gemeinsamen Elternpaar an Position sieben beider Arme. Je zwei münden in dasselbe h. Bei festen r-Enden ist jedes h durch seine Lage unter dem betreffenden r fest, also bleiben drei unabhängige Vertauschungen der eintretenden Ketten. Ferner sind bei jedem h die zwei k-l-Ketten zwischen h und q vertauschbar. Der gemeinsame Ort p mit sechs unmittelbaren Eltern bleibt fest. Damit sind alle Orte erfasst.
* Bei freien r-Enden kommen alle sechs Permutationen der drei vollständigen Zweige hinzu. An zwei Stämmen wirkt also auf M die Gruppe G der unabhängigen Zeilen- und Spaltenpermutationen mit zusätzlicher Transposition, von Ordnung 72.

Ein Automorphismus der Endordnung induziert eine Matrixsymmetrie. Jede solche Symmetrie hebt sich zu einer Abbildung der Stämme und einer Bijektion der zugehörigen Kontaktgruppen. Der Kern dieser Gruppenwirkung besteht aus den beiden unabhängigen inneren Stammsymmetrien und den beliebigen Permutationen der Kontakte gleicher Eltern. Daher gilt

    |Aut(C_M)| = K² · |Stab_G(M)| · ∏ᵢⱼ Mᵢⱼ!

Zur Gegenprobe wurden die verschiedenen Summen von drei Permutationsmatrizen gebildet und jede unter allen 72 Bildern auf ihr zeilenweise kleinstes Wort gebracht. Die Tabelle zählt ausschliesslich die Struktur.

| M | Bahngrösse | Stabilisator | ∏ Mᵢⱼ! | Automorphismen |
|---|---:|---:|---:|---:|
| 003030300 | 6 | 12 | 216 | 173946175488 |
| 003120210 | 18 | 4 | 24 | 6442450944 |
| 012111210 | 18 | 4 | 4 | 1073741824 |
| 012120201 | 12 | 6 | 8 | 3221225472 |
| 111111111 | 1 | 72 | 1 | 4831838208 |

Die Bahnen partitionieren 55 Matrizen. Pro unmarkierter Klasse wird genau ein Repräsentant verwendet, wenn durch die volle Automorphismenzahl dividiert wird.

## X6 und die konkrete klassische Familie

Die [Absorptionskontrolle aus N788](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/pruefung/Kontrolle.md) gilt bereits ab dem ersten Gleichstand aller sechs Zähler bei null. Die Mindestmasse eines geeigneten Einzelvorschlags ist 256/19683. Jeder erfolgreiche Vorschlag belegt mindestens einen freien Platz und überschreitet keine Rundengrenze. Ohne Frist gelingt die Runde fast sicher. Unabhängige Permutationen beider Seiten machen jede vollständige Paarung gleich wahrscheinlich. Frische unabhängige Versuche nach jeder fast sicher endlichen Abschlusszeit geben wieder dieselbe Verteilung, für jedes feste t zwischen 0 und 2/7. X6 beginnt mit extern präparierten Stämmen. Für jede der sechs möglichen ersten Paarungen bleiben genau zwei geordnete Ergänzungen zu J. Damit beträgt die Masse 12/216. Das ist eine Modellrechnung, keine Messung.

Für die klassische Rechnung ab leerer Ordnung verwenden wir [Rideout und Sorkin, Gl. (12) und §4.4](https://arxiv.org/pdf/gr-qc/9904062#page=18) sowie [§5, Gl. (17)–(18) und Fn. 13](https://arxiv.org/pdf/gr-qc/9904062#page=22). Im Bereich nichtnegativer endlicher Kopplungen cᵢ mit c₀ = 1 sei

    L(a,b) = Σ für i = b,…,a von binom(a−b,i−b) cᵢ.

Ein konkretes Vorgängerideal mit a Orten und b Maxima hat bei n bisherigen Orten Übergangswahrscheinlichkeit L(a,b)/L(n,0). Jede Teilmenge erzeugt genau ein Ideal. Zu einem gegebenen Ideal gehören genau die Teilmengen, die seine gesamten Maxima und beliebige weitere seiner Orte enthalten. Summieren der Gewichte cᵢ nach Teilmengengrösse gibt deshalb den Nenner. Einbettungen sind dabei bereits durch die individuellen Vorgängermengen gezählt.

Jede natürliche Beschriftung von C bestimmt genau einen Pfad konkreter Vorgängermengen. Sein spezifisches Gewicht w(C) ist das Produkt aller L(a,b) über die Orte, geteilt durch das Produkt der L(n,0) für n von 0 bis 206. Welche Geburt welchen Nenner trägt, hat auf das Produkt keinen Einfluss. Die Ortsdaten (a,b) bestehen aus zwei identischen Stammlisten und neun Einträgen (64,2). Das Gewicht ist daher auch zwischen den fünf Klassen gleich. Diese zweite Gleichheit folgt aus dem konkreten Übergangsgesetz. Die Pfadkovarianz allein begründet nur die Gleichheit für dasselbe C.

Für cᵢ = 1 ist L(a,b) = 2^(a−b). Eine Auszählung der strikten Vergangenheiten und ihrer Maxima am Kern ergibt je Stamm 1853 Relationen und 127 Links. Mit den Kontakten sind es 4282 Relationen und 272 Links. Daher ist w(C) = 2^(4282−272−21321) = 2^(−17311) positiv. Für allein positives c₀ entfällt E vollständig. Bei Nullkopplungen ist eine Division nur bei positivem Gesamtgewicht erlaubt. [Varadarajan und Rideout, §III, Gl. (3.3)–(3.4), Remark 1 und The Final Picture, S. 17](https://arxiv.org/pdf/gr-qc/0504066#page=17) behandeln mögliche Phasen. Ein echter Übergang innerhalb des Präfixes verlangte, dass alle späteren Orte über allen früheren der abgeschlossenen Phase liegen. Das trennt den Graphen der Unvergleichbarkeit. Hier ist dieser Graph zusammenhängend, weil die beiden Stämme quer vollständig unvergleichbar sind und jeder Kontakt mit vielen Stammorten unvergleichbar bleibt. Eine innere Phasengrenze ist damit ausgeschlossen.

Schliesslich zählt e(C) alle linearen Erweiterungen der konkreten Ordnung, einschliesslich jeder erlaubten Verflechtung. Zwei solche Nummerierungen geben genau dann dieselbe beschriftete Relation, wenn sie durch einen Automorphismus auseinander hervorgehen. Die Wirkung auf bijektiven Nummerierungen ist frei. Für das Endereignis auf Stufe 207 folgt daher

    W(C) = e(C) / |Aut(C)|
    P(E) = w · Σ über die fünf Klassen W(C)
    P(J | E) = W(J) / Σ über die fünf Klassen W(C), sofern w > 0.

Ein weiterer Bahnfaktor oder eine zusätzliche Wahl des Anfangs darf hier nicht mehr eingefügt werden. Die Herleitung lässt den numerischen Test der strikten Ungleichheit ausdrücklich der Gegenrechnung und dem Beschluss N793.
