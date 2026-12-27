# N63 · Zweite Schranke aus der Ordnung und Konsequenz für späte Fenster

## Voraussetzung

Wie in N62 steht ein einzelner unverzweigter Strang über fünf synchronen Kindern mit Armhäufigkeiten 1,1,2,2,2,2. Die Eingangsorte bleiben präpariert. Gerechnet wird mit der Skalenzeit u und den Reaktionen aus N56, also ohne die Division durch d in N59. Die ersten drei Zeiten sind 64+d, 64+d(1+r), 64+d(1+r+s), wobei d = 144/35 und beide Faktoren zwischen 49/200 und 401/200 einschliesslich liegen. H = 19/3528. Alle Aussagen über die weitere Kette setzen die Freigabe der fünf Kinder und danach der jeweils ältesten offenen Uhr voraus.

## Direkte Intervallschranke

Jede neue Spalte addiert entgegengesetzte Reaktionsbeiträge. Vor der Erweiterung sind die neun Kinder frei. Sobald die betroffenen fünf Kinder wieder frei sind, muss die Reaktionssumme P der vier offenen Folgeorte daher gleich dem Negativen der gesamten Änderung an den ersten 25 Orten sein. Auf diese Orte wirken nur die ersten drei Spalten, die vierte erreicht noch die fünf Kinder. Ab der fünften Spalte ändern sich nur Reaktionen auf dem Strang. P bleibt unter jeder zulässigen Zweigwahl konstant.

Für jede der drei Spalten j berechnet das Programm die Koeffizienten c aus den Intervallgrössen der vollen Ordnung. Bei den Armbeiträgen zum negativen Reaktionszuwachs ohne Gewicht erhält man

    Bⱼ = −Σ_{i<25} cᵢⱼ (uⱼ−uᵢ)
    B₁ = 5d,   B₂ = 16(u₂−48),   B₃ = 16(u₃−56).

Die erste Identität nutzt die freie Geburt des ersten Folgeorts. Das Programm benutzt jeweils die unsimplifizierte Summe. Alle Bⱼ sind positiv. Die drei Gewichte sind

    wⱼ = [531 + H Σ_{i≺j} cᵢⱼ (uⱼ−uᵢ)²]/4096.

Innerhalb eines Rechtecks sind die Zeitdifferenzen für diese drei Spalten positiv und in r und s monoton nicht fallend. Die untere und obere Ecke liefern daher für jeden Summanden sichere Schranken unter Berücksichtigung des Vorzeichens. Für Bⱼ werden die gesamten affinen Ausdrücke an den beiden Ecken benutzt. Weil Bⱼ und wⱼ positiv sind, liefert das Produkt der jeweiligen unteren Schranken eine untere Schranke für jeden Beitrag Bⱼwⱼ zu P.

Durch simultane Halbierung beider Achsen bei unzureichender Schranke entstehen 13 Teilrechtecke, maximal vier Teilungsebenen. Die schlechteste rationale Schranke lautet

    P ≥ 597511349448407/8403500000000 > 71.

Das ist keine Behauptung über die Lage des Minimums. Zusätzlich prüft das Programm alle Paare aus den beiden Randwerten und dem N62-Raster direkt über die Änderung der Reaktionen an allen alten Orten. Die verwendete Ordnung ist die erste Geometrie aus N56. Die Schranke überträgt sich auf das identische Armprofil, da die Kopplungen zum Strang nur die Anzahlen der pro Arm ausgewählten Kinder und die vorgegebenen Zeiten verwenden. Das Resultat setzt keine bestimmte vierte Wurzel voraus. Es weist keine solche Wurzel nach. Bei mehreren gemeinsam ausgeglichenen Strängen mit verbleibendem Einzelbeitrag an den Kindern folgt diese Einzelstrangbilanz nicht.

## Keine asymptotische Angleichung

Für konstante Lücke a ≥ 0 sei W(a) = (531−19Ha²)/4096. Die Summe 19aW(a) hat ihr globales Maximum bei a² = 531/(57H). Das Quadrat des Maximums beträgt 2445447753/524288 < (683/10)². Damit scheidet nicht nur die exakte Gleichheit aus.

Betrachte sieben aufeinanderfolgende Lücken der reinen Kette, ab dem ersten Folgeort oder später. Alle vier am Ende offenen Orte haben bei ihrer Geburt jeweils vier Vorgänger auf der Kette. Die Reaktionen dieser Orte sind vollständig aus den betreffenden vier Spalten bestimmt, da sie vor ihrer Geburt keine Reaktion tragen. Die dafür erforderlichen Zeiten reichen bis sieben Lücken zurück. Daher ist P ein stetiges Polynom in diesen sieben Lücken. Bei sieben gleichen Lücken a ist P = 19aW(a).

Gäbe es unter den zulässigen Fenstern eine Folge mit grösster minus kleinster Lücke gegen null, so hätte sie entweder eine beschränkte Teilfolge oder die kleinste Lücke würde gegen unendlich gehen. Eine beschränkte Teilfolge hätte ihrerseits einen Grenzpunkt mit sieben gleichen Lücken a ≥ 0. Dort müsste durch Stetigkeit P ≥ 71 gelten, im Widerspruch zum Maximum. Im zweiten Fall gehen die vier letzten Lücken geteilt durch die kleinste Lücke gegen eins. Die quadratische Summe der letzten Spalte geteilt durch das Quadrat der kleinsten Lücke geht dann gegen 1−36+144−128 = −19. Das neue Gewicht wird negativ. Derselbe Widerspruch gilt, wenn statt der Differenz der Quotient aus grösster und kleinster Lücke gegen eins geht.

Es gibt also einen strikt positiven Abstand von der Gleichförmigkeit in beiden Kriterien, ohne hier eine optimale Konstante zu bestimmen. Auch eine unbegrenzt lange Folge könnte ihre Lücken nicht asymptotisch angleichen. Ob nichtgleichförmige Stränge dauerhaft existieren, bleibt durch dieses Argument offen.
