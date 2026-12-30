# N907 · Energie und Rückstellung

Vor der Bilanzrechnung festgelegt am 30. Dezember nach N903. Für die Nennstarts aller fünf Eingänge in allen drei Profilen werden die Arbeits- und Impulsintegrale der Signalgruppe aus N887 wiederholt. Hinzu kommen die beiden freien Vergleichsgruppen einschliesslich Mitte. Geprüft werden der Endpunkt 0,010 und die Frage, ob die gespeicherte Wärme im vorhandenen Modell wieder null erreichen kann. Das ist eine notwendige Bedingung für denselben Anfangszustand. Zusätzliche Messvorrichtungen werden nur in dem Umfang bilanziert, in dem ihre Dynamik angegeben ist.

## Rechnung und Rückwirkung

[bilanz.py](bilanz.py) übernimmt für die Signalgruppe die N887-Funktionen columns, rates und trace. Der Vollständigkeit halber lautet die Energiebilanz mit Gesamtimpuls P, translatorischer Energie K einschliesslich Schieber und Gegenkörper und Potential V der veränderlichen Spalten

    P′ = G_Stamm + G_Z
    (K + V + Ω²/2 + Q)′ = G_Z z′
    V = (3m_X² + m_Z² + 3m_v² + m_W² + 3m_s² + m_Y²)/4.

Die sechs ungewählten X bleiben beim Nennstart in Ruhe. Konstante Spalten sind weggelassen. G_Stamm ist die Summe aller 198 äusseren Reaktionen. Denn innere Kräfte heben sich paarweise auf. G_Z ist bei freiem Z null, sonst Sollbeschleunigung minus innere Kraft. Die Summe der Halterleistungen verschwindet bei festgehaltenen Koordinaten. Das sagt nichts über die Kosten der Herstellung aus. Acht Teilintervalle je Taylorschritt schliessen die Integrale der Leistungen und Impulse ein. Nach jedem Schritt wird geprüft, dass Energie-, Speicher- und Impulsdifferenzen mit diesen Flüssen vereinbar sind.

Für jeden Vergleichsarm mit lokalem Impuls P und H = K + V + Ω²/2 + Q gilt P′ = −R und H′ = −R z′ durch Translation bzw. den Potentialgradienten. Da z′ gleich ±d′ ist, sind 1000d′ + P₊ − P₋ und 500(d′)² + H₊ + H₋ konstant. comparison prüft beide Beziehungen am Endzustand aus paar.py. Die [Daten](bilanz.json) enthalten die Vergleichswärme und die Summe aller drei Wärmen als Q_total je Versuch. Der Vergleich allein speichert am Ende zwischen 2,086494 und 2,086495 Millionsteln.

| Freier Nennfall | Stammimpuls | Wärme gesamt in Millionsteln |
|---|---:|---:|
| 232 Nein | 13,241 bis 13,246 | 4,406684 bis 4,406686 |
| 48 Ja | 17,079 bis 17,084 | 2,661263 bis 2,661265 |
| 16 Ja | 19,409 bis 19,415 | 2,358918 bis 2,358920 |

Dies sind Hilfseinheiten für den unbelasteten Abgriff. Zum Aufbau gehören mindestens drei Rotoren mit insgesamt 150 Einheiten Anfangsenergie, die mechanische Präparation und die Stützen. Die Wahl eines Potentialnullpunkts bestimmt keine Herstellungsarbeit. Die Ausgangsgruppen belasten die Eingänge mit R. Gegenkörper und Rotoren übernehmen die linearen Gegenkräfte bzw. internen Drehmomente. Eine räumliche Lagerung ist nicht modelliert.

## Ablesen und Zyklus

N904 ergänzt eine ideale Phasenabfrage. N905 ergänzt vier Messkörper. Je Kontakt heben sich die Impulsänderungen aus den Kontaktkräften auf. Der Verlust an mechanischer Energie ist exakt die Reibungswärme. Für alle vier Kontakte zusammen bleiben diese Wärme unter 3,204·10⁻⁹ und die kinetische Energie der vier Messkörper unter 3,2·10⁻⁹. Das sind Zusatzbudgets aus [Messung.md](Messung.md). Die Tabelle wurde ohne diese Kontakte berechnet. Das zeitgenaue Ein- und Ausschalten, eine reale Anzeige mit genügend Auflösung, die Kopplung an die N904-Marken und die Rückstellung besitzen keine vollständige Dynamik.

Das Vorzeichen nach Polaritätskorrektur und die Neutralzone reduzieren zwei analoge Eingaben auf drei mögliche Symbole, also höchstens log₂(3) Bit pro Entscheidung. Im freien Versuch gibt es nur zwei Sollsymbole. W und Y tragen dieselbe Antwort. Messkörper, Rotorphase, Gegenimpulse und Halter können weitere fallabhängige Information behalten. Die Symbolzahl allein liefert weder deren Entropie noch Löschkosten. Temperatur und Wärmesenke fehlen.

Alle Q haben nichtnegative Ableitung. Schon im nominalen freien Versuch ist die Gesamtwärme am Ende strikt positiv. Eine Fortsetzung mit denselben Gleichungen kann die leeren Speicher nicht wiederherstellen. Auch das Zurücksetzen einer einzelnen Anzeige schliesst den Zyklus nicht. **PARTIAL** für die Bilanz, Rückkehr zum Anfangszustand ohne zusätzliche Wärmesenke ausgeschlossen. Keine Behauptung über alle möglichen Geräte.
