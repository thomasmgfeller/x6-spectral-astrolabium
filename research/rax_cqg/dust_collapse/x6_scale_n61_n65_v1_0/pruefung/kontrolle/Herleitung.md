# Interne Gegenprüfung · Wie kommt der Strang ins gleichmässige Raster?

## Unabhängiger Rechenweg

Grundlage sind N44 (quadratische Gewichtswirkung), N53, N56 und N59. Wir verwenden die Skalenzeit u von N56 und p = (∂I/∂u)/H mit H = 19/3528, ohne die zusätzliche Division durch den Startabstand aus N59. In der Kettenrechnung stehen die Zeiten in Einheiten s, die Reaktionen in Einheiten s und der Vorfaktor ist z = Hs². Beim Armversuch bleiben die Zeiten unskaliert.

Das Programm erzeugt die strikten Vergangenheiten aus den direkten Vorgängern, zählt die Zwischenorte für jedes vergleichbare Paar und berechnet daraus die Koeffizienten 1, −9, 16, −8, danach null. Es berechnet alle Reaktionen aus Paarbeiträgen. Ein Paar i < j liefert dem früheren Ort c wⱼ(uⱼ−uᵢ) und dem späteren das Negative. Nach jeder Spalte kontrolliert es die Summe null und H Σ uᵢpᵢ = Σ wⱼ(19−Fⱼ), mit Fⱼ = 19 + H Σ c(uⱼ−uᵢ)². Bei variierten Gewichten gilt 4096wⱼ = 512 + Fⱼ. Das ist eine Bilanz der Wirkungsableitungen.

## Die beiden offenen Ränder

Bei gleichem Abstand s > 0 beginnen die Zähler 4096w mit 531, 531+z, 531−35z, 531+109z, danach stets 531−19z. Die vierte Summe stammt aus 1−36+144, die fünfte erhält zusätzlich −128. Werden alle Gewichte variiert, ist 0 < z < 531/35 notwendig und hinreichend für die Gewichtsschranken einer solchen Kette ab fünf Orten. Bei vier festen Eingangsgewichten 1/8 reicht 0 < z < 531/19. Die ersten vier Uhren bleiben präpariert, ihre Reaktionen werden mitgeführt.

Mit W = (531−19z)/4096 ist die Geburtsreaktion ab der fünften Uhr sW. Die nächsten vier Spalten addieren nacheinander 1, −18, 48, −32 in denselben Einheiten. Daher hat jede Kette ab acht Orten rechts die Reaktionen (32, −16, 2, 1)sW, dazwischen null und links die konstante Summe −19sW. Das bestätigt die bereits in N44 beschriebene Familie samt ihrer endlichen Präparation.

Die nächste Lücke λs hat Gewicht (531−17z−2zλ)/4096. Die älteste Reaktion verschwindet genau bei λ = 1 oder λ = (531−25z)/(2z). Die zweite Lösung hat Gewicht 8z/4096 und ist im Bereich zulässiger W nur für z < 531/25 streng geordnet. Bei z = 531/27 fallen die Lösungen zusammen. Die doppelte Nullstelle ist kein regulärer Zweig. Das Programm prüft auch formal die ungeordnete Fortsetzung und markiert λ ≤ 0 als unzulässig.

## Ausschluss des direkten Eintritts für mindestens zwei Kinder

**Satz.** Ein einzelner Strang über m ≥ 2 unmittelbaren Kindern kann beim vierten Folgeort den obigen homogenen Rand aus Zeiten und Reaktionen nicht erreichen, wenn seine erste Uhr bei Geburt frei war. Vorausgesetzt sind die reine Strangform aus N53 ohne weitere Anschlüsse an die Folgeorte, alle Kinderzeiten streng vor der ersten Uhr sowie die Gewichtsgleichungen und 0 < w < 1. Die Kinder dürfen unterschiedliche Zeiten haben. Andere Stränge dürfen dieselben Kinder benutzen.

**Beweis.** Nummeriere die Folgeorte ab 1. Ein direkter Eintritt verlangt uⱼ = u₁ + (j−1)s für j = 1 bis 4. Im vierten Beitrag haben alle Kinder den Koeffizienten −8. Alle früheren Vorfahren der Kinder sind ausser Reichweite. Die drei vorangehenden Folgeorte liefern für das erste und zweite Moment 31s und 109s². Mit Dᵢ = u₄−tᵢ > 3s für die Kinder folgt

    sW = p₄ = (8 Σ Dᵢ − 31s) w₄ > (24m−31)sw₄ ≥ 17sw₄,
    0 < 4096w₄ = 531 + 109z − 8H Σ Dᵢ² < 531 − (72m−109)z ≤ 531 − 35z.

Also w₄ < W/17 und W > 531·16/(35·4096). Da p₁ bei Geburt null war, gilt nun

    32sW = p₁ = s(w₂ − 18w₃ + 48w₄).

Dies erzwingt w₂ > (32−48/17)W > 1. Widerspruch. Der Beweis braucht keine Nullbedingung an den Kindern und keine Annahme zum weiteren Zweig. Er schliesst weder späteren Eintritt noch andere dauerhafte Lösungen aus.

Zur konkreten Kontrolle verwendet das Programm die erste Geometrie aus N56 mit der Fünfergruppe 25, 26, 28, 29, 31 (Zählung ab 0). Bei d = 144/35, tᵢ = 64 und u₁ = 64+d sind p₄ = (89s+40d)w₄ und 4096w₄ = 531−H(251s²+240ds+40d²). Sieben rationale Abstände kontrollieren diese Formeln an vollständigen Ordnungen. Die erste und letzte Abweichung im Protokoll sind p₁−32sW und p₄−sW. Fälle mit verletzten Gewichtsschranken dienen als Gegenproben.

## Weshalb die Rückwärtsrechnung keine globale Folgerung erlaubt

N42 betrachtete eine andere Gewichtsgleichung. Hier sei nur der ausgehende reduzierte Zustand (u,p) bekannt, mit vier äquidistanten Zeiten und homogenem p. Ist rs der Abstand vom ausgeschiedenen ältesten zum neuesten Ort, so verlangt dessen Geburtsreaktion

    (8r−31)(531+109z−8zr²) − 4096W = 8(r−4)[531+105z−z(8r²+r)] = 0.

Für z = 531/100 passen r = 4 und r = 5. Die neuen Gewichte sind W und W/9. Die Eingangsreaktionen erhält man durch Subtraktion der letzten Spalte vom Vektor (0,32,−16,2,1)sW. Beide reduzierten Vorgänger erfüllen den geordneten Vorwärtsschritt mit zulässigem neuem Gewicht. Die Rechnung lässt Eingangsreaktionen frei und behauptet keine Erreichbarkeit beider Zustände aus einer festen Präparation. Bei bekanntem neuem Gewicht sind die beiden Fälle unterscheidbar. Aus dem reduzierten Zustand allein folgt keine eindeutige Vorgeschichte.
