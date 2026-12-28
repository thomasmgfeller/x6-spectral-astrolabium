# N194–197 · Was ist am Ausgleich eindeutig?

[Rechnung](test.py) · [Protokoll](Lauf.txt) · [Existenz und Zeiten](../ausgleich/Herleitung.md)

## N194 · Vier negative und zwei positive Richtungen

Untersucht wird die Lösung mit 81 Orten. Frei variieren ausschliesslich die sechs Zeiten der ausgewählten e, f, g. Die übrigen Zeiten, auch die von h, k, p, ℓ, sowie sämtliche Ordnungsrelationen bleiben fest. Die betroffenen freien Gewichte folgen ihrer stationären Gleichung. Das unterscheidet sich von einer Variation bei festgehaltenen Gewichten. Alle berührten Gewichte liegen im Innern ihres zulässigen Bereichs, alle kausalen Abstände sind strikt positiv.

Für jeden betroffenen Term der in Einheiten z²/4096 gemessenen reduzierten Wirkung gilt Sⱼ = −Mⱼ²/4 bis auf additive Konstanten. Setze für jede eingehende Relation q = tⱼ−tᵢ, d = ∇q, c = Schichtkoeffizient, Mⱼ = 137/2 + Σ c q². Dann ist

    b = Σ c q d,    C = Σ c d dᵀ,    ∇²Sⱼ = −2 b bᵀ − Mⱼ C.

Die Rechnung addiert die Beiträge der sechs alten Uhren und der vier Nachfolger. Bei A₇, B₇ und früheren Eltern mit gleichem Zeitabstand fasst sie die zwei identischen Beiträge zusammen. Die rationalen Zeitintervalle der Breite 10⁻¹² umfassen die engeren Existenzboxen. Durch Tausch der Zweige hat die Hesse-Matrix die Blockform ((A,B),(B,A)). Die orthogonale Zerlegung nach gleich- und gegenläufigen Verschiebungen ergibt A+B und A−B. Die Vorzeichen der führenden Hauptminoren bestimmen über die Quotienten aufeinanderfolgender Minoren die Trägheit.

| Block | Vorzeichen einschliesslich Minor 0 | negative Richtungen | positive Richtungen |
|---|---|---:|---:|
| A+B | + − + − | 3 | 0 |
| A−B | + − − − | 1 | 2 |

Alle sechs Diagonalen sind negativ. Verschiebt man nur die beiden f um denselben Betrag, liegt die zweite Ableitung zwischen −13931 und −13930. Bei entgegengesetzten Änderungen liegt sie zwischen 789 und 790. Diese Richtungen haben Länge √2. Die [Gegenrechnung](../kontrolle/Herleitung.md) prüft beide direkt. Der Sattelpunkt ist aufgrund der invertierbaren Hesse-Matrix im untersuchten sechsdimensionalen Raum lokal isoliert. Ohne Kinetik folgt daraus keine zeitliche Stabilitätsentscheidung. Die andere Konstruktion mit 226 Orten wurde hier nicht auf Krümmung geprüft.

## N195 · Was können frühere Daten auswählen?

Am Stand 77 sind die sechs Ketten mit Eltern A₇ und B₇ samt Zeiten unter jeder Permutation dieser sechs Ketten austauschbar. Die Gruppe wirkt transitiv auf den 15 ungeordneten Paaren. Eine deterministische, unter Umbenennung kovariante Regel aus diesen Daten kann kein einzelnes dieser Paare auswählen. Eine Wahrscheinlichkeitsregel, die genau ein Paar auswählt und diese Symmetrie wahrt, hätte bedingt gleiche Chancen 1/15. Damit ist die Wahrscheinlichkeit dieser Ereignisklasse noch offen.

Am Stand 78 markiert h ein Paar. Aus dem gesamten bisherigen Zustand kann eine vorbereitete Vorschrift das Paar ablesen, die drei Zeiten aus der festgelegten Topologie berechnen und die Ereignisse in der Reihenfolge k,p,ℓ anfügen. Kein altes Datum muss dafür umgeschrieben werden. Für den strikt lokalen Seitenort p ist das anders. Seine Vergangenheit besteht nur aus den beiden e und deren Vergangenheit. Ob genau diese beiden Ketten h tragen oder zwei andere, ist darin ununterscheidbar. Ein lokaler Test an diesem Elternideal kann die beiden Fälle nicht trennen. Eine gemeinsame Vorbereitung, ein grösserer Zugriff auf das bisherige System oder eine zusätzliche Auswahlregel wären eigene Annahmen. Das Argument verbietet weder Korrelationen noch stochastisches Wachstum.

## N196 · Wiederholung mit derselben Einstellung

Ab 77 werden die sechs passenden Ketten in ein, zwei oder drei disjunkte Paare eingeteilt, wobei ungenutzte Ketten unverändert bleiben. Pro Paar kommen h, k, p, ℓ an den bereits bestimmten Abständen t,v,u,w dazu. Alle h werden zuerst gesetzt, dann alle k, dann alle p, zuletzt alle ℓ. Unvergleichbare Orte dürfen denselben Uhrenwert tragen. Für ein Paar fallen die letzten drei Geburten mit N192 zusammen. Mehrere Paare sind parallele Wiederholungen, keine zeitlich fortgesetzte Entlastung derselben sechs Uhren.

Da kein zusätzliches Ereignis in ein bereits benutztes Intervall fällt, wiederholen sich die Einzelgleichungen exakt. Pro Paar verschwinden sechs Gesamtreaktionen. Die Änderungen an A₆ und B₆ sowie A₇ und B₇ addieren sich. Bei drei Paaren beträgt die Änderung an jedem der beiden Eltern des Rangs 7 zwischen 98251 und 98252. Eine Verschiebung des Abstands u um +0,001 hebt den Ausgleich am jeweiligen e auf. Die Funktion u P(u) steigt dabei um 0,756 bis 0,757. Auch unveränderte Wiederholung erfordert somit präparierte Zeiten.

## N197 · Die Paarung lässt sich aus Intervallzahlen nicht ablesen

Halte die Paarung für h bei (01)(23)(45) fest. Für die drei Seitenorte p durchläuft das Programm alle 5·3·1 = 15 perfekten Paarungen der sechs e. Jeder Zweig gehört weiterhin zu genau einem h und einem p. Der Seitenbeitrag hängt nur von den zwei gleichen e-Zeiten und den gemeinsamen älteren Eltern ab. Damit sind die 18 gewählten Reaktionen für jede Paarung exakt null. Die Intervallprobe im Programm kontrolliert die Formeln zusätzlich auf der rekonstruierten Ordnung.

| Komponenten des ungerichteten Vergleichbarkeitsgraphen auf den 30 oberen Orten | Anzahl Paarungen |
|---|---:|
| 10 + 10 + 10 | 1 |
| 10 + 20 | 6 |
| 30 | 8 |

Die 30 Orte sind die sechs Tripel und ihre zwölf neuen Ereignisse. Die ganze Ordnung bleibt durch die älteren Eltern verbunden. Bei jeder Paarung hat jeder neue Ort dieselbe Art von Vergangenheitsmenge wie sein Gegenstück, und alle p sind maximal. Die gesamten Häufigkeiten offener Intervallgrössen, das Verhältnis 1549/3916 vergleichbarer Paare und die nach Zeiten und Schichten summierten Wirkungsbeiträge stimmen daher überein. Die Komponenten unterscheiden sich bereits auf der durch die gleichen Eltern und Zeiten bestimmten Teilmenge. Ein aus der Ordnungsdichte allein berechneter Dimensionsschätzer würde diese Unterschiede übersehen. Das Beispiel legt weder eine Raumdimension noch eine Einbettung oder ein Kontinuum fest.
