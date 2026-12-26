# Zwei genaue Treffer am neuen Ort und ihre Kosten am alten Rand

**Ergebnis.** Bei festen Uhren 64h scheitert die freie Gleichungspaarung des N35-Testkindes für beliebig viele Kinder der ersten Schicht. Bei freier Verteilung der ersten Zeiten gelingt sie schon mit fünf Kindern. Bei gleichen Gewichten innerhalb jedes Arms sind neun nötig und hinreichend. Beide Beispiele bewahren beim ersten Schritt sämtliche vorgegebenen Randlasten. Beim zweiten Schritt ändern sich alte Reaktionen zwingend. Damit bleibt das erste Hindernis von N35 bestehen.

## Ausgangsproblem

Wir prüfen nur den reduzierten Sektor und die Geburtsform aus [N32](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7d7162ba1703cca75a7f0f165e94bb000b6cc7a4/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/pruefung/n32/Herleitung.md) und [N35](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7d7162ba1703cca75a7f0f165e94bb000b6cc7a4/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/pruefung/n35/Herleitung.md). Alle Zeiten sind in Einheiten h mit h² = 19/3528 angegeben. Über der gemeinsamen Wurzel 0 liegen zwei Ketten A und B mit Zeiten (17,32,48,56) und (8,17,32,48,56). Diese zehn Stellen sind Rand mit Gewicht 1/8. Auf jede Spitze setzen wir mindestens ein Kind. Von der ersten Antikette mit insgesamt m Kindern wählen wir beliebige k auf A und l auf B als vollständige direkte Eltern des Testkindes Z, mit k+l > 0.

Ein Kind bei p > 56 hat an seinen letzten vier Vorgängern in Reihenfolge 17,32,48,56 die Koeffizienten (−8,16,−9,1). Die gewichteten Summen von 1, p−u und (p−u)² mit diesen Koeffizienten betragen 0, 0 und −3528, unabhängig von p. Somit gelten F = J = 0 am Kind. Auf jedem Arm reichen Σw = 1/4 und Σwp = 16 für die vorgegebenen vier Änderungen ΔJ/h = (−94,128,−36,2), denn jede einzelne lautet c(Σwp − u Σw). Die Freiheit, mehrere Uhren gegeneinander zu verschieben, besteht trotz der festen Last. Das Verschieben nur einer Uhr bei sonst gleichen Daten würde die Last ändern.

## Vollständige Fallunterscheidung

Schreibe u_Z = 56+x und yᵢ = u_Z−pᵢ für die ausgewählten Eltern, also 0 < yᵢ < x. Setze S = Σyᵢ und T = Σyᵢ². Bei positivem Gewicht an Z lauten die freien Bedingungen

    −J_Z/(h w_Z) = S + L(k) + L(l) = 0
    F_Z/h² = 3528 + T + Q(k) + Q(l) = 0.

Die direkten Eltern tragen +1 bei. Die Spitze eines beteiligten Arms hat genau so viele Zwischenorte wie dort Eltern gewählt sind. Pro älterem Kettenort kommt einer hinzu. Die gemeinsame Wurzel liegt jenseits der vier Koeffizienten. Die verbleibenden Beiträge eines Arms sind daher

| Zahl n der Eltern | L(n) | Q(n) |
|---|---:|---:|
| 0 oder ≥ 4 | 0 | 0 |
| 1 | −x−64 | −x²−128x−3584 |
| 2 | 8x−64 | 8(x−8)²−1024 |
| 3 | −8x | −8x² |

Wir nennen die erste Tabellenzeile kurz O. Die folgenden Fälle gelten bis auf Vertauschung der Arme.

- (O,O) ist wegen S > 0 unmöglich. Bei (1,1), (1,3) und (3,3) würde S die Schranke S < (k+l)x verletzen.
- Bei (1,O) gilt S = x+64. Aus T < xS folgt F_Z/h² < −56−64x. Bei (1,2) gilt S = 128−7x und ebenso F_Z/h² < −568−128x.
- Bei (2,O) und (2,2) bleibt F_Z/h² mindestens 3528−2048 > 0.
- Bei (2,3) bleiben S = 64 und 128x = 3016+T. Folglich x ≥ (3016+4096/5)/128 = 2397/80. Bei festen pᵢ = 64 wäre 5(x−8)=64, also x=104/5, zu klein. Bei armweise gleichen Gewichten ist die Summe von p−56 über **alle** m Kinder gleich 8m. Allein die fünf gewählten benötigen 5x−64 ≥ 1373/16 > 80. Somit wäre m ≥ 11 in diesem Fall nötig.
- Bei (3,O) gilt S = 8x. Wegen S < (k+l)x braucht es mindestens neun Eltern. Bei pᵢ = 64 folgt T = (x−8)S und damit 3528−64x = 0. Dann wäre k+l = 8x/(x−8) = 3528/377, keine ganze Zahl.

Dies erschöpft alle zehn Paare. Der Ausschluss bei festen Zeiten ist unabhängig von den Gewichten der ersten Schicht. Die Untergrenzen fünf und neun für veränderliche Zeiten werden wie folgt erreicht.

## Zeugen

**Fünf Kinder.** A hat zwei, B drei Kinder. Jeweils eines ist früh bei 4083/64, die übrigen spät bei 5811/64. Je Arm liegt der Anteil 13/1728 des Armgewichts 1/4 zu gleichen Teilen auf den späten Kindern, der Rest auf dem frühen. Das Mittel ist 64. Z hat alle fünf Eltern und Zeit 5939/64. Die Abstände (29,2) und (29,2,2) ergeben S = 64 und T = 1694. Es gilt 128x = 4710. Diese Umverteilung der Gewichte lockert die N32-Gleichteilung.

**Neun Kinder.** A hat drei Kinder bei 64 mit je 1/12. B hat eines bei 94 und fünf bei 58 mit je 1/24. Beide Mittel sind 64. Z hat alle neun Eltern und Zeit 128. Die Abstände ergeben S = 576 und T = 37944. Es gilt x = 72 und T = 8x²−3528. Die Gleichteilung der Gewichte bleibt erhalten. Das Beispiel erweitert den Zahlenbereich von N35 und verändert die Zeiten.

## Reaktionsbilanz und Grenze

Für w_Z = 1/8 ergeben sich folgende Änderungen von J/h beim Anfügen von Z. Alle unerwähnten Änderungen sind null.

| m | Änderungen am ursprünglichen Rand | Änderungen an den direkten Eltern |
|---|---|---|
| 5 | A48 −2867/64, A56 +2355/32, B56 −2355/64 | je früh +29/8, je spät +1/4 |
| 9 | A56 −72 | A je +8, B einmal +17/4 und fünfmal +35/4 |

Die Gesamtsumme der Änderungen ist null. Das Zeitmoment Σ tᵢ ΔJᵢ beträgt beim ersten Schritt 19/2 und beim zweiten 19/8. Die Gewichtsableitungen an früheren Orten bleiben unverändert. Jede direkte Elternreaktion wächst um h w_Z yᵢ > 0. Eine Lösung aller alten freien Gleichungen ohne Änderung von Lasten oder Feldern scheidet aus. Auch die ursprünglichen Randlasten müssten im zweiten Schritt angepasst werden. Die Konstruktion ist ein Existenzbeweis für die zwei neuen Gleichungen. Sie enthält keine autonome Wahl der Erstzeiten, keinen Energieversorger und keine physikalische Massenbestimmung. Insbesondere legt ein Gleichgewicht der Gewichte keine Dynamik der Uhren fest.

[Prüfplan](Plan.md) · [Rechnung](test.py) · [Lauf mit allen Residuen](Lauf.txt). Der Test zählt die Zwischenorte im vollständigen Vorgängerbereich neu, löst den Doppelnullstellentest relativ zu 64 für alle 3 048 ursprünglichen Fälle und verschiebt Z zur Negativkontrolle um h. J0, J1, J2 bezeichnen die drei aufeinanderfolgenden Reaktionsvektoren. F am fixierten ursprünglichen Rand ist keine freie Gleichung. Es handelt sich um eine eigenständige interne Gegenrechnung.
