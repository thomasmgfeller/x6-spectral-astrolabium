# N930–N932 · Freier Speicher und elastischer Abruf

[Prüfplan](Pruefplan.md) · [Quelle](elastik.py) · [Fälle](elastik.json) · [Zweiter Weg](Reihe.md)

## Welche Grösse bleibt erhalten?

Nach Ende beider viskoser Kontakte ist das Paar B vom Sender getrennt. Es gibt im N923-Modell keine mittlere Reibung an B. Bis zum Einrücken gilt für jede Bahn

    q₂(t) = q₂(T) + u₂(T)(t−T),    u₂(t) = u₂(T).

Die frühere Versuchsänderung, bei der B eine zweite Dämpfungszone durchläuft, ist hier abgeschaltet. Der Impulsunterschied m u₂ bleibt erhalten. Der Weg wird vollständig mitgeführt. Das neue Paar C driftet bis zum Einrücken unabhängig mit seinen Startgeschwindigkeiten. Der Speicher braucht keine digitale Vorentscheidung.

## Lokale Freigabe im Modell

Die beiden Folger haben wie beim Vorgänger das Potential κ[θ−rψ−M−δ]₊²/2 im festen Gehäuse. Der Betrag F des Rotorgegenmoments ist κ mal die positive Kompression. Der Folger erhält rF, das Gehäuse (1−r)F. Aus |ψ″| ≤ ε bis H folgt |ψ| ≤ A = ε+H(η+Hε). Bei 9,94 < θ′ < 10,001 ist F ≤ κ(10,001H+2ε+rA−0,099340) und rF < ε. Die alte Summenlast plus beide neuen Gegenmomente bleibt unter 1,125·10⁻⁵. Beide alten Rechnungen erlauben 2·10⁻⁵. Das schliesst einen ersten Austritt aus. Die neuen Federn bleiben bis H angeschlossen. Die Kompression durchläuft den Schaltweg streng monoton.

Der Winkel bei Durchgang ist M+10⁻⁷ mit Fehler höchstens d=ε+rA+5·10⁻⁸. Für absolute Zeiten zählt zusätzlich der Rotorstartfehler ±ε. Für zwei Marken desselben Rotors entfällt er. Aus einem nominellen Abstand D > 2d folgt für die Zeitdifferenz

    (D−2d)/10,001 − ℓ ≤ Δt ≤ (D+2d)/9,94 + ℓ.

Das gilt zum Einschalten gegenüber jedem der beiden bisherigen Ausschalter bei 0,098012. Daher gilt es auch gegenüber dem späteren von beiden. Für die Untergrenze der Speicherzeit wird zusätzlich der grösste Nachlauf ℓ bei T abgezogen. Für das Ende der Übergabe an C kommt zum spätesten Ausschalten wiederum ℓ hinzu.

| Grösse | Nach aussen gerundeter Einschluss |
|---|---|
| Speicherung bis zum ersten Kontakt | 0,0001324657 bis 0,0001338740 |
| Dauer des elastischen Kontakts | 4,22857 bis 4,79950 Millionstel |
| Übergabe an C einschliesslich Nachlauf | 0,0099373057 bis 0,0099988128 |

Das Überlappen absoluter Zeitintervalle verschiedener Starts hebt die Reihenfolge auf einer einzelnen Bahn nicht auf. Nur die lokalen Ereignisse steuern den Versuch.

## Ein gemeinsamer elastischer Zweig

Auf getrennten Schienen werden die beiden Enden jedes Teleskops an den beiden Körpern seines Paars geführt. Der Weg eines Teleskops ist die Differenz der beiden Einzelwege. Somit kann jedes Paar eine eigene beliebige gemeinsame Geschwindigkeit innerhalb der alten Hüllen haben. Auf den Abgriff des einen relativen Weges wirkt die Übersetzung a, auf den anderen b. Beide Übersetzungen dürfen unabhängig voneinander abweichen. Die Auslöschung der gemeinsamen Bewegung folgt aus der angenommenen exakten Zweipunktgeometrie innerhalb jedes Teleskops. Zwei unabhängige Einzelgetriebe pro Paar mit eigener Fehlübersetzung wären ein anderes System.

Am lokalen Einschaltpunkt t₀ greift eine idealisierte stufenlose Kupplung an der augenblicklichen Stelle der beiden Wege. Eine masselose, in beiden Richtungen belastbare Feder ist vorher zwischen zwei Haltern geklemmt. Für die relative Federdehnung gilt während des Pulses

    h = h₀ + s a [q₂(t)−q₂(t₀)] − b [q₃(t)−q₃(t₀)].

Die Differenzen sind die seit dem Eingriff zurückgelegten Wege. Die Geometrie setzt Zugriff über den ganzen Schienenbereich und eine freie Wahl der Eingriffsstelle voraus. Die Eingangslagen werden weder überschrieben noch auf null gebracht. Nach dem Ausschalten halten die Klemmen beide erreichten Endlagen fest. Die Halter nehmen die entgegengesetzten Federkräfte auf, ohne weitere Arbeit bei Stillstand. Der verbleibende Federhub ist ein eigener Speicherzustand. Die Abschaltung trennt die Kraftübertragung für den Rest von H, es gibt keinen erneuten Eingriff. Beim Unterbruch bleiben die Klemmen durchgehend geschlossen und die Steuerung läuft unverändert.

Weder der masselose Abgriff noch die Klemmen benötigen im Modell einen Impulssprung. Endliche Trägheit der Kupplung, Klemmverluste, Spiel und die technische Ausführung des gemeinsamen Schalters sind damit nicht belegt. Es gibt einen einzigen Schaltvorgang pro Flanke, mit unabhängigen Fehlern der beiden Flanken. Das Modell enthält keine zwei separat zeitgesteuerten Federenden. Die neue Rotorlast stammt von beiden Federfolgern, nicht von einer mechanisch ausmodellierten Verbindung zur Klemme.

Aus dem Potential k h²/2 ergeben sich am ersten und zweiten Körper von B die Kräfte −s a k h und +s a k h, an C entsprechend +b k h und −b k h. Die beiden Mittengeschwindigkeiten bleiben erhalten. Für S=a²+b², ω²=2kS/m und die Zeit τ seit Einschalten gilt

    h″ = −ω² h
    h(τ) = h₀ cos(ωτ) + (s a u₂₀ − b u₃₀) sin(ωτ)/ω
    u₃(τ) = s ab(1−cos(ωτ)) u₂₀/S
             + [1−b²(1−cos(ωτ))/S] u₃₀ + 2kb h₀ sin(ωτ)/(mω).

Hier sind u₂₀ und u₃₀ die Werte bei t₀. Die entsprechende B-Gleichung folgt durch Integration mit Faktor −2sak/m. Die Kraft wechselt endlich beim Schalten. Bei offenen Anschlüssen bleibt C frei.

## Einschluss und Last

Bei ω zwischen 694700 und 705300 weicht der Endwinkel von π höchstens um z=0,243494 ab. Die π-Schranken folgen aus der Machin-Identität mit alternierenden Arkustangenssummen. Es gilt |sin| ≤ z und 2−z²/2 ≤ 1−cos ≤ 2. Der Verstärkungsfaktor hat wegen 2ab/S = 1−(a−b)²/S eine Untergrenze von 0,985128 und ist höchstens eins. Der Diagonalfaktor ist im Betrag höchstens eins. Der Gesamtfehler aus C-Start und Federfehler ist höchstens 2η+2k_max b_max ε z/(mω_min). Bei Kreuzung ändert sich das Vorzeichen des B-Beitrags. Die Fehler bleiben im selben Bereich. Bei verbundenem Zweig bleibt am B-Ausgang |u₂| ≤ 0,000509, denn sein Diagonalfaktor ist im Betrag höchstens |b²−a²|/S+z²/2.

Die konservierte innere Energie ist m(u₂²+u₃²)/4+k h²/2. Ihre Anfangsgrenze ergibt für alle Teilzeiten |u| ≤ 0,010123, |h| < 0,000020502 und jede Einzelkraft unter 2,537·10⁻⁷. Das gilt auch für die über die Klemmen gehaltene Dehnung. Die B-Mitte bleibt im Betrag unter 2,02, die C-Mitte bei höchstens η. Damit bleibt jede Einzelgeschwindigkeit unter 4 und jede Lage im zugänglichen Bereich ±0,041, selbst mit Vorlauf. Für B zählen ab T die volle Restzeit und für C bis zur Übergabe der freie Vorlauf und die gesamte Kontakt- und Nachlaufzeit. Daraus folgen

    |q₂| ≤ 4,890353·10⁻⁶ ab T bis H
    |q₃| ≤ 2,249088·10⁻⁶ im Übergabefenster.

Die engere Lagegrenze an C gilt am selben Ereignis wie die Geschwindigkeiten. Sie wird nicht bis H extrapoliert. Die Geschwindigkeitsbereiche in elastik.json sind bewusst äussere Grenzen. Die Energie kann die obere Geschwindigkeitsgrenze weiter verkleinern.

## Einzelergebnisse

Die Schlüssel in cases geben die zeilenweise Matrix und den nullbasierten Index des lexikographischen Kantentripels an. Die 45 Zeichen pro Eingabe stehen in der Reihenfolge freie Bahn, 0, −50, +50 und +100, darin jeweils erster und dann zweiter Übergang in der Reihenfolge direkt, getrennt, gekreuzt. Der zweite Index läuft am schnellsten. Abgleich mit graph.json und den geschwindigkeitsbasierten Richtungen von kontakt.json. Die Codes dienen nur zur Auswertung. Die Schaltung erhält keinen dieser Schlüssel.
