# N168 · Gegenrechnung über die Teilmengen der Gabel

[Programm](test.py) · [Lauf](Lauf.txt) · [Matrizen N154](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/pruefung/auswahl/Lauf.txt) · [Vergleichsregel N89](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/pruefung/wachstum/Herleitung.md)

Die Prüfaufgabe und die erwartete Richtung des Rangwechsels waren bekannt. Die interne Gegenrechnung entstand ohne Einsicht in den Prüfcode des Wachstumsteils. Sie beginnt bei den festen 23 Orten. Eine Teilmenge von k der aktuell n vorhandenen Orte habe Gewicht tₖ, unabhängig von deren Namen. Ihre Vergangenheit einschliesslich der gewählten Orte wird Vergangenheit des nächsten Ereignisses. Die Gewichte sind nichtnegativ mit positiver Normierung bei jedem Schritt.

## Zählung ohne geschlossene Formel für die Übergänge

Verarbeite jeden der 23 Orte u einzeln. Der Zustand (D,k) speichert die bisher erreichte Vergangenheit und die Zahl der gewählten Orte. Übertrage seine Häufigkeit sowohl auf (D,k) als auch auf (D vereinigt mit der inklusiven Vergangenheit von u, k+1). Identische Zustände werden addiert. Nach dem letzten Ort ergeben sich 105 verschiedene D für insgesamt 8 388 608 Teilmengen. Die Summen für jedes k müssen den Binomialkoeffizienten entsprechen. Umgekehrte Reihenfolge ergibt dieselbe Tabelle.

Für eine neue Spitze mit vorgeschriebenen Eltern kann keine frühere Spitze ausgewählt sein, da alle neuen Spitzen unvergleichbar bleiben müssen. Somit gilt die obige Zählung für die **Zähler** aller 18 Schritte. Der Nenner enthält dagegen bei n alten Orten sämtliche Teilmengen von n Orten. Er ist je Schritt allen drei Endklassen gemeinsam und fällt aus den Verhältnissen heraus.

Für jedes D bezeichne p(D) den vollständigen Vektor der Anzahlen getrennt nach k. Der entsprechende Faktor ist das Skalarprodukt dieses Vektors mit t. Für jedes Elternpaar mit m gleichen Spitzen und h bisher angeordneten Spitzen entstehen durch Einfügen ihrer Plätze genau C(h+m,m) Möglichkeiten. Dieses Verfahren berücksichtigt alle Elternfolgen und fügt keine zweite Symmetriegewichtung hinzu.

## Befund

Die vollständigen Multimengen der Vektoren p(D) von I und II sind gleich. Die Zahl der Elternfolgen hat das Verhältnis 720 zu 1. Damit gilt derselbe Quotient für die beiden Ereignisse bei beliebigen Gewichten dieser Klasse, sofern deren Wahrscheinlichkeiten positiv sind. Bei verschwindendem Faktor verschwinden beide Wahrscheinlichkeiten. Diese Aussage ist auf die festgelegte Familie von Auswahlregeln beschränkt.

Bei tₖ = 1 für alle k ergeben sich I : II : III = 2160 : 3 : 160. Eine Änderung nur von t₂₁ erreicht ausschliesslich die Faktoren mit Vergangenheit der Grösse 21. Diese enthalten 2¹⁹ Teilmengen, darunter genau eine vollständige. Jeder solche Faktor wächst relativ um den Multiplikator 1 + (t₂₁−1)/2¹⁹. III besitzt einen solchen Faktor mehr als I oder II. Die Gleichheit I = III liegt deshalb bei t₂₁ = 6 553 601. Der gesetzte Wert 1 + 14 · 2¹⁹ = 7 340 033 liefert 720 : 1 : 800.

Für die transitive Perkolation mit konstantem p zählt das Programm pro Folge 36 zwingend gewählte Eltern und 225 zwingend ausgelassene Orte über alle Geburten hinweg. Alle übrigen Wahlen sind frei. Die Wahrscheinlichkeit, von der festen Gabel aus nach 18 Geburten in einer der drei Klassen zu landen, beträgt daher

    (100037089152000 + 138940401600 + 7410154752000) p³⁶ (1−p)²²⁵.

Die Ableitung im Inneren hat das Vorzeichen von 36−261p. An beiden Endpunkten verschwindet die Wahrscheinlichkeit. Das Maximum liegt bei 4/29 und strikt zwischen 3,6019 und 3,6020 mal 10⁻³². Diese Schranke betrifft nur diesen Start, dieses Fenster und diese Perkolationsfamilie. Sie misst weder die Wahrscheinlichkeit der vorgegebenen Uhrwerte noch die Häufigkeit anderer Gabeln.
