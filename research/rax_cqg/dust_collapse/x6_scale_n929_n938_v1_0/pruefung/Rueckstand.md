# N937 · Energieübertrag und zwei Hindernisse für die Rückstellung

[Rechnung](rueckstand.py) · [Grenzen](rueckstand.json) · [Federbewegung](Elastik.md) · [Vorstufenbilanz #696](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d7e09d44b35f721ba1a1eeaa179205afba84990f/research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/pruefung/Speicher.md)

Diese Bilanz gilt für N933 mit beiden geschlossenen Signalwegen und unveränderter Einmalsteuerung. Die später untersuchten Varianten sind getrennte Versuche. Die Wärmeuntergrenze der Vorstufe gilt auch bei offenen Signalwegen.

## Welche Energie erreicht C?

In jedem Paar sind die beiden Kräfte betragsgleich und entgegengesetzt. Damit bleiben die beiden Schwerpunktsimpulse während und nach dem elastischen Kontakt erhalten. Der Einzelimpuls ändert sich um höchstens 1,218·10⁻¹². Die Arbeit an den inneren Bewegungen erfüllt

    (m u₂²/4)′ = −s a k h u₂
    (m u₃²/4)′ =    b k h u₃
    (k h²/2)′  = k h (s a u₂ − b u₃).

Die Summe E bleibt konstant. Das gilt auch an den beiden Schaltkanten mit stetigen Geschwindigkeiten und stetigem Hub. Es entsteht im idealen Zweig keine Wärme. Die Halter nehmen die verbliebene Spannung in Ruhe auf. Die mechanische Arbeit eines realen Schliessvorgangs ist damit nicht bestimmt.

Die aktive B-Bewegung enthält am Eingang mindestens 2,44530·10⁻¹⁵. Für den Endhub folgt mit Phasenfehler z aus der Hauptrechnung

    |h_end| ≤ ε + 1005 (U_B,max + 2η) z / 694700 < 4,569·10⁻⁶.

Die verbleibende Federenergie und die relative Bewegung von B zusammen enthalten höchstens 1,350·10⁻¹⁶. Aus E ≥ m u₂₀²/4 folgt E_C/E ≥ 0,94482 am Ende des aktiven Kontakts. E_C bezeichnet nur m u₃²/4. Der Anteil ist eine Untergrenze für diesen inneren Energieaustausch. Die Energie der gemeinsamen Bewegung, der Rotoren, der Vorbereitung und der Vorstufen ist im Nenner nicht enthalten. Daraus folgt kein Gerätewirkungsgrad.

Die beiden neuen Folger nehmen über Fθ′ Arbeit vom Rotor auf. Die grobe Leistungsgrenze liefert zusammen unter 1,345·10⁻⁸, die direkte Zustandsgrenze für den Energieinhalt unter 1,454·10⁻¹⁰. Die feste Abstützung nimmt 95 Prozent des jeweiligen Rotordrehimpulsverlusts auf, zusammen höchstens 1,277·10⁻⁹. Die restlichen 5 Prozent gehen an die Folger. Die Federn belasten den Rotor bis H weiter. Die ältere Bilanz mit der bewegten Vergleichsmitte, den festen Haltern und gegebenenfalls der Steuerarbeit an Z gilt weiterhin. Die zusätzliche Last ist in beiden Vorstufenbeweisen eingeschlossen. Energie auf der ersten Rampe stammt aus ihrer Präparation.

## Die Restspannung hängt vom Start ab

Wähle zwei zugelassene Anfangshübe −ε und +ε, alle anderen Daten identisch. Das ideale Schalten isoliert beide von der Rotorsteuerung. Beim Ausrücken sind die Endhübe wegen der linearen Lösung um 2ε |cos(ωτ)| getrennt. Die Untergrenze 2ε(1−z²/2) übersteigt 1,9407·10⁻⁶. Da der Kosinus für diese Pulse negativ ist, ist die Reihenfolge vertauscht. Es können also weder beide auf einen gemeinsamen Anfangswert zurückkehren noch beide ihre jeweiligen Startwerte wiederherstellen. Der festgehaltene Hub geht nicht verloren. Die Rückstellung braucht eine zusätzliche Operation.

Zudem steigt die Wärme der belasteten Vergleichsarme bis H um mindestens 62,7729 Millionstel. [speicher.py](speicher.py) integriert vier nichtnegative Quadrate auf den belasteten Hüllen. Der Vergleich bleibt vom neuen Federzweig isoliert. Unter den vorhandenen Gleichungen können Wärmespeicher nicht abnehmen. Selbst ein perfekter elastischer Rücktausch zwischen B und C würde den Gesamtzustand nicht zurückbringen.

## Information und offene Posten

Der Richtungscode enthält höchstens log₂(3) Bit oder ein Bit bei freien Eingaben. +50 und +100 bleiben als Richtung identisch. Der Endhub, die übrigen Bewegungen und die Wärme sind weitere physische Zustandsgrössen. Ihre statistische Information ist ohne Verteilung unbekannt. Die maximale Impulsdifferenz an C bleibt unter 1,013·10⁻¹². Die alte absolute Messungenauigkeit von 10⁻⁵ kann den Richtungscode immer noch verdecken. Eine nutzbare Anzeige, ein Lastzyklus für die Klemmen, Rückführung von Rotoren, Körpern und Potentialen sowie Wärmeabfuhr und Löschkosten sind offen. Kein thermodynamischer Zyklus nachgewiesen.
