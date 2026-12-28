# N299–308 · Wann reicht schon ein einziges ununterscheidbares Paar?

[Festlegung](Plan.md) · [Prüfer](test.py) · [Rohprotokoll](Lauf.txt) · [N259–268](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5aa68804ffb68f243b9aef52310cbaea475e38b9/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/pruefung/grad/Herleitung.md) · [N294–298](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5aa68804ffb68f243b9aef52310cbaea475e38b9/research/rax_cqg/dust_collapse/x6_scale_n259_n298_v1_0/pruefung/auswahl/Herleitung.md)

**Hauptsatz.** Für K ≥ 5 disjunkte Stämme scheitert jede deterministische, umbenennungskovariante Wahl eines verbundenen direkten Kontaktgraphen unter der Lastvorgabe von N263, sobald eine Symmetrie der verfügbaren Eingabe genau zwei Stämme vertauscht und alle übrigen Stämme festlässt. Die Aussage betrifft die Projektion auf Stämme. Innere Orte dürfen sich dabei mitbewegen. Bei K = 4 gibt es Ausnahmen.

## N299 · Was ist vor der Auswahl sichtbar?

Ein Betrachter am Ereignis v erhält im stärksten hier untersuchten lokalen Lesemodell das gesamte vergangene Ideal einschliesslich v, mit Ordnung und bisher wirklich vorhandenen Markierungen. Bewahrt ein Isomorphismus die Wurzel und alle diese Daten, muss eine skalare, deterministische Ausgabe gleich sein. Der Test rekonstruiert die Elternlisten der ungekoppelten 99 Orte eines N259-Stamms. Die Menge strikter Vorgänger P(v) ist die Vereinigung der Eltern und ihrer strikten Vorgänger. Spätere Ortsreaktionen, künftige Kontaktzahlen, Dateipositionen und Erzeugungsnummern liegen ausserhalb der Eingabe. Auch ein vollständiges Ideal auszulesen kann in einem engeren physikalischen Modell Ressourcen kosten.

## N300 · Welche Rollen lassen sich erkennen?

| Rolle | Strikte Vorgänger | Unmittelbare Eltern | Längste Kette bis zur Rolle, Orte |
|---|---:|---:|---:|
| p | 25 | 6 | 14 |
| jedes r | 31 | 1 | 20 |

Zu p führen die fünf gemeinsamen Anfangsorte, je sieben Armorte und sechs e. Zu r führen dieselben 19 Anfangs- und Armorte, zwei Dreierketten, h, zwei parallele Zweierketten und q. Die Höhen folgen rekursiv aus eins plus dem Maximum der Elternhöhen, bei leerer Elternmenge aus eins. Schon die Elternzahl trennt p und r unter diesen vier Ausgängen. Zwischen verschiedenen Kopien derselben Rolle erzeugt keine dieser Zahlen einen Unterschied.

## N301 · Hat ein r Vorrang?

Die sechs e-f-g-Ketten der Ziele bilden drei Paare. Ein Tausch zweier Paare samt ihren jeweiligen h-, k-, ℓ-, q- und r-Orten erhält die Elternrelation, die gemeinsamen Zeiten und die Gewichte der symmetrischen Präparation. Der Test kontrolliert alle sechs Permutationen der drei Blöcke an allen 99 Elternlisten. Die drei r sind damit frei vertauschbar. Es gibt keinen deterministisch ausgezeichneten ersten r. Die ungeordnete Menge aller drei lässt sich in der gegebenen Viererauswahl beschreiben. Ihre Verfügbarkeit bei einem einzigen früheren Leser folgt daraus nicht.

## N302 · Kann man die Herkunft zweier Meldungen vergleichen?

In derselben Kopie gilt |P(p) ∩ P(r)| = 21, denn zusätzlich zum gemeinsamen Unterbau liegen zwei e in beiden Vergangenheiten. Zwei verschiedene r teilen genau 19 Vorgänger. Zwischen disjunkten Kopien ist der Schnitt leer. Bei drei Kopien liefert die Prüfung aller 66 Paare aus zwölf Ausgängen 9, 9 und 48 Fälle in dieser Reihenfolge. Die Zahlen im Programm identifizieren Orte nur bei der Berechnung der Gleichheit. Die Schnittgrösse selbst bleibt unter jeder Umbenennung erhalten.

Dieser Vergleich könnte die Herkunft bereits gemeinsam sichtbarer Meldungen klären, sofern ein Leser geteilte Ereignisse als dieselben erkennen kann. Zwei isolierte Isomorphietypen ohne gemeinsame Identitätsinformation genügen nicht. Unter den vier Ausgängen sieht keiner einen anderen in seiner Vergangenheit. Vor der ersten Verbindung kann daher keiner aus diesem Vergleich einen fremden Partner bestimmen. Ein neu angenommener gemeinsamer Leser wäre selbst ein zu erklärender Kontakt.

## N303 · Trägt der Ausschluss aus N295?

Für Eingabe X und Ausgabe F(X) fordert Kovarianz F(πX) = πF(X). Jede Symmetrie der Eingabe erhält also die Ausgabe als Menge. Wir betrachten einfache ungerichtete Graphen, pro Kante eine direkte Brücke von N262. Der Prüfer übernimmt den bewiesenen Test Δ ≤ 2 aus N263 und fordert zusätzlich Zusammenhang. Bei K identischen disjunkten Kopien führen benachbarte Vertauschungen jedes Paar in jedes andere über. Die berechnete Bahn umfasst für K = 2 bis 7 alle Paare. Allgemein kann jede Zuordnung zweier verschiedener Stämme auf zwei beliebige verschiedene Stämme zu einer Permutation erweitert werden. Damit bleiben der leere und der vollständige Graph. Ab K = 4 verletzt der erste den Zusammenhang, der zweite die Lastvorgabe. Ein Pfad nach Dateireihenfolge scheitert im Test bereits beim Tausch der ersten beiden Nummern.

## N304 · Wie viel Restsymmetrie genügt zum Ausschluss?

Ein zusammenhängender endlicher einfacher Graph mit Maximalgrad zwei und K ≥ 2 ist Pfad oder Ring. Auf dem Pfad legt das Bild eines Endes den gesamten Verlauf fest. Die einzige nichttriviale Symmetrie ist die Umkehrung mit höchstens einem festen Punkt. Auf dem Ring legt das Bild eines Knotens und eines Nachbarn den Verlauf fest. In zyklischen Koordinaten sind die Abbildungen i ↦ a ± i modulo K. Eine nichttriviale Drehung fixiert keinen Ort, eine Spiegelung löst 2i = a modulo K und fixiert höchstens zwei Orte. Eine einzelne Transposition müsste K−2 Orte fixieren. Ab fünf Stämmen sind das mindestens drei. Damit ist der Hauptsatz bewiesen.

Die Voraussetzung ist scharf. Eine gleichzeitige Vertauschung mehrerer Paare durch Pfadumkehr bleibt zulässig. Identische Einzelansichten reichen allein nicht zum Ausschluss, wenn die gesamte Eingabe bereits korrelierte Beziehungen enthält. Der Prüfer kontrolliert Umkehr und Einzeltausch getrennt.

## N305 · Welche Klassengrössen bleiben möglich?

Nehmen wir unabhängige freie Vertauschbarkeit innerhalb jeder Merkmalsklasse an und keine weiteren Symmetrien auf Stammebene. Dann ist die folgende Einteilung für die Existenz eines invarianten verbundenen Direktgraphen vollständig.

| K | Zulässige Verteilungen der Klassen |
|---|---|
| 2 | Alle. Die einzige Kante genügt. |
| 3 | Alle. Das Dreieck genügt. |
| 4 | Klassengrösse höchstens zwei. |
| ab 5 | Sämtliche Klassen einelementig. |

Am Viererring lässt sich ein Paar gegenüber anordnen. Zwei weitere Orte dürfen ebenfalls ein Paar bilden. Eine Klasse aus mindestens drei Elementen erfordert zwei Transpositionen mit überlappendem Träger. Auf dem Viererring sind die einzigen einzeln vertauschbaren Paare die beiden disjunkten Diagonalen, auf dem Viererpfad gibt es keines. Bei lauter Einzelklassen fixiert jede Symmetrie jeden Stamm. Die Tabelle beschreibt abstrakte Existenz. Selbst ein Pfad nach vollständiger Sortierung aller verschiedenen Zahlen benötigt Zugang zu dieser Ordnung.

Zur Gegenprobe erzeugt der Prüfer alle Pfade und Ringe für K = 2 bis 7 und testet für jede ganzzahlige Partition von K alle Vertauschungsgeneratoren der Klassen. Für K = 7 umfasst dies 2 880 verschiedene Graphen. Bei K = 4 bleibt in den Fällen 2+2 und 2+1+1 jeweils genau ein Graph.

## N306 · Ist Paarbildung leichter als Vernetzung?

Bei geradem K gibt es eine invariante Aufteilung in ungeordnete Zweiergruppen genau dann, wenn jede frei vertauschbare Klasse höchstens zwei Elemente besitzt. Würde ein Mitglied einer Mehrfachklasse einen Partner ausserhalb haben, müsste dieser durch Vertauschung mit allen Mitgliedern gepaart sein. Innerhalb der Klasse sind alle Paare gleichwertig, also ist die vollständige interne Paarmenge nur bei Grösse zwei eine Paarung. Umgekehrt bildet jede Zweierklasse ein Paar. Die verbleibende gerade Zahl von Einzelklassen erlaubt eine beliebige feste Paarung auf ihren Merkmalen. Alle Paarpartitionen für K = 2, 4, 6, 8 bestätigen den Satz. Die Zweierklasse legt keine Reihenfolge ihrer beiden Mitglieder fest. Ein Netz oder eine konkrete Ausgabeberechtigung ist damit noch nicht erzeugt.

## N307 · Unabhängige Gegenrechnung zu N294

Für jedes K von 2 bis 8 wählt das Programm alle Teilmengen aus K−1 der K(K−1)/2 möglichen Kanten. Bei jedem Zusammenschluss zweier bereits verbundener Punkte scheidet die Menge wegen eines Zyklus aus. Andernfalls bleibt nach K−1 Vereinigungen genau eine Komponente. Unter diesen Bäumen zählt der Prüfer jene mit Maximalgrad zwei. Er benutzt keine Prüfer-Wörter der Vorserie.

Bei K = 8 bestehen 20 160 von 262 144 Bäumen. Über alle sieben Grössen stimmen die Anzahlen mit K!/2 und K^(K−2) überein. Diese Gleichverteilung auf beschrifteten Bäumen ist ein Vergleichsensemble mit vorweg garantiertem Zusammenhang.

## N308 · Welche Rolle spielen Markenkollisionen?

Jeder Stamm erhält unabhängig eine gleichverteilte Zahl aus 0 bis K−1. Bei vollständigem Paarangebot entsteht genau dann eine Kante, wenn der absolute Zahlenabstand eins beträgt. Für jedes Wort und jede benachbarte Vertauschung prüft das Programm, dass sich die Kantenmenge entsprechend umbenennt. Es untersucht Zusammenhang durch Graphensuche und zählt den Maximalgrad unmittelbar.

| K | Getrennt, Grad ≤ 2 | Getrennt, Grad > 2 | Verbunden, Grad > 2 | Verbunden, Grad ≤ 2 | Alle |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 0 | 0 | 2 | 4 |
| 3 | 9 | 0 | 0 | 18 | 27 |
| 4 | 118 | 0 | 72 | 66 | 256 |
| 5 | 1 475 | 480 | 1 050 | 120 | 3 125 |
| 6 | 17 546 | 17 640 | 10 750 | 720 | 46 656 |

Ab K = 5 schliesst N304 jedes Wort mit Wiederholung aus. Bei lauter verschiedenen Zahlen kommt jede Zahl einmal vor und der Graph ist ein Pfad. Also beträgt die Erfolgswahrscheinlichkeit exakt K!/K^K. Unter denselben Eingaben ist das zugleich eine obere Schranke für jede deterministische kovariante Direktwahl. Die Abstandsregel erreicht sie. Gegenprobe bei K = 4 mit den Zahlen 0,0,1,1 ergibt einen bestandenen Viererring. Von den 66 erfolgreichen Wörtern dieser Grösse sind 42 mit Wiederholung.

Die Schranke setzt ein festes Alphabet, vollständiges Angebot und keine weiteren Symmetriebrecher voraus. Der einzelne Zahlenvergleich braucht nur zwei Werte, doch die Prüfung aller angebotenen Paare stellt weder die Angebote noch die Zufallsquelle her. Physikalische Autonomie bleibt offen.
