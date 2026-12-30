# N916 · Wann wird ein Zeichen weitergegeben?

**Die bisherige Kette erzeugt parallele Anzeigen. Ein zusätzlicher mechanischer Wandler kann unter einer Schaltannahme drei Geschwindigkeitsbereiche wiederherstellen.** Eine wiederholte Übertragung auf weitere Empfänger bleibt offen. [Rechnung](regeneration.py) · [Grenzen](regeneration.json) · [Entscheid N913](N913.md).

## Was L bereits bei der Entscheidung an Y trägt

In der idealen Kette aus N913 kommt das Abgriffspaar an L nach dem Paar an Y. Über alle Profile liegen die Abstände zwischen 0,1475 und 1,5043 Millionsteln der Hilfszeit. Dennoch wurde das Signal schon vorher aufgebaut. Die Beträge der Beschleunigungen an L bleiben laut [Taylorrechnung](taylor.json) unter 340 in S und unter 248 in +. Vom gerichteten Nichtnullwert bei der späteren Abfrage ziehen wir deshalb höchstens 588 mal den maximalen Abstand ab. Schon beim Abschluss der Y-Abfrage beträgt der gerichtete synchrone Rohwert an L mindestens 0,019054 und liegt damit über der höchsten Schwelle 0,011660. Die Schranke verwendet die fehlerbehaftete Untergrenze auch für den darin enthaltenen synchronen Fall ohne Ablesefehler.

Bei konstantem Z und den beiden entgegengesetzten Startstörungen aus N906 bzw. N909 bleibt Y jeweils neutral. Bei synchronen Abgriffen an den jeweiligen Marken ist der Betrag an Y rund 0,000493 und an L rund 0,002899. Das Vorzeichen an L wechselt mit der Störung. Die Entscheidung an L bleibt neutral. In der Gleichung für die Kraft −160(y′−c₂)Ω₂ kommt das Symbol von Y gar nicht vor. Selbst eine falsch gespeicherte Y-Entscheidung würde die L-Bahn im idealen Modell unverändert lassen. Die Reihenfolge der Messungen beweist hier keine Übertragung des Symbols.

## Ein eigener mechanischer Kandidat nach N913

Der folgende Entwurf nutzt die beiden **bereits vorhandenen Messkörper von Y** aus [N915](messung.json), je mit Masse m = 10⁻¹⁰. Er verwendet ihre Relativlage q und Relativgeschwindigkeit u = q′ in der Orientierung S minus +. Er benötigt weder eine digitale Vorentscheidung noch eine Messung der winzigen Einzelimpulse. Die Körper laufen nach ihrem jeweiligen Kontaktende frei, bis beide Kontakte beendet sind. Dann soll eine lokale Verriegelung die innere Kopplung innerhalb von 5·10⁻⁸ freigeben. Wir setzen voraus, dass die Freigabe keinen zusätzlichen Impuls liefert.

Beide Kontaktenden sind am Ort Y verfügbar. Die Verriegelung müsste zwei unabhängige Endmeldungen speichern und beim Eintreffen der zweiten öffnen, auch bei umgekehrter Reihenfolge oder Gleichzeitigkeit. Das ist eine lokale UND-Bedingung. Die Abfrage, ihr Verzögerungsbudget und die Rückwirkung der Verriegelung sind **Annahmen**. Ihre mechanische Realisierung folgt nicht aus N915. Der neue Wandler wirkt nur auf die abgetrennten Messkörper. Er treibt das bisherige L nicht an.

Die folgenden Zahlen sind eine Konstruktion für die bereits bekannten Eingangsbereiche. Für Null gilt |u| ≤ 0,00096 und für aktive Eingaben 0,0093 ≤ |u| ≤ 0,025 mit dem richtigen Vorzeichen. Die N915-Hüllen schliessen die tatsächlichen Geschwindigkeiten ein, denn Ablesefehler null sind zulässig. Für den Startort gilt

    |q| ≤ 2(10⁻⁶ + 0,010·10⁻⁵) + 8·10⁻⁹ + 4·3·10⁻⁷ + 0,025·5·10⁻⁸
        = 3,40925·10⁻⁶.

Hier zählen beide freien Vorläufe, beide Kontaktpulse, der Lauf des früher gelösten Körpers mit Geschwindigkeit höchstens 4 während des Paarversatzes sowie die gemeinsame Laufzeit bis zur Freigabe. Das späteste Kontaktende ist 0,00755.

Auf jeder Seite liegt eine Rampe, die bezogen auf |q| bei 7·10⁻⁶ beginnt und bei 12·10⁻⁶ endet. Jede der vier Grenzen darf unabhängig um 10⁻⁶ abweichen. Die beiden Massen erfahren die Kräfte +m f und −m f. Daher ist u′ = 2f. Die Bewegung selbst bestimmt den Zweig.

| Bereich | Kraft pro Masse f |
|---|---|
| Zwischen den Rampen | −λu/2 |
| Auf einer Rampe | F sign(q) − F u abs(u)/V² |
| Hinter der Rampe | 0 |

Es gelten λ ∈ [398,402], F ∈ [995,1005] und V ∈ [0,0199 bis 0,0201]. Beide Rampen dürfen eigene konstante Kennwerte haben. Der Übergang ist ein idealer endlicher Kraftwechsel am Ort ohne Impulssprung. Für alle zugelassenen aktiven Eingaben erfolgen die Übertritte transversal.

## Fehler und Zeiten

Der Abstand zur jeweiligen Eintrittsfläche beträgt mindestens 2,59075·10⁻⁶ und höchstens 11,40925·10⁻⁶. In der Mitte gilt u(t) = u(0) exp(−λt). Bei Null ist der gesamte mögliche Weg kleiner als 2,413·10⁻⁶. Keine der beiden Rampen kann erreicht werden. Bei einem aktiven Eingang bleibt das Vorzeichen erhalten. Der zurückgelegte Weg bis t = 0,00172 wäre ohne Rampe selbst für λ = 402 und Startbetrag 0,0093 grösser als der maximale Eintrittsabstand. Es wird somit immer die richtige Rampe erreicht.

Für die zurückgelegte Rampenstrecke s und den Eintrittsbetrag b folgt aus der Kraft

    u²(s) = V² + (b² − V²) exp(−4Fs/V²).

Bis zum Erreichen von |u| = 0,018 oder bis zum früheren Austritt gilt für die Beschleunigung nach aussen mindestens 2·995·(1−(0,018/0,0199)²). Danach bleibt der Betrag mindestens 0,018. Mit einer Breite von höchstens 7·10⁻⁶ ergibt das eine Durchlaufzeit unter 0,000439. Schon die kleinste Breite 3·10⁻⁶ genügt zur Einengung des Austrittsbetrags. Die Rechnung begrenzt exp(−x) durch den Kehrwert der positiven Exponentialreihe bis Grad 19 für x ≥ 0.

| Eingang | Ausgang ab 0,0022 nach Freigabe bis H |
|---|---|
| Nein oder −50 | −0,0202 < u < −0,0198 |
| Null | abs(u) < 0,0004 |
| Ja, +50 oder +100 | 0,0198 < u < 0,0202 |

Die Bereiche liegen strikt innerhalb der jeweiligen Eingangsbereiche. Dieser Einschluss gilt für Geschwindigkeiten. Für die nächste Stufe wäre auch eine neue geeignete Relativlage erforderlich. Das Ergebnis kommt für den bisherigen L-Abgriff zu spät. Als Fehlerkontrolle ausserhalb der zugelassenen Box ergibt ein Start bei q = 8·10⁻⁶ auf der nominellen positiven Rampe trotz u = 0 ein falsches positives Signal. Die Lagepräparation ist somit wesentlich.

## Energie und verbleibende Grenze

Die Gegenkräfte erhalten den Gesamtimpuls. Die Relativenergie ist m u²/4. Auf der Rampe fällt die potentielle Energie um mFs. Die Wärmeleistung ist in der Mitte mλu²/2, auf der Rampe mF abs(u)³/V² und anschliessend null. Die zentrale Lage kann auf einem gemeinsamen Potentialplateau liegen, mit unabhängig tiefen Aussenseiten. Die Kräfte bleiben einzeln unter 3·10⁻⁷. Der Wärmezuwachs nach Freigabe beträgt höchstens 7,19125·10⁻¹³. Das sind Zusatzkosten zur N915-Rechnung, ohne die Verriegelung. Die Leistung der Rampe stammt aus ihrer Präparation. Bei der idealen Aktivierung auf dem Plateau kann der Potentialwert vor und nach dem Umschalten gleich gewählt werden.

Der relative Impulsbetrag bleibt unter oder gleich 2,5·10⁻¹². Die bisherige absolute Impulsauflösung von 10⁻⁵ kann weiter alle Zustände verdecken. Der Wandler zeigt eine **bedingte mechanische Wiederherstellung von Geschwindigkeitsbereichen**. Beladung eines Folgesystems, Wiederherstellung von Ort und Potential, Schalter und Wärmeabfuhr sind unbewiesen. Keine Rekursionsfreigabe.
