# X6 · Ereignisabschluss am ersten Nulldurchgang

## 1 · Fragestellung und Aussagebereich

Auf dem Materialweg 7 → 8 → 9 → 10 lag in #559 der Abschluss jeweils bei einem vollen Umlauf. Jetzt gibt eine lokale Bewegung das Ende frei. Jede neue Last gehört zum offenen Kontakt. Der zugehörige mechanische Eingang besteht aus dem Impulsvektor j, der Spannenergie C und der vorbereiteten Materialkonstante H. Der Federmechanismus bekommt weder die Feldzeiten noch eine Gangvorgabe. Die Geometrie der ersten drei aktiven Winkeleinheiten, die Trägerordnung, die Einstellung der Übersetzungen und die Bereitstellung des nächsten Kontakts bleiben vorgegeben.

Die Frage lautet, ob ein an 9 bestimmter Umrechnungsfaktor auch an 10 gilt. Mit dᵢ = tᵢ − tᵢ₋₁ und mechanischer Gesamtdauer Sᵢ wird für jeden Verlauf einzeln gerechnet.

    ρ₉ = d₉ / S₉       d̂₁₀ = ρ₉ S₁₀
    f = d₁₀ / d₉       ε = d̂₁₀ / d₁₀ − 1 = S₁₀ / (f S₉) − 1

Die Prognose ist bedingt auf die an 10 gemessene mechanische Dauer. Sie ist vor der Freigabe des Vergleichswertes t₁₀ möglich. Eine Prognose vor dem Kontakt 10 wäre stärker. Die Mechanik und die Feldanzeige teilen Eingänge. Insbesondere hängen die früher hergeleiteten Federwege über die Kontaktkräfte vom aktuellen Feldzustand ab. Eine separate Messung der physikalischen Staubeigenzeit liegt nicht vor.

N25 und N26 mit den vier Einstellungen 2042, 2045, 2051 und 2054 liefern acht Präparationen. Die Verfahren Quelle und Bilanz haben je zwei vorbereitete Näherungen erster und zweiter Ordnung. Sie verwenden Informationen aus der Präparation oder einer Modellfortsetzung. Nur die Eingangsregel löst die Zelle aus den mitgeführten Zuständen und den anliegenden Randdaten ohne die spätere Geometrie. Die vorbereitete Endkraft an 10 bleibt eine Randbedingung. Verschiedene Regeln sind alternative Modelle. Ein gemeinsames Gerät für alle sieben ist eine zusätzliche, explizite Robustheitsforderung.

## 2 · Die lokale Auslösung

Es gelten die Einheiten und die Impulsbank aus #554. Die Kontaktfedern haben Steifigkeit 2H. Die einzelnen vorgegebenen Wege s* ergeben C = H Σ(s*)² > 0. Das Rad bewegt sich mit positiver relativer Geschwindigkeit q, sein Vorrat ist V = q²/2. Die Bank erhält während der zweiten aktiven Winkeleinheit den Zuwachs u j für 0 ≤ u ≤ 1. Wie in #559 werden die Gegenrotoren mitgeführt.

Auf der dritten aktiven Winkeleinheit ändern wir den Federweg. Bis zur Freigabe sind die Federn wie bisher ideal geführt und die zusätzlichen Massen entkoppelt. Anstelle sofortiger Wärme verbleibt beim Auskuppeln ein Teil der Spannenergie elastisch gespeichert.

    s(u) = s* √[1 − 15 u(2−u)/16]
    E_F(u) = C [1 − 15 u(2−u)/16]
    s(1) = s*/4       ds/du (1) = 0       E_F(1) = C/16

Das Rad erhält dieselbe Energie wie beim bisherigen Entspannen. Frühere Messimpulse werden vollständig mitgenommen. Das Koppeln ruhender Massen am Ende des Hubs erfolgt im Modell ohne Arbeit. Während des folgenden freien Rücklaufs bleibt q konstant. Der Antriebswinkel wird weitergezählt und darf mehrere Umdrehungen zurücklegen. Der nächste Hub beginnt am neuen Ort. Eine ideale Kupplung sperrt erneute Kontakte bis zum Auslösen. Ihr eigener Energiebedarf ist nicht hergeleitet.

Alle verbleibenden Wege haben die Form (s*/4)x. Jede Feder bewegt eine relative Einheitsmasse. Ein zusätzlicher gemeinsamer Rotor darf die Trägheit I ≥ 0 haben. Gegenläufige Paare realisieren die relativen Freiheitsgrade ohne zusätzlichen Gesamtimpuls. Bei I = 0 genügt die identische Eigenfrequenz aller Einzelbewegungen. Bei I > 0 ist die Kopplung über x eine neue ideale Zwangsbedingung.

    m = I + C/(16H)       U(x) = (C/16)x²
    m x″ = −(C/8)x       x(0) = 1       x′(0) = 0
    ω² = C/(8m)          x(s) = cos(ωs)
    R(C,H,I) = π/(2ω) = √[π²/(8H) + 2π² I/C]

Der erste absteigende Nulldurchgang ist eindeutig. Dort gilt x′ = −ω. Ein inelastischer Anschlag wandelt die kinetische Energie mω²/2 = C/16 in Wärme um. Die Feder ist wieder entspannt. Dieser Übergang ist dissipativ. Eine Rückgewinnung dieser Wärme wird nicht angenommen. Die gemessene Gesamtdauer ist S = T + R mit aktiver Dauer T. Der zurückgelegte Radwinkel ist 3 + q R, wobei q unmittelbar nach dem letzten aktiven Abgriff gilt.

Der zeitliche Unterschied zwischen den beiden Ausführungen ist prüfbar. Bei I = 0 kürzt sich C heraus. Der Rücklauf dauert bei allen drei Ereignissen einer Präparation gleich lang. Mit I = 1/8192 dauert er bei kleiner Spannenergie besonders lange. Dieser zweite Wert übernimmt die Grössenordnung des bisherigen Radabgriffs als Modellwahl. Weder die Einzelmassen noch die Kopplung oder der Anschlag folgen aus der X6-Wirkung.

## 3 · Messung und Bilanz

Während jeder halben aktiven Winkeleinheit ist q² ein konkaves quadratisches Polynom mit quadratischem Koeffizienten −ωₐ². Die drei Werte für ωₐ² sind 2C, 2E(j) und 15C/8 mit E(j) = Σ j²/2. Sind p und q die Randgeschwindigkeiten innerhalb eines solchen Halbabschnitts, so beträgt die Dauer 2 atan[ωₐ/(2(p+q))]/ωₐ. Die Auswertung übernimmt den nach aussen gerundeten Reihenrest aus #559. Die Kontrollrechnung bestimmt die aktive Dauer per Simpson-Integration und sucht die erste Nullstelle der freien Bewegung mit Runge-Kutta vierter Ordnung und Bisektion.

Die beiden Winkelpaare A = (16,17) und B = (11,20) werden an 8 beladen. Danach liegen ihre vier Adressen ausserhalb der aktiven Liste. Während des gesamten folgenden Fensters bleibt die jeweilige Differenzgeschwindigkeit Ω konstant. Die Winkel Y laufen weiter. Bei der Beladung 8 wird der lineare Impulsaufbau integriert. An jedem Abschluss erhält der Winkelzeiger den Impuls J = K Y mit K = 1/32. Der Impuls wirkt auf die beiden Rotoren zurück. Nach dem Stoss gilt Ω⁺ = Ω⁻ − 2J. Die Vorratsänderung ist J Ω⁺, der Zeiger speichert J². Nur bei 8 folgen die Geschwindigkeitszeiger mit β = 1/16 und Impuls p = β Ω₈⁺/2 pro Gegenpaarhälfte nach dem Abgriff.

    S₉ = (J₉ − J₈)/(K · 2p/β)
    S₁₀ = (J₁₀ − J₉)/[K · (2p/β − 2J₉)]

Paar A legt die Eichung fest, Paar B liefert die Prüfdauer. Beide Formeln werden für beide Paare kontrolliert. Die sieben Radabgriffe an 9 und 10 haben η = 1/8192 und ändern q auf q/(1+η). Sie kontrollieren ausschliesslich die aktive Dauer T. Die freie Federdauer wird von diesen sieben Werten allein nicht gemessen. Der Leser akzeptiert t₁₀ erst in einem getrennten Vergleichsschritt. Für jede gemeldete Zahl gilt hier eine absolute Unsicherheit von höchstens 10⁻¹¹ in der jeweiligen Modelleinheit.

Mit kinetischer Energie E der belasteten Bank, federseitiger Wärme Q, Messwärme D und Zeigerenergie M gilt zu allen Zeiten

    E + V + E_F + E_Bewegung der Federn + Q + D + M = 64.

Die Bilanz folgt auf den offenen Teilstücken aus den Bewegungsgleichungen. An den Phasengrenzen, Abgriffen und Anschlägen prüft das Programm die Bilanz nochmals mit Intervallen. Das Maximum der kinetischen Energie während der Übertragung liegt an einem der beiden Ränder. Bei beiden festgelegten Ausführungen bleibt der Vorrat im gesamten ursprünglichen Würfel über 19,88. Das System enthält die Messzeiger nur für diesen Durchlauf. Die Bereitstellung der Feldgeschichte, das Auslesen oder Löschen der Zeiger und die ideale Steuerung sind ausserhalb der Bilanz.

## 4 · Eine Schranke ohne Wahl des Auslösers

Für die weiteren Vergleiche braucht man aktive Zeiten, die bei veränderten Rückläufen gültig bleiben. Die Änderungen der Arbeitsbank durch frühere Messungen betreffen nach 8 nur die vier inaktiven Adressen. Sie ändern den Kreuzterm mit j bei 9 und 10 nicht. Durch das Rad entsteht bei einem Abgriff aus der Vorratsdifferenz w gegenüber dem ungemessenen Rad mit momentaner Energie V die neue Differenz (V+w)/(1+η)² − V.

Solange die Zeitpaare vorwärts laufen und die Messimpulse keine Umkehr verursachen, sind die Rückgaben J Ω⁺ nichtnegativ. Insgesamt sind sie durch die anfängliche Differenzenergie Σ Ω₀²/4 < 0,00019 begrenzt. Jeder spätere Radabgriff dämpft eine frühere positive Rückgabe. Die Funktion projected in feder.py nimmt deshalb an jedem Randpunkt den nur durch die Radabgriffe bestimmten Vorrat und addiert das Intervall von null bis zu dieser Differenzenergie. Die Halbwinkelrechnung liefert gültige Hüllen für T₉, T₁₀ und die beiden Radgeschwindigkeiten nach dem aktiven Hub. Die Restbewegung darf bis zum Anschlag keine weitere Arbeit am Rad oder an den beiden Zeitpaaren leisten.

Betrachtet seien zunächst Abschlüsse, die ausschliesslich vom seit dem Fensterbeginn zurückgelegten Weg abhängen. Nach dem aktiven Hub gilt bei s ≥ Tᵢ

    zᵢ(s) = (3 + qᵢ(s−Tᵢ), Ωᵢ,A s, Ωᵢ,B s).

Dieselbe nach oben abgeschlossene Auslösemenge U gelte für beide Fenster. Sobald eine Kombination genügt, genügt auch jede komponentenweise grössere Kombination. Beide Fenster müssen U erstmals nach oder bei Hubende erreichen. Für λ als Minimum der Quotienten T₁₀/T₉, q₉/q₁₀ und Ω₉,k/Ω₁₀,k für k = A,B gilt z₁₀(s) ≤ z₉(s/λ) für s ≥ T₁₀. Folglich ist S₁₀/S₉ ≥ λ. Hier bezeichnet Ωᵢ,k die Geschwindigkeit zu Beginn des Fensters bis i.

Bei Beladung 8 läuft der Zeitrotor auf der Übertragungsrampe im Winkelmittel mit einem halben und bei der anschliessenden Entspannung mit einem ganzen Geschwindigkeitsanteil. Wegen q ≤ √128 gilt für jedes Paar Y₈/Ω₉ ≥ b = (1+β) · 1,5/√128. Damit ist Ω₉/Ω₁₀ ≥ 1/[1−2K(b+S₉)]. Zusätzlich gilt S₁₀/S₉ ≥ T₁₀/S₉. Das Maximum dieser fallenden und steigenden Schranke ist mindestens ihr Wert am Schnittpunkt. Zusammen folgt

    S₁₀/S₉ ≥ min(T₁₀/T₉, q₉/q₁₀, (1+2K T₁₀)/(1−2K b)).

Division durch f und Abzug von eins ergeben in allen 56 ursprünglichen Bereichen mehr als 0,717 % Überschätzung. Dies gilt auch für monotone Kombinationen mehrerer Wegschwellen unter den genannten Annahmen. Ein Auslöser mit eigener Federkoordinate x fällt im Allgemeinen ausserhalb dieser Klasse.

## 5 · Grenzen für die Wahl der Trägheit

Bei fester Einheitsmasse pro Feder sei y = R₉, v = R₁₀, r = √(C₉/C₁₀) und R₀ = π/√(8H). Dann gilt

    v² = r² y² + (1−r²)R₀²       v′(y) = r²y/v
    G(y) = (T₁₀+v)/(T₉+y)
    (T₉+y)² G′(y) = v′ T₉ − T₁₀ + (r²−1)R₀²/v.

Für r > 1 ist v′ ≥ r. Ist zusätzlich r T₉ > T₁₀, steigt G bei festen aktiven Zeiten. Für r < 1 und r T₉ < T₁₀ fällt G entsprechend. Bei der Anwendung werden die aktiven Zeiten über alle zulässigen Rückwirkungen eingeschlossen. Man hält die tatsächlich realisierten T beim Vergleich mit einem Schwellenwert fest und wertet den Vergleich dann über die ganze Hülle aus. Damit wird keine Monotonie der rückwirkenden Zeiten selbst vorausgesetzt.

Im ursprünglichen Lastwürfel ist für I ≤ 1,43 · 10⁻⁶ die reine Eingangsregel N25/2042 schon über 1,704 % Fehler. Für I ≥ 1,43 · 10⁻⁶ liegt die feste Quelle N26/2042 über derselben Grenze. Eine gemeinsame Wahl I = 1,45 · 10⁻⁶ erzielt zugleich weniger als 1,940 % in allen 56 Bereichen. Damit liegt das Infimum des grössten absoluten Fehlers zwischen 1,704 und 1,940 %. Es wurde kein exakter Optimierer bestimmt. Die Schranken erlauben eine eigene Eichung jeder Geschichte an 9.

Für die obere Grenze wird bei den 24 Bilanzbereichen jede Lastachse halbiert. Die aus #554 stammende Kontraktionsrechnung liefert lineare und quadratische Lastanteile sowie einen eingeschlossenen Rest. teilung.py wertet diese Anteile auf acht Teilwürfeln mit dem globalen Rest aus. Die beiden Näherungsregeln verwenden ihre vorbereiteten Polynome. Zusammen mit den übrigen 32 Bereichen entstehen 224 Intervallrechnungen. Dies sind Abdeckungen des bisherigen kontinuierlichen Bereichs und keine 224 unabhängigen Experimente.

## 6 · Zwei stärkere Gegenproben auf dem ursprünglichen Raster

Bei der reinen Eingangsregel können zwei Fortsetzungen derselben Vorgeschichte selbst mit individueller Gerätewahl pro Präparation keinen exakten Gleichgang für beide letzten Lasten erreichen. Man setzt an 8 und 9 jeweils null und an 10 einmal −10⁻⁶ und einmal +10⁻⁶. Aus Abschnitt 5 und der Hülle der aktiven Zeiten werden zunächst alle noch möglichen I durch Bisektion eingeschlossen. Die notwendige Bedingung ist T₁₀ − f T₉ + R₁₀ − f R₉ = 0. Der Anteil R₁₀ − f R₉ fällt streng mit I, da r < 1 < f.

Für die Schnittmenge der beiden verbleibenden Trägheitsbereiche werden beide mechanischen Präfixe mit Rückwirkung nachgerechnet. Bei gemeinsamer Trägheit wird die Differenz der Rücklaufzeiten durch Rationalisieren eng eingeschlossen.

    R₁₀,− − R₁₀,+ = 2π² I (1/C₁₀,− − 1/C₁₀,+) / (R₁₀,− + R₁₀,+)

Bei allen acht Präparationen gilt f₋ < f₊, während S₁₀,₋ − S₁₀,₊ > 3,02 · 10⁻⁸. S₉ ist jeweils gleich. Exakter Gleichgang verlangt die umgekehrte Reihenfolge. Dieses feine Gegenbeispiel betrifft die ungerundete Modellrechnung. Die Anzeigeauflösung allein sichert diese kleine Differenz nicht.

Für die Bilanzregel gilt noch eine andere Grenze. Sei der Nachlauf irgendeine gemeinsame nichtnegative monotone Funktion F(C) allein der aktuellen Spannenergie, bei sonst unveränderten aktiven Phasen und Messungen. Auch konstante Funktionen sind erlaubt. Gleichgang verlangt je Verlauf

    D = T₁₀ − f T₉ = f F(C₉) − F(C₁₀).

Bei nicht zunehmendem F werden die Lastfolgen (0,−,+) und (−,0,−) verglichen. Die erste hat grösseres C₉, kleineres C₁₀ und kleineres f. Ihre rechte Seite darf höchstens gleich gross sein. Ihr D liegt aber in allen acht Präparationen um mehr als 4,10 · 10⁻⁶ höher.

Bei nicht abnehmendem F werden (+,+,0) und (−,+,+) verglichen. Die erste hat kleineres C₉, grösseres C₁₀ und grösseres f. Der Überschuss der rechten Seite ist höchstens die Differenz der f multipliziert mit 16, weil Ω₁₀ = Ω₉ − 2K(Y₈+Ω₉ S₉) > 0 bereits F(C₉) ≤ S₉ < 16 verlangt. Die D-Differenz übersteigt selbst diese Grenze um mehr als 1,03 · 10⁻⁵. Die beiden Fälle schliessen gemeinsam alle solchen monotonen Funktionen für exakten Gleichgang der Bilanzregel aus. Eine Regel mit Gedächtnis oder weiteren Eingängen ist damit nicht beurteilt.

## 7 · Grössere Lasten und die Grenze des Vergleichsbands

Nach der Anpassung auf dem ursprünglichen Würfel wurde der Parameter I = 1,45 · 10⁻⁶ für die fünf Stufen 2, 4, 8, 16 und 32 festgehalten. Jede Stufe hat alle acht Vorzeichenkombinationen bei Lastbetrag Faktor mal 10⁻⁶, acht Präparationen und sieben Regeln. Das Band |ε| ≤ 2 % ist eine gewählte Rechengrenze. Die Eingänge und die Feldmechanik stammen aus demselben Modell. Die Näherungsregeln sind ausserhalb des ursprünglichen Würfels lediglich als eigene Rechenregeln geprüft.

Bis einschliesslich Stufe 16 bestehen alle 1 792 geprüften Eckfälle. Bei Stufe 32 überschreiten 48 von 448 die Grenze. Es sind alle drei Bilanzvarianten mit negativer Last an 9 und 10 für jede Präparation und beide Vorzeichen an 8. Die übrigen 400 liegen im Band. Kein Fall ist gesperrt oder unentschieden. Eine spätere Verfeinerung mit den ungerundeten Modellgrössen liefert bei Faktor 17, 18 und 19 jeweils 0, 12 und 24 Überschreitungen unter 448 Fällen. Eine nachträgliche zweite Wahl von 1,405 · 10⁻⁶ bringt alle Eckfälle der Stufe 18 ins Band.

Für Stufe 19 genügen zwei Verläufe mit drei negativen Lasten. Bei I ≤ 1,40 · 10⁻⁶ liegt der Fehler im Fall N25/2042 Eingang über 2,027 %. Bei I ≥ 1,40 · 10⁻⁶ liegt er im Fall N26/2042 Bilanz über 2,007 %. Die Richtung folgt aus Abschnitt 5. Kein gemeinsames I hält hier das Band. Bei Faktor 20 genügen sogar zwei Regeln derselben Präparation N26/2042 und derselben Lastfolge (−,−,−). Der Schnitt liegt bei 1,38 · 10⁻⁶, die Untergrenzen betragen 2,116 % und 2,015 %. Bei Faktor 32 liefern dieselben beiden Regeln am gleichen Schnitt 2,117 % und 2,223 %. Stufe 20 umfasst nur diese beiden Gegenproben.

Diese Tests liefern weder eine kontinuierliche Belastungsgrenze zwischen den Stufen noch einen Ausschluss für jede einzelne Feldregel beim 2-%-Band. Die reine Eingangsregel allein bleibt mit der ersten Anpassung bei allen fünf vorab gewählten Stufen im Band. Die mechanische Uhr ist kein Beleg für den physikalischen Status der Feldzeit.

## 8 · Reproduktion und nächste Entscheidung

Die interne Arithmetik verwendet nach aussen gerundete Ganzzahlintervalle in Schritten von 10⁻⁷². Ausgegebene Intervallpaare sind untere und obere Ganzzahlgrenzen in Einheiten von 10⁻²⁴. Die registrierten Impulse und Feldzeiten sind in Einheiten von 10⁻¹¹ gespeichert. Auf dem ursprünglichen Raster entstehen aus 1 512 Lastfolgen je Ausführung 504 Eichungen und 1 512 Vergleiche. Für die beiden festen Ausführungen und die nachträgliche Einstellung zusammen sind es 6 552 Präfixe und 4 536 Vergleiche. Sechs unzulässige Eingaben wurden erkannt. Eine Änderung des Zielwerts ändert nur den anschliessenden Vergleich.

Bei 336 Abschlüssen beider festen Varianten mit Lasten null beträgt die grösste absolute Differenz zur separaten Quadratur über neun Messgrössen weniger als 2,12 · 10⁻¹². Für die Rücklaufdauer allein bleibt sie unter 1,40 · 10⁻¹⁴. Diese Zahlen beziehen sich auf die durchgeführte Gleitkommarechnung. Die numerische Kontrolle teilt die Eingangsdaten mit der Intervallrechnung. Beide gehören zur internen Reproduktion.

Der nächste sachliche Test ist eine getrennte Prüfung der reinen Eingangsregel an einer neuen Präparation oder an einem weiteren, kausal zulässigen Kontakt mit vorher festgehaltenem Gerät. Vor einer Fortsetzung über 10 muss insbesondere geprüft werden, ob die vier Zeitadressen weiterhin frei sind und eine eindeutige Trägerfortsetzung existiert. Aus dem vorliegenden Versuch folgt keine Freigabe von X, Pilotradien, Massen oder Staubeigenzeit.
