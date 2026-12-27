# N79 · Wann zwingt die klassische Lichtreichweite die Gabel aus dem Gleichgewicht?

**Entscheidung nach N78.** Wir ersetzen die frei gewählten Expansionsgesetze durch zwei klassische Staublösungen aus N15 und N69. Ziel ist ein notwendiger Verträglichkeitstest an der vorgegebenen Gabel. Ein Kontinuumsgrenzwert wird damit nicht gebildet.

## Endliche Prüfung ohne Annahme einer Symmetrie

Stamm und Takt wie N76 für k = 2, zwei Arme mit je vier Orten zu den Zeiten 4,5,6,7, jeweils streng geordnet. Wir lassen als Kandidaten alle gerichteten Quervergleiche zwischen verschiedenen Schichten zu. Das sind zweimal sechs mögliche zusätzliche Vergleiche. Ihre Abwesenheit ist ebenfalls Teil der Ordnung. Es gibt keine weiteren Ereignisse in den Intervallen. Die Gewichte berechnen wir für jede transitive Maske neu. Die linke Last ist frei, die gemeinsame Uhr F bei 3 muss wieder Reaktion null tragen.

Von 4096 Masken sind 3900 nicht transitiv. Bei 159 der 196 Ordnungen verletzt wenigstens ein Gewicht die Bedingung 0 < w < 1. Von den verbleibenden 37 lassen 36 eine Restreaktion an F. Genau die leere Maske besteht. Die Prüfung ist vollständig, weil die festen Zeiten alle weiteren Vergleichsrichtungen ausschliessen. Ein späterer Ort auf einem dieser beiden Arme hat bereits vier Zwischenorte über F. Er kann dessen Reaktion nicht mehr ändern. Neue Arme, zusätzliche Ereignisse oder andere Uhren sind davon nicht erfasst.

## Klassische Referenz und Skalenwahl

Wir verwenden zwei homogene expandierende Staubräume mit Λ = 0, Ω = 1 oder 64/125, b(0) = 1, b′(0) = 1, b′² = Ω/b + 1−Ω. Der Strich bezeichnet die Ableitung nach x = H₀(T−T₀). Das ist die mit der klassischen Materiedichte gekoppelte Referenz. Insbesondere b″(0) = −Ω/2. Diese Beziehung ist von aussen vorgegeben. Wir ändern Ω im Hintergrund und lassen den X6-Stamm gleich. Die X6-Wirkung hat hier keine Zuordnung eines Staubstroms zu Ω.

Wir setzen explorativ x = (t−3)/8 für die Modellzeit t. Die Einheit aus N77 wird nicht übernommen. Der früheste Stammort liegt bei −17/32. Beide Räume reichen weit genug zurück, da das Alter in diesen Einheiten mindestens ∫₀¹ √b db = 2/3 ist. Der Stamm liegt am mitbewegten Ursprung. Ab Schicht eins habe jeder Arm einen eigenen festen mitbewegten Ort. Entfernungen sind geodätische Abstände der auf b = 1 normierten Raumgeometrie in c/H₀. Die Ordnung soll genau die kausalen Vergleiche enthalten, einschliesslich Lichtgrenze.

Sei χⱼ = ∫₀^(j/8) dx/b. Damit F beide ersten Orte erreicht, muss der Abstand der Arme voneinander nach der Dreiecksungleichung höchstens 2χ₁ sein. In beiden Fällen gilt χ₄ > 3χ₁. Also erreicht der erste Ort jedes Armes spätestens den vierten des anderen. Das widerspricht genau der einzigen zulässigen Maske. Die Wahl der beiden Positionen ist dafür beliebig.

## Kontrolle der Integrale

Mit konformer Zeit χ gilt dx/dχ = b und d²b/dχ² = Ω/2 + (1−Ω)b. Zweimaliges Ableiten bzw. Entwickeln und Integrieren ergibt für κ = 1−Ω

    x(χ) = χ + Σᵢ₌₀…∞ κⁱ [χ^(2i+2)/(2i+2)! + (1−Ω/2)χ^(2i+3)/(2i+3)!].

Ab Grad 14 ist der Rest für 0 ≤ χ ≤ 1 höchstens (15/14)χ¹⁴/14!, da die normierten Koeffizienten höchstens eins sind und die Fakultätsschritte mindestens 15 betragen. Der Prüfer klammert jede Inverse streng zwischen zwei rationale Zahlen mit Abstand 10⁻⁷. Schon 0,4078285 > 3 · 0,1179118 genügt für beide Fälle.

Eine nach Erkundung gewählte Illustration stellt die Arme entgegengesetzt im Radius 0,101 auf einer Raumgeodäte auf. Die Reichweite χ₃−χ₁ liegt für Ω = 1 über 0,202 und für Ω = 64/125 darunter. Bis zur zweiten Schicht stimmen die Ordnungen überein. An Schicht drei ergibt sich im ersten Fall für beide neuen Orte D = 1−36+4−72 = −103 und w = −36639/561152. Der zweite Fall hat dort noch D = −19, w = 52569/561152. Auch er kann F bis Schicht vier nicht ausgleichen. Die Trennung an Schicht drei ist keine Vorhersage für die Materiedichte.

**Reichweite.** Das Gegenbeispiel betrifft die feste Uhrskalierung, unveränderte N68-Zeiten, zwei feste mitbewegte Orte und eine vollständige Wiedergabe der Kausalrelation. Es betrifft weder bewegliche Detektoren noch ein verfeinertes Kausalset mit weiteren Zwischenorten. Der isolierte Kollapsball mit Aussenraum ist eine andere Referenz. Eine Rückwirkung gemessener Materie auf eine selbst erzeugte Geometrie oder ein allgemeiner Widerspruch zur Relativitätstheorie folgt daraus nicht.

## Verstärkung nach der Gegenrechnung · Der freie Zeitmassstab genügt nicht

Die [getrennte Variation](../kontrolle79/Herleitung.md) liefert dieselben Anzahlen und schliesst alle kosmischen Schrittweiten 0 < h ≤ 1/6 für 0 ≤ Ω ≤ 1 aus. Nun lassen wir h frei und verlangen, dass auch die vier linken Uhren mit derselben affinen Zuordnung x = h(t−3) in den expandierenden Staubraum passen. Hier bezeichnet h die Eichung, unabhängig vom gleichnamigen Randparameter in N76.

**Satz für den gesamten zulässigen Bereich.** Unter diesen Annahmen gibt es für kein 0 ≤ Ω ≤ 1 eine solche Einbettung mit ausgeglichener Gabel. Ω = 0 ist der leere Grenzfall.

* Auf dem Ast b > 0 bis zur Gegenwart ist b′ ≥ 1. Das Alter seit b = 0 ist daher höchstens 1. Die linke Uhr bei −5/4 liegt um 17h/4 zurück. Folglich h ≤ 4/17 < 1/4.
* Für 0 ≤ s ≤ h gilt 1 ≤ b(s) ≤ 1+s und b′ ≥ 1/√b ≥ 2/√5 > 4/5. Daher gilt b(s) ≥ 1+4s/5 und 1/b(s) ≤ 1−2s/3. Die letzte Ungleichung folgt durch Multiplikation, da 2s(1−4s)/15 ≥ 0. Beide Armorte haben vom Ursprung aus Abstand höchstens χ(h) ≤ h−h²/3.
* Auf [h,4h] gilt weiter b(s) ≤ 1+s. Die Tangente an 1/(1+s) bei 5h/2 ergibt durch Integration χ(4h)−χ(h) > 3h/(1+5h/2). Dies ist grösser als 2h(1−h/3), denn 3−13h+5h² ist auf [0,1/4] fallend und am rechten Ende noch 1/16.

Also erzwingt schon die Reichweite vom ersten bis zum vierten Armort einen Quervergleich. Der endliche Test lässt keinen zu. Die Zeitbindung des frühesten Stammorts ist wesentlich. Bei einer eigenen Eichung nur für die Arme entfällt das Altersargument. Das Ergebnis zeigt eine Unverträglichkeit genau dieser vorgeschriebenen Gabel mit dieser klassischen Familie, keine Auswahl eines kosmologischen Parameters. Die freie Normierung H₀ fällt aus dem Argument heraus.
