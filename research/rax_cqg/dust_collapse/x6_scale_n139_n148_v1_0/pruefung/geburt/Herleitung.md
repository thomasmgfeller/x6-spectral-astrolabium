# N144–N148 · Welche Zukunft wählt die Wirkung?

**Bei gleicher stationärer Wirkung können zwei oder vier maximale Orte übrig bleiben.** Beide Fortsetzungen fügen der gleichen Gabel zwei Orte hinzu. Die Zeiten und Gewichte an allen alten Orten bleiben identisch. Der Unterschied betrifft die kausalen Beziehungen. Die benötigten äusseren Haltekräfte dürfen dabei wechseln.

[Prüfplan](../Plan.md) · [Rechnung](test.py) · [Ausgabe](Lauf.txt)

Die konkrete Armlänge, das Variantenpaar, die halbe Rückgabe und das Volumenbeispiel sind explorative Spezialisierungen. Die Kontrolle umfasst drei getrennte Systeme. Der Zähler treibt die Gabel nicht an. Die Raumzeiten im letzten Abschnitt sind externe Vergleichsfälle.

## N144 · Was variiert?

Wir verwenden die [stationäre Einzelwirkung aus N80](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/12bf3be9298b03dac37da037129de857cba58e83/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md). Für z = 1062/137 und mᵢⱼ strikte Zwischenorte gilt

    S = Σⱼ [1024(wⱼ−1/8)² − wⱼ(19+zDⱼ)/2]
    Dⱼ = Σᵢ≺ⱼ c(mᵢⱼ)(tⱼ−tᵢ)²,   c = (1,−9,16,−8,0,…).

Variation bei fester Ordnung liefert wⱼ = z(137/2 + Dⱼ)/4096 an freien Gewichten. Zur Reaktion (∂S/∂t)/z tragen die beiden Enden i und j einer Beziehung +wⱼ c(mᵢⱼ)(tⱼ−tᵢ) und dessen negatives Gegenstück bei. Nur freie Zeiten verlangen Reaktion null. Es gibt hier keine Variation der Anzahl oder der Vorgängermengen. Schon ein ordnungsabhängiger Summand, der von allen Zeiten und Gewichten unabhängig ist, liesse die stationären Feldgleichungen unverändert. Ein Vergleich von Ordnungen über ihre Wirkung bräuchte daher die festgelegten absoluten Summanden und ein Auswahlgesetz. Selbst mit obigem festem S können Werte zusammenfallen.

## N146 · Zwei Fortsetzungen mit gleichem Wirkungszuwachs

Auf vier Stammorte mit Zeiten −5/4, 0, 1, 2 und festem Gewicht 1/8 folgen F bei 3 und zwei getrennte Ketten A und B mit je sieben Orten bei 4 bis 10. Frei sind die Zeiten an F, A₁ und B₁ sowie alle Gewichte ausser am Stamm. Die 19 angegebenen Orte lösen die Gleichungen. Der Test prüft jede freie Ableitung, die strikte Zeitordnung und 0 < w < 1. Die beiden Arme tragen je Ort 52569/561152. Gegenüber N80 halten wir zusätzliche Randuhren fest.

Eine neue Spitze (i,j) hat die direkten Eltern Aᵢ und Bⱼ. Alle weiteren Beziehungen entstehen aus Transitivität. Zwei solche Spitzen sind untereinander unvergleichbar, beide Uhren fest auf 11. Für jedes der folgenden Paare bleibt die alte freie Reaktion null, weil die äussersten vier beitragenden Orte je Arm nur festgehaltene Uhren besitzen.

| Elternränge der Spitzen | Welche alten Enden bleiben maximal? | Maxima insgesamt |
|---|---|---:|
| (7,5) und (5,7) | keine | 2 |
| (6,6) und (6,6) | A₇ und B₇ | 4 |

Bei Abstand x von der Spitze zum Elternort trägt der Arm

    x² − 9(x+1)² + 16(x+2)² − 8(x+3)² = −2x − 17

zu D bei. Ältere Orte fallen wegen mindestens vier Zwischenorten weg. Die Abstände summieren sich jeweils zu vier. Also gilt D = −42 an jeder Spitze und ΔS = 4128152287/153755648 für jedes Paar. Verschiedene Maximalzahlen schliessen einen Ordnungsisomorphismus aus.

Eine deterministische Auswahl genau eines der beiden alten Enden allein aus dieser symmetrischen Präparation scheitert am Armtausch. Die gewählte Einermenge müsste unter dem Tausch fest bleiben. Dagegen bleiben beide Varianten als ungeordnete Paare unter dem Tausch erhalten. In der zweiten Variante sind zwei verschiedene Ereignisse mit gleichem Vorleben zugelassen. Wer solche Paare verbietet, ergänzt eine weitere Bedingung. Die Konstruktionen verwenden nur Ränge und die ungeordnete Menge der Arme, daher vertragen sie beliebige Umbenennung. Keine Aussage über globale Minima, dynamische Erreichbarkeit oder gleiche Randkräfte. Die Reaktionsvektoren unterscheiden sich nachweislich.

## N145 und N147 · Wie viele Marken ermöglicht die Energie?

Wir übernehmen ausschliesslich den abgegebenen Arbeitsstrom aus [N137](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/12bf3be9298b03dac37da037129de857cba58e83/research/rax_cqg/dust_collapse/x6_scale_n129_n138_v1_0/pruefung/bilanz/test.py). Dabei gilt die alte Entnahme. Für den exakten gleichsinnigen Impuls p = 1/16384 rekonstruiert der Test den Zeitfehler b mit b vor null gleich null, b ab Index sieben gleich null und der symmetrischen Koeffizientenreihe d aus dem Programm. Bis Index sechs gilt Σₖ dₖ bⱼ₋ₖ = 128 p [j=0]. Ab sieben ist der Befehl uⱼ = Σₖ₌₁…₈ dₖ bⱼ₋ₖ /128. Je Arm entstehen acht Zahlungen uⱼ² in Einheiten E₀. Zusammen ergeben sie rund 0,02863416 E₀.

Ein lokaler Empfänger sammelt Zahlungen und nach drei Kontakten eintreffende Rückgaben. Aus seinem Guthaben G entstehen m = floor(G/q) Marken. Er behält den Rest G−mq, bindet (1−r)mq und schickt rmq in die eigene Rückleitung. Die Leitung startet leer. An jedem Kontakt gilt exakt

    bisherige Zahlungen = Rest + Energie unterwegs + (1−r)q × bisherige Markenzahl.

| Rückgabe r | q = E₀/256 | q = E₀/128 |
|---|---:|---:|
| 0 | 6 | 2 |
| 1/2 | 12 | 4 |

Die Werte umfassen beide Empfänger nach 32 Kontakten. Die Leitungen sind dann leer und die verbleibenden Guthaben kleiner als q. Bei r < 1 begrenzt die obige Bilanz die Markenzahl auch für beliebig viele Kontakte bei endlicher Zufuhr. Die Rückführung verändert die künftige Rate des Zählers, wobei jede Marke weniger Energie bindet. Schwelle, Anteil und Verzögerung sind Zusatzdaten. Eine mechanische Rückwirkung auf die Stationen, die Kosten der Verarbeitung und eine Vorschrift für neue Vorgänger fehlen. Die Herleitung eines physischen Energiequants bleibt offen. Ein selbstkonsistentes Raumzeitwachstum wurde daher ausgesetzt.

## N148 · Welche Rolle spielt die Dichte?

In einer Koordinatenzelle vom Volumen eins betrachten wir 0 ≤ η ≤ 1 und drei gesetzte Metriken ds² = a²(−dη² + dx² + dy² + dz²) mit

    a(η) = 1 + s(η−1/2),   s ∈ {−1,0,1},   n(η) = a(η)⁻⁴.

Positive Faktoren lassen die kausalen Beziehungen derselben Punkte unverändert. Die Ereignisdichte n pro physischem Vierervolumen ergibt die Koordinatenintensität n a⁴ = 1. Derselbe Punktprozess in Koordinaten kann also dieselben Zählungen und dieselbe Ordnung liefern. Eine mitbewegte Uhr misst über das ganze Intervall ∫ a dη = 1 in allen drei Fällen. Die Zwischenanzeigen können sich unterscheiden. Das räumliche Volumen ist a³. Das Verhältnis von End- zu Anfangsvolumen beträgt 1/27, 1 bzw. 27. Diese Aussagen folgen algebraisch. Das Programm kontrolliert zusätzlich 33 rationale Stützstellen je Fall.

Der Vergleich erlaubt eine freie physische Dichte und setzt keine Staubgleichungen durch. Ein unabhängiges Dichtegesetz oder zusätzliche Uhrdaten könnten die Fälle unterscheiden. Aus den getesteten Zählungen, der Ordnung und der gesamten Eigenzeit folgt allein keine eindeutige Volumenentwicklung. Die physische Expansionsrechnung aus einer erzeugten X6-Geometrie bleibt NOT_RUN.
