# N919 · Wann dieselbe Paarlage ausscheidet

[Prüfplan](Pruefplan.md) · [Rationale Rechnung](geometrie.py) · [Einschlüsse](geometrie.json) · [Modell N916](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4f04954e7642c352ee32d2c0e44575e6107673ae/research/rax_cqg/dust_collapse/x6_scale_n909_n918_v1_0/pruefung/Regeneration.md)

**Die aktiven Körper verlassen die nachgewiesene Eingangsbox.** In den unveränderten Relativkoordinaten von A liegt die äussere Rampenkante selbst bei maximaler Abweichung mindestens 11·10⁻⁶ vom Zentrum entfernt. Der aktive Austritt erfolgt mit strikt nach aussen gerichtetem Tempo. Bis zum ersten Kontakt mit B läuft A danach frei. In diesem Abschnitt ist

    |q| − 3,40925·10⁻⁶ ≥ (11 − 3,40925)·10⁻⁶ = 7,59075·10⁻⁶.

Eine gemeinsame Verschiebung beider Körper ändert q nicht. Der Ausschluss trifft den unmittelbaren Wiedereinsatz nach dem aktiven Austritt in genau der bisherigen Box. Er schliesst andere Dynamiken, eine tatsächliche Ortsrückführung, eine andere relative Referenz oder grössere beweisbare Eingangsbereiche nicht aus. Er betrifft auch nicht pauschal alle neutralen Lagen.

## Unabhängiger Nachweis der Schnittstelle

Aus den [N915-Einschlüssen](messung.json) ergeben sich für die Untergruppen und alle Kontrollbahnen beim Ende der Y-Pulse Beträge bis 0,00096 bei Null und zwischen 0,0093 und 0,025 mit richtigem Vorzeichen bei aktiven Eingaben. Die Hüllen berücksichtigen insbesondere die zulässige Ableseabweichung null. Die Mechanik braucht zum Weiterlaufen keinen Zahlenwert vom Leser. Beim Freigeben gilt

    |q| ≤ 2(10⁻⁶ + H·10⁻⁵) + 8·10⁻⁹ + 4·3·10⁻⁷ + 0,025·5·10⁻⁸
        = 3,40925·10⁻⁶.

Die Beiträge sind freier Vorlauf, beide Kontaktwege, vorzeitiges Ablösen eines Körpers und der gemeinsame Nachlauf vor der idealen UND-Freigabe. Die nachstehende Prüfung benutzt Weg- und Zeitungleichungen anstelle der Exponentialschranke des früheren Rechenwegs. Alle Intervalle sind in Modelleinheiten angegeben.

### Mitte

Für die Betragsgeschwindigkeit w bis zur Rampe gilt w′ = −λw mit 398 ≤ λ ≤ 402. Bei neutraler Eingabe bleibt der gesamte Weg unter 0,00096/398 und damit |q| unter 5,822·10⁻⁶. Die innere Kante liegt mindestens bei 6·10⁻⁶. In jeder Zeitzelle h fällt w um mindestens 398h mal den Endwert der Zelle. Für 4096 Zellen der Gesamtdauer 0,0022 liefert wiederholte Division durch 1+398h die obere Grenze 0,000399984925212. Auch w = 0 ist erfasst.

Bei aktiver Eingabe wird in Richtung des Geschwindigkeitsvorzeichens gemessen. Auf dem Weg s bis zur Eintrittskante gilt dw/ds = −λ. Deshalb ist w ≥ 0,0093 − 402s bis zum grösstmöglichen Abstand D = 11,40925·10⁻⁶. Diese Untergrenze bleibt positiv. Die rechte Riemannsumme aus 256 Zellen für den Kehrwert dieser Untergrenze auf [0,D] liefert eine obere Zeitgrenze von 0,001692851.

### Rampe

Gemessen ab der Eintrittskante erfüllt y = w² die Gleichung dy/ds = 4F(1−y/V²). Auf der jeweiligen Rampe sind F und V konstant. w bleibt zwischen dem Eintrittstempo und V. Insbesondere überschreitet w nie 0,025. Für den Abstand z = |y−V²| gilt dz/ds = −(4F/V²)z einschliesslich der Gleichgewichtslösung. Mit c = 4·995/0,0201² gilt in jeder Wegzelle h

    z(s+h) ≤ z(s)/(1+c h).

Die maximale Abweichung am Anfang ist höchstens 0,025². Selbst auf der kürzesten Rampe mit 48 Zellen von je 10⁻⁶/16 reicht der Abbau aus, um beim Austritt 0,0198 < w < 0,0202 zu garantieren.

Für die Laufzeit setzen wir b = 0,0093−402D. Nach i Zellen ist über die gesamte nächste Zelle

    y ≥ 0,0199² − (0,0199²−b²)/(1+c h)ⁱ.

Bei Annäherung von unten folgt dies durch Kontraktion von V²−y und Monotonie der rechten Seite in V². Bei Annäherung von oben ist bereits y ≥ V² ausreichend. Das Programm rundet Quadratwurzeln über ganzzahlige Wurzeln nach unten und summiert Weg geteilt durch die Geschwindigkeitsschranke über 112 Zellen der maximalen Breite. Damit bleiben für die Rampe höchstens 0,000365434 und für den gesamten aktiven Weg höchstens 0,002058284. Beide Schranken liegen innerhalb der vorherigen Frist.

### Gemeinsame Bewegung

Die Kräfte des Wandlers sind entgegengesetzt und die Massen gleich. Der Mittelwert der beiden Einzelgeschwindigkeiten ist daher bis zum Kontakt mit B konstant und liegt im Betrag höchstens bei 4. Das Relativtempo ist bis 0,025 zugelassen. Jede Einzelgeschwindigkeit liegt somit im Betrag höchstens bei **4,0125**. Das Zentrum wird nicht künstlich in Ruhe gesetzt.

## Abschalten bei 0,0978 rad

Für den Mitnehmer mit Übersetzung r = 0,05 und Federsteifigkeit 10⁻⁴ gilt unter dem vorläufigen Beschleunigungslimit 10⁻⁶ bis H die Winkelgrenze P = 10⁻⁶ + H·10⁻⁵ + H²·10⁻⁶/2. Bei Rotortempo zwischen 9,94 und 10,001 bleibt das rückwirkende Moment für alle neun Mitnehmer am ersten Rotor zusammen unter 1,112·10⁻⁵ und für beide am zweiten unter 5,003·10⁻⁶. Die Einzelbeschleunigung r mal Federmoment bleibt strikt unter 10⁻⁶. Damit schliesst sich die Abschätzung mit den N915-Momentgrenzen 2·10⁻⁵ bzw. 10⁻⁵. Die Rechnung deckt die fünf neuen Marken mit dem frühesten neuen Winkel ab.

Der relative Winkel wächst strikt. Die Kompressionsschwelle an der Trennmarke liegt bei 0,05 bis 0,15 Millionsteln. Mit Toleranz 2·10⁻⁶ + rP, den Rotortempogrenzen und höchstens 5·10⁻⁸ Nachlauf liegt die Trennung zwischen 0,009778821617588 und 0,009839306036469. Die garantierte Ausgabe ist spätestens bei 0,00755 + 5·10⁻⁸ + 0,0022 = 0,00975005 vorhanden.

Die absoluten Zeithüllen von Trennung und Kontakt überlappen. Entscheidend ist der Abstand der Winkel auf **demselben** Rotor. Für den zeitlichen Vorsprung ergibt sich die Untergrenze

    (0,0002 − 2·10⁻⁶ − 2rP − 10⁻⁷)/10,001 − 5·10⁻⁸ > 0,000019727.

Der gemeinsame Phasenfehler fällt heraus. Die Trennung erfolgt also nach der gesicherten Ausgabe und vor jedem der beiden Kontakte. Beim Trennen liegen die Körper auf dem zentralen Plateau oder ausserhalb einer bereits durchlaufenen Rampe. Der erreichte konstante Potentialwert bleibt als gespeicherter Rest erhalten. Für Null endet die zentrale Reibung. Schaltung und Freigabe bleiben impulsfreie Modellannahmen. Nach der Trennung sind die Geschwindigkeitsgrenzen bis zum ersten Kontakt unverändert, eine erneute Kopplung an die Rampen ist nicht vorgesehen.
