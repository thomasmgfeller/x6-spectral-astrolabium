# X6 · Randzustand und Reichweite der Modelluhr

## 1 · Was die Uhr tatsächlich vorhersagt

Die Frage aus #561 war, ob sich die frei gewählte Endkraft an Ereignis 10 durch einen früheren Zustand des Materials bestimmen lässt. Wir trennen drei Fragen. Welche Kraft fordert die frühere Wirkung? Kann ein lokaler Kontakt den Uhrvergleich bei 10 bestehen? Bleibt das Ergebnis bestehen, wenn die Uhr ohne Neueichung weiterläuft?

Für jeden Verlauf wird der Gang einmal an 9 bestimmt. Die erste Referenzspanne liegt zwischen 8 und 9. Der Leser erhält anschliessend die mechanischen Signale des gerade erfolgten Kontakts. Die zugehörige Feldzeit wird erst zur Kontrolle aufgedeckt. Eine positive Abweichung bedeutet eine zu lange geschätzte Spanne.

    dᵢ = tᵢ − tᵢ₋₁                    Feldspanne
    Sᵢ = Tᵢ + Rᵢ                       aktive Zeit plus Federrücklauf
    Rᵢ = √(π²/(8H) + 2π² I/Cᵢ)         erster absteigender Nulldurchgang
    ρ₉ = d₉/S₉                         je Verlauf konstant
    εᵢ = ρ₉ Sᵢ/dᵢ − 1                 Test auf |εᵢ| ≤ 0,02

Der aktuelle Feldzustand wirkt bereits auf Impulse und Spannenergie Cᵢ. Die Schätzung ist damit an den erfolgten Kontakt gebunden. Es gibt weder eine Vorhersage allein aus Ereignis 9 noch einen unabhängigen physikalischen Eigenzeitstandard. Die 2 % sind eine interne Diagnose. Die Uhr aus #560 verwendet I⋆ = 1,45 · 10⁻⁶. Mit I = 0 bleibt die effektive Masse Cᵢ/(16H) im Rücklauf erhalten. Nur die Zusatzträgheit entfällt.

## 2 · Welche Fälle und welche Lasten eingehen

Die vier lokalen Ausgangsfälle P, Z, W2047 und W2049 nutzen die reine Frühpräparation aus #561. Auf den 19 Orten bis einschliesslich 7 sind neun Zeiten vorgegeben. Für die übrigen zehn gilt die früheste lokal kausale Wurzel der eingehenden Gewichtszeile. Der Strom 3/4 und die frühen Kanten sind in vorstudie/schnitt.py festgelegt. W steuert die frühe Zeit an Ort 3.

    Fall      W      κ       H       U₇
    P         2048   106     424     −17/500
    Z         2048   106     424      0
    W2047     2047   104     416     −1/32
    W2049     2049   108     432     −1/32

N25 und N26 verwenden die beiden frühen Projektionen stationärer Lösungen bei W = 2048 aus #561. Darin können spätere Gleichgewichtsbedingungen bereits enthalten sein. Die alte Endkraft wird beim Fortschreiben nicht eingelesen. Die weiteren neun lokalen Fälle kreuzen κ aus {96, 106, 116} mit H/κ aus {15/4, 4, 17/4} bei W = 2050 und U₇ = −1/32. Das sind gezielt gewählte Modellvarianten. Die Fallzahlen haben keine statistische Interpretation.

Jeder Kontakt ab 8 erhält eine eigene Last Lᵢ im geschlossenen Intervall [−10⁻⁶, +10⁻⁶]. Das Intervall wird bei jedem Schritt neu angesetzt. Dadurch enthält die Rechnung auch Folgen mit wechselnden Vorzeichen. Die Hüllen sichern alle Werte innerhalb dieses Bereichs und dürfen wegen verlorener Korrelationen breiter sein als die erreichbaren Werte. Die 15 Präparationen selbst bleiben diskret.

## 3 · Welcher Teil der Endkraft frei bleibt

Schreibe σ für das Grundgewicht w₇, w = σ(1+v) für das neue Gewicht, U für den neuen Materialwert und u für den vorigen. Die Koeffizienten der aktiven früheren Zeiten sind 1, −9, 16 und −8 für null bis drei Zwischenorte. Der direkte Vorgänger erhält zusätzlich gM = 3/2⁴⁰. Mit Pⱼ = Σₐ cₐ(t−tₐ)ʲ gelten im eintretenden Kontakt die Gleichungen aus #552 und #553.

    p = κ(U + 1 − d) = w P₁ − L
    m = κ(U − v) = σ(19 + P₂)/2
    μ = H(U − u) = p + m + B

Der Term −B U in der früheren Wirkung behandelt B als äussere Vorgabe. Nach Kenntnis von U, w und t lässt sich B = μ−p−m zurückrechnen. Aus dem Präfix allein folgt dieser Wert nicht. Eine lokale Beziehung für B ergänzt die Dynamik. Die Wahl B = 0 ist eine solche Annahme.

Für eine Feder mit Bezug r und Steifigkeit D = nH gilt B = −D(U−r). Sie entspricht dem Zusatz D(U−r)²/2 in der lokalen Wirkung. Das Rechenverfahren ersetzt H vorübergehend durch (1+n)H und die Quelle durch −nQ, wobei Q = H(u−r). Danach werden die drei ursprünglichen Zeilen mit dem tatsächlichen H geprüft. Für einen festen Bezug erfüllt der fortgeschriebene Speicher Q′ = Q + μ die Bilanz (Q′²−Q²)/(2H) = (Q′+Q)(U−u)/2. Diese Identität allein liefert keine Energieversorgung für einen externen Kraftgeber.

## 4 · Weshalb keine Endkraft das alte freie Gleichgewicht wiederherstellt

Der folgende Ausschluss gilt für P, Z, N25 und N26. Die eingehenden Kontakte 8 und 9 sind bereits mit B₈ = B₉ = 0 festgeschrieben. An 10 seien d > 0 und w > 0, bei unveränderter Zeit- und Gewichtszeile. Für alle älteren Orte ausser 9 ergeben sich die Koeffizienten 16 an 7, −9 an 8 und je −8 an 14, 18, 19 und 22. Ihre Summe ist −25. Setze ℓ = 1+gM und δ = 10⁻⁶.

    Q₀ = −Σₐ cₐ(t₉−tₐ) > 91
    P₂₀ = Σₐ cₐ(t₉−tₐ)² < −363
    Q = Q₀ + 25d
    P₁ = −Q + ℓd
    P₂ = P₂₀ − 2Q₀d − (25−ℓ)d²
    w(κ/σ − P₁) = κd − L − σ(19 + P₂)/2

Q bezeichnet hier eine Hilfsgrösse der Zeitzeile. Die rechte Seite der letzten Gleichung ist grösser als z₀ = −δ−σ(19+P₂₀)/2 > 0. Zugleich ist Q/(κ/σ−P₁) > Q₀/(κ/σ+Q₀). Die noch offene Reaktion in der alten freien Zeitzeile an 9 müsste verschwinden. Tatsächlich gilt für jede zulässige Fortsetzung

    ℓwd − p = L + wQ > −δ + Q₀ z₀/(κ/σ+Q₀) > 0,002286.

B kommt in der unteren Schranke nicht vor. Die alte freie Materialzeile an 9 würde zusätzlich μ₁₀ = 0 verlangen. Schon die Zeitzeile schliesst die Reparatur durch B₁₀ allein aus. Eine vollständig neu gelöste gemeinsame Wirkung könnte die früheren Werte verändern. Bei festgehaltenen Werten trägt die Halterung die Reaktion.

Für P und Z beträgt auch das Defizit an 7 bereits vor dem Beitrag von 10 mehr als 0,15307. In der Schreibweise von #551 ist dies −F₇,₈−F₇,₉−R₇ mit R₇ = 2²¹(t₇−7) + σ Σᵢ(cᵢ₇+2⁻³⁸qᵢ₇)(t₇−tᵢ). Der weitere Term 16w(t₁₀−t₇) ist positiv. Die Rechnungen in bilanzen.py geben zusätzliche, getrennte Grenzen mit der Einheitsbank oder der freien Materialzeile an.

## 5 · Grenze für eine Rückstellung auf U₇

Dieser zweite Ausschluss gilt für die sechs ersten Präparationen, B₈ = B₉ = 0, die bisherige Krafteinspeisung an 10, I⋆ und die bisherige Mechanik ohne zusätzlichen Federweg. Auch eine nichtlineare Kennlinie darf verwendet werden, sofern B(U−U₇) ≤ 0. Es wird weder ein bestimmter Federfaktor noch Stetigkeit verlangt.

Setze a = 25−ℓ. Dann ist p = −w(Q₀+ad)−L < δ und m(d) = σ(19+P₂₀−2Q₀d−ad²)/2 streng fallend. Wäre U ≥ U₇, so wäre d > l = 1+U₇−δ/κ und es folgte B > H(U₇−U₉)−δ−m(l) > 0,3839. Damit ist U > U₇ ausgeschlossen. Bei Gleichheit ist B positiv, bei U < U₇ erzwingt die Vorzeichenbedingung B ≥ 0.

Eine obere Schranke z für w liefert wegen κ > a und U ≤ U₇ eine obere Schranke b für d und anschliessend ein schärferes z. Beginnend mit z = 1 ergeben drei Auswertungen

    b = [κ(1+U₇) + zQ₀ + δ]/(κ−az)
    B ≤ H(U₇−U₉) + z(Q₀+ab) + δ − m(b)
    z_neu = σ[1 + U₇ − m(b)/κ]
    0 ≤ B < 0,857924.

Je 16 lückenlos anschliessende Kraftintervalle über [0, 0,858] ergeben in passiv.py für jede dieser sechs Präparationen und alle drei Lasten ε₁₀ > 3,209 %. Diese Grenze betrifft genau den bisherigen Kraftanschluss. Ein veränderter Bezug, ein anderes Gerät oder ein eigener Reaktionskontakt ändern die Voraussetzungen.

## 6 · Vom festen Bezug zum gespeicherten Materialwert

In der ersten Reihe wurde die Kraft am bisherigen Anschluss eingespielt. Geprüft wurden der freie Fall und je eine Feder H mit Bezug U₇ oder 0, einmal nur an 10 und einmal ab 8. Von 30 Kombinationen gelang ein Treffer, mit Bezug 0 nur an 10 in W2047. Eine erst bei 10 geschlossene Feder benötigt ein Signal zum Schliessen.

Nach einem Suchversuch mit negativer Kraft um −0,1 wurde eine andere Regel gewählt. Ein anfangs leeres Register behält ab 8 die beiden zuletzt gelösten Materialwerte. Sobald zwei Werte vorliegen, liefert der ältere den Bezug. An 10 ist dies U₈, an X₁ dann U₉. Der Zeitpunkt des letzten Kontakts wird nicht abgefragt. Beginn, Speichertiefe und die drei Steifigkeiten sind Modellentscheidungen. Die Nähe zur gesuchten Kraft war ein Auswahlgrund.

Bei der internen Feder wird der Kontakt aus #553 mit Steifigkeit 2D und Weg (U−r)/2 ausgeführt. Die gespeicherte Seite erhält −B, die neue Seite +B. Letzteres hebt den Rest −B im neuen Materialkanal auf. Die Summe der zusätzlichen Impulse verschwindet. In die Federspannung des Geräts gehen weitere B²/(4D) ein. Die mechanische Kontaktenergie unterscheidet sich vom Zusatz zur lokalen Wirkung. Der ältere Feldwert wird bei diesem Vorgang nicht rückwirkend geändert. Aufbau, Kopieren und Löschen des Registers sind als Zustandsregel vorgegeben, ohne ein eigenes physikalisches Speichermodell.

Bei P liefert D = 4H an 10 etwa −0,1007. Die frühere Vorgabe +7,1 wird damit nicht hergeleitet. Mit den drei Steifigkeiten H, 2H und 4H gelingen an 10 jeweils 0, 12 und 15 von 15 Vergleichen. Als Kontrollen wurden die Bezüge U₇ und U₉ an 10 in den sechs Ausgangsfällen mit allen drei Steifigkeiten gerechnet. Keine dieser beiden Alternativen trifft dort das Band.

## 7 · Erstes Zusatzereignis und Kontrolle der Trägheit

Wie in #555 wird ein neuer maximaler Ort X₁ mit einzigem direktem Vorgänger 10 angefügt. X₁ ist vom alten Ort 11 verschieden. Danach hat Xᵢ jeweils nur Xᵢ₋₁ als direkten Vorgänger. Die zusätzliche Kette ist eine ausdrücklich gewählte Fortsetzung. Für die vier jüngsten Orte gelten die Koeffizienten −8, 16, −9, 1+gM in zeitlicher Reihenfolge. Nach 10 werden weder Zeiger noch Speicher oder Rad zurückgesetzt.

Schreibe A und E für die ersten beiden Momente am Zeitpunkt des letzten direkten Vorgängers, g = gM und h = (1+n)H. Die reduzierte Gleichung für X₁ lautet

    P₁ = A + gd
    b = σ(19 + E + 2Ad + gd²)/(2κ)
    U = [H(u + nr) + κ(1−d+b)]/(h−κ)
    w = σ(1+U−b)
    F = κ(1+U−d) − wP₁ + L = 0.

Wegen h > 2κ folgt w″ < 0. In jedem Fall prüft fort.py die Vorzeichen w′(0) < 0, w(32) < 0 und F′ < 0 auf [0, 32]. Ein Vorzeichenwechsel zwischen 0,8 und 1,2 und die Intervallverengung sichern die einzige zulässige Lösung mit 0 < w < 1. Die freie Kette nutzt zusätzlich die separate Routine aus #555. Bei X₁ werden beide Einschliessungen auf Überlappung geprüft.

Die 4H-Regel mit I⋆ verfehlt bei X₁ in allen 15 Fällen die 2 %. Die Kontrolle mit I = 0 reduziert die Abweichung, verfehlt die Grenze aber ebenfalls. Erst die freie Regel mit I = 0 besteht beide Kontakte in der getesteten Auswahl. Bei kleinem Cᵢ vergrössert der Term 2π²I/Cᵢ den Rücklauf stark. Bei I = 0 bleibt Rᵢ = π/√(8H) für einen gegebenen Materialfall konstant.

## 8 · Warum Nachstellen der Zusatzträgheit nicht genügt

Betrachtet wird je Verlauf eine konstante gemeinsame Zusatzträgheit I ≥ 0, mit Eichung bei 9 und nur so lange der vorgeschriebene Vorwärtsbetrieb zulässig ist. Die Kontaktenergien und das Feld sind dabei fest. Ab 9 werden die beiden Differenzgeschwindigkeiten Ω der Zeiger nur durch die Ablesung verändert. Die insgesamt mögliche positive Rückgabe an das Antriebsrad ist höchstens die anfängliche Differenzenergie ΣΩ²/4 < 0,00030. Das folgt aus J(Ω−2J) ≤ [Ω²−(Ω−2J)²]/4 für J ≥ 0. Jeder Radabgriff dämpft den zusätzlichen Energieanteil um (1+η)⁻². reichweite.py begrenzt damit die aktiven Zeiten Tᵢ vom Rücklauf unabhängig. Der Radabgriff selbst bleibt berücksichtigt.

Für f = dᵢ/d₉ > 0, R₀ = π/√(8H) und Cᵢ < C₉ gilt Rᵢ′(I)/R₉′(I) ≥ √(C₉/Cᵢ). Die gleiche Schranke gilt für das Verhältnis der Rücklaufzuwächse gegenüber I = 0. Die Gesamtquote ist ein gewichtetes Mittel der Grundquote und der Quote dieser Zuwächse. Mit unteren und oberen aktiven Zeiten folgt

    1 + εᵢ ≥ min{ (Tᵢ⁻+R₀)/[f(T₉⁺+R₀)], √(C₉/Cᵢ)/f }.

Bei 4H an X₁ ist somit ε > 2,592 % in allen 15 Fällen. Im freien Fall Z an X₇ gilt ε > 2,005 %. Falls die Uhr früher sperrt, gibt es keine gültige Ablesung mehr. Die Schranke lässt andere Messkontakte, einen anderen Gang oder eine andere Felddynamik offen.

## 9 · Weshalb die Zeiger an X₈ sperren

Die Winkelpaare (16, 17) und (11, 20) werden bei 8 beladen. Sei Y der relative Winkel, Ω⁻ die positive Differenzgeschwindigkeit vor der Ablesung, J = KY der Messimpuls und K = 1/32. Direkt danach wäre Ω⁺ = Ω⁻ − 2J. Bei 8 wird die Geschwindigkeit anschliessend zusätzlich durch 1+β mit β = 1/16 geteilt. Ab 9 gibt es keine weitere Beladung dieser Paare. Schreibe r für Y geteilt durch die nach allen Abgriffen verbleibende Geschwindigkeit. Die Anfangszeit L₈ enthält den ersten Moment der Beladungsrampe, den dritten Hub und den Rücklauf. Hier bezeichnet L₈ diese effektive Zeit und keine Feldlast.

    r₈ = (1+β)L₈/(1−2KL₈)
    yᵢ = rᵢ₋₁ + Sᵢ
    Ω⁺ = Ω⁻(1−2Kyᵢ)
    rᵢ = yᵢ/(1−2Kyᵢ)     nur für yᵢ < 16

Diese Abbildung steigt bis zur Sperre streng an. Für I = 0 und B = 0 sind alle 15 Ketten bis X₇ ablesbar. Bei X₈ ergeben sich in beiden Paaren strikt negative Geschwindigkeiten nach dem probeweise berechneten Stoss. Die Rechnung stoppt vor dem Stoss. In jeder Kette stehen zu diesem Zeitpunkt noch mehr als 58 der anfänglichen 64 Energieeinheiten am Rad zur Verfügung. Feld und Mechanik bis vor die Ablesung sind berechnet. Es gibt keinen gültigen achten Fehlerwert.

Selbst für beliebiges zulässiges I ≥ 0 liefert die untere Vergleichsfolge mit L₈ bei I = 0 und Tᵢ⁻+R₀ an X₈ bereits y > 16,85 in allen 15 freien Fällen. Somit sperrt der Vorwärtsbetrieb spätestens dort. X₈ ist der zehnte Folgekontakt nach 8, da 9 und 10 mitzählen.

Es gibt auch eine gröbere allgemeine Schranke für genau dieses Gerät. Bei Gesamtenergie 64 und Einheitsrad ist die Geschwindigkeit höchstens √128. Für den ersten Moment der linearen Impulsrampe und den dritten Hub gilt zusammen L₈ ≥ 1,5/√128. Drei aktive Hübe je Folgekontakt liefern Sᵢ ≥ 3/√128. Bereits die damit erzeugte Minimalfolge erreicht beim zwölften Folgekontakt y > 98. Ohne Rücksetzung, neue Differenzimpulse oder eine Änderung des Abgriffs lassen sich zwölf solche Folgekontakte nicht alle vorwärts ablesen. Dies ist eine Grenze des Messgeräts. Daraus folgt keine Umkehr der Feldzeit und keine Aussage über einen kosmologischen Bounce.

## 10 · Numerische Kontrollen und Prüfstatus

Die Rechnungen verwenden nach aussen gerundete Ganzzahlintervalle auf einem Gitter von 10⁻⁷². Die ersten drei Kontakte verwenden die kubische Isolation aus #561 mit Rückprüfung in den ursprünglichen Gleichungen. Die Datentabellen speichern Intervalle nach aussen gerundet in 10⁻²⁴. Die unabhängige Dezimalrechnung löst bei Nulllast mit 60 Stellen direkt die vier Gleichungen in t, v, U und B. Für die geprüften Folgen bis X₁ liegen ihre Gleichungsreste unter 10⁻⁵⁰ und die Abstände zu den Intervallmitten unter 10⁻³⁷. Die mechanische Kontrolle mit Simpson und Runge-Kutta vierter Ordnung auf 128 und 256 Schritten weicht bei den verglichenen Grössen um weniger als 10⁻⁸ ab. Auf den freien Ketten reicht sie bis X₇.

Der kontinuierliche Lastbereich wird mit den direkten Modellzeiten geprüft. Separat gibt es 1 485 diskrete Folgen bis 10 mit quantisierten Anzeigen an der Mitte und an allen Ecken der 165 Lastwürfel. Für die 90 Folgen bis X₁ und die 15 langen Ketten werden die Anzeigen bei Nulllast geprüft. Die Auflösung beträgt 10⁻¹¹. Spätere Spannen werden aus Paar B mit allen vorangegangenen Messimpulsen rekonstruiert. Für Z an X₇ bleibt die Abweichung auch bei dieser Ablesung über 2 %. Es gibt keine Behauptung über beliebige zusätzliche Messfehler oder einen realen Sensor.

In einer separaten Kopie fehlen die archivierten Messdaten, die stationären Vorbereitungen und die alten Geometrietabellen. Die 13 lokal vorbereiteten Fälle liefern für 4H mit I⋆ und die freie Regel mit I = 0 jeweils bis X₁ bytegleiche Datensätze. Dies prüft die Eingabedateien. Die Modellannahmen stammen weiterhin aus den Vorstudien.

Die fünf intern mit SHA-256 dokumentierten Schritte sind zeitlich gestaffelt. Die erste Reihe folgt auf #561. Der Zweischrittspeicher wurde nach Vorversuchen gewählt, X₁ nach dem Erfolg bei 10 geprüft, die Trägheitskontrolle nach dem Scheitern an X₁ und die lange Kette nach dieser Kontrolle gerechnet. Bei Z wurde nach der ersten Überschreitung die Sperre an X₈ zusätzlich untersucht. Die Prüfsummen sind keine externe Zeitbeglaubigung. Alle Befunde sind interne Modelltests. P3 bleibt offen.

