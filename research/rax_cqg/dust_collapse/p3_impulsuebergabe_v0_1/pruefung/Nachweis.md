# X6 · Impulsübergabe an einen weiteren Freiheitsgrad

## 1 · Was nach dem Ausschalten übrig bleiben soll

Am laufenden Schnitt nach den Ereignissen 8, 9 und 10 befindet sich ein Rotor mit negativem Materialimpuls P₀ an der Adresse 10. Der Rotor ist von dem bereits festgeschriebenen Materialwert an Ereignis 10 zu unterscheiden. Gesucht wird eine lokale Übertragung, die den Betrag des Rotorimpulses nach dem vollständigen Rückweg des Schalters verkleinert und die fehlende Menge auf einem weiteren Freiheitsgrad nachweist.

In #556 war der Winkel des Arbeitsrotors zyklisch und es wirkte kein zusätzliches Drehmoment. Mit dem mechanischen Impuls Π = P + sJ führte die Rückkehr zu s = 0 zwangsläufig zu Π = P. Jeder Zusatz, der die einzelnen kanonischen Impulse unverändert lässt und dieselbe Kopplung am Anfang und Ende hat, teilt dieses Problem.

**Konstruktion.** Wir ergänzen genau einen beweglichen Empfänger mit Winkel ψ, Trägheit eins und Impuls r = ψ̇. Er beginnt leer. Eine einseitige lokale Reibkupplung übt entgegengesetzte Drehmomente auf den Arbeitsrotor an 10 und den Empfänger aus. Sie ändert die einzelnen kanonischen Impulse. Ihre Summe bleibt erhalten. Die Reibkupplung, ihre Kennlinie und ihre Kosten sind neue physikalische Annahmen.

Die beiden Widerlegungsmöglichkeiten sind getrennt. Wenn nach einer Periode der Empfänger wieder leer ist, misslingt die Übergabe. Wenn der Vorrat Energie verliert, misslingt die positive Rückgewinnung. Eine erfolgreiche Übergabe allein garantiert keinen Energiegewinn.

## 2 · Eingänge, Ordnung und Feldwirkung

Alle Eingangszustände werden aus dem unveränderten Paket #556 übernommen. Die 8 Präparationen kombinieren N25 und N26 mit je vier früheren Einstellungen. Zu jeder Präparation gehören sieben frühere Feldregeln. Für N25 gibt es vier, für N26 sechs zulässige Mengen direkter Vorgänger mit 10 als einem ihrer Elemente. So entstehen 280 Bereiche. Die drei früheren Lasten können darin unabhängig zwischen −10⁻⁶ und +10⁻⁶ liegen. Die frühere Zeit an Ereignis 21 wird hier übernommen. Die dortige Wurzelwahl ist Bestandteil der früheren Präparation.

Für die neue maximale Zelle X wird die gesamte nach unten abgeschlossene Vergangenheit ihrer direkten Vorgänger vereinigt. Ein gemeinsamer Vorfahr zählt genau einmal. Die Koeffizienten cₐ sind 1, −9, 16, −8 bei 0, 1, 2, 3 Zwischenereignissen und sonst null. An 10 kommt der bekannte Trägerzusatz 3/2⁴⁰ hinzu. Das Material und die passive Marke gelangen allein über 10 zu X. Die Seitenzweige liefern zeitliche Beiträge. Es wird kein alter Materialweg erneut optimiert. Das mechanische Drehmoment am Speicher ist kein neuer Staubstrom.

Wir verwenden u als festen Materialwert an 10, S = w₇, H = κm, d = t_X−t₁₀, v = w/S−1, z = (d,v,U) und ρₐ = t₁₀−tₐ. Damit gilt

    M₁ = Σ cₐ(d+ρₐ)                 M₂ = Σ cₐ(d+ρₐ)²
    p = κ(U+1−d)                    b = κ(U−v)
    μ = H(U−u)                      ℓₐ = −cₐ w(d+ρₐ)

    G = −w(19+M₂)/2 + H(U−u)²/2 − [p²+b²]/(2κ).
    ∇G = (p−wM₁, b−S(19+M₂)/2, μ−p−b).

Am freien Start ist ∇G(z₀) = 0. Es wird geprüft, dass X nach allen direkten Vorgängern liegt und 0 < w < 1 gilt. Die vier gesperrten Bereiche sind N25 mit den Vorgängern 10 und 24 und der früheren Regel Eingang. Sie erhalten keine mechanische Fortschreibung. Beim Einschalten sind alle übrigen 276 Zellen noch offen.

Für den Geschwindigkeitsanteil der Wirkung benutzen wir wie in #556 die negativen Eingangsableitungen von G und je einen Gegenrotor. Der Stern bezeichnet diesen Gegenrotor.

    Jₜₐ = ℓₐ + p·1[a=10]           Jₜ* = wM₁−p
    Jᵤ₁₀ = μ                       Jᵤ* = −μ
    C(z) = (Σ ℓₐ² + p² + μ²)/(4H).

C ist die positive Spannenergie der Kontaktfedern. Die übrigen Übersetzungen sind null. Die J-Summe jedes Sektors verschwindet für jeden Feldwert, auch abseits des freien Zustands. Der Gegenrotor im Zeitsektor bleibt deshalb in der Rechnung.

## 3 · Periodischer Schalter mit eigenem Antrieb

Zwei gegenläufige Schwungräder der Trägheit 2 haben die Impulse +q und −q. Sie speichern V = q²/2 und tragen zusammen keinen Drehimpuls. Ihr relativer Winkel φ bewegt sich mit φ̇ = q > 0. Eine Periode besteht aus einem halben Umlauf dieses Winkels. Zwei gleiche Profile liegen um π versetzt auf dem Rad. Der zusätzliche freie Bogen verhindert, dass ein Weg von drei Radiant versehentlich mit einer geschlossenen Umdrehung identifiziert wird.

Für 0 ≤ x ≤ 1 seien S₁(x) = 10x³−15x⁴+6x⁵ und B(x) = 64x³(1−x)³. Mit ξ = φ modulo π lautet der Weg einer Periode

| Winkelabschnitt | s | h | g | Bedeutung |
|---|---|---|---|---|
| 0 bis 1 | S₁(ξ) | B(ξ) | 0 | Schalter und Felder belasten |
| 1 bis 2 | 1 | 0 | B(ξ−1) | Empfänger kuppeln und wieder lösen |
| 2 bis 3 | S₁(3−ξ) | B(3−ξ) | 0 | Mit neuer Belegung zurückstellen |
| 3 bis π | 0 | 0 | 0 | Frei auslaufen |

Die Kennlinien und ihre ersten beiden Ableitungen schliessen stetig an. Ein einzelner lokaler Kontakt bleibt im Versuch für einen relativen Umlauf verfügbar. Es gibt keine Zeitliste für die Übergabe. Der durch die Bewegung erreichte Winkel steuert das Profil. Die Startlage am Beginn eines offenen Kontakts ist eine Präparationsbedingung. Die Auswahl und Freigabe eines solchen Kontakts ist nicht aus dem Feldgesetz hergeleitet.

Die erweiterte konservative Lagrangefunktion mit allen bisherigen Arbeits- und Gegenrotorwinkeln θ ist

    ℒ = (‖θ̇‖² + φ̇² + ψ̇²)/2 − Λ[G(z)−G(z₀)]
        − s J(z)·θ̇ − h[C(z)+1] − g.

Die beiden Einserbarrieren werden vorübergehend gespannt und wieder entspannt. Die Gewichtung Λ beträgt H oder 4H. Die Energie für die erstmalige Entstehung der Zelle wird durch die Wahl des Differenznullpunkts G(z₀) nicht bestimmt. Die Bilanz gilt ab dem freien Start derselben Zelle.

Für P = θ̇−sJ und Π = P+sJ lautet die momentane Energie ausserhalb des Schwungrads und der Wärme

    Ψ = Λ[G(z)−G(z₀)] + ‖Π‖²/2 + r²/2 + h(C+1) + g.

Bei jeder Belegung und jedem Winkel lösen wir simultan

    Λ∇G + s(DJ)ᵀΠ + h∇C = 0.

Der Ansatz ist algebraisch in d, v, U. Diese drei Grössen haben keine eigene Trägheit. Ihr kompletter Rückwirkungsterm wird beibehalten, auch während der Beladung des Empfängers und beim Rückweg. Dazu werden die drei in #556 hergeleiteten impliziten Zeilen bei aktualisiertem P gelöst. Die positive Kontraktionsprüfung der Gleichungen ist kein dynamischer Stabilitätsbeweis für zusätzliche, träge Felder.

## 4 · Das lokale Gesetz, das den Rückweg übersteht

Schreibe [x]₊ = max(x,0). Als dissipative Funktion wählen wir

    ℛ = (γ/2) g(φ) [ψ̇−θ̇ᵤ₁₀]₊²,      γ = 4.

Die verallgemeinerten Kräfte sind die negativen Geschwindigkeitsableitungen. Für δ = r−Πᵤ₁₀ folgt

    T = γ g [δ]₊,       Ṗᵤ₁₀ = T,        ṙ = −T.
    Q̇_Reib = γ g [δ]₊² ≥ 0.

Die dissipative Funktion hängt vom Winkel φ, aber nicht von seiner Geschwindigkeit ab. Sie erzeugt kein zusätzliches direktes Moment am Schwungrad. Die Kosten der Betätigung stehen separat in der Barriere g und dem Verlustgesetz des Antriebs. Die Wahl einer einseitigen Kennlinie modelliert einen Freilauf. Sie gibt keine gewünschte Impulsmenge vor.

Mit dem kumulierten Betrag a = −r gilt jederzeit Pᵤ₁₀ = P₀+a. Alle anderen kanonischen Arbeitsimpulse bleiben konstant. Die Summe der mechanischen Impulse einschliesslich Empfänger bleibt erhalten, weil die Summen über J verschwinden und die beiden neuen Momente einander aufheben. Der Ortswert an 10 bleibt unverändert.

Am Periodenende sind s = h = g = 0. Die freie Lösung ist wieder z₀. Also gelten exakt

    Πᵤ₁₀ = P₀+a,           r = −a,           E_R = a²/2.

Ein freier, verlustlos gelagerter Empfänger behält r für beliebig lange Zeit. Sein Winkel läuft weiter. Auch bei einer zweiten Aktivierung kann a nur steigen. Der Impuls bleibt nach dem Öffnen ohne gespeicherte Federverformung und ohne statische Haltekraft bestehen. Lagerreibung, ein externes Gegenmoment oder eine spätere Entnahme würden diese Aussage ändern.

## 5 · Welche Energie wohin fliesst

Die Wärme Q₀ aus den drei früheren Kontakten bleibt gebucht. Sie ist die Summe ihrer Spannenergien geteilt durch 16. Der anfängliche Vorrat ist V₀ = 64−Q₀−‖P(0)‖²/2. Zusätzlich zur einseitigen Reibkupplung gilt das folgende Verlustgesetz je Winkeleinheit. Der Strich bezeichnet die Ableitung nach φ.

    D = (|s′| + |g′| + C(z)[−h′]₊)/16
    q̇ = −s′Π·J − h′(C+1) − g′ − D
    Q̇ = qD + γg[δ]₊².

Die Abhängigkeit von C und J von den Feldern ist bereits in ∇Ψ = 0 enthalten. Differenzieren ergibt

    Ψ̇ = q [s′Π·J + h′(C+1) + g′] + Πᵤ₁₀ T − rT
       = q [s′Π·J + h′(C+1) + g′] − γg[δ]₊².

Damit ist die vollständige Energiebilanz des definierten lokalen Systems an jedem Zwischenpunkt

    V + Ψ + Q₀ + Q = 64.

Der Schlupf erwärmt den Kontakt auf Kosten der beiden beteiligten Rotoren. Ein zweiter Abzug derselben Wärme am Schwungrad wäre eine Doppelzählung. In jeder Periode betragen die gesamten Änderungen von s und von g im Betrag jeweils 2. Deshalb werden genau 1/4 Einheiten Schaltwärme erzeugt. Die beiden abfallenden h-Flanken kosten zusätzlich das Integral von C[−h′]₊/16. Die erste und zweite Feldrampe müssen dabei mit unterschiedlicher Beladung ausgewertet werden.

### Exakte Reduktion während der Übergabe

Im Mittelteil ist s = 1 und h = 0. Der Summand g ist unabhängig vom Feld. Der stationäre Feldwert hängt bei unveränderten Eingängen nur von a ab. Bezeichne ihn mit z(a), den entsprechenden Materialimpuls mit μ(a). Dann gilt

    δ(a) = −P₀−2a−μ(a).
    F(a) = Ψ(z(a),P(a),−a,φ) − g(φ).
    F′(a) = P₀ + 2a + μ(a) = −δ(a).

Hier steht der Strich für die Ableitung nach a. Die Feldableitungen entfallen durch Stationarität. Von a₁ bis a₂ beträgt die Reibwärme exakt F(a₁)−F(a₂) = ∫δ(a) da. Die Rotorarbeit des dissipativen Moments kompensiert diese Wärme auch lokal. Auf dem gesamten Mittelteil gilt also mit V₁ als Vorrat nach dem Vorlauf

    V = V₁ − g − TV(g)/16.

TV(g) ist die bis zum aktuellen Winkel durchlaufene Gesamtvariation. Auf der steigenden Seite ist sie g, auf der fallenden Seite 2−g. Die grösste Zwischenbelastung beträgt 17/16, der bleibende Anteil 1/8. Der Drehwinkel folgt autonom aus q = √(2V). Es gibt keinen von aussen festgelegten Momentenverlauf.

### Bilanz nach n vollständigen Perioden

Mit a als Gesamtübertragung seit dem unbeladenen Start und Q_F als kumulierter Federwärme gelten

    A₁₀ = −P₀a − a²/2                 Energieabgabe von Kanal 10
    E_R = a²/2                        Energie des Empfängers
    Q_Reib = −P₀a − a² − ∫₀ᵃ μ(y) dy
    ΔV = ∫₀ᵃ μ(y) dy − n/4 − Q_F
    A₁₀ = E_R + Q_Reib + n/4 + Q_F + ΔV.

Alle anderen Arbeitsrotoren haben ihre anfänglichen mechanischen Impulse zurück. Die Feldenergie im Endzustand ist relativ zum Start null. Die Formel gilt bei Wiederholung am selben offenen X mit derselben Kennlinie und denselben Eingängen. Sie zeigt, warum die Energieabgabe an 10, die Energie im Empfänger und die Rückgewinnung im Vorrat getrennt zu messen sind.

**Kontrollversuch.** Für γ = 0 bleibt der Empfänger leer. #556 liefert die beiden Flanken und den Rückweg bei fester Belegung. Die zusätzliche Einserbarriere kostet 1/8 pro Periode. Insgesamt sinkt V um mehr als 0,250 und weniger als 0,251 pro Periode. Entfernt man stattdessen die Übersetzung J vollständig, kann die Reibung weiterhin Impuls verschieben. Ohne eine vom Rotorzustand abhängige Feldkopplung entfällt die positive Arbeit am Vorrat.

## 6 · Warum die Übergabe vor der vollständigen Entladung endet

Die Feldrechnung verwendet die drei Koordinaten x = (p,b,μ) mit U = u+μ/H, d = 1+U−p/κ, v = U−b/κ. Der Fixpunkt x = B(x,a) ist die Umstellung der stationären Feldgleichungen aus #556, Abschnitt 4. Der Materialimpuls an der Adresse 10 wird dort überall durch P₀+a ersetzt. Für die ganze Parameterbox

    0 ≤ a ≤ 4,     0 ≤ s,h ≤ 1,     |p| ≤ 4, |b| ≤ 3, |μ| ≤ 12

werden Selbstabbildung und Kontraktion mit einer Lipschitzschranke L < 0,02 in der Maximumsnorm geprüft. Dies gibt einen eindeutigen stetigen Ast innerhalb dieser Box. Die Invertierbarkeit von 1−DₓB folgt aus L < 1. Aussagen über entfernte andere Lösungen sind damit nicht verbunden.

Im Mittelteil ist der explizite a-Anteil der Fixpunktabbildung besonders einfach. Für f = Λ/H gilt

    ∂ₐB = (0, 0, −1/(f+2)).
    x′ = DₓB x′ + ∂ₐB,      ‖x′‖∞ ≤ 1/[(f+2)(1−L)].

Die Programme verfeinern diese Schranke dreimal mit den produktspezifischen Ableitungsgrenzen jeder Zeile. Die dritte Komponente liegt für f = 1 zwischen −0,333631 und −0,333036, für f = 4 zwischen −0,166961 und −0,166372. Auf dem gesamten geprüften Übergabebereich gilt daher

    −1/2 < μ′ < 0,      −2 < δ′ = −2−μ′ < −3/2.

Bei a = 0 ist der Schlupf positiv und bei a = 4 negativ. Es gibt genau eine Nullstelle a* dazwischen. Für die aktiven Abschnitte sei λ das integrierte Mass ∫γg dφ/√(2V). Dann gilt

    da/dλ = δ(a),          dδ/dλ = −[2+μ′(a)]δ.

Daraus folgt δ > 0 bei endlicher Aktivität. Jede vollständige Periode mit positivem Vorrat erhöht a strikt, ohne a* zu erreichen. Der Empfänger nimmt den Impuls auch beim zweiten Durchgang in dieselbe Richtung auf. In den Ruheabschnitten ist a konstant. Über beliebig viele solche Perioden am selben Kontakt gilt, solange sie überhaupt durchlaufen werden können,

| Skala | Schranken für den Gleichgewichtsbetrag a* | Obergrenze des entladbaren Anteils |
|---|---:|---:|
| Λ = H | 2,303 bis 3,018 | unter 42,5 % |
| Λ = 4H | 2,568 bis 3,769 | unter 53,1 % |

Die Kapazität von vier Impulseinheiten, entsprechend acht Energieeinheiten im Empfänger, wird somit nicht erreicht. Die Gleichgewichtsschranken sind keine Vorhersage, dass der Vorrat eine beliebige Anzahl von Perioden erlaubt. In beiden Varianten bleibt ein negativer Restimpuls an 10.

### Eine Grenze, die keine Wahl der Kupplungsdauer behebt

Falls μ′ ≤ −β < 0, ist die Arbeit bis a höchstens μ(0)a−βa²/2. In N26 bei Λ = 4H mit den Vorgängern 10 und 25 gilt μ(0) < 0,211901 und β > 0,1663729. Das Maximum dieser Parabel ist kleiner als 0,135. Schon für n = 1 sind die unvermeidlichen Schaltverluste von 0,25 grösser. Die 28 zugehörigen Bereiche haben deshalb bei diesem Weg **für jede Kupplungsdauer und jede nichtnegative Kupplungsstärke** ein Energiedefizit, sofern der gleiche stationäre Ast und das gleiche Verlustgesetz gelten.

Verwendet man zusätzlich die individuelle Obergrenze für a*, bleibt die gesamte erreichbare Arbeit in allen Bereichen bei Λ = H unter 6,658 und bei Λ = 4H unter 5,620. Spätestens ab 27 beziehungsweise 23 solchen Perioden kann die kumulierte Vorratsänderung gegenüber dem Start folglich nicht positiv sein. Das sind obere Grenzen aus der Bilanz. Ausgerechnet werden zwei Perioden. Die Zeit kann eine Fortsetzung bereits viel früher ausschliessen.

## 7 · Kausalität und die richtige Stelle für die Sperre

Die einzige aktive Wechselwirkung liegt am laufenden Schnitt. Benötigt werden die bereitgestellten früheren Werte, ihre Ordnung, die Zustände der mitgeführten Rotoren, die neue Zelle im noch offenen Zustand und der relative Winkel. Die Rechnung benutzt keine gemessene spätere Zeit, keine Korrektur einer abgeschlossenen Kante und keinen rückwirkenden Kraftstoss auf ein früheres Ereignis. Relativbewegung und Feldgleichungen bestimmen die Übergabe. Der Empfänger ist lokal am selben Kontakt verfügbar. Für eine räumlich verteilte Apparatur müsste die Anlieferung der erforderlichen Informationen separat modelliert werden.

**Ordnung.** Vor dem Einschalten berechnet man aus den Eingängen die freie Lösung z₀ und den Abstand Δ = t_X(z₀)−max tₐ zu den direkten Vorgängern. Bei Δ ≤ 0 bleibt der Kontakt gesperrt. Während beider Perioden muss der vorläufige Abstand immer positiv bleiben. X wird erst nach vollständigem Rückweg mit z₀ festgeschrieben. Bei freiem Auslauf gilt bereits z = z₀. Ein späteres Ändern von X für die zweite Periode ist nicht erforderlich.

**Laufzeit.** Die mechanische Dauer bis zum Ende der n-ten Periode ist τₙ = ∫₀ⁿπ dφ/√(2V). Sie umfasst den freien Winkelrest π−3 jeder Periode. Sei ρ die Anzahl von Feldzeiteinheiten pro mechanischer Zeiteinheit. Startet das Gerät beim spätesten Vorgänger, gilt als erforderliche Endbedingung ρτₙ ≤ Δ. Der Datensatz gibt Δ/τₙ als Schwelle aus. Die stärkere Freigaberegel vergleicht die obere Dauer mit dem kleinsten vorläufigen Abstand über den gesamten Weg. Sie vermeidet auch ein Überholen der noch beweglichen Feldzeit während der Rechnung.

Die Auswertung prüft vor der Freigabe den gesamten vorgesehenen Weg anhand von Einschliessungen aus den Eingangsdaten. Ein zu kurzes Fenster sperrt das angeforderte Gesamtprogramm. Der Kontakt wird in diesem Fall gar nicht gestartet. Die mathematisch weitergerechneten Werte sind dann Diagnosen und werden nicht nachträglich zurückgebucht. Wenn nur eine Periode angefordert ist, gilt ihre eigene Bedingung. Eine zusätzliche technische Rechen- oder Transportzeit ist im Modell null gesetzt. Bei einer bekannten Latenz wäre sie dem Zeitbedarf hinzuzurechnen.

| Hypothese ρ = 1 | Eine Periode | Zwei Perioden im selben Fenster | Davon mit positivem Gesamtgewinn |
|---|---:|---:|---:|
| Λ = H | 252 | 252 | 252 |
| Λ = 4H | 252 | 224 | 224 |

Die 24 zulässigen Bereiche in N25 mit 10 und 24 sind bereits für eine Periode zu knapp. Bei Λ = 4H reichen die Fenster in N26 mit 10 und 25 für eine, aber nicht für zwei Perioden. In den übrigen Fällen übersteigt der kleinste vorläufige Abstand die obere Gesamtdauer um mehr als 0,032 beziehungsweise 0,00089. Zwölf zunächst unklare Intervalle wurden mit feineren Feldrampen entschieden. Zum Vergleich reichen bei ρ = 0,1 die 276 geordneten Fenster für beide Perioden und beide Skalen. Keiner dieser hypothetischen Werte ersetzt eine unabhängige Eichung.

Erreicht das Gerät seine Endlage früher, ist eine Wartezeit bei gelöster Kopplung vorgesehen. Die Bilanz setzt einen idealen, unbelasteten Ein- und Austritt am Rand des offenen Kontakts voraus. Wegen s = h = g = 0 und verschwindender Profilableitungen wird dort keine Energie oder Impulsänderung eingesetzt. Die Kontaktgelegenheit endet nach dem betrachteten Umlauf. Eine technische Vorrichtung, die neue Kontakte auswählt, die Startlage synchronisiert und einen unbeaufsichtigten Dauerbetrieb garantiert, wird nicht hergeleitet.

## 8 · Einschliessungen und interne Nachprüfung

Für die Lastbereiche werden dieselben korrelierten Eingangsgrössen wie in #556 verwendet. Die nach aussen gerundete Intervallrechnung arbeitet in Einheiten von 10⁻⁷² und speichert die Resultate mit 24 Dezimalstellen. Jede Feldrampe wird zunächst in 16 Stücke aufgeteilt. Ist die Laufzeit nicht entschieden, folgen 64 und gegebenenfalls 256 Stücke. Auf jedem Teilintervall werden die gesamten Profile, die Feldantwort, die kinetischen Sektoren, die Feldenergie und die Wärmezuwächse eingeschlossen. Auf den Rückweg folgt ein neuer Vorlauf mit derselben weitergereichten Beladung. Der Vorrat bleibt bei Λ = H über 15,38 und bei Λ = 4H über 11,85. Die verlangte Mindestreserve beträgt 1.

Im Mittelteil werden 96 Winkelstücke verwendet. Für die Dauer und für λ wird 1/√(2V) auf jedem Stück eingeschlossen. Das Polynom g wird exakt integriert. Die Summe der Gewichte ist 16/35. Liegt 2+μ′ in [k₋,k₊] und sind δ₁ und λ die anfängliche Differenz und die in diesem Abschnitt erreichte Aktivität, so ist der Zuwachs in a eingeschlossen durch

    δ₁ (1−exp(−k₊ λ))/k₊ ≤ Δa ≤ δ₁ (1−exp(−k₋ λ))/k₋.

Die Exponentialfunktion ist durch die alternierenden Partialsummen der Grade 25 und 26 eingeschlossen. Die Integrale von μ und δ folgen aus ihren Anfangswerten und den Ableitungsgrenzen. Sie werden zusätzlich mit den aus den Plateauenergien gewonnenen Intervallen geschnitten. Die Endbilanz wird separat aus allen einzelnen Rotorenergien, beiden Wärmeständen und dem Vorrat kontrolliert.

Eine zweite numerische Implementierung integriert die Bewegung mit dem Runge-Kutta-Verfahren vierter Ordnung. Sie berechnet den Vorrat aus dem Drehmoment am relativen Winkel und kontrolliert die Energie separat an jedem Gitterpunkt. Die beiden Gitter mit 128 und 256 Schritten je aktivem Winkelabschnitt stimmen bei den verglichenen Endwerten bis auf weniger als 10⁻⁷ überein. Verwendet werden die zehn Vorgängermengen beider Ordnungen bei Präparation 2042, fester Quelle und mittleren Eingangsgrössen. Diese Mittelpunkte brauchen keiner einzelnen früheren Lastfolge zu entsprechen. Beide Skalen und beide Perioden liefern 40 Endzustände und 200 Intervallvergleiche. Das ist eine interne Gegenrechnung mit gemeinsamen Ausgangsdaten.

**Geltungsbereich.** Gezeigt ist eine dauerhafte Teilübertragung bei wiederverwendbarer Schaltkurve im erweiterten lokalen Modell. Der Vorrat gewinnt Energie aus zuvor bewegten Rotoren. Der Empfänger ist ein endlicher Speicher. Ohne neue Quelle oder Abnehmer gibt es keinen unbegrenzt wiederholbaren Gewinn. Im abgeschlossenen Feldzustand sind d, w und U wieder wie am freien Start. Eine neue geometrische oder gravitative Messgrösse wird damit noch nicht gewonnen.
