# N881 · Ein mechanischer Wandler am Anschluss W–Y

[Prüfplan](Pruefplan.md) · [Ausgangsgleichungen N876](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6e0e5fc33d18b0de7972dc02b4963f3b52ce6bbe/research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/pruefung/Stufe.md) · [Rechnung](motor.py) · [Referenz](Referenz.md)

## Was sich am Modell ändert

Die 216 Orte bleiben erhalten. Zwischen W und Y liegen drei parallele geteilte Orte. Deshalb hat W in der Y-Spalte den Schichtkoeffizienten −8. An **diesem bestehenden Paar** wird ein zusätzlicher mechanischer Koppler angenommen. Er greift auf die lokalen Relativgeschwindigkeiten seiner beiden Enden gegenüber derselben frei beweglichen Gegenmasse sowie auf den eigenen Drehimpuls zu. Er besitzt keinen Zugang zu Z, den Auswahlindizes, der Klasse oder einer Referenzbahn. Die neue Wechselwirkung setzt voraus, dass diese beiden Enden mechanisch zusammenwirken können. Sie ist nicht aus dem Koeffizienten −8 hergeleitet. Eine Beschränkung auf direkte Eltern würde den Koppler nicht zulassen.

Die Uhren bewegen sich in der Hilfszeit t auf fester Ordnung, Variante II mit vorgegebenem Λ = 0. Die idealen Schieber, die geschwindigkeitsabhängige Wechselwirkung und die dissipative Last sind Zusatzannahmen. Insbesondere ist der Wandler kein bewiesener Bestandteil der stationären X6-Wirkung. Die Positionen der freien Gegenmasse und die Rotorphase sind zyklisch, ihre Startwerte können einheitlich null sein. Sie sind keine Graphorte. Die übrigen Präparationen folgen dem [Prüfplan](Pruefplan.md).

## Interne Auslösung, Impuls und Leistung

Schreibe c für die Geschwindigkeit der Gegenmasse mit M = 1000, Ω für die Winkelgeschwindigkeit eines Rotors mit Trägheit eins und Q für die gespeicherte Wärme. Alle Translationen beginnen in Ruhe. An allen Eingaben gilt Q(0) = 0 und Ω(0) = 10. Die Anfangsenergie des Rotors beträgt 50 Hilfseinheiten. Für die Relativgeschwindigkeiten a = w′−c und b = y′−c setzt der Wandler die folgenden Zusatzkräfte und das folgende Drehmoment an.

    G_W = −a
    G_Y = −160 a Ω
    M c′ = −G_W − G_Y
    Ω′ = 160 a b
    Q′ = a²

Eine relative Bewegung bei W aktiviert die Kopplung kontinuierlich. Eine Ja-Nein-Entscheidung, eine Zeitvorgabe oder eine äussere Schaltfolge kommen im Gesetz nicht vor. Die Last bei W ist viskos. Die beiden anderen Leistungsgrössen sind durch eine schiefsymmetrische Matrix verbunden.

    (G_Y, Ω′) = 160 a (−Ω, b)
    b G_Y + Ω Ω′ = 0

Der Eingang a steuert diese Umsetzung. Die Kraft am Ausgang verändert ihrerseits die Bewegungen von Y und der Gegenmasse. Die Gegenmasse verändert a und b. Y wirkt zusätzlich über die Schichtkräfte auf W zurück. Alle drei Translationskräfte summieren sich zu null. Die Leistung an den drei Translationen ist

    w′ G_W + y′ G_Y + c M c′ = a G_W + b G_Y = −Q′ − (Ω²/2)′.

Somit ist die Energierichtung zustandsabhängig. Ein stärkeres **Differenzsignal** erfordert keine Nettoentladung des Rotors. Die Rechnung zeigt für die drei freien Fälle C am Ende Ω > 10. Der Rotor nimmt über die gesamte Zeit netto Energie auf. Durch die normale Drift kann er unter Last bremsen und je nach Profil unterschiedlich viel Energie speichern. Die Kopplung modelliert einen idealen Wandler ohne gesonderte Herstellungskosten und ohne Verzögerung. Eine physikalische Realisierung ist damit offen.

## Bewegung und Gegenkräfte

Die Buchstaben v,u bezeichnen die drei jeweils gleich präparierten ersten Schieber und Ausgänge, s,r die drei zweiten. Gleiche Koordinaten einer Gruppe bleiben durch Symmetrie und Eindeutigkeit gleich. Mit A = 137/2 und der bisherigen Gewichtsskala L = 280576/531 gilt m = L mal Gewicht. Die aktiven Schichtspalten und die Summen ihrer Abstände lauten

    m_W = A + 3(w−u)² − 8(w−z)²,   F_W = 3(w−u) − 8(w−z)
    m_s = A + (s−w)² − 27(s−u)²,   F_s = (s−w) − 27(s−u)
    m_Y = A + 3(y−r)² − 8(y−w)²,   F_Y = 3(y−r) − 8(y−w).

Die Schichtgrössen F sind von den Wandlerkräften G zu unterscheiden. An einem neuen Schieber gibt es je drei ältere U-Ausgänge mit Koeffizient −9. Je älterer Ausgang erhält den Rückbeitrag von drei Schiebern. Die vollständigen Gleichungen des mechanischen Teils ab u sind

    u″      = m_W(w−u) − 27 m_s(s−u)
    w″      = −m_W F_W + 3m_s(s−w) − 8m_Y(y−w) + G_W
    1000 s″ = −m_s F_s
    r″      = m_Y(y−r)
    y″      = −m_Y F_Y + G_Y.

Für die bereits vorhandenen Spalten siehe [N871](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6e0e5fc33d18b0de7972dc02b4963f3b52ce6bbe/research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/pruefung/Algebra.md). Die drei ausgewählten X mit x = T+h, Z und die drei v erfüllen weiterhin

    h″      = −16m_X h + m_Z(z−x) − 27m_v(v−x)
    z″      = −m_Z F_Z + 3m_v(v−z) − 8m_W(w−z) + G_Z
    1000 v″ = −m_v F_v.

Die sechs ungewählten X bleiben bei T. In A und B ist G_Z die Differenz von 2β und der inneren Z-Reaktion. In C verschwindet G_Z. Die 198 Stammhalter tragen die entgegengesetzten Gesamtreaktionen ihrer Orte. Ihre Summe sei G_S. Sie wirken bei Geschwindigkeit null. Der Eingangsschieber v bleibt ungestützt. Dasselbe gilt für u, s und r.

Sei V das reduzierte Potential mit Beiträgen m²/4 − L²/256 je variierter Spalte. Die fest gewichteten Stammbeiträge ändern sich nicht. Die Übersetzungssymmetrie der Abstände und die paarweisen Kräfte liefern mit allen Vielfachheiten

    P = 3h′ + z′ + 3000v′ + 3u′ + w′ + 3000s′ + 3r′ + y′ + M c
    P′ = G_S + G_Z
    2K = 3h′² + z′² + 3000v′² + 3u′² + w′² + 3000s′² + 3r′² + y′² + M c²
    (K + V + Ω²/2 + Q)′ = G_Z z′.

Die Bilanz folgt direkt aus den Gleichungen. Wandler- und Schieberkräfte sind innere Kräfte. Die Halter übertragen Impuls ohne ideale Haltearbeit. Der Z-Antrieb kann in den vorgeschriebenen Versuchen Arbeit leisten. In C bleibt die Summe der vier Energiebeiträge erhalten.

## Identische Eingänge und gemeinsame Referenz

Bei vorgegebenem z sind die Gleichungen für (u,w,s,r,y), ihre Geschwindigkeiten sowie c, Ω und Q geschlossen. Weder die Werte von v und X noch die Stammreaktionen treten darin auf. Die Geschwindigkeitskraft ist polynomial, ebenso der Rest des Feldes nach Einsetzen der Gewichte. Die Anfangsdaten des geschlossenen Teils sind identisch. Lokale Eindeutigkeit und die in N882 gesicherte Fortsetzung beweisen **exakte Gleichheit** der Ausgänge bei gleicher Vorgabe im ganzen Intervall. Das schliesst β = 0 ein. Entsprechend genügt eine gemeinsame Nullbahn im aktiven Aufbau für die Referenzwerte beider Uhren. Die Referenz steuert den Wandler nicht.

Für die Nennstarts in den 15 Kombinationen aus Profil und Versuch ergeben die Röhren aus [motor.json](motor.json) folgende aufgerundete Betragsgrenzen bis 0,010.

| Grösse | Betrag unter |
|---|---:|
| Eingangslast G_W | 0,031 |
| Ausgangskraft G_Y | 49 |
| Kraft auf die Gegenmasse | 49 |
| Rotordrehmoment | 0,254 |
| Gesamtkräfte auf W und Y, jeweils | 28 |
| Z-Steuerung | 361 |
| Wärme | 0,0000024 |

Die Drehgeschwindigkeit liegt zwischen 9,99 und 10,002. Die Lastgrenze gilt für den geprüften Zeitraum. Das polynomiale Gesetz besitzt keine globale Sättigung. Ein Fortbetrieb oder Rücksetzvorgang ausserhalb des Zeitfensters folgt daraus nicht.

## Bedeutung der Verstärkung

Die technische Eingabe ist die **wirkliche** Geschwindigkeit am mechanischen Anschluss. Ausgelesen wird die Uhränderung relativ zur gemeinsamen Nullbahn. Für den Kontrast zwischen Signal und Nullbahn gilt bei nichtverschwindender Z-Startbeschleunigung δw = B t⁴ + O(t⁵). Denn die zweite Ableitung von w hängt direkt von z ab und dessen Änderung beginnt quadratisch. Die Kopplerbeiträge zur Differenz setzen erst über δw′ in Ordnung drei ein. Die Differenz von c beginnt daher in Ordnung vier. An Y liefert die Geschwindigkeitskraft im Unterschied zur Nullbahn den führenden Term −1600·4B t³. Zweimalige Integration ergibt

    δy = −(1600/5) B t⁵ + O(t⁶).

Diese lokale Entwicklung motiviert die Wahl der Kopplung. Sie beweist keine Verstärkung auf einem endlichen Zeitfenster. Die dafür erforderlichen gleichzeitigen Vergleiche beider Kontraste und ihrer Geschwindigkeiten werden in N882 unabhängig eingeschlossen.
