# N309–N318 · Wie weit reichen unabhängige Zufallsmarken?

[Plan](Plan.md) · [Programm](test.py) · [Rohzahlen](Lauf.txt) · [Referenz N262–265](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5aa68804ffb68f243b9aef52310cbaea475e38b9/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/pruefung/grad/Herleitung.md) · [N294–295](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5aa68804ffb68f243b9aef52310cbaea475e38b9/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/pruefung/auswahl/Herleitung.md)

Variante II, Λ = 0. Die Rechnung ist kombinatorisch. Alle Zählwerte sind exakt. Exponentialdarstellungen sind gerundet. Es gibt keine Stichproben. Der Fünferfall zur Begrenzung der Kontakte, die Erweiterung auf beliebige ganzzahlige Gesetze und der allgemeine Satz N318 sind explorative Ergänzungen des Plans.

## N309 · Welche Information braucht ein Paar?

K ≥ 2 vorbereitete Sechserstämme erhalten je eine unabhängige gleichverteilte ganzzahlige Marke aus 0,…,K−1. Eine angebotene Begegnung zweier Stämme erzeugt genau dann eine direkte Brücke, wenn die Marken sich um eins unterscheiden. Diese Entscheidung benötigt nur die beiden bereits vorliegenden Marken. Jedes Paar wird einmal angeboten, die Meldungen sind mehrfach nutzbar. Der Vergleich verlangt weder eine Sortierung noch die Kenntnis weiterer Kontakte. Den Wertebereich, das Angebot aller Paare und das Ende der Vorbereitung vor dem Brückentakt 4,80 setzen wir voraus.

Im endlichen Modell kann die Regel mit jedem neuen Eingang alle bisher angebotenen früheren Partner vergleichen. Das verlangt entsprechende Zugriffsrechte und die Aufbewahrung früherer Meldungen. Die Reihenfolge der Prüfung ist eine Rechenreihenfolge. Bei gleichem Brückentakt liefert sie keine physikalische Sequenz von Signalen zwischen den maximalen Brücken.

## N310 · Bricht die Regel die Symmetrie?

Die Gleichverteilung der Marken ist invariant unter jeder Umbenennung der Stämme. Für jede feste Belegung vertauscht ein Umbenennen mit mitgeführten Marken genau die Endpunkte der erzeugten Kanten. Damit ist das Graphengesetz invariant, obwohl einzelne Realisierungen etwa einen Pfad auszeichnen können. 256 Belegungen mit je 24 Permutationen bei K=4 erfüllen diesen Test. Gleich markierte Stämme bleiben untereinander vertauschbar. Bei identischen Marken fehlt jede Brücke. Mit den zusätzlichen Zufallsdaten ändern sich die Voraussetzungen von N295. Eine spontane Erzeugung der Daten durch X6 bleibt offen.

## N311 · Wie werden alle Fehlschläge gezählt?

Sei bᵢ die Besetzung der Marke i, ausserhalb des Bereichs null. Jeder Stamm der besetzten Klasse i hat Grad bᵢ₋₁ + bᵢ₊₁. Der Graph ist genau dann verbunden, wenn die besetzten Klassen einen einzigen ununterbrochenen Abschnitt mit mindestens zwei Werten bilden. Innerhalb eines solchen Abschnitts verbinden sich auch zwei gleiche Marken über einen Nachbarn. Bei einer einzigen Klasse ist der Grad überall null.

Der Algorithmus zählt alle beschrifteten Zuweisungen. Sein Zustand speichert die bisherige Stammzahl u, die letzten beiden Besetzungen a,b, die Anzahl begonnener Abschnitte (bei zwei abgeschnitten) und den bisherigen Höchstgrad. Für die nächste Besetzung c gibt es C(K−u,c) Möglichkeiten. Ist b positiv, geht a+c in das Maximum ein. Ein neuer Abschnitt beginnt bei b=0 und c>0. Am Ende wird der rechte Rand mit c=0 ergänzt. Die Kontrollsumme ist K^K. Eine zweite Zählung der verbundenen Wörter wählt die Länge j ≥ 2 des belegten Intervalls, dessen Lage und eine surjektive Abbildung darauf. Sie liefert

    Σ_{j=2}^K (K−j+1) Σ_{i=0}^j (−1)^i C(j,i) (j−i)^K.

Beide Zählungen stimmen für K=2 bis 16 überein. Bis einschliesslich K=5 prüft das Programm zusätzlich alle Wörter mit Adjazenzlisten und Graphensuche.

## N312 · Wann können Kollisionen bestehen?

Erfolg verlangt Zusammenhang und maximalen Grad zwei. Bei mindestens vier aufeinanderfolgenden besetzten Werten müssen die Nachbarklassen jeder inneren Klasse je einen Stamm haben. Jede Klasse ist Nachbar einer inneren Klasse. Somit haben alle genau einen Stamm. Bei drei Werten haben die äusseren Klassen je einen, die Mitte höchstens zwei. Bei zwei Werten darf jede Klasse höchstens zwei Stämme enthalten.

Für K ≥ 5 sind daher genau die K! Permutationen erfolgreich. Für K=4 bestehen zusätzlich die Muster (1,2,1) an zwei möglichen Positionen und (2,2) an drei Positionen. Das ergibt 24 Pfade und 2·12 + 3·6 = 42 Viererringe. Für K=3 bestehen 6 + 2·6 = 18 Wörter, für K=2 beide Permutationen. Diese Ausnahmefälle verhindern den Fehlschluss, jede Kollision sei fatal.

## N313 · Welche Last und welcher Ausfall treten auf?

Bei den Zeiten und Elternlisten von N262–263 gilt für jeden Stamm mit Grad g am Ort ℓ gerundet R = −1 287,423327 + 10 578,942177 g. Damit überschreitet bereits Grad drei die Testvorgabe 25 000 mit rund 30 449,40. Bei höchstens zwei Nachbarn bleiben alle Beträge unter 22 325. Diese Aussagen stammen aus den vollständigen Rollenrechnungen der Referenz. Neue Kosten für Markenträger sind darin nicht enthalten. In jeder Zeile stehen alle Belegungen, ohne Entfernen gescheiterter Versuche.

| K | Verbunden, zulässig | Verbunden, zu hoch | Getrennt, zulässig | Getrennt, zu hoch |
|---:|---:|---:|---:|---:|
| 4 | 66 | 72 | 118 | 0 |
| 6 | 720 | 10 750 | 17 546 | 17 640 |
| 8 | 40 320 | 1 601 474 | 3 410 702 | 11 724 720 |
| 10 | 3 628 800 | 360 901 878 | 1 094 270 782 | 8 541 198 540 |

Im Protokoll stehen die Zeilen C und D für verbundene und getrennte Graphen, jeweils nach maximalem Grad 0 bis K−1 aufgeschlüsselt. Die Muster (0,1,0,0) und (0,1,3,3) zeigen unabhängig voneinander Überlast und fehlenden Zusammenhang.

## N314 · Hilft eine andere Markenverteilung?

Bei K ≥ 5 erfordert Erfolg selbst auf ganz ℤ genau K aufeinanderfolgende verschiedene Marken. Sie treffen jede Restklasse modulo K einmal. Für beliebige unabhängige, identisch verteilte ganzzahlige Marken mit Restklassenwahrscheinlichkeiten pᵢ ist die Erfolgswahrscheinlichkeit also höchstens

    K! ∏ pᵢ ≤ K! / K^K ≤ 2^(−⌊K/2⌋).

Die erste Schranke zählt alle Zuordnungen der Restklassen. Die zweite folgt aus dem arithmetisch-geometrischen Mittel, die dritte aus den ersten ⌊K/2⌋ Faktoren des Produkts ∏(i/K). Die Gleichverteilung auf einem Block von K aufeinanderfolgenden Zahlen erreicht K!/K^K. Die Schranke betrifft diese Differenzregel. Grössere Alphabetbreite allein löst das Problem nicht.

## N315 · Wie unterscheidet sich der Befund vom Baumensemble?

Beim gleichverteilten beschrifteten Baum aus N294 beträgt der erfolgreiche Anteil K!/(2 K^(K−2)). Bei K ≥ 5 ist die Erfolgswahrscheinlichkeit der geprüften Gleichverteilung genau 2/K² davon. Bei K=8 ergeben sich 315/131 072 gegenüber 315/4 096. Bei K=16 sind es rund 1,13423·10⁻⁶ für die Markenregel. Beide Gesetze verwenden unterschiedliche Grundräume. Der Baum ist schon durch die Wahl des Ensembles verbunden. Keine dieser Wahrscheinlichkeiten stammt aus der Wirkung.

## N316 · Hilft eine Begrenzung bei der Ankunft?

Ohne Begrenzung ist die Kantenmenge die Vereinigung aller positiven Paarentscheidungen. Diese Operation ist kommutativ. Bei K=4 bestätigen dies 6 144 Ankunftsversuche und 184 320 Folgen von Paarangeboten. Bei jeweils neu eintreffendem Stamm werden die früheren Partner in Reihenfolge ihrer Ankunft geprüft. Die Marken sind schon vorab fest an die jeweiligen Stämme gebunden.

Eine Zusatzregel sperrt den Kontakt, sobald ein Endpunkt schon zwei Nachbarn hat. Diese Regel braucht einen veränderlichen Zähler an jedem Ende und atomare Vergabe. Bei 72 von 256 Belegungen ändern sich dann je nach Reihenfolge die akzeptierten Kanten. Der Zusammenhang wechselt bei K=4 noch nie. Deshalb haben wir mit fünf Stämmen gezielt nach einem Gegenbeispiel gesucht. Bei (0,1,1,2,3) ergeben alle 120 Ankunftsreihenfolgen ohne Sperre einen verbundenen Graphen mit Gradspitze drei. Mit Sperre bleiben 80 verbunden und 40 getrennt. Zwei Kontakte zur Klasse 1 können den Stamm mit Marke 2 bereits belegen, bevor die 3 eintrifft. Ein zeitliches Vorrecht entscheidet hier über die Lösung. Diese logische Variante braucht für eine physikalische Umsetzung eine zusätzliche Vorgeschichte der Sperre.

## N317 · Welche Korrelation genügt?

Eine zufällige Permutation der K Marken ohne Zurücklegen liefert sicher einen Pfad. Jede ungerichtete Pfadordnung tritt genau zweimal auf, je einmal pro Leserichtung. Die vollständige Kontrolle bis K=8 bestätigt dies. Das Gesetz bleibt umbenennungsinvariant. Es benötigt eine koordinierte Vergabe, etwa einen gemeinsam verwalteten Vorrat ohne Doppelentnahme. Die Entropie der gesamten Zuweisung beträgt log₂(K!) Bit gegenüber K log₂ K Bit bei unabhängigen Ziehungen. Das ist eine Informationsbilanz. Die Ausgabe exakter Gleichverteilungen kann zusätzliche Zufallsbits verbrauchen.

Bei vollständigem Angebot fallen K(K−1)/2 Vergleiche an. Eine feste Binärdarstellung benötigt je Marke ⌈log₂ K⌉ Bit. Unabhängige Gleichverteilung erzeugt im Mittel (K−1)²/K Brücken, da jedes Paar mit Wahrscheinlichkeit 2(K−1)/K² aktiv ist. Bei der Permutation sind es genau K−1. Die direkte Wirkung ist für E angenommene Kanten die Summe von K Stammwirkungen und E identischen Brückenspalten. Das Anbieten und Verwerfen, das Übertragen der Marken und die gemeinsame Verwaltung des Vorrats haben hier keine eigenen Wirkungsterme. Ohne solche Träger gibt es keinen Nachweis von Autonomie oder einer Energiebilanz.

## N318 · Gilt das Scheitern auch für andere Paarregeln?

**Explorativer Satz.** Jeder Stamm erhält unabhängige, identisch verteilte Daten, auch stetige oder mehrdimensionale. Jedes Paar entscheidet nach derselben symmetrischen Funktion beider Daten und optional einer eigenen unabhängigen, identisch verteilten Zufallszahl. Die Gesetze und Funktionen dürfen von K abhängen. Dann geht die Wahrscheinlichkeit für Zusammenhang mit Maximalgrad zwei mindestens exponentiell gegen null. Das schliesst weder korrelierte Daten noch gemeinsam veränderliche Zustände oder dynamische Neuverhandlungen ein.

**1. Zufällige Teilung nur im Beweis.** Für K ≥ 8 wähle gleichverteilt m = ⌊K/8⌋ Stämme links und n = K−m rechts, unabhängig vom Graphen. X zählt die rechten Stämme mit mindestens einem linken Nachbarn. Ein erfolgreicher Graph ist ein Pfad oder Ring. Auf einem festen Pfad beträgt die mittlere Zahl der querenden Kanten 2mn/K. Für jeden der K−2 inneren Stämme ist die Wahrscheinlichkeit, rechts zu liegen und zwei linke Nachbarn zu haben, n m(m−1)/(K(K−1)(K−2)). Subtraktion der Doppelzählung ergibt

    μ = mn(2K−m−1)/(K(K−1)) ≥ 105m/64.

Beim Ring kann Entfernen einer Kante X nur verringern oder unverändert lassen, die Untergrenze gilt ebenfalls. Auf erfolgreichen Graphen ist X ≤ 2m. Für t = ⌈3m/2⌉ gilt deshalb nach Mittelung über die Teilung

    P(X ≥ t | Erfolg) ≥ q = (μ−t+1)/(2m−t+1) ≥ 9/32.

Die letzte Abschätzung folgt durch Einsetzen von μ ≥ 105m/64 und t−1 ≤ 3m/2. Falls die Erfolgschance null ist, gilt die behauptete Obergrenze unmittelbar.

**2. Unabhängige Versuche vor jeder Erfolgsbedingung.** Fixiere Teilung und linke Daten. Die Listen der linken Nachbarn sind für die rechten Stämme unabhängig und identisch verteilt. Das bleibt für die nichtleeren Listen nach Vorgabe der Menge aktiver rechter Stämme richtig, weil die Aktivität einzeln je Liste entschieden wird. Bei X ≥ t ziehe aus jeder der ersten t nichtleeren Listen unabhängig einen gleichverteilten Nachbarn. Die Reihenfolge steht unabhängig von den Daten fest. Diese t Ziele sind dann unabhängige Ziehungen aus einem gemeinsamen, unbekannten Gesetz p auf m Zielen. Hier wurde ausdrücklich noch nicht auf Erfolg konditioniert. Bei Erfolg darf kein Ziel mehr als zweimal getroffen werden.

**3. Gleichverteilung ist optimal.** Setze F(x) = 1+x+x²/2. Die Chance für höchstens zwei Treffer je Ziel ist t! mal der Koeffizient von z^t in ∏ F(pᵢ z). Beim Angleichen zweier Massen a,b bleiben die Koeffizienten bis Grad zwei in ihrem Produkt unverändert. Die höheren Koeffizienten ab(a+b)/2 und a²b²/4 steigen schwach. Der übrige Faktor hat nichtnegative Koeffizienten. Wiederholtes Mitteln von Maximum und Minimum führt zur Gleichverteilung, da die Quadratsumme pro Schritt um die halbe quadrierte Spannweite sinkt. Damit ist die gesuchte Chance höchstens

    B = (t!/m^t) [z^t] F(z)^m
      = m^(−t) Σ_{j=t−m}^{⌊t/2⌋} C(m,j) C(m−j,t−2j) t!/2^j.

Dabei zählen j Ziele mit zwei Treffern. Zusammen folgt q P(Erfolg) ≤ P(Erfolg und X ≥ t) ≤ B. Das Programm überprüft μ und die Belegungszahl im Zähler von B auf kleinen Fällen direkt. Für K=128, 256 und 512 liegen die jeweiligen Obergrenzen B/q unter 0,007283, 0,00001207 und 2,774·10⁻¹¹.

**4. Grenzübergang.** Bei r = t/m liefert die Auswertung bei positivem r die Schranke B ≤ (t!/t^t) F(r)^m. Aus log(t!) ≤ ∫₁ᵗ log x dx + log t folgt B ≤ e t [exp(−r) F(r)]^m. Die Klammer nimmt für r ≥ 3/2 ab und liegt schon bei 3/2 strikt unter eins. Da q ≥ 9/32 und m linear wächst, folgt der Satz. Dies ist eine Ausschlussaussage für unabhängige Eingaben und feste Paarentscheidungen. Sie begründet keine universelle Grenze für kausales Wachstum.
