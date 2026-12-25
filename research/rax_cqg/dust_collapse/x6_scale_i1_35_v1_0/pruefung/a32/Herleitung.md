# I1.32 · Kann ein gemeinsames Variationsprinzip die Gewichte von 3 und 15 festlegen?

**Bedingtes Ergebnis.** Eine gemeinsame Obergrenze und ein zusätzliches Minimierungsprinzip genügen für die Aufteilung. Für alle acht geprüften Uhrbereiche folgt bei nichtnegativen Gewichten aus $w_3+w_{15}\le w_2$ das eindeutige Randminimum $(w_3,w_{15})=(w_2,0)$. Der gesamte Betrag wird dabei verbraucht. Die Herkunft der Obergrenze, die Wahl des Extremums und die rechtzeitige Verfügbarkeit der Zieluhren bleiben offen. Eine freie Stationarität der beiden Gewichte folgt daraus nicht.

## 1. Gleicher Test für alle Modellvarianten

Wir übernehmen die Vorzeichenkonvention der Wirkung $I$ aus I1.22 und I1.28. Die beiden Zielorte haben genau dieselben drei strikten Vorgänger mit Kopplungen $(16,-9,1)$. Im Gewichtsblock bei festgehaltenen Uhren und allen übrigen Feldern gilt

$$
D(t)=19+16(t-t_0)^2-9(t-t_1)^2+(t-t_2)^2,\qquad
g=\frac{D(t_3)}2,\quad h=\frac{D(t_{15})}2,\quad
I_{\rm Paar}=-gx-hy,
$$

wobei $x=w_3$ und $y=w_{15}$ sind. In den Paartermen zählt das Zielgewicht. Die späteren ausgehenden Paare von 3 und 15 enthalten daher weder $x$ noch $y$. Die zusätzlichen Uhrbindungen und Quellterme in I1.22 enthalten diese Gewichte ebenfalls nicht.

Wir ändern für die Untersuchung den Variationsbereich der zwei ursprünglich vorgegebenen Gewichte. Die neue Obergrenze $U=w_2=1/8$ verwendet die vorliegende Präparation unverändert. Die Idee, den Vorgängerwert als verfügbaren Vorrat an beide Ziele gemeinsam weiterzugeben, ist eine **zusätzliche Hypothese**. Auch die Auswahl der beiden Ziele als Gruppe setzt voraus, dass der Geltungsbereich des Vorrats bekannt ist.

Für $t>t_2>t_1>t_0$ gilt $D(t)>19$ und

$$
\frac12 D'(t)=16(t-t_0)-9(t-t_1)+(t-t_2)>0.
$$

Damit scheitert die freie Stationarität beider Gewichte bereits an $\partial_x I=-g<0$ und $\partial_y I=-h<0$. Ohne gemeinsame Grenze kann eine positive Erhöhung eines der beiden Gewichte $I$ weiter senken. Die Reihenfolge der Zieluhren entscheidet, welches Gewicht bei gemeinsamer Begrenzung bevorzugt wird. Es gibt keine für diese Rechnung angepasste Uhrschwelle.

## 2. Lösung der Ungleichungen

In allen geprüften Bereichen gilt $t_3>t_{15}$, also $g>h>0$. Für jeden zulässigen Punkt des Dreiecks $x,y\ge0$, $x+y\le U$ gilt die exakte Identität

$$
I_{\rm Paar}(x,y)-I_{\rm Paar}(U,0)=g(U-x-y)+(g-h)y.
$$

Beide Terme sind nichtnegativ. Nur $x=U,\ y=0$ setzt beide auf null. Bei umgekehrter Zeitreihenfolge gewinnt die andere Ecke. Bei gleichen Uhren ist jede Aufteilung mit ausgeschöpfter Summe optimal.

Die Lagrangefunktion für die Ungleichungen lautet

$$
\mathcal{L}=-gx-hy+\lambda(x+y-U)-\mu_3x-\mu_{15}y .
$$

Am Minimum sind die Multiplikatoren $\lambda=g$, $\mu_3=0$, $\mu_{15}=g-h$. Sie sind nichtnegativ und erfüllen Stationarität und Komplementarität. Insbesondere kompensiert die gemeinsame Obergrenze die von null verschiedene Ableitung am positiven Ort 3. Der zweite Multiplikator misst, wie viel die Verschiebung von einer Einheit des vorhandenen Gewichts zu 15 in der Wirkung kostet.

| Übernommene Uhren | Intervall für λ, nach aussen gerundet | Untergrenze für μ₁₅ |
|---|---|---:|
| N22 schwer | [69,27777777, 69,27777778] | 4,99986 |
| N22 leicht | [69,27891757, 69,27891758] | 5,13577 |
| N23 schwer, Nennpunkt und Rechteck | [69,27777777, 69,27777778] | 5,90201 |
| N23 leicht, Nennpunkt und Rechteck | [69,27891757, 69,27891758] | 5,82120 |
| N25 mit Hilfsenden | [69,27771610, 69,27771669] | 5,27725 |
| N26 mit Hilfsenden | [69,27771484, 69,27771543] | 5,27725 |

Die N23-Nennpunkte gehören zu den jeweiligen Rechtecken. Die acht Bereiche sind keine unabhängigen Stichproben. Die beiden N22-Fehlentscheidungen der lokalen Uhrregel aus I1.31 bleiben reproduzierbar. Hier wird eine andere, gemeinsame Entscheidungsregel geprüft. Sie nutzt die zwei Zieluhren der bereits gelösten Zustände.

## 3. Was bleibt bei Variation der übrigen Freiheitsgrade erhalten?

Bei festem $U$ sind Wert und alle partiellen Uhrantworten des minimierten Blocks $-Ug$ am bisherigen Punkt genau dieselben wie mit den vorbereiteten Gewichten $(U,0)$. Denn die Ungleichung $g>h$ ist strikt und bleibt in einer Umgebung bestehen. Die zugehörigen Multiplikatorenterme enthalten bei unabhängiger Variation keine Uhr. Der Prüfer vergleicht die fünf betroffenen Uhrableitungen symbolisch. Weitere Uhren treten im Block nicht auf. Das zeigt die Verträglichkeit der ersten Variation der bisher freien Grössen mit diesem eingeschränkten Randminimum. Es ist kein Minimum der gesamten Wirkung über sämtliche Felder nachgewiesen.

Die Aussage ändert sich, wenn $U$ das **mitvariierte** Gewicht $w_2$ ist. Zur bisherigen partiellen Antwort in dieser Richtung kommt dann

$$
\Delta\partial_{w_2}I=-g=-\lambda
$$

hinzu. Im bisherigen Modell ist $w_2$ fest. Die Zusatzantwort beschreibt den Preis einer hypothetischen dynamischen Kopplung an dieses Gewicht. $\lambda$ ist eine Ableitung der Wirkung und keine nachgewiesene Energiequelle.

**Beschränkung eines frühen Ausgleichs.** Vergleiche die zwei Zweige aus I1.20 mit derselben frühen Präparation $D,a$ und den jeweiligen festen Hilfsuhren. Ein glatter Zusatz, dessen Ableitung nach $w_2$ vor Kenntnis des Zweigs denselben Wert in beiden Fällen hat, kann die Zusatzantwort nicht in beiden Fällen aufheben. Denn

$$
g_{25}>69{,}27771610,\qquad g_{26}<69{,}27771543 .
$$

Für mindestens einen der beiden Fälle verbleibt ein absoluter Fehler grösser als $3{,}35\cdot10^{-7}$, die Hälfte des konservativ abgeschätzten Abstands. Derselbe Widerspruch gilt für den Versuch, ohne Obergrenze die freie Gleichung an 3 durch einen in beiden Zweigen identischen frühen Zusatzgradienten nach $w_3$ zu erfüllen. Ein später vom Zweig oder von anderen Feldern abhängiger Zusatz fällt nicht unter diesen Ausschluss. Seine eigene Variation wäre zu berücksichtigen.

## 4. Warum die Grenze nicht beliebig erweitert werden kann

**Positives Innengewicht.** Ort 4 hat in den N22- und N23-Boxen positives Gewicht und $|D_4|<10^{-6}$. Für N25/N26 gehört die Dichtegleichung $D_4=0$ zum freien System. Würden 3 und 4 unter einer gemeinsamen ungewichteten Summengrenze beide positiv und frei variabel bleiben, müsste derselbe Multiplikator $D_3/2$ und $D_4/2$ sein. Bereits der zulässige Transfer von 4 nach 3 senkt $I$ bei festgehaltenen Uhren. Das schliesst eine einzige solche Obergrenze für alle Gewichte als alleinige Nebenbedingung aus. Zusätzliche aktive Grenzen oder andere Gewichtsbeiträge wären ein anderes Problem.

**Leere Empfänger.** Für die N23-Erweiterungen aus I1.31 prüft der Code die vier Uhrenboxen mit je einem bis fünf leeren Empfängern. Ihre identischen Eingangsspalten liefern $11<D_E<13$. Ist ein Empfänger ausserhalb der gemeinsamen Grenze bei null einseitig variierbar, senkt eine kleine positive Besetzung $I$ wegen $-D_E/2<0$. Das widerspricht dort einem Minimum von $I$. Wird er hingegen in die Obergrenze der zwei Ziele aufgenommen, erhöht ein Transfer von 3 zu ihm die Wirkung pro Einheit um $g-D_E/2>62$. Dann bleibt er leer. Beides sind ausdrücklich abgeänderte Variationsverträge. Ein fest vorgegebenes Nullgewicht lässt gar keine solche Variation zu.

Die ältere einseitige Bedingung $D_E\ge0$ der Empfängertests entspricht in unserer Vorzeichenkonvention einer nichtpositiven Ableitung von $I$. Die Umkehr des Vorzeichens bewahrt freie Stationarität, vertauscht aber Minimum und Maximum. Bei der umgekehrten Wahl würde unter der Obergrenze $(0,0)$ gewinnen, bei erzwungener Gleichheit $(0,U)$. Die Wahl des Extremums ist also physikalisch begründungsbedürftig.

## 5. Kausale Verfügbarkeit

3 und 15 sind kausal unvergleichbar. Der erste gemeinsame Blick auf beide realisierten Uhren ist bei vorwärts gerichteter Übermittlung frühestens in der gemeinsamen Zukunft möglich. Die minimalen gemeinsamen Nachfolger der untersuchten Ordnungen sind bei N22 und N23 jeweils 7, bei N25 mit Hilfsenden 7 und 23 sowie bei N26 mit Hilfsenden 7, 23 und 24. Eine dortige Auswertung liefert keine rückwirkungsfreie lokale Entscheidung bei der früheren Geburt.

Ein einfacher Test zeigt den Unterschied zwischen lokaler und gemeinsamer Information. Halte $(t_0,t_1,t_2,t_3)=(0,1,2,4)$ fest und wähle $t_{15}=3,4,5$. Dann ist $g-h$ nacheinander 35, 0 und −43. Beim Ort 3 bleiben alle lokal zugelassenen Uhren gleich, während das gemeinsame Problem zwischen zwei verschiedenen eindeutigen Gewinnern und einem Gleichstand wechselt. Dies sind ordnungskompatible Eingaben des isolierten Blocks, keine zusätzlichen Lösungen des vollständigen Modells. Die Gegenprobe schliesst lokale Verfahren auf speziell eingeschränkten Lösungsfamilien nicht aus.

## 6. Nachrechnung und Geltungsbereich

Im entpackten Archiv prüft `python3 -IBS verify.py` die Referenzen und die neue Rechnung. `python3 -IBS a32/test.py` führt nur den neuen Teil aus. Die durchgehenden Schranken beruhen auf rationalen Intervalloperationen und Polynomidentitäten. Je 15 Punkte pro Dreieck kontrollieren die Ungleichung nochmals. Die Ausgangszertifikate für die Uhren werden als Vorresultate verwendet.

- [I1.31 und Quelldaten](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0) liegen im Archiv unter `ref/`. Die beiden JSON-Dateien in `ref/a31/quellen/` werden per SHA-256 geprüft.
- Die I1.20-Bänder stehen unter `ref/ref/ref/ref/ref/ref/lokal20/Feste_Uhren.md`. Die Variation in `ref/ref/ref/ref/bestand22/bestand.py` liefert den Anfangspunkt und die vollständigen Gleichungszeilen beider späteren Modelle.
- [Ältere Vorzeichen- und Sektorbedingungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/reports/CST-DUST-Stationaritaet.md) und [N23-Kopplungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1/modell.py) bestimmen den Vergleich mit den früheren Archiven.

**Entscheid.** Eine gemeinsame Obergrenze kann die beiden fest vorgegebenen Einzelgewichte in einem bedingten Variationsmodell ersetzen. Eine lokale Ursache der Aufteilung aus der ursprünglichen Wirkung ist damit weiterhin offen. Interne Modellprüfung. **P3 HOLD.**
