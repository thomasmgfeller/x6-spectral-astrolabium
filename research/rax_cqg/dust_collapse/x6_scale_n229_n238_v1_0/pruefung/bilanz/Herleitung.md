# N232–234, N236–237 · Fluss, Paarung und lokaler Abschluss

[Programm](test.py) · [Lauf](Lauf.txt) · [Zeit- und Intervallrechnung der Vorserie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/83ce1658bf990412a429af0e40bb20154d72d52c/research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/pruefung/ressource)

## Ausgangsrechnung und Fehlerkontrolle

Wir übernehmen die rationalen Intervalloperationen, den 77er-Stamm und die Prüfungen der Zeitklammern aus N228. Für jeden Fall entstehen alle offenen Intervalle aus den strikten Vergangenheiten. Die ersten vier Gewichte sind fest bei 1/8. Bei z=1062/137, σ=z²/4096, D=Σ c(n)Δt², M=137/2+D und c=(1,−9,16,−8,0,…) gilt für freie Gewichte w*=zM/4096. Es muss 0<w*<1 gelten. Die Spaltenwirkung lautet 1024(w−1/8)²−w(19+zD)/2, also 16−σM²/4 an freien stationären Gewichten. Für jeden früheren Ort i und späteren j sei Fᵢⱼ=c(n)(tⱼ−tᵢ)wⱼ·4096/z. Die Zeitreaktion R in der bisherigen Normierung ist die ausgehende minus eingehende Summe der F. R ist weder der Bestand eines Speichers noch eine physikalische Energie.

Die alten g-Zeiten sind durch rationale Bisektion eingeschlossen. Für v,w (hier Zeit von k,ℓ ab 13) gelten die beiden Vorzeichenwechsel auf gegenüberliegenden Seiten des Rechtecks für G und 2F+G der Vorserie. Diese lokalen Gleichungen der Zeitlösung sind von den Flüssen Fᵢⱼ zu unterscheiden. Das Programm prüft die Seiten mit rationalen Intervallen. Die Existenz folgt durch den mehrdimensionalen Zwischenwertsatz, die Wahl des Zweigs wie in N216. Im Protokoll sind Werte gerundet, auch scheinbar punktförmige Grenzen. Spalten einer Ortszeile sind M, Gewicht, volle Einzelwirkung und R. Die drei e,f,g-Zeilen je Detailfall geben nur R an. Das Programm prüft die Summenregel und die 59 Altorte sowie alle Zielorte.

## N233 · Was sich wirklich als Fluss schreiben lässt

Für jede vergleichbare Paarung verteile Fᵢⱼ zu gleichen Teilen auf alle gesättigten Wege von i nach j. Jede durchlaufene direkte Verbindung erhält den entsprechenden Anteil. Die Beiträge heben sich an inneren Wegorten paarweise weg. Daher ist die Divergenz an jedem Ort genau R. Der Wegmittelwert ist eine kovariante Wahl, die Wirkung bestimmt diese Aufteilung im Allgemeinen nicht eindeutig. Sie wird erst mit Kenntnis der jeweiligen Endorte berechnet. Das ist eine nachträgliche Darstellung der Wirkung.

Am ersten e gehen je 1620,535829 über die beiden Arme ein, an f gehen 2298,210656, an p gehen 942,861002. Auf k → ℓ ergeben sich −6061,020765. Dieses Vorzeichenproblem lässt sich **durch keine Wahl nichtnegativer Flüsse mit derselben Divergenz** beseitigen. Für jedes Ordnungsideal I fehlen eingehende Verbindungen von aussen. Also muss bei durchweg nichtnegativen vorwärts gerichteten Werten gelten

    Σ_{i∈I} R_i = Σ_{i∈I,j∉I} Q_ij ≥ 0.

Im 100er ist der Bestand der 77 alten Orte ein Ideal mit Summe +19446,429944. Nimmt man alle h und k hinzu, bleibt es ein Ideal und die Summe beträgt −30708,958582. Mit umgekehrter Vorzeichenkonvention scheitert schon das erste Ideal. Die Intervallgrenzen liegen strikt über 19000 bzw. unter −30700. Das Argument gilt sogar für beliebige vorwärts gerichtete vergleichbare Paare. Eigene Vorräte, zusätzliche Quellen oder eine andere Divergenz sind dadurch nicht ausgeschlossen. An den Zielorten allein folgt kein solcher Ausschluss.

### Andere Bilanz mit gesetzten Eingängen

Auf dem fertigen Netz seien je e zwei anonyme Einheiten vorhanden, ohne weitere Quelle. Die beiden e eines Paares leiten a,b aus {0,1,2} über f,g nach h, den Rest an p. h leitet k und a+b−k über die zwei Wege nach q. Bei genau einem s, keinem Zwischenvorrat und festen Kanten folgen alle übrigen Werte. Je Paar gibt es Σ(a+b+1)=27 nichtnegative ganzzahlige Lösungen, also 19683 für drei Paare mit unterscheidbaren Wegen. **Strikte Positivität auf jeder vorhandenen Verbindung** lässt nur a=b=k=1. Das setzt die Existenz dieser Verbindungen voraus. Bei Teilbarkeit lassen schon beliebige 0<a,b<2 und 0<k<a+b kontinuierlich viele Lösungen zu.

Auch strikte Positivität erzwingt kein einzelnes s. Bei zwei s mit denselben Vorgängern kann jedes r je eine Einheit an beide senden und p je drei. Das erhält alle zwölf. Die beiden s haben je sechs statt zwölf. Dass alle Eingänge eine einzige gemeinsame Abnahme erfordern, wäre ein weiteres Postulat. Der Prüfer zählt die ganzzahligen Lösungen bei einem s. Der Zweierfall ist hier ein explizites Gegenbeispiel durch Angabe sämtlicher geänderter Kantenwerte.

## N234 · Bedingte Erzeugung aus Meldungen

Versuch einer gemeinsamen Regel mit folgender Zusatzstruktur. Es gibt einen präparierten Schnitt mit aktivierten e und zugehörigen g, zwei getrennten Beständen je Zweig und Kenntnis der eigenen Herkunft. Ein unteilbarer Übergang verbraucht die passenden Pakete und erzeugt einen Ort mit den liefernden Eltern. Postfächer, Phasen und einmaliger Verbrauch gehören zur Hilfsdynamik. Die Meldungen sind hier keine zusätzlichen X6-Orte.

1. Für die Seite erhält jedes e als Kontaktnetz eine vollständige lokale Gruppe. Alle senden die eigene geschlossene Nachbarschaft. Bei identischen Listen und vollständigen Zusagen bildet die Gruppe ein p, falls sie mindestens vier Elemente hat. Die Schwelle genügt zur Abschirmung älterer Arme. Die Vorgabe von disjunkten vollständigen Gruppen kodiert ihre Aufteilung. Das Programm verwendet direkt die daraus folgenden Listen. Netzwerkaufbau und reale Laufzeiten sind NOT_RUN.
2. Ein gegenseitiger Zuschlag zweier g aus dem [Paarverfahren](../prozess/Herleitung.md) ermöglicht h. Die beiden Pakete behalten verschiedene e-Herkünfte. Auf jedes einzelne Paket folgt ein k und auf dessen Weitergabe ein ℓ. Bei Rückkehr aller Pakete derselben Verzweigung wird q möglich. Ein gemeinsames Paket wird über r weitergereicht. Die Phasenfolge ist eine vorgegebene Grammatik. Die am h bekannte Menge bestimmt die Zahl der Durchläufe. Eine verspätete Meldung kann den Abschluss verzögern.
3. Jedes p meldet seine Menge von e auf der Seite, jedes r die zugehörige Menge auf dem Paarweg. Zwei Meldungen mit gemeinsamer Herkunft werden verbunden. Zusammenhängende Teile vereinigen ihre Bestände. Sobald in einem Teil beide Herkunftsmengen übereinstimmen, kann genau dieser Teil einen Abschluss s erzeugen. Alle zugehörigen p und r sind dessen direkte Eltern. Die Einheiten ruhen dort. Bei unzulässigem Gewicht bleibt es bei einem abgewiesenen Vorschlag ohne Übergabe.

Das ist eine Konstruktion für vollständige, widerspruchsfreie Pakete. Die beiden Familien sind je eine Partition derselben Zweige. Der Test erzeugt die Folgeorte aus gegebenen Paaren und Gruppen, führt doppelfreie Bestände und bilanziert jeden Übergang. Die Namen im Code dienen dem Nachweis der Herkunft. Die Reihenfolge der Namen entscheidet keinen Wettbewerb. Im 100er ergeben sich 3 h, 6 k, 6 ℓ, 1 p, 3 q, 3 r und 1 s. Die Rollen, Kontaktgraphen, Zeitvorschrift und Nachrichtenannahmen gehen über Variante II hinaus.

### Warum der Abschluss ohne Gesamtzähler eindeutig ist

Im bipartiten Graphen der p und r steht jedes e für eine Kante zwischen seinen beiden Meldungen. Gleichheit der beiden Herkunftsmengen einer nichtleeren Teilmenge bedeutet, dass keine Kante diese Teilmenge verlässt. Also sind die minimalen nichtleeren ausgeglichenen Mengen genau die Zusammenhangskomponenten. Innerhalb einer offenen Komponente können noch Meldungen fehlen. Eine bereits verbundene und ausgeglichene Menge kann unter der Partitionsannahme keine spätere Verbindung mehr erhalten.

Damit sind **bei festgelegten beiden Partitionen** die Elternlisten der s unabhängig von der Eintreffreihenfolge. Der Empfangstest vereinigt nur Gruppen, die die neue Meldung berührt. Er vergleicht alle Übergänge zwischen Empfangsmengen einschliesslich Wiederholungen, bei zwölf Meldungen 4096 Zustände und 49152 Übergänge je Beispiel. Die Mengenberechnung im Programm ist eine Referenz für diesen abstrakten Übergang. Unteilbare Vereinigung, die Adressierbarkeit über eine gemeinsame Herkunft und die Erkennung bereits verarbeiteter Nachrichten kosten Zustand. Eine vollständige asynchrone Implementierung mit Fehlern bleibt offen. Ein ganz fehlender isolierter Teil ist von den übrigen aus unsichtbar. Bei einer fehlenden Einzelmeldung bleibt deren Teil offen. Eine widersprechende dritte Meldung für dasselbe e verletzt die Voraussetzung. Aus lokalem Abschluss folgt kein Wissen darüber, ob das ganze Netz fertig ist.

## N232 und N236 · Zeit und Rückwirkung

Die Reihenfolge ist die Verarbeitung von Daten innerhalb der Hilfsregel. Eine physikalische Wartezeit pro Runde wurde nicht hergeleitet. Für X6 bleiben die Zeiten ab 13 wie in N228, h bei 1/4, k,ℓ bei v,w, q,r bei 1,7 und 1,8, s bei 5,5. Für ein p mit b Eltern gilt u(137/2+b u²)=T mit T=16vK(v)−16tH aus der Referenz. Das Polynom wächst strikt und die rationalen Klammern bei 3 und 5,5 haben verschiedene Vorzeichen. T ist vorbereitete Information. Insbesondere kennt ein p aus seinen e allein die später realisierten Paare nicht.

Ein um 0,01 verzögertes p erzeugt +4,662298 an jedem e. Ein zusätzlicher gemeinsamer Abstimmungsort genau zwischen einem g-Paar und dessen h lässt nur zwölf Zielnullen. Die angepassten Eingangsgewichte sind zulässig, die alten Daten blieben fest. [N238](../kontrolle/Herleitung.md) prüft den Einschub unabhängig. Es gibt somit keine Begründung, die Nachrichten einfach als kostenfreie neue X6-Orte zu interpretieren.

## N237 · Reichweite der neuen Endbedingung

Für eine Komponente mit n Zweigen und p-Grössen b gilt mit d=5,5, r=1,8 und q=1,7

    M_s = 137/2 + Σ_b (d−u_b)²
          + (n/2) [(d−r)² − 9(d−q)² + 32(d−w)² − 16(d−v)²].

Alle r und p sind direkt, die q haben einen Zwischenort, die ℓ zwei und die k drei. Ab h greift die Abschirmung. Jedes e hat mindestens die beiden Paarwege in der Komponente und erhält weiterhin genau einmal T. Die f und g behalten die Gleichungen aus N216. Damit sind die Zielnullen exakt. Die 59 verbleibenden alten Orte erhalten keinen Beitrag. Die ungerundete Intervallrechnung vergleicht zusätzlich für jeden getesteten Anschluss die Formel und die vollständige Ordnung.

Bei geraden n=4 bis 18 und b≥4 gibt es 46 ungeordnete Grössenlisten. Für jede prüfen wir eine volle Ordnung mit einem s und eine mit getrennten Abschlüssen bei aufeinanderfolgenden Paaren. Für alle anderen Paarungen bestimmt die Formel die Gewichtsentscheidung je Komponente. Jede Komponente ist selbst eine solche Liste gerader Summe. Bis 16 sind alle 30 Möglichkeiten zulässig. Bei 18 sind alle 16 zusammenhängenden Fälle unzulässig. Deshalb genügt dort genau eine Zerlegung in mindestens zwei Komponenten. Die Grenze betrifft diese Zeitvorschrift und diesen Bereich.

Zum Zählen aller Paarungen bei festen, unterscheidbaren Blöcken wähle die Komponente des ersten Blocks. Für jede echte Teilmenge der Blöcke mit diesem ersten Block multipliziere ihre Zahl zusammenhängender Paarungen mit der Verteilung der übrigen Blöcke. Der Rest von (n−1)!! ist zusammenhängend. Ungerade Teilgrössen haben keine abgeschlossenen Paarungen, die leere Menge eine. Dies ist eine disjunkte Rekursion, da die erste Komponente eindeutig ist. Die Wahrscheinlichkeiten setzen uniforme perfekte Paarungen unabhängig von den Seitenblöcken voraus.

Bei 4+4 liefern 9 von 105 Paarungen zwei s und 96 eines. Bei 6+6+6 liefern 3375 von 34459425 Paarungen drei Abschlüsse, 457650 zwei und 33998400 einen. Damit sind 683/51051 der Fälle zulässig. Sind nur Paarungen innerhalb der drei Sechsergruppen erlaubt, sind es alle. Das wäre ein anderes Kontaktnetz. Für 12 von 16 Grössenlisten bei 18 existiert mindestens eine zulässige Paarung. Bei 5+13, 7+11, 9+9 und 18 existiert keine. Die getrennten Abschlüsse teilen weiterhin den alten Stamm. Ein zusammenhängender Grenzwert oder eine physikalische Dynamik folgt daraus nicht.
