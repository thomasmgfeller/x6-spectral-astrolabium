# N936 · Welche Zustände sind bis H erneut nutzbar?

[Beschluss](N933.md) · [Prüfquelle](nutzung.py) · [Einschlüsse](nutzung.json)

**C bleibt bis H in der Eingangsbox. Kein aktiver Fall erreicht eine neue Regeneration.** B läuft nach der Übertragung relativ langsam, kann aber die zulässige Eingangsposition verfehlen. Die beiden Paare spielen unterschiedliche Rollen.

## C als Eingang und als möglicher Wandler

Gegenstand ist der feste N933-Versuch mit der bisherigen idealen Schaltung. Ab einem beliebigen zulässigen Übergabezeitpunkt an C vergleichen wir freien Lauf mit der bedingten Aktivierung eines weiteren Wandlers wie in N916. Für diesen zweiten Versuch setzen wir die impulsfreie Freigabe, beide unabhängig vorbereiteten Rampen, unveränderte Toleranzen und ein eigenes Wärmereservoir mit Startwert zwischen 0 und 10⁻⁶ voraus. Die Kontaktfeder bleibt bei ihrer Enddehnung festgehalten und greift nicht erneut ein. Es wird keine Wiederherstellung der realen Schalter angenommen.

Bis H = 0,010 bleiben zwischen 1,18722 und 62,69424 Millionstel Modellzeit. Die früheste Rampenkante liegt bei |q₃| = 6·10⁻⁶. Aus der Übergabe mit |q₃| ≤ 2,249088·10⁻⁶ fehlen mindestens 3,750912·10⁻⁶. Bis zur ersten Kante gilt entweder u₃′ = 0 oder u₃′ = −λu₃ mit 398 ≤ λ ≤ 402. Bei Anfangsbeträgen bis 0,010216734 reicht die Zeit damit höchstens für 0,640531·10⁻⁶ Weg. Ein erster Kontakt mit der Rampe ist ausgeschlossen. Das aktive Ausgangsband ab 0,0198 wird nie erreicht.

Für die Frage, ob die **Eingangsbox** bis H erhalten bleibt, benutzen wir die engere untere Aktivgrenze aus dem [analytischen Beweis](elastik.json). Die im Beschluss gemeinsam angegebenen gerundeten Grenzen beider Methoden allein wären hier zu weit. Mit t seit Freigabe gilt für aktive Eingaben in der richtigen Orientierung

    |u₃(t)| ≥ 0,0096361822 · (1 − 402t) > 0,00939332.

Der Betrag bleibt neutral höchstens 0,000316734. Das gilt auch für unterbrochene Verbindungen. Die Lage bleibt in allen Fällen unter 2,889619·10⁻⁶. Die zusätzliche Gegenkraft mλ|u₃|/2 ist je Körper kleiner als 2,054·10⁻¹⁰. Der Betrag der Impulsänderung bleibt unter 1,288·10⁻¹⁴. Die Wärmeleistung mλu₃²/2 liefert bis H weniger als 1,316·10⁻¹⁶ Zusatzwärme. Die beiden Kräfte erhalten die Bewegung der Mitte. Das vorbereitete Potential wird nicht genutzt.

## Restzustand an B

Bei verbundenem Federzweig ist der Faktor der Anfangsgeschwindigkeit von B im Ausdruck für u₂ nach dem Kontakt

    1 − a²(1−cos φ)/S = (b²−a²)/S + a²(1+cos φ)/S,    S = a²+b².

Mit ρ = (1005²−995²)/(2·995²), z als Obergrenze für |φ−π| aus [N932](Elastik.md) und 2a²/S ≤ 1+ρ bleibt der Betrag des Faktors unter ρ+(1+ρ)z²/4. Hinzu kommen der C-Startbeitrag bis 2η und der Federbeitrag bis 2·1005·k_max·ε·z/(m·694700). Somit bleibt |u₂| nach dem Ausschalten bis H unter 0,000360219, sogar im engeren neutralen Geschwindigkeitsbereich. Bei unterbrochenem Federzweig behält B dagegen seine bisherige Geschwindigkeit.

Für den [positiven Zeugen](Grenze.md) 003120210/64 mit beiden direkten Verbindungen liegt q₂ bereits beim Einrücken bei mindestens 3,506086·10⁻⁶. Dazu kommen im ungünstigsten Rücklauf zwei mögliche Verkürzungen. Während des Pulses begrenzt das Energieresultat aus N932 den Weg auf 0,048582·10⁻⁶. Nachher verbleibt ein Weg von höchstens 0,022584·10⁻⁶. Selbst wenn beide Wege vollständig nach innen weisen, ergibt sich

    q₂ ≥ 3,434920·10⁻⁶ > 3,40925·10⁻⁶

vom Einrücken bis H. Damit ist für B die direkte Wiederverwendung als neutraler Eingang innerhalb der bekannten Box widerlegt. Die innere Sicherheitsgrenze 10⁻⁵ bleibt eingehalten. Diese Rechnung betrifft die unveränderte Mechanik ohne zusätzliche Rückführung. Auch für C ist mit dem Erhalt der Eingangsbox allein weder ein weiterer Speicherzyklus über 0,000132 noch die Wiederverwendung des elastischen Zweigs bewiesen. Schon die verbleibende Zeit ist dafür zu kurz.
