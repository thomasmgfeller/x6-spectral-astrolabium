# N40 · Dasselbe Raster stabilisiert Gewichte und verstärkt Zeitfehler

## Gewichtsentwicklung bei exakten Abständen

Auf der festen Kette ist ein Uhrenabstand von eins eine exakte Lösung. Die N37-Formel gibt jeweils die nächste ganze Zeit, da Σ c d²=−19 für d=(4,3,2,1). Setze P=Σp. Nach vier Geburten tragen alle vier Randorte eigene erzeugte Gewichte. Die Summe der offenen Ableitungen ergibt durch Addition der Spalten

    P = 32wₙ − 16wₙ₋₁ + 2wₙ₋₂ + wₙ₋₃.

Setze b=P/19, eᵢ=wᵢ−b. Dann gilt |eₙ| ≤ (19/32) max(|eₙ₋₁|,|eₙ₋₂|,|eₙ₋₃|). Somit kontrahiert das Maximum über drei Gewichte nach jeweils drei Schritten. Wenn b in (0,1) liegt und die ersten drei Abweichungen kleiner als min(b,1−b) sind, bleiben alle Gewichte zulässig und konvergieren zu b.

Bei festem Raster sind die ersten drei Gewichte und b linear in den vier Anfangssteigungen. Die strikten Ungleichungen sind Schnitte linearer Halbräume. Es genügt daher der exakte Eckentest pro Box. Für alle drei Boxen in Plan.md bestehen alle Ecken. Damit gilt der Schluss für das Innere und für beliebig viele Schritte in exakter Arithmetik. Die endlichen Läufe kontrollieren zusätzlich 51 × 128 = 6 528 Übergänge. Die Spalten werden mit dem umgekehrt indizierten Kern erneut summiert. Auch frühere abgeschlossene Reaktionen, Moment, Summe sowie ein kürzerer Lauf werden geprüft. Der Kettenverlauf der Zeiten ist hier unabhängig von p. Ein lesbarer Wert von w allein gibt keine Masse an.

## Instabilität der Zeitabstände

Die Uhrregel hängt ausschliesslich von t ab. Im Einheitsraster ist B=1. Die Ableitung der neuen Uhr gegenüber den vier früheren Uhren ist (32,−48,18,−1). Ein gemeinsames Verschieben lebt als Eigenwert 1 fort. Für die drei aufeinanderfolgenden Abstände bleibt nach Entfernen dieser Translation

    λ⁴+λ³−18λ²+48λ−32 = (λ−1)(λ³+2λ²−16λ+32).

Die Umkehrung auf den Abständen hat das charakteristische Polynom proportional zu 32μ³−16μ²+2μ+1. Direkt gilt für Abstandsstörungen in Vorwärtsrichtung (a,b,c) ↦ (b,c,−32a+16b−2c). In Rückwärtsrichtung ist der neu berechnete ältere Wert daher (16b−2c−d)/32. Nach drei Rückwärtsschritten ist die Maximumsnorm der Ableitung höchstens 19/32. Das inverse dritte Iterat ist um den Fixpunkt glatt und in einer hinreichend kleinen konvexen Umgebung strikt kontrahierend. Bliebe ein anderer Start dort für immer, wäre sein Anfangsabstand vom Fixpunkt durch beliebig hohe Potenzen des Kontraktionsfaktors mal dem Umgebungsdurchmesser beschränkt. Das ist unmöglich. Vorwärts muss eine abweichende Folge die kleine Umgebung verlassen oder vorher stoppen. Das beweist lokale Instabilität. Ein späterer Verstoss gegen die Zeitordnung folgt allein daraus nicht.

## Störversuche

Eine einzelne Uhr wird in der vorab gewählten Richtung und Grösse gestört, alle Steigungen bleiben unverändert. Das Protokoll zählt die erfolgreichen Schritte **vor** der ersten Ablehnung. Bei 10⁻² gelingen 1 bis 3 Schritte, bei 10⁻⁴ sind es 4 bis 6. Bei 10⁻⁶ gelingen 7 bis 8. Die erste Rechnung stoppt 22 Mal wegen y≤t₃ und zweimal am Rechenbudget von 8192 Bits. Die zwei Fälle werden mit unverändertem Modell bei 65536 Bits nachgeprüft. Beide verletzen nach acht erfolgreichen Schritten die Ordnung. Dies sind gezielte Gegenproben, keine Stichprobe von 24 unabhängigen Messungen.

**Entscheid.** Das offene Modell liefert einen exakt fortsetzbaren Spezialfall auf einer vorgegebenen Geometrie. Es ist gegenüber Uhrenfehlern lokal instabil. Keine autonome Wahl einer Raumzeit, kein physikalischer Skalentest, keine Öffnung der acht Pilotradien oder der übrigen 52 Punkte. Die Serie endet hier.
