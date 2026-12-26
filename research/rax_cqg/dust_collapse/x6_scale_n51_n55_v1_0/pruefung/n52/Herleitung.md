# N52 · Wann hilft gemeinsames Neulösen?

## Welcher Rand bleibt fest?

N51 führt Reaktionen als offene Grössen. Hier sollen nun die neun Kinder ohne äussere Uhrenlast aus diesem Rand entlassen werden. Die Wurzel bei null und sechs Viererarme bilden 25 Randorte mit vorgegebenen Uhren und Gewichten 1/8. Ihre Reaktionen werden ausgewiesen, sie sind keine 25 weiteren freien Gleichungen. Die gemeinsame Variation umfasst die neun Kinder und den neuen Ort z. Es gilt die Wirkung von N46 mit h² = 19/3528 und der quadratischen Gewichtskorrektur auch an z. Der rein geometrische Anteil ist bei fester Ordnung feldunabhängig.

Für jeden Ort j lauten die beiden Gradienten in Skalenzeit u = t/h

    J_j/h = −w_j Σ_i c_ij (u_j−u_i) + Σ_l w_l c_jl (u_l−u_j),
    H_j   = −F_j/2 + 2048 (w_j−1/8) · 1_{j frei},
    F_j   = 19 + h² Σ_i c_ij (u_j−u_i)².

Die Summen laufen über Vorgänger i und Nachfolger l. Für 0,1,2,3,mehr Zwischenorte gilt c = 1,−9,16,−8,0. An freien Orten ist J = H = 0 verlangt. Die Gegenkräfte am Rand sind die negativen Randgradienten. Für alle Uhren zusammen gilt ΣJ = 0 durch paarweise Aufhebung. Dies ist eine Verschiebungsbilanz, kein physikalischer Energienachweis.

## Gemeinsame Lösung bei der Präparation aus N50 ausgeschlossen

Mit C = (−8,16,−9,1) und T = (17,32,48,56) gilt je Arm ΣC = ΣCT = 0 und ΣCT² = −3528. Der Beitrag ΣC(x−T) verschwindet für **jede** Kinderzeit x. Das Gewicht ist immer w₀ = 493/4096. Ein Kind hat zwei Arme, die gemeinsame Wurzel koppelt nicht direkt. Ohne z erfüllen beliebige neun Zeiten über 56 die freien Gleichungen, die Reaktionen der Arme hängen von diesen Zeiten ab.

Mit z fordert jedes gewählte Kind e bei x_e die Bedingung w_z(v−x_e) = 0 mit v = u_z. Kein positives Gewicht und keine strikt spätere Uhr erfüllen sie. Deshalb scheitern alle 4 599 Fälle auch bei gemeinsamer Neulösung von zehn Uhren und zehn Gewichten, unabhängig von etwaigen weiteren Anforderungen an die Armreaktionen. Der Gleichheitsfall im Prismadreieck bei 64 erfüllt formal auch die neuen Gleichungen mit w_z = 75625/602112, verletzt aber die Zeitordnung.

## Welche Auswahl überlebt bewegliche Arme?

Lasse zuerst die Armzeiten beliebig variieren und schreibe Q_a = −Σ_i C_i T_ai. Für jedes Armpaar e = ab gilt

    w_e (Q_a+Q_b) = 1_{e gewählt} w_z (v−x_e).

Daher muss Q_a+Q_b bei Auswahl strikt positiv sein und sonst null. Das ist unabhängig von der Wahl der positiven Gewichte. Es verhindert unter anderem die Auswahl nur eines Teils einer Gruppe paralleler Kanten.

Der Test verwendet je Arm zwei Knoten ±a. Die Bedingung Q_a+Q_b > 0 ergibt Pfeile −a → +b sowie −b → +a mit Mindestzuwachs 1. Die Normierung ist dank endlicher Anzahl und homogener strikter Ungleichungen möglich. Bei Gleichheit kommen Pfeile beider Richtungen mit Zuwachs 0 hinzu. Ein Kreis mit positivem Zuwachs schliesst eine Lösung aus. Fehlt ein solcher Kreis, genügen maximale Weglängen t von beliebigen Startorten, weil Schleifen ohne Gewinn entfernt werden können. Nach spätestens elf Kanten reichen einfache Wege. Eine Verbesserung in Runde zwölf beweist daher Unlösbarkeit. Die Differenzen Q_a = t(+a)−t(−a) erfüllen alle ursprünglichen Vorzeichenbedingungen durch Addition der beiden spiegelbildlichen Ungleichungen. Der Test prüft sie nochmals direkt.

603 der 4 599 Auswahlen erfüllen dieses Teilsystem. Falls jeder beteiligte Arm drei gewählte Kinder besitzt, ist in der z-Gleichung nur noch die jeweilige Spitze s_a mit Koeffizient −8 neben den Kindern mit +1 beteiligt. Wegen x_e > s_a,s_b gilt

    Σ_e (v−x_e) < (3/2) Σ_a (v−s_a) < 8 Σ_a (v−s_a).

Damit entfallen weitere 19. Es bleiben 584 Kandidaten, darunter 76 von 756 Dreierauswahlen. Die Zahlen bezeichnen Masken auf den neun Vertretern, keine Wahrscheinlichkeiten oder vollständigen Lösungszahlen. Klasse 1 scheitert vollständig. Die Verteilung steht in Lauf.txt.

## Nachtrag · Beliebig kleine Änderung zweier Armspitzen genügt als Randänderung

Im letzten Graphen der Datei Arme.txt hat K₃,₃ die Seiten {0,4,5} und {1,2,3}. Wähle alle sechs Kinder, die Arm 0 oder 4 berühren. Ändere nur die beiden zugehörigen Spitzen auf s = 56−ε mit 0 < ε ≤ 1. So haben die sechs gewählten Kanten Q_a+Q_b = ε und die übrigen null. Die drei nicht gewählten Kinder bleiben bei 64 oder beliebig über 56. Setze x für die gemeinsame gewählte Kinderzeit und δ = v−x. Die z-Uhr fordert

    6δ − 16(v−s) + 48(v−56) − 24(v−48) = 0,
    v = 80+2ε−3δ/4,    x = v−δ.

Die beiden geänderten Spitzen haben je drei gewählte Kinder, die drei gegenüberliegenden Arme je zwei. Aus den Gewichtsgleichungen folgen

    w_c = w₀ + h² ε (2x−112+ε)/4096,
    w_z = 1/8 + [19 + h² (6δ²−16(v−s)²+48(v−56)²−24(v−48)²)]/4096.

Alle übrigen Kinder behalten w₀. Es bleibt R = δ w_z − ε w_c = 0. Auf 0 ≤ δ ≤ 2ε liegen v in [80,82] und x in [78,82]. Mit v−s ≤ 27, v−48 ≤ 34 und v−56 ≤ 26 folgen 0,07 < w_z < 0,18 und 0 < w_c < 0,13. Deshalb ist R bei null negativ und bei 2ε strikt positiv. Stetigkeit liefert eine strikt geordnete Lösung. Schon die drei ungewählten Kinderzeiten ergeben bei freien Randreaktionen eine kontinuierliche Mehrdeutigkeit.

Zur Kontrolle rekonstruiert full in test.py alle 35 Vergangenheiten, zählt die Zwischenorte und berechnet die beiden Gradienten direkt. Nach Einsetzen der Formeln sind sie Polynome vom Grad höchstens drei je Variable ε und δ. Das rationale 4×4-Gitter bestätigt deshalb identisch alle zehn freien Gewichtsbedingungen, die sechs Uhrenreste R, die vier übrigen Uhrenreste null und die Randbilanz Σ_Rand J/h = −6R. Für ε = 1 enthält das Protokoll zusätzlich eine rationale Wurzeleinschliessung und alle Randgradienten am unteren Intervallende. Die exakten Reaktionen folgen durch Auswertung derselben Polynome an der Nullstelle.

Der neue Rand ist physikalisch nicht bereitgestellt. Selbst die Wurzel reagiert anders, weil die beiden Spitzen mit Koeffizient −8 an sie koppeln. Ihr J/h wächst um 2ε bei Randgewicht 1/8. Der Nachtrag ändert also auch frühere Lasten ausserhalb der N51-Trägermenge. Für ε gegen null gehen x und v gegen 80, nicht gegen die alte Kinderzeit 64. Die Existenz betrifft eine andere Präparation mit vorgegebener Auswahl und offenen Randreaktionen. Ein autonomes Wachstum aus N50 oder eine Lösung mit allen ursprünglichen Ziellasten folgt daraus nicht.

## Nachträgliche Grenzbetrachtung für K₃,₃

Auch veränderliche Armzeiten liefern bei K₃,₃ keine Folge solcher Einzelanschlüsse, die mit sämtlichen neun Kindern und z gegen die gemeinsame Zeit 64 und mit allen Armzeiten gegen die Referenz strebt. Bei endlich vielen Auswahlen genügt eine konstante Teilfolge. Nach Division durch das positive Gewicht von z hat an der Grenze jeder beteiligte Arm je nach Auswahlgrad 1, 2 oder 3 den Beitrag −72, 0 oder −64 zur Uhrgleichung von z. Die Kinder selbst tragen null bei. Daher muss der ausgewählte Teil auf seinen beteiligten Armen überall Grad zwei haben. In K₃,₃ bleibt ein Vierer- oder Sechserkreis. Bei einem Viererkreis sind die zwei nicht beteiligten Arme durch eine ungewählte Kante verbunden. Somit summieren sich die Q der nicht beteiligten Arme in beiden Fällen zu null. Die ungewählten Gleichungen ergeben durch Summieren Σ_aktiv Q + 3 Σ_inaktiv Q = 0. Die gewählten erfordern aber 2 Σ_aktiv Q > 0. Dieser Widerspruch gilt bereits vor dem Grenzübergang für die feste Auswahl. Er erklärt, weshalb die obige Lösungsfamilie bei abnehmender Störung die ursprüngliche Kinderzeit nicht erreicht.
