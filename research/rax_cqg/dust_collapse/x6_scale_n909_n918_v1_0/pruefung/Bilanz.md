# N917 · Was nach einer Entscheidung zurückbleibt

[Rechnung](bilanz.py) · [Zahlen](bilanz.json) · [Beschluss](N913.md)

## Strikter Ausschluss einer Rückkehr mit unveränderten Wärmespeichern

Im idealen Dreistufenmodell nehmen allein die vier Wärmespeicher der Vergleichsarme bis H zwischen **62,774 und 89,266 Millionsteln** an Wärme auf. Das gilt für die volle Fehlerbox. Dazu wird in jeder eingeschlossenen Taylorbahn der beiden Vergleichsarme je Schritt der Wertebereich von (w′−c₁)² und (y′−c₂)² integriert. Enthält der Geschwindigkeitsunterschied null, ist die verwendete Untergrenze null. Die Summenuntergrenze bleibt strikt positiv. Diese Arme sind unabhängig von der freien Signalbewegung. Alle sechs Wärmeraten sind nichtnegativ. Eine Rückkehr zum Anfangszustand ist daher unter denselben Gleichungen ohne Wärmeabfuhr ausgeschlossen. Ein neues Gerät mit Wärmesenke fällt nicht unter diese Aussage.

## Bilanz der drei Gruppen

Für jedes Wandlerpaar setze a = p_in−c, b = p_out−c. Die beiden Zusatzkräfte sind −a und F = −160aΩ. Der Gegenkörper erhält a−F und der Rotor das Drehmoment 160ab. Die Summe der drei translatorischen Kräfte verschwindet. Die Leistungsbilanz lautet

    −a p_in + F p_out + (a−F)c + 160abΩ + a² = 0.

Y geht in beide Bilanzen ein. Die Summe der kinetischen Energien K zählt jeden Körper nur einmal. V ist die Summe der acht veränderlichen Spaltenterme m²/4 mit Vielfachheiten 3,1,3,1,3,1,3,1. Die 198 äusseren Halter leisten bei festen Lagen keine Arbeit. Sie nehmen Impuls auf. Im Signalarm gilt mit Halterreaktion J und Steuerkraft G an Z

    P′ = J + G
    (K + V + (Ω₁²+Ω₂²)/2 + Q₁ + Q₂)′ = G z′.

Die beiden Vergleichsgruppen wirken mit R₊ und R₋ auf die Mitte. Ihr Energiefluss ist −R₊d′ + R₋d′. Die Änderung von 500(d′)² kompensiert diesen Fluss. Die nach Orientierung gezählte Impulsgrösse 1000d′ + P₊ − P₋ bleibt erhalten. Bei nominalen Vergleichsstarts ist d identisch null. Dann ergeben zwei Kopien der lokalen Bewegung mit konstantem Z genau die Vergleichswärme.

Für alle 15 Nennversuche schliessen 64 Teilintervalle Leistungen, Kraftintegrale und Wärme ein. Die Differenzen zu den Endpunktbilanzen enthalten null. Die algebraischen Identitäten begründen die Bilanz, die Intervalle kontrollieren ihre numerische Umsetzung. Wärme aller drei Gruppen bei freien Nennstarts in Millionsteln der Modellenergie:

| Eingabe | Anzahl | Wärme bis H |
|---|---:|---:|
| C0 · Nein | 232 | 140,35762 bis 140,35764 |
| C1 · Ja | 48 | 100,87339 bis 100,87340 |
| C2 · Ja | 16 | 89,89237 bis 89,89238 |

## Fehlende Posten

Die sechs Nennrotoren enthalten anfangs zusammen 300 Energieeinheiten. Aufbau, Markengeometrie, Lager und Herstellung der Anfangszustände sind zusätzliche Voraussetzungen. Die Einzelversuche [N914](Ausloesung.md), [N915](Messung.md) und [N916](Regeneration.md) haben eigene Kontakt-, Speicher- und Ausgabebilanzen. Ihre jeweiligen Extremwerte dürfen nicht als gemeinsamer Lauf addiert werden.

Der Code enthält höchstens log₂(3) Bit pro Entscheidung, in der freien Familie höchstens ein Bit. Drei korrekte Kopien desselben Symbols verdreifachen den Informationsgehalt nicht. Zeitpunkte, Hilfsgeschwindigkeiten und Wärmen können weiterhin vom Eingang abhängen. Eine Entropie oder Rückstellarbeit lässt sich ohne Zustandsverteilung, Speicherprotokoll und Temperatur nicht daraus bestimmen. Ein vollständiger geschlossener Zyklus bleibt offen.

### Erweiterte Versuche nach dem Beschluss

N914 überträgt pro Kontakt Drehimpuls J vom Rotor, davon 0,05J an den Mitnehmer und 0,95J an das Gehäuse. Die sechs Feder-Mitnehmer-Energien bleiben zusammen unter 6,07856·10⁻⁷. N915 berücksichtigt deren Lastintervalle mit den sechs Messpulsen. Die paarweisen Kontaktkräfte erhalten den Impuls. Die Kontaktwärme liegt zusammen unter 4,801·10⁻⁹ und die Energie der Messkörper vor der zusätzlichen Umformung unter 4,8·10⁻⁹. In N916 kommt am abgetrennten Y-Paar Wärme bis 7,19125·10⁻¹³ aus der Relativbewegung und dem vorbereiteten Potential hinzu. Auch wenn diese Teilbudgets eingehalten werden, fehlen die Energien für die physische Verriegelung, für den Anschluss des nächsten Empfängers und für die Wiederherstellung des Potentials. Der strenge Wärmeuntergrenzwert oben bezieht sich auf das ideale N913-System.
