# Reichen frühe Stellerkräfte zur Bestimmung der Randparameter?

X6 · CST-DUST · 15. Dezember 2026 · Modellprüfung nach #540

## 1. Fragestellung und Ergebnis

Das vorgegebene Feldgesetz enthält fünf unbekannte Grössen θ = (κ,m,a,b,c). Die Steifigkeit κ und die Trägheit m sind Materialparameter im Modell. Die anderen drei Werte kennzeichnen die Präparation. Innerhalb eines Falls bleibt θ bei jeder Änderung von W gleich. Der Empfänger kennt zwei mögliche Ordnungen und die Grundgleichungen. Er erhält keine Zielwerte an 8, 9 oder 10. Gesucht ist das Vorzeichen von D = w₉−w₈ beim zurückgehaltenen W = 2051.

Bei fester Ordnung haben zwei Anregungen an allen 31 untersuchten Referenzpunkten lokal genügend Information für fünf Parameter. Die kleinen Kräfte brauchen eine hohe Auflösung. Für ein explizites Paar in N26 liefern acht absolute Kräfte bei Rundung auf 13 Nachkommastellen dieselbe Nachricht, obwohl die Zielvorzeichen verschieden sind. Eine zusätzliche Messung von w₄ bei W = 2042 trennt dieses Paar. In der erweiterten Vergleichsserie ergibt die Kombination 31 richtige Vorzeichen bei 31 Versuchen.

Die Frage nach einem physikalischen Ursprung von κ und m bleibt offen. Die Tests betreffen stationäre Modellantworten bei vorgegebenem Feldgesetz. Ob ein Labor die Kräfte und w₄ unabhängig messen kann, ist unbekannt. Die Gleichgewichte enthalten schon die Rückwirkung der späteren Variablen. Die Lage eines Messorts im kausalen Vergangenheitsbereich begründet keine autonome Vorwärtsentwicklung.

## 2. Übernommenes Modell und unabhängige Implementierung

Der Ordner quellen enthält die genauen Definitionen aus #540. Die Vorgängerpaare der veröffentlichten Kraftgleichungen aus #536 werden mit den drei Relationen der Anfangskette ergänzt und transitiv geschlossen. Das ergibt 190 bzw. 205 strikte Relationen. Die Zahl der Zwischenelemente bestimmt den Schichtwert 1, −9, 16, −8 oder 0. Der Prüfer rekonstruiert sie unter Berücksichtigung aller sechs Kantenkorrekturen aus #540. Die Randbedingungen und die beiden Anfangszeiten nach t₀ entsprechen #540.

    U = −½ Σⱼ wⱼ [19 + Σᵢ Cᵢⱼ (tⱼ−tᵢ)²] − V
    V = K/2 [(t₃−19/6)² + (t₇−7)² + r² + Σⱼ(zⱼ−r)²] − (W−2048)(t₃−19/6)
    K = 2²¹, zⱼ = tⱼ−τⱼ, r = Σⱼ zⱼ / 5, j ∈ {15,17,20,22}
    Pⱼ = K(zⱼ−r)
    eᵢ = tᵢ−tᵢ₋₁−1, ρᵢ = wᵢ/s−1, s = w₇
    Lᵢ = κ/2 [m(qᵢ−qᵢ₋₁)² − (qᵢ−eᵢ)² − (qᵢ−ρᵢ)²], i = 8,9,10
    q₇ = a, e_T = (t_T−t₀)/8−1, T = N−1
    L_T = κ/2 [m(q_T−c)² − (q_T−e_T)² − q_T²]
    S = U + Σᵢ Lᵢ − κm b q₁₀ + L_T

Das Problem F(x,θ,W) = ∂ₓS = 0 hat 41 bzw. 43 freie Variablen einschliesslich vier Feldwerten. Es wird als Gesamtsystem gelöst. V und die festen Anfangsgewichte sind Modellannahmen. Die 30 gespeicherten Gleichgewichte aus #540 wurden mit neu angesetzten Gleichungen aus groben Startwerten nachgerechnet. Der maximale Abstand zu den archivierten Zentren liegt unter 5·10⁻⁸⁵. Alle 22 zulässigen und acht unzulässigen Fälle wurden wiedererkannt. Eine separate zentrale Differenz mit rationalen Zahlen bestätigt an je einem Punkt alle 3950 Ableitungseinträge von F nach Zustand und Parametern. In jeder einzelnen Variablen ist F höchstens quadratisch.

## 3. Zwei Stellungen und fünf Unbekannte

Seien P⁰, P⁻, P⁺ die vier Kräfte in der Reihenfolge 15,17,20,22 bei W = 2048,2042,2054. Die beiden Beobachtungsvektoren sind A = (P⁻,P⁺) und H = (P⁻−P⁰,P⁺−P⁰). Die dritte Messung P⁰ dient hier nur zur Bildung der Änderungen. Für die absolute Auslese wird sie nicht verwendet. Bei fester Ordnung und festem W folgt lokal

    X = ∂x/∂θ = −(∂ₓF)⁻¹ ∂θF
    ∂θP = K (I−11ᵀ/5) X_Z.

Die Ziffern der folgenden Zeilenauswahlen beginnen bei null. Für A sind die Zeilen (0,1,3,5,7), für H die Zeilen (0,1,3,4,7) regulär. Im Zusatztest werden A₀,A₁,A₃,A₇ und w₄ bei W = 2042 verwendet. Alle drei 5×5-Matrizen sind an den 31 geprüften Punkten invertierbar. Nach dem Satz über die lokale Umkehrfunktion bestimmen diese ausgewählten Werte θ in einer geeigneten Umgebung bei bekanntem N. Für die beiden diskreten Ordnungen werden getrennte Möglichkeiten gerechnet. Eine globale Eindeutigkeit über unbekannte Zweige folgt daraus nicht.

Bei nur einer Änderung P⁻−P⁰ ist der Rang genau vier. Die vier Zeilen sind Teil des geprüften regulären Fünferblocks (0,1,3,2,4) von H. Die drei Spalten der Präparation besitzen schon auf (0,1,3) Rang drei. Somit hat die lokale Faser für die einzelne Änderung Dimension eins, und ihre Tangente kann nicht allein in den Präparationsspalten liegen. κ und m gemeinsam sind mit einer einzigen Änderung bei freier Präparation lokal nicht eindeutig. Dieser Rangbefund allein sagt nichts über einen notwendigen Wechsel des Zielvorzeichens.

Der nahezu doppelte Messkanal besitzt eine einfache Ursache. Mit B = Σⱼ C₂₀,ⱼ wⱼ, τ₁₇ = τ₂₀ und ε = 10⁻¹¹ stimmen die betreffenden Zeilen bis auf die Korrektur an (17,18) überein. Die beiden Gewichte an 17 und 20 sind null. Subtraktion ergibt

    (K+B) (P₁₇−P₂₀) = −ε K w₁₈ (t₁₈−t₁₇).

Im zulässigen Bereich gilt K+B > K−25. Ohne die Korrektur wären beide Signale gleich. Zudem gilt in linearer Antwort P⁻−P⁰ = −(P⁺−P⁰). Erst die nichtlinearen Beiträge liefern hier zusätzliche Information. Bei den sechs Archivpräparationen beträgt der Quotient der Maximumsnormen von P⁺+P⁻−2P⁰ und P⁺−P⁻ nur rund 1,03 bis 1,04 mal 10⁻⁵. Das erklärt die hohe Empfindlichkeit bei ausschliesslicher Nutzung der Änderungen.

## 4. Einschluss und Rangnachweis

Für jede der 31 Präparationen werden bei vier W-Werten 124 lokale Gleichgewichte eingeschlossen. Alle endlichen Dezimalvorgaben der Präparationen gelten als exakt. Der Rechenkern verwendet 108 Dezimalstellen für Newton-Vorschläge. Die folgenden Ungleichungen werden über rationalen Zahlen kontrolliert. Es gilt durchweg die Maximumsnorm, bei Matrizen die maximale absolute Zeilensumme.

Sei x₀ ein numerisches Zentrum, A₀ = ∂ₓF(x₀) und M eine angenäherte Inverse. Nur die Volumenanteile mit wⱼ(tⱼ−tᵢ)² ändern die Hesse-Matrix bei einer Variation von x. Pro betroffener Zeile reicht 4|Cᵢⱼ| als Lipschitzbeitrag. Die maximalen Zeilensummen sind durch 40481/64 und 40737/64 beschränkt. Für ρ = 10⁻⁷⁰ gilt

    c = ‖I−M A₀‖ + ‖M‖ L ρ < 10⁻³⁵
    β = ‖M F(x₀)‖,   β + cρ < ρ.

Damit kontrahiert x ↦ x−M F(x) auf der abgeschlossenen Kugel in den freien Variablen. Die Lösung ist dort eindeutig. Die Nebenbedingungen werden mit dem Radius geprüft. Der kleinste kausale Zeitabstand übersteigt 0,092, das kleinste positive Gewicht 9,28·10⁻⁸. Die festen Nullgewichte bleiben ausgenommen. Alle übrigen Gewichte liegen unter eins. Keine der 124 Referenzen überschreitet 8,75·10⁻⁸ bei der grössten absoluten Stellkraft. Die Grenze ist 10⁻⁷.

Mit B₀ = ∂θF(x₀) und Näherung X₀ gilt

    η = ‖M‖ [‖A₀ X₀ + B₀‖ + (L‖X₀‖ + L_B)ρ] / (1−c)
    ‖X−X₀‖ ≤ η.

L_B = 10⁷ reicht für die hier geprüften Werte. Nur die Spalten für κ und m variieren mit x. Für jede der vier Feldstufen sind die Einsnormen der linearen Formen in Differenz-, Zeit- und Gewichtsterm höchstens 2, 3 und 256. Mit m < 6, κ < 160 reicht daher 4·[(6+160)·2² + 3² + 256²] < 10⁷. Die Randquellen tragen zu diesen Zustandsableitungen nichts bei. Auf die Kräfte übertragen ergibt sich ein Fehler von höchstens 2Kη. Für die Änderungen wird die doppelte Schranke verwendet.

Für einen gewählten Sensitivitätsblock J₀ mit Schranke e und vorgeschlagener Inverser R gilt u = ‖I−R J₀‖ + ‖R‖e < 10⁻¹². Daraus folgen Invertierbarkeit und ‖J⁻¹−R‖ ≤ u‖R‖/(1−u). Für jede Zeile wird dieser Term zur nominalen Zeilensumme addiert. Der zusätzliche Block mit w₄ hat denselben Fehlerschutz. Die Fehler des Zielgradienten ∂θD bei W = 2051 sind durch 2η beschränkt.

Die Zahlen unter linear_bounds bilden aus (∂θD) J⁻¹ und halben Rundungsschritten eine obere Schranke für den linearen Term bei fester Ordnung. Über die 31 Punkte beträgt sie bei 13 Nachkommastellen der Kräfte höchstens 2,105·10⁻⁹. Mit dem zusätzlichen w₄ auf neun Nachkommastellen beträgt sie höchstens 2,502·10⁻¹¹. Diese Rechnung beschränkt keine höheren Terme auf der gesamten Messzelle. Die nichtlinearen Fits an die gerundeten Daten werden separat numerisch getestet.

## 5. Messversuch und Gegenbeispiele

Die sechs Archivpräparationen haben κ = 64, 105 oder 128 und m = 4. Zwölf Transferfälle verwenden die sechs neuen Materialpaare aus Plan.json je einmal pro Ordnung, mit verschobenen Randdaten. Vier weitere Fälle liegen absichtlich nahe D = 0. Für diese wird die kalibrierte Nullstelle bei W = 2048 gesucht. Eine Tangente hält drei Kraftänderungen und P₁₇ der Grundstellung in erster Ordnung konstant. Die Verschiebungen ±8·10⁻⁶ in κ längs dieser Tangente geben zwei Paare mit verschiedenen Zielvorzeichen. Ihre acht Kraftänderungen unterscheiden sich je Paar um weniger als 4·10⁻²⁰ in der Maximumsnorm. Die absoluten Kräfte trennen sie jeweils um mehr als 6·10⁻⁸. Die drei Kalibrierbedingungen aus #540 dienen der Konstruktion und einem gemeinsamen Startwert für Newton. Im Fit sind a,b,c frei.

Der erste Leser verwendet fünf absolute Werte zum Fit und drei zur Kontrolle. Er startet bei beiden Ordnungen mit derselben Materialwahl (105,4) auf dem jeweils zugehörigen kalibrierten Zweig. Der kleinere maximale Kontrollfehler entscheidet nur, wenn genau ein Modell innerhalb von drei Rasterschritten liegt und das gewählte Modell zulässig ist. Andernfalls enthält sich der Leser. Diese selbst gewählte Regel ist eine Heuristik. Die beiden möglichen Werte von N wurden getrennt angepasst. Bei 13 Stellen lag der grösste Kontrollfehler des passenden Kandidaten unter 1,35·10⁻¹³ und der kleinste Fehler des anderen über 6,57·10⁻¹¹. Maximaler absoluter Schätzfehler für κ unter 0,00121, für m unter 0,000343. Die ausgegebenen Zahlen bei zehn Stellen dürfen wegen 22 Enthaltungen nicht als Entscheidungen gelesen werden.

Im ersten Lauf stimmen 21 von 22 Vorzeichen bei 13 Nachkommastellen. Beim einzigen Fehler liefert der gefundene Fit selbst ein zweites zulässiges N26-Modell. Für die beiden exakt gespeicherten Parametersätze verifiziert der Prüfer alle acht Rundungszellen mit einem Sicherheitsabstand über 1,87·10⁻¹⁵ zur nächsten Zellgrenze. Der maximale Kraftabstand liegt unter 6,18·10⁻¹⁴. Die beiden Zielwerte sind +3,8894383·10⁻¹⁰ und −1,5820613·10⁻¹⁰. Ihre absoluten Restfehler gegenüber den ungerundeten Zentren sind höchstens 2ρ. Keine Auswertung allein dieser acht gerundeten Kräfte kann auf beiden Geschichten dasselbe Verfahren mit garantiert korrektem Vorzeichen liefern. Bei einem gleichverteilten Paar beträgt die bestmögliche Trefferwahrscheinlichkeit 1/2.

Im explorativen Nachtest des vergrösserten Satzes ergeben 14 und 15 Nachkommastellen jeweils 23 Treffer unter 23 Fällen. Das ist keine allgemeine Präzisionsgrenze. Die Auflösung der absoluten Kräfte bezeichnet ein Raster in Modelleinheiten. Eine Auflösung beim direkten Ablesen der Zeiten ist wegen des Faktors K gesondert zu bestimmen.

## 6. Frühe Zusatzmessung und Grenzen

Ereignis 4 liegt in beiden Ordnungen vor 7. Bei W = 2042 liegen die beiden Gewichte w₄ im Kollisionspaar um 1,3591381·10⁻⁸ auseinander. Bei einem beliebigen absoluten Fehler von höchstens 5·10⁻⁹ je Messung sind die beiden möglichen Werteintervalle disjunkt. Diese Aussage gilt genau für dieses Paar. Sie beweist keine allgemeine Trennung aller Fälle.

Die Wahl von w₄ folgte nach Öffnung der ersten Resultate anhand von lokalen Ableitungen an drei Pilotpunkten. Der Kraftleser bestimmt weiterhin N. Der neue Fit ersetzt dann die Kraft P₁₇ bei W = 2054 durch w₄ bei W = 2042. Die ausgelassene Kraft steht für eine zusätzliche Kontrolle zur Verfügung. Zu den 23 Fällen kommen acht vorher definierte Grenzfälle aus Zusatzplan.json mit m = 3,5 und 4,5. Die ursprünglichen Kräfte allein ergeben 28/31 korrekte Entscheidungen, darunter 6/8 in der neuen Gruppe. Mit w₄ bei neun oder acht Nachkommastellen stimmen alle 31. Der grösste beobachtete absolute Fehler in D sinkt von 1,35·10⁻⁹ auf unter 1,98·10⁻¹¹ bei neun Stellen. Die Daten sind keine unabhängige Stichprobe und enthalten gezielt ausgewählte schwierige Fälle.

Der offene Punkt ist ein belastbarer Bereich für alle mit einer Messung verträglichen Parameter und Zweige. Dazu kommt eine physikalisch getrennte Eichung von w₄, ohne Rückgriff auf 8 bis 10. Die Studie beweist weder eine Materialkonstante aus reiner Volumendynamik noch einen dynamischen Staubkollaps. P3 bleibt auf HOLD. Pilotradien und physische Prüfpunkte wurden nicht freigegeben.
