# N36 · Was entscheidet die Uhr der ersten Schicht?

**Ergebnis.** Im Zweiarmversuch aus N32 verhindert die synchrone Uhr 64h die freie Einzelgeburt aus der jüngsten Schicht bei jeder Elternzahl. Lässt man die Uhren innerhalb der bisherigen stationären Lösungsmenge auseinanderlaufen, gibt es einen exakten Treffer. Die alten Reaktionen ändern sich dabei. Die zwei Hindernisse sind tatsächlich getrennt.

[Plan](Plan.md) · [Rechnung](test.py) · [Protokoll](Lauf.txt) · [N32 und N35 auf dem Ausgangsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7d7162ba1703cca75a7f0f165e94bb000b6cc7a4/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/pruefung)

## Drei Arten von Lösungen

1. S1 variiert die freigegebenen Felder auf einer vorgegebenen markierten Ordnung mit Randdaten. Eine Lösung des ganzen Gebiets muss auf einem Ausschnitt ohne die abgeschnittenen Beiträge keine Lösung bleiben. Der Ordnungswechsel ist in diesen Feldgleichungen keine freie Variation.
2. Stationarität auf jedem abgeschlossenen Vergangenheitsabschnitt mit unveränderten alten Gleichungen verlangt zusätzlich, dass sich die neu hinzukommenden Beiträge an jedem alten freien Ort aufheben. Schon am bisher maximalen Elternort mit direktem Koeffizienten +1 ergibt jedes Kind einer neuen Antikette den strikt positiven Zuwachs w(t_neu−t_alt), falls das Gewicht positiv ist und die Uhr wächst. Dies verletzt die Forderung.
3. Eine kausale Entwicklung könnte am offenen Rand Daten fortschreiben und erst bei Abschluss eine endgültige Gleichung verlangen. Dafür braucht sie eine Regel für Rand, Uhren und Geburten aus verfügbaren Daten. Das blosse Fortlassen künftiger Ableitungen ändert die Gleichungen. Die beiden gemischten Ableitungen eines glatten Skalars sind gleich, während eine strikt einseitige, nichtverschwindende Kopplung im selben Satz von Gradientenkomponenten eine einseitige Ableitungsmatrix hätte. Dieses Argument betrifft die direkte Gradientenform. Es schliesst weder zusätzliche Felder noch implizite Lösungsverfahren oder Randformulierungen aus.

## Bilanz mit Resten

Für den reduzierten Staubterm seien F_j = 19 + Σ c_ij(t_j−t_i)² und J_i der Ausgang minus Eingang der signierten Beiträge c_ij w_j(t_j−t_i). Die Vergangenheit P enthält alle Vorgänger. Ihre Felder und alten Paarwerte bleiben fest. Für den Zuwachs R der alten J und die neue Menge Q folgt durch Addition der beiden Endbeiträge jedes neuen Paares

    Σ_P R = −Σ_Q J,
    Σ_P (t−τ)R = Σ_Q [w(19−F) − (t−τ)J].

Liegen alle Träger von R in einem Zeitintervall der Länge L, liefert dessen Mitte als τ eine obere Schranke L Σ|R|/2 für den Betrag rechts. Nur bei verschwindenden Resten auf Q folgt direkt die N32-Forderung 38 Σ_Q w ≤ L Σ_P |R|. Für L=0 und positive Gewichtssumme ist dann keine Lösung möglich. Ein fester neuer Gewichtswert erzwingt F=0 im Allgemeinen nicht. Vorgeschriebene Kräfte und neu gelöste alte Paarwerte brauchen eine eigene Bilanz. Ein Lastmoment bestimmt keine einzelne Fortsetzung.

## Synchroner Ausschluss für beliebig viele Eltern

Schreibe u=t/h, h²=19/3528. Die Spitze jedes Arms liegt bei 56. Die Kinder der ersten Schicht haben u=64. Ein weiteres freies Kind mit positivem Gewicht wähle seine unmittelbaren Eltern ausschliesslich unter diesen Kindern. In v=u_neu−56 > 8 lauten die zwei Anforderungen T = Σ c Δu = 0 und G = 3528 + Σ c Δu² = 0. Ein Arm mit k ausgewählten Kindern liefert k(v−8) und k(v−8)² sowie folgende ältere Beiträge. Die Wurzel liegt ausserhalb der Reichweite. Es zählt der Kern (1,−9,16,−8,0,…) nach Zahl der Zwischenorte.

| k | T älter | G älter |
|---|---|---|
| 0 oder ≥4 | 0 | 0 |
| 1 | −v−64 | −v²−128v−3584 |
| 2 | 8v−64 | 8v²−128v−512 |
| 3 | −8v | −8v² |

Ein einzelner aktiver Arm hat strikt negatives T für k=1,3 und strikt positives T sonst. Gleiches Vorzeichen auf beiden Armen scheidet aus. Für (1,2) und (3,2) verlangt T=0 jeweils v=76/5 und 104/5. Dann ist G jeweils −13432/5 und 5864/5. Für (1,k≥4) müssten die positiven Abstände d der Eltern zum Kind Σd=v+64 und Σd²=v²+128v+56 erfüllen. Das widerspricht Σd² < v Σd. Für (3,k≥4) gilt mit n=3+k die Bedingung n(v−8)=8v. Also n>8 und G=3528−512n/(n−8). Die Nullstelle erfordert k=2397/377, keine ganze Zahl. Das erschöpft die Fälle und erweitert den endlichen N35-Test. Die Rechnung reproduziert dessen 3 048 beschriftete Möglichkeiten über die Vielfachheiten der Auswahlzahlen.

## Gegenprobe mit unveränderten Gewichten und gleicher erster Last

Die Wurzel hat u=0, A die Folge (17,32,48,56), B die Folge (8,17,32,48,56), alte Gewichte 1/8. Bei jedem Kind der ersten Schicht sind die letzten vier Koeffizienten vom ältesten zum jüngsten (−8,16,−9,1). Ihre Summe und ihr erstes Abstandsmoment verschwinden, das zweite ist −3528. Daher bleiben die freien Gleichungen für jede Uhr oberhalb 56 erfüllt. Die Last am alten Arm hängt nur von Σw und Σwu ab. Mit 1/4 und 16 ergeben sich auf den letzten vier Orten die Zuwächse (−94,128,−36,2) für J/h. Für m neue Kinder und positive Aufteilung a+b=m gibt es mindestens m−1 unterscheidbare Geometrien, da a der Anzahl maximaler Orte mit fünf Vorgängern entspricht. Wirkungswert und Last stimmen überein. Die 28 Aufteilungen von m=2 bis 8 wurden nachgerechnet.

Der folgende zusätzliche Zeuge mit neun Kindern wurde konstruktiv gesucht. Die Uhrwerte sind Eingaben für eine Existenzprüfung, keine Vorhersage. Im Fall (3,6) verlangt T=0 bei Mittelwert 64 den Wert v=72. G=0 fordert dann Σ(u_i−56)²=1656. Eine ganzzahlige Lösung ist

| Arm | Uhren u | Gewicht je Kind |
|---|---|---|
| A | 64, 64, 64 | 1/12 |
| B | 58, 58, 58, 58, 58, 94 | 1/24 |

Über allen neun Eltern bei u_neu=128 ergibt sich T = 3·64+5·70+34−8·72 = 0 und G = 3528+3·64²+5·70²+34²−8·72² = 0. Bei Gewicht 1/8 ändern sich J/h an der älteren Spitze A um −72 und an den neun Eltern zusammen um +72. Somit reicht auch ein Rand, der nur die neun maximalen Orte umfasst, für diese Fortsetzung bei unveränderten älteren Reaktionen nicht aus. Die Änderung auf u_neu=129 liefert G=1 und J/h=−1/8. Eine einzelne Verschiebung der ersten A-Kinderuhr um +1 erhält deren freien Gleichungen, verändert aber die erste Last.

**Folge.** Die asynchrone Präparation muss bereits vor dem zweiten Schritt gewählt werden. Eine rückwirkende Wahl aus Kenntnis des gewünschten Kindes wäre keine kausale Erklärung. N37 muss sowohl ältere Orte im Wirkungsbereich als auch die Herkunft der benötigten Lasten berücksichtigen. Alle Aussagen betreffen den angegebenen reduzierten Sektor. Sie belegen keine physische Skalierung.
