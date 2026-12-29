# X6-SCALE N779–N788 · Was bleibt an der fertigen Ordnung messbar?

29. Dezember 2026 · Variante II · Λ = 0 gesetzt · P3 HOLD

**Bedingter Modellvergleich.** Bei vorgegebener erster Paarung und je zwei weiteren Einsätzen pro Zweig trifft X6 die vollständige Belegung J mit 1/18, klassisches sequentielles Wachstum (CSG) im unten angegebenen Bereich mit 4/45. Beide erzeugen dieselben fünf unmarkierten Endklassen. Ein Unterschied in den Gewichten bleibt erhalten, auch wenn sich der tatsächlich benutzte Weg am einzelnen Ende nicht rekonstruieren lässt.

[Prüfplan](Pruefplan.md) · [Reproduktion von sechs Vorarbeiten](Referenzen.md) · [Fachprüfung](Fachpruefung.md) · [Unabhängige Rechnung](Kontrolle.md) · [Einzelstatus](Entscheidung.md)

## N779 · Gemeinsamer Versuch

Zwei getrennte Stämme von je 99 Orten tragen je drei verwendete Zweigenden. I ergänzt AA, BB, CC und ist als Anfang mit 201 Orten fest eingebettet. Die Buchstaben sind Koordinaten des Versuchs. Wir vergleichen ausschliesslich die Ordnung. Im Versuch B folgen genau sechs weitere Kontakte zwischen den beiden Stämmen und keine anderen Orte. Alle neun Elternpaare dürfen wiederholt werden. Am Schluss kommt jeder Zweig auf jeder Seite genau zweimal zusätzlich vor. Ein Vorschlagsversuch ohne Annahme ist keine Geburt. Es gibt keine Vorgabe zur Zwischenbalance und keine Auswahl nach dem Ziel.

Wir schreiben M = I + X für die 3×3-Matrix der gesamten Kontaktzahlen, X für die Zusätze. Ausgegeben wird zuerst M und dann ihre Isomorphieklasse. [vergleich.py](vergleich.py) baut die Stämme mit dem unveränderten Kern aus N759–768 auf. I hat 3 898 strikte Relationen. Alle neun möglichen Vergangenheiten sind verschieden. Sie haben je 64 Orte und genau zwei maximale Elemente. Jeder Stammort hat höchstens 31 Vorfahren. Die Kontakte sind maximal und paarweise unvergleichbar, auch bei Wiederholungen. In der Endordnung mit 207 Orten ist J deshalb genau das Ereignis, dass die neun Orte mit 64 Vorfahren neun verschiedene unmittelbare Elternmengen besitzen. Das ist invariant unter Umbenennung.

Der tatsächlich ausgewählte Anfang und das Fenster B werden von aussen festgelegt. Wir suchen am Ende weder nach einem passenden Anfang noch wählen wir unter Einbettungen erneut aus. [Brightwell et al., §§2–3, 7](https://arxiv.org/pdf/gr-qc/0210061) behandeln kovariante Ereignisse und Stems. Die Existenz eines Anfangsideals wählt keinen bestimmten Schnitt aus. Wir beanspruchen hier kein intrinsisches Beobachtungsfenster des unendlichen Wachstums.

## N780 · Wie aus Vorschlägen vollständige Runden entstehen

Modellannahme aus N610 und N616–617 sind frische unabhängige Vorschläge mit festem t zwischen 0 und 2/7 bei jedem Versuch, auch nach einer Ablehnung. Die Verteilung der 512 Teilmengen einschliesslich der t-abhängigen Dreier steht in der [Gegenrechnung](Kontrolle.md). Die deterministische Gewinnstrategie aus N689–698 ist kein Teil dieses Gesetzes.

Ab Zählergleichstand lässt der Filter jeweils nur eine ganze nichtleere Teilpaarung bisher unbenutzter Minimalzweige der laufenden Runde zu. Sonst bleibt der Zustand gleich. Auch zwei oder drei gleichzeitige Erfolge passen vollständig in die offenen Plätze. Eine Runde endet nach genau drei akzeptierten Kontakten. In jeder offenen Lage ist mindestens ein Einzelvorschlag mit Masse 256/19683 möglich. Ohne Versuchsfrist endet die Runde daher fast sicher. Die bei 37 liegende Einsatzgrenze greift in keinem hier betrachteten Lauf.

Die Vorschlagsverteilung und der Filter erlauben unabhängige Umbenennungen links und rechts, weil die alte Paarmatrix nicht gelesen wird. Diese Gruppe wirkt transitiv auf den sechs vollständigen Paarungen. Jede hat also Masse 1/6. Die Annahme frischer Ziehungen liefert nach der endlichen Stoppzeit wieder dieselbe unabhängige Vorschlagsfolge. Der gemeinsame Zählerstand ist um eins erhöht. Damit tritt B fast sicher ein und jede geordnete Folge zweier Paarungen hat Masse 1/36. Das begründet in diesem Rahmen die Verwendung der Ziehungen aus N713. Es folgt keine Gleichverteilung einzelner Kontaktfolgen. Die [exakte Absorptionskontrolle](kontrolle.py) prüft alle 28 offenen Zustände gegen sechs Ziele, einschliesslich Selbstschleifen. Die Gleichungen vor Division sind affin in t, daher genügen beide Randwerte. 1/14 dient als zusätzliche Kontrolle.

## N781 · Wann die klassische Vergleichsverteilung gilt

Für die klassische Familie nach [Rideout und Sorkin, Gl. (12), §4.4](https://arxiv.org/pdf/gr-qc/9904062#page=18) bezeichne cᵢ die dortigen Kopplungen tᵢ, unabhängig vom Vorschlagsparameter t. Für eine konkrete nach unten abgeschlossene Vorgängermenge der Grösse a mit b maximalen Elementen bei n bisherigen Orten gilt innerhalb der betrachteten Wachstumsphase

    L(a,b) = Σᵢ₌ᵦ…ₐ binom(a−b,i−b) cᵢ
    α(n,a,b) = L(a,b) / L(n,0).

Für nichtnegative endliche Kopplungen mit c₀ = 1 folgt die Normierung direkt. Jede Teilmenge der n Orte erzeugt genau ein Ideal durch Abschluss nach unten. Die erzeugenden Teilmengen eines Ideals enthalten dessen b Maxima und beliebige weitere Elemente des Ideals. Summiert man ihre Gewichte cᵢ erst nach Idealen und dann nach Teilmengengrösse, erhält man denselben Nenner L(n,0). Konkrete Einbettungen, die zu isomorphen Kindern führen, sind einzeln berücksichtigt. Das Gesetz verwendet weitere CSG-Voraussetzungen wie die klassische Markov-Summenregel und Bell-Kausalität. Diskrete allgemeine Kovarianz allein erzwingt keine gleichen Gewichte für unterschiedliche Endordnungen.

Bei fest natürlich nummeriertem I legt ein Wort aus sechs Zellen jeden Vorgängersatz eindeutig fest. Auch bei wiederholten Eltern kommt kein früherer Kontakt als Vorfahr hinzu. Jedes Wort trägt somit den Faktor

    W = ∏ für n = 201,…,206 von L(64,2) / L(n,0).

Der Faktor ist unabhängig von I-Nummerierung und Zellfolge. Pro Schritt gibt es für dieselbe Zelle genau einen Elternsatz. Die Multiplizität der verschiedenen Wörter wird beim Summieren erfasst. Ein weiterer Faktor für natürliche Nummerierungen oder Automorphismen würde das Mass ändern.

Erforderlich sind ein erreichbares I und P(B | I) > 0. Bei cᵢ = 1 sind alle endlichen natürlichen Präfixe positiv, W = 2^(−849) und P(B | I) = 8100 W. Das ist eine extrem seltene Konditionierung. Auch cᵢ = 1+i² ergibt nach Division denselben Wert für J. Bei allein positivem c₀ ist schon I unerreichbar. Bei Nullgewichten muss die Erreichbarkeit vor jeder Division geprüft werden.

[Varadarajan und Rideout, §II und Gl. (3.3)–(3.4), Schlussbild](https://arxiv.org/pdf/gr-qc/0504066) präzisieren den Nullfall. Nach einer echten Epochengrenze wären alle späteren Orte über dem gesamten abgeschlossenen früheren Teil. Der Graph der Unvergleichbarkeit hier ist zusammenhängend, weil die Stämme quer vollständig unvergleichbar sind und jeder Kontakt mit Stammorten unvergleichbar bleibt. Eine solche Grenze im Inneren dieses positiven Präfixes ist ausgeschlossen. Wir benutzen die Formel nur bei zulässigen Übergängen in derselben Phase und extrapolieren sie nicht durch Nullstellen. [Fachliche Prüfung mit Fundstellen](Fachpruefung.md)

## N782 · Drei Zählräume

* X6 hat 36 gleichgewichtete geordnete Rundenpaare. J braucht beide komplementären Dreierzyklen in einer der beiden Reihenfolgen. Das gibt 2/36 = 1/18.
* CSG hat pro Seite 6!/(2!)³ = 90 Wörter. Unter B trägt jedes Wortpaar nach Normierung W/(8100 W) = 1/8100. Für J dürfen die sechs ausserdiagonalen Zellen beliebig angeordnet werden. Damit ergeben sich 720/8100 = 4/45.
* Hält man die linke Reihenfolge fest, hat jede rechte Folge genau (2!)³ Realisierungen durch unterscheidbare Anschlüsse. Die gemeinsame Umordnung der Positionen ändert M nicht. Für J lassen sich an jedem der sechs Zweige zwei Anschlüsse auf die beiden Partner verteilen. Das ergibt 2⁶/6! = 64/720 = 4/45. Diese Kontrolle setzt die Gewichtung aus N781 voraus.

## N783 · PASS

[Separater Beschluss vor N784–787](N783.md). Der Unterschied CSG minus X6 beträgt 1/30 bei gleicher äusserer Bedingung. Der Beschluss betrifft die Endstatistik. Die frühere Sperre N773 bleibt bestehen.

## N784 · Vollständige Verteilungen

Für k neue Paarungen und balancierte Vorbereitung H sei M = H + X. X hat alle Zeilen- und Spaltensummen k. Für X6 beginnt die Anzahl A₀ bei eins für die Nullmatrix und null sonst. Aₖ(X) ist die Summe der Aₖ₋₁(X−P) über alle sechs Permutationsmatrizen P, negative Einträge tragen null bei. Die Masse ist Aₖ(X)/6ᵏ. Die klassische Masse ist

    [(3k)! / ∏ᵢⱼ Xᵢⱼ!] / [ (3k)! / (k!)³ ]².

Der Zähler ordnet das Multiset der Zusatzkontakte. Der Nenner zählt beide balancierten Seitenwörter. [enden.py](enden.py) vervollständigt jede zulässige Wahl der vier linken oberen Einträge und kontrolliert Trägergleichheit und beide Summen. Die Trägergleichheit folgt auch aus der Zerlegung eines regulären bipartiten Multigraphen in Paarungen. Jede Menge von s linken Zweigen hat bei k>0 mindestens s Nachbarn, da diese sk Kanten aufnehmen müssen. Nach Entfernen einer perfekten Paarung gilt dasselbe Argument mit k−1.

Bei I und k = 2 bleiben 21 Matrizen mit punktweise fixiertem Anfang. Bei erhaltener Anfangsmenge sind simultane Zweigpermutationen und Seitentausch zulässig, es bleiben acht Klassen. Ohne Anfangsmarke bleiben fünf. Entfernt man die an ihrer Vergangenheit erkennbaren Kontakte, bleiben zwei zusammenhängende Stämme. Jede Isomorphie erhält oder tauscht diese Komponenten und permutiert ihre benutzten Enden. Umgekehrt lassen sich die drei gleich gebauten Zweige jedes Stamms unabhängig permutieren (Konstruktion in kern.py, Order.stem). Bei gleicher Matrix können Kontakte gleicher Eltern beliebig zugeordnet werden. Dies erklärt genau die 72 wirkenden Zeilen-, Spalten- und Transpositionsabbildungen, ohne eine Aussage über die Grösse der gesamten Automorphismengruppe.

[enden.json](enden.json) enthält alle drei Verteilungen unter scan[1] als named_law, marked_law und free_law. Die Einträge geben M zeilenweise in lexikographisch kleinster Form, dann X6- und CSG-Masse. Die erste Paarung bleibt als Kontaktbestand in M erhalten. Die Massen aller Urbilder werden addiert.

| M ohne Markierung | D | X6 | CSG |
|---|---:|---:|---:|
| 003 030 300 | 9 | 1/36 | 1/90 |
| 003 120 210 | 5 | 1/4 | 1/6 |
| 012 111 210 | 2 | 1/2 | 8/15 |
| 012 120 201 | 3 | 1/6 | 1/5 |
| 111 111 111 | 0 | 1/18 | 4/45 |

[klassencheck.py](klassencheck.py) erzeugt unabhängig für jede der 36 Rundenfolgen und 720 Anschlussbijektionen alle 72 Bilder. Die fünf Zählerpaare stimmen nach Normierung vollständig überein.

## N785 · Welcher Unterschied ist direkt ablesbar?

D = Σᵢⱼ binom(Mᵢⱼ,2) zählt ungeordnete Kontaktpaare mit gleichen Eltern. Der Erwartungswert ist 3 bei X6 und 13/5 bei CSG. Hier trennt D alle fünf Klassen. Die totale Variation, die halbe Summe der absoluten Massendifferenzen, sinkt von 1/5 bei benannten Zweigen auf 1/10 nach Vergessen der Präparation. Das Ereignis D ≥ 5 erreicht diesen Abstand mit 5/18 gegenüber 8/45. Es wurde nach der Rechnung als anschauliches Beispiel gewählt. J war vorab festgelegt.

## N786 · Welche Änderungen spielen eine Rolle?

Die t-Familie ändert Wartezeiten, die abgeschlossenen Paarungen bleiben gleichverteilt. Für k = 2 ergeben alle sechs ersten Paarungen dieselbe unmarkierte Verteilung bis auf Umbenennung. Die elf paarweise gleich angesetzten Präparationen in preparations umfassen zusätzlich die leere Matrix, 2I, I plus Transposition, I plus Dreierzyklus und J. Die unmarkierte totale Variation beträgt für diese fünf Fälle der Reihe nach 1/5, 1/5, 2/15, 3/20 und 1/5. Dazu werden die Präparationen in beiden Modellen extern gesetzt, bei CSG beispielsweise mit allen Kopplungen eins. Es wird kein Mischungsverhältnis zwischen Präparationen unterstellt.

Für gemeinsame Zeilen- und Spaltensumme h von H gilt in den betrachteten Fenstern

    E_X6 D = D(H) + hk + k(k−1)/2
    E_CSG D = D(H) + hk + 3 binom(k,2) (k−1)/(3k−1).

Jeder neue Eintrag hat Erwartungswert k/3, daher stammt der Kreuzterm hk. Zwei unabhängige Paarungen stimmen im Mittel an einem Zweig überein. Bei CSG haben zwei Positionen desselben linken Zweigs mit Wahrscheinlichkeit (k−1)/(3k−1) den gleichen rechten Partner. Die Differenz X6 minus CSG ist k(k−1)/(3k−1), unabhängig von H. Das ist eine interne Aussage unter den angegebenen Hypothesen.

## N787 · Endliche Entwicklung bei festem I

k bezeichnet auf der klassischen Seite nur die Zahl zusätzlicher Einsätze je Zweig. Für jedes k wird separat auf den Endrand nach 3k Geburten bedingt. Keine Forderung an frühere Ränder, keine gemeinsame konditionierte Zeitreihe. Die exakten Zähler und Brüche stehen in scan. Die Kontrolle mit beiden Erwartungsformeln gilt für jede Zeile.

| k | Benannt | Unmarkiert | E_X6 D | E_CSG D |
|---:|---:|---:|---:|---:|
| 1 | 6 | 3 | 1 | 1 |
| 2 | 21 | 5 | 3 | 13/5 |
| 3 | 55 | 9 | 6 | 21/4 |
| 4 | 120 | 13 | 10 | 98/11 |
| 5 | 231 | 21 | 15 | 95/7 |
| 6 | 406 | 29 | 21 | 327/17 |
| 7 | 666 | 42 | 28 | 259/10 |
| 8 | 1035 | 56 | 36 | 772/23 |

Bei k = 1 sind beide Gesetze identisch. Bei k = 2 bis 8 unterscheiden sie sich bereits im Mittel von D. Die Rechnung endet planmässig bei 24 zusätzlichen Kontakten. Sie liefert keinen Grenzwert.

## N788 · Tragweite

Das Zählerprotokoll erzeugt unter den festgelegten Bedingungen eine eigene Endstatistik gegenüber der geprüften klassischen Familie. Ein einzelnes fertiges Ergebnis identifiziert die benutzte Dynamik nicht. Offen sind insbesondere eine physikalisch begründete Präparation und Fensterwahl, ein Messprotokoll und die Pflichten D1–D7 aus CST-DUST-MC-001 §2. Es gibt hier weder experimentelle Daten noch einen Schluss auf alle kovarianten Modelle, eine physikalische Zeit oder Quantengravitation. Keine neue Phase oder Variante III. N773 STOP, N774–777 NOT_RUN und P3 HOLD bleiben bestehen.
