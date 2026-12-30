# N927 · Bilanz einer Übergabe

[Rechnung](speicher.py) · [Zahlen](speicher.json) · [Kontaktgesetz](Kontakt.md)

## Was im Modell erhalten bleibt

Die beiden Kräfte jedes Anschlusses summieren sich zu null. Die Änderung des Einzelimpulses ist im Betrag höchstens 2,010005·10⁻¹⁰. Mit d = a−b gilt

    d/dt [m(a²+b²)/2] = −γd² = −Q′.

Die Schalter geben im Modell keinen Impuls und leisten keine Arbeit. Die viskosen Kontakte speichern keine Lageenergie. Die Abtrennung von A erhält den erreichten Wert des Potentials. Die zentrale Reibung und der Rampenterm von N916 geben mλu²/2 bzw. mF|u|³/V² an Wärme ab. Der Abfall der vorbereiteten Rampenenergie liefert mF pro Weg. Die Rückführung auf das ursprüngliche Plateau erfordert bei aktivem Durchlauf die erneute Bereitstellung dieser Energie.

Für jeden neuen Folger ergibt die Ableitung von ψ′²/2 + κ max(h,0)²/2 den Wert Fθ′. Die fünf zusammen entziehen dem Rotor bis H höchstens 1,107·10⁻⁷ Arbeit nach der groben Leistungsgrenze. Ihre gespeicherte Energie bleibt nach der direkten Zustandsgrenze unter 1,474·10⁻⁹. Die beiden Schranken dürfen nicht addiert werden. Vom Drehimpulsverlust gehen 5 Prozent an die Folger und 95 Prozent an das feste Gehäuse, dort höchstens 1,051·10⁻⁸. Feste Halter leisten keine Arbeit, nehmen aber Impuls auf.

Die alten Wandler haben mit x = p_in−c und y = p_out−c die Leistungsidentität

    −x p_in − 160xΩ p_out + (x+160xΩ)c + 160xyΩ + x² = 0.

Ihre translatorischen Kräfte summieren sich zu null. Die bewegliche Mitte der Vergleiche kompensiert deren Randarbeit durch die Änderung von 500(d′)² mit d als Mittenlage. Damit bleibt für die Summe aus Kinetik einschliesslich Rotoren, Potentialen und Wärme der äussere Leistungsterm G z′ der vorgeschriebenen Z-Bahn. Für den freien Fall ist G null. Bei der Impulsbilanz zählen die Halterreaktionen und das Vorzeichen des gespiegelten Vergleichsarms samt dessen Kontakten. Die Körper von Y werden auch nach dem Wechsel ihrer Funktion nur einmal gezählt.

## Kein geschlossener Zyklus

Für die beiden neuen direkten oder gekreuzten Kontakte zusammen gilt bei aktiver Übergabe ΔQ ≥ 4,89·10⁻¹⁵. Denn D₁²+D₂² ≥ (D₁−D₂)²/2 und |D₁−D₂| ≥ 0,0198−2η. Für beide Kontakte zusammen ist ΔQ ≤ 8,081·10⁻¹⁰. Die sechs alten Messpulse, die innere Formung an A und die zwei neuen Pulse ergeben zusammen weniger als 5,609·10⁻⁹ Zusatzwärme bis H im N923-Versuch. Die hypothetische nächste Formung an B und eine zusätzliche Verriegelung sind hier nicht eingebaut.

Für die belasteten Vergleichsarme werden die vier Quadrate x² über die 16 Zeitabschnitte der Taylorhüllen integriert. Schneidet ein Geschwindigkeitsintervall null, ist die Untergrenze im Abschnitt null. Die Summe liegt zwischen 62,7729 und 89,2687 Millionsteln. Sie ist selbst bei Null und bei unterbrochener Übertragung strikt positiv. Diese Rechnung schliesst die Messlast ein. Die älteren Zahlen aus bilanz.json gelten ausschliesslich für das frühere ideale Modell. Unter den unveränderten Gleichungen kann kein Wärmespeicher abnehmen. Exakte Rückstellung aller Speicher ist somit ausgeschlossen.

Der Empfänger trägt höchstens log₂(3) Bit im Richtungscode, im freien Test ein Bit. Die beiden positiven Profile sind im Code zusammengefasst. Restbewegungen, Anschlagfolgen und Wärme dürfen weitere Information tragen. Der Differenzimpuls bleibt kleiner als 1,012·10⁻¹², die alte absolute Auflösung von 10⁻⁵ genügt weiterhin nicht. Es fehlen eine reale Schaltarbeit, eine Senke für Wärme und Hilfsinformation, Wiederpräparation von Rotoren, Rampen, Folgern und B sowie ein Rückstellprotokoll. Ohne Zustandsverteilung und Temperatur ergibt sich keine numerische Löschkostenbilanz. **Teilbilanz, keine Rekursionsfreigabe.**
