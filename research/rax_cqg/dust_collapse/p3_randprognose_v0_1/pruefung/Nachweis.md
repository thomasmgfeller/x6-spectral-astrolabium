# Was die frühe X6-Dynamik über den Rand verrät

X6 · CST-DUST · 15. Dezember 2026 · Mathematische Modellprüfung

## 1 · Zwei verschiedene Bedeutungen von «früher»

**Die archivierte Vorgeschichte lässt sich mit dem dynamischen Rand nicht unverändert fortsetzen.** Schon die Zeitbilanz erzwingt für Ereignis 8 ein negatives Gewicht. Dieser Widerspruch tritt in beiden untersuchten Ordnungen auf, unabhängig davon, wie man die drei Randdaten a, b, c, die Steifigkeit κ oder die Trägheit m wählt. Er betrifft die Kopplungen und die Kraftbilanz aus [#536](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/536).

**Eine bereits auf den Rand reagierende Vorgeschichte trägt mehr Information.** Aus 16 Uhrenwerten und 10 Gewichten bis einschliesslich Ereignis 7 lassen sich in zwölf synthetischen Fällen alle fünf Parameter berechnen. Danach lässt sich die Gewichtsänderung bei einem Eingriff an Ereignis 3 vorhersagen. Die Parameter bleiben dabei fest. Die Ausgangsmessung stammt aus einer vollständigen stationären Lösung und enthält damit Information über den Rand.

| Verfügbare Eingabe | Ergebnis für Δ = w₉−w₈ |
|---|---|
| Bisherige Anfangsvorgaben und drei Bedingungen an die Steller | Beide Vorzeichen möglich |
| Tatsächlicher früher Teil der alten Lösungen aus #527 | Keine positive Fortsetzung mit der Bilanz aus #536 |
| Früher Teil einer neuen stationären Lösung bei W = 2048 | Rekonstruktion der Gewichte derselben Lösung |
| Dieselben frühen Werte und eine geänderte Vorgabe W | Bedingte Vorhersage ohne erneute Anpassung |

Δ > 0 bedeutet, dass Ereignis 9 mehr Gewicht trägt. Beim früher verwendeten Kontrast C = (w₈−w₉)/(w₈+w₉) ist das Vorzeichen umgekehrt. Alle Grössen sind dimensionslos. Eine Identifikation mit einer gemessenen Masse fehlt.

## 2 · Was die alten Lösungen ausschliesst

Aus den beiden Zeugen von [#527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527) übernehmen wir nur die Messwerte im abgeschlossenen kausalen Vergangenheitsbereich P von 7. Die Ereignisnummern sind Kennungen. Auch 11 bis 20 und 22 liegen vor 7. Die Zeiten und Gewichte von 8, 9, 10 und den späteren Stellen des Nebenasts werden für diese Prüfung weggelassen.

    P = {0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22}
    Z = {15,17,20,22}        K = 2²¹      W₀ = 2048
    t₀ = 0, t₁ = 1, t₂ = 2+32/K         w₀,…,w₃ = 1/8
    wᵢ = 0 auf Z            s = w₇ ≈ 0,003931808594
    H = w_T = 2⁻²⁰          T = N−1

Die sechs Restgleichungen aus Abschnitt 3 erzwingen die Identität R = 8 D w₈. Die Grössen R und D enthalten allein frühe Daten und bekannte Kopplungen. Bei D > 0 muss daher R ≥ 0 sein, selbst wenn man das Nullgewicht zulässt. Die folgende Tabelle zeigt die erzwungenen Werte, gerundet. Die negativen Zahlen sind ein Widerspruch zur geforderten Fortsetzung. Die archivierten Gewichte selbst bleiben positiv.

| Aus der frühen Geschichte erzwungen | N25 | N26 |
|---|---:|---:|
| D | 0,450897304 | 0,450897199 |
| R | −0,201039295 | −0,201750253 |
| w₈ | −0,055733116 | −0,055930225 |
| w₉ | −0,114054870 | −0,114345020 |
| w₁₀ | −0,165777960 | −0,166384714 |

**Robustheit.** Selbst bei unabhängigen Änderungen der 26 variablen Eingaben um jeweils höchstens 9,5 · 10⁻⁸ bleibt D > 0,4508 und R < −0,0016. Die rationalen Intervalle umfassen zusätzlich den alten Lösungsradius 10⁻²⁸ und die Rundung der Eingabe. Jede zulässige Lösung mit unverändertem Gesetz muss sich also in mindestens einer dieser Koordinaten um mehr als 9,5 · 10⁻⁸ bewegen. Diese hinreichende Ausschlussgrenze ist keine Bestimmung des exakten Mindestabstands.

**Was müsste eine Zusatzkraft leisten?** Blieben alle frühen Daten exakt erhalten und änderte sich allein die sechste Bilanz durch r₇ → r₇+δ, müsste δ in beiden Ordnungen grösser als 0,201 sein. Der Beitrag verschiebt R um δ. Die Schranke ist notwendig. Ob ein zusätzlicher physikalischer Strom diesen Betrag und alle übrigen Gleichungen verträglich erzeugen kann, bleibt offen.

## 3 · Wie sechs frühere Gleichungen die drei Gewichte festlegen

Wir übernehmen die Schichtkoeffizienten Cᵢⱼ und die sechs Korrekturen aus [#533](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533). Diese Kopplungen sind in der Rechnung vorgegeben. Die beiden Ordnungen stimmen innerhalb von P überein. Jede Kante i ≺ j in P trägt Cᵢⱼ wⱼ (tⱼ−tᵢ) bei i positiv und bei j negativ zur Ableitung Jᴾ der Volumenwirkung bei. Wir ziehen diese Summe von der bekannten Stellkraft ab.

    rᵢ = ∂V/∂tᵢ − Jᵢᴾ          dᵢ = t₇−tᵢ
    ∂V/∂t₃ = K(t₃−19/6)−(W−2048)      ∂V/∂t₇ = K(t₇−7)
    zᵢ = tᵢ−τᵢ für i in Z       pᵢ = K(zᵢ−Σⱼ∈Z zⱼ/5)
    ∂V/∂tᵢ = pᵢ auf Z           ∂V/∂tᵢ = 0 sonst

Die Sollzeiten τ stammen aus der Reihe H mit Index 32. Das versteckte Moment Xⱼ = wⱼ(tⱼ−t₇) macht alle Beiträge der Hauptkette linear. Je nach Ausgangszeile ergeben sich drei affine Funktionen des Alters d.

    L(d) = −8(X₈+d w₈)                               für 11,16,17,20
    A(d) = 16 X₈−8 X₉ + d(16 w₈−8 w₉)              für 12,13
    B(d) = −9 X₈+16 X₉−8 X₁₀ + d(−9 w₈+16 w₉−8 w₁₀)
                                                       für 14,18,19,22

An 11, 12, 13, 14 und 18 gibt es keinen zusätzlichen Beitrag des Nebenasts. Damit ist r₁₁ = L(d₁₁). Die Paare 12 und 13 sowie 14 und 18 bestimmen durch lineare Interpolation A(d) = u+v d und B(d) = h+g d. Die beiden Altersdifferenzen müssen von null verschieden sein.

**Die sechste Gleichung kommt von der Rückwirkung auf Uhr 7.** Summiert man die stationären Zeitgleichungen von 7 bis 10, heben sich die drei inneren Randkräfte und die Beiträge zwischen diesen vier Ereignissen auf. Es bleibt −r₇ = ΣL + ΣA + ΣB, jeweils über die oben genannten Zeilen. Die folgenden Ausdrücke verwenden damit ausschliesslich frühe Grössen.

    S_L = −r₇ − r₁₂ − r₁₃ − r₁₄ − r₁₈ − B(d₁₉) − B(d₂₂)
    D = d₁₆+d₁₇+d₂₀−3d₁₁            R = 4r₁₁−S_L
    w₈ = R/(8D)                       X₈ = −r₁₁/8−d₁₁w₈
    w₉ = 2w₈−v/8                     X₉ = 2X₈−u/8
    w₁₀ = (23w₈−2v−g)/8             X₁₀ = (23X₈−2u−h)/8
    tⱼ = t₇+Xⱼ/wⱼ                    für j = 8, 9, 10

Bei D = 0 besitzen diese sechs Gleichungen eine freie Richtung. Zusätzliche Bedingungen könnten sie einschränken. Der Ausschluss in Abschnitt 2 braucht weder die Division durch Gewichte noch die Feldgleichung, die m bestimmt.

## 4 · Der zweite Ausgang und die drei Randdaten

Für c brauchen wir den zweiten Ausgang T. Im Messpaket fehlen die Gesamtereigniszahl und sämtliche Werte bei 21 sowie ab 23. Die beiden möglichen Kopplungsmatrizen sind bekannt. Wir ziehen die rekonstruierten Beiträge der Hauptkette an 3, 4, 15, 16, 17, 19 und 22 ab. Die sieben Restwerte ergeben ein lineares System für sieben Unbekannte.

    y = (X₂₁, w₂₁, X_P, W_P, z₂₅, z₂₆, η)
    W_P = Σⱼ wⱼ,   X_P = Σⱼ Xⱼ            für j = 23,…,T−1
    η = H bei N25, sonst 0
    z₂₅ = η(t_T−t₇)         z₂₆ = (H−η)(t_T−t₇)

Hier bezeichnet der Index P an X_P und W_P die direkten Eltern von T. Für jede Zeile i seien α = Cᵢ₂₁, β = Cᵢ₂₃ und γ, δ die beiden möglichen Werte von Cᵢ_T. Nach Abzug von δ H dᵢ lautet die Zeile der Matrix

    (α, αdᵢ, β, βdᵢ, γ, δ, (γ−δ)dᵢ).

Die Matrix ist in allen zwölf neuen Ausgangsfällen invertierbar. η unterscheidet die beiden bekannten Ordnungen. t_T = t₇+(z₂₅+z₂₆)/H. Im Fall N26 haben die beiden Eltern dieselbe quadratische Gewichtsgleichung. Ihre Zeitgleichungen und die positiven Gewichte erzwingen eine positive Ableitung an beiden Nullstellen. Eine quadratische Funktion kann nur eine solche Nullstelle haben. Damit stimmen die Elternzeiten überein. Die Zeitgleichung ergibt dann auch gleiche Gewichte.

### Steifigkeit aus der Differenz zweier Kräfte

Sei Jᵢ die Zeitableitung der bisherigen Wirkung einschliesslich Steller, vor Addition des Randfelds. Für die Hauptkette setzen wir

    eᵢ = tᵢ−tᵢ₋₁−1                     ρᵢ = wᵢ/s−1
    πᵢ = −(19 + Σₗ Cₗᵢ(tᵢ−tₗ)²)/2
    fᵢ = −Σⱼ₌ᵢ¹⁰ Jⱼ                    gᵢ = −s πᵢ
    fᵢ = κ(qᵢ−eᵢ)                     gᵢ = κ(qᵢ−ρᵢ)

Die stationären Zeit- und Gewichtsgleichungen liefern die beiden letzten Identitäten. Ihre Differenz eliminiert das unbekannte Feld qᵢ. Wir verwenden Zeile 9 und kontrollieren zusätzlich 8 und 10. Ist eine einzelne Differenz null, liefert die Summe über alle drei Zeilen eine Alternative, sofern die Summe der Quadrate positiv ist.

    κ = (f₉−g₉)/(ρ₉−e₉)
    κ = Σᵢ(ρᵢ−eᵢ)(fᵢ−gᵢ) / Σᵢ(ρᵢ−eᵢ)²

### Trägheit, Anfangswert, Endsteigung und Nebenast

Im Modell von #536 ist q₇ = a, der formale Endimpuls ist κm b und das Vorgängerfeld des Nebenasts ist c. Aus der inneren Feldgleichung bei 9 folgt m. Die übrigen drei Feldgleichungen liefern a, b und c.

    qᵢ = eᵢ+fᵢ/κ
    m = (2q₉−e₉−ρ₉)/(2q₉−q₈−q₁₀)
    a = 2q₈−q₉−(f₈+g₈)/(κm)
    b = q₁₀−q₉−(f₁₀+g₁₀)/(κm)
    e_T = (t_T−t₀)/8−1         q_T = e_T−8J_T/κ
    c = q_T−(2q_T−e_T)/m

Alle verwendeten Nenner schliessen null aus. Die folgenden Zahlen kommen aus der Rekonstruktion der zwei Hauptfälle von #536. Die früher kalibrierten Werte dienen erst anschliessend dem Vergleich.

| Aus der stationären Antwort bei W = 2048 | N25 | N26 |
|---|---:|---:|
| a | −0,04196517983 | −0,04094261177 |
| b | 0,02464789002 | 0,02400695882 |
| c | 0,27285477547 | 0,03652893343 |
| κ | 128 | 128 |
| m | 4 | 4 |
| Δ im Ausgangszustand | +0,00004202037647 | +0,00003950374476 |

Die Übereinstimmung von κ und m erklärt sich hier durch die gemeinsame Wahl in #536. Andere Eingaben führen zu anderen Werten.

## 5 · Warum die Anfangsvorgaben allein nicht reichen

Bei W = 2048 verlangen wir wie in der inversen Lösung aus #536 die drei Bedingungen p₁₅ = p₂₂ = p₁₇+p₂₀ = 0. Bei festem N, gleicher Trägheit m = 4, gleichen Anfangszeiten, Gewichten der festgelegten Stellen, Kopplungen und Sollzeiten gibt es dennoch je zwei zulässige Lösungen. Die Steifigkeit und die drei daraus bestimmten Randdaten unterscheiden sich. Die einzelnen Antworten p₁₇ und p₂₀ dürfen variieren.

| Δ am selben W | κ = 128 | κ = 64 | Unvermeidbarer Fehler in mindestens einem Fall |
|---|---:|---:|---:|
| N25 | +0,00004202 | −0,00014943 | ≥ 0,0000957260 |
| N26 | +0,00003950 | −0,00015212 | ≥ 0,0000958131 |

Wer nur die gemeinsamen Eingaben sieht, muss beiden Fällen dieselbe Zahl zuordnen. Wegen der Dreiecksungleichung beträgt der grösste Fehler mindestens die halbe Differenz der beiden wahren Werte. Auch das Vorzeichen ist mehrdeutig. Die Tabelle verwendet hier den ungerundeten Kalibrierfall für κ = 128. Die Hauptrechnung des Transfers verwendet die festgeschriebenen, auf elf Nachkommastellen gerundeten Randdaten.

Diese Gegenbeispiele betreffen die konkret vorgegebenen Daten. Die 26 stationären Messwerte unterscheiden sich in den beiden Zuständen. Eine zusätzliche unabhängig gewonnene Reaktion oder eine neue Bewegungsgleichung könnte die Mehrdeutigkeit auflösen.

## 6 · Vorhersage bei einer geänderten Vorgabe

Wir bilden aus jeder vollständigen Ausgangslösung bei W₀ = 2048 ein separates Paket mit den frühen Werten. Das Auswerteprogramm kennt die festen Vorgaben und beide zulässigen Ordnungen. Die Pakete enthalten weder die richtige Ordnung noch die fünf Parameter, das Feld oder die Zielgewichte. Erst nach Rekonstruktion und Speicherung des Prüffingerabdrucks der Vorhersagen startet die Vergleichsrechnung für die geänderten Werte von W. Sie löst das vollständige System mit den ursprünglichen Parametern und einem eigenen Startvektor.

Die Änderung von W greift an der Zeitgleichung bei 3 an. Es handelt sich um einen Vergleich verschiedener stationärer Geschichten. Ein Eingriff nach Erreichen von 7 in derselben Geschichte ist damit nicht beschrieben. Die drei Randdaten, κ und m bleiben bei jedem Vergleich unverändert.

### Eine quadratische Vorhersage ohne neue Lösung am Zielpunkt

G bezeichnet die 41 oder 43 stationären Gleichungen, x₀ den rekonstruierten Zustand, M eine näherungsweise Inverse der Ableitung von G bei x₀ und B den quadratischen Anteil. E₃ ist der Einheitsvektor der Zeitgleichung bei 3. Für jedes W im Intervall [2035, 2061] setzen wir

    λ = (W−2048)/13          v = −13 M E₃
    u = −M B(v,v)            y = x₀ + λv + λ²u
    Δ̂(W) = y[w₉] − y[w₈]

Für eine exakte Inverse fallen die linearen und quadratischen Änderungen des Residuums weg. Für die gerundete Inverse prüfen wir zusätzlich alle niedrigeren Terme. Ein Vergleich mit dem blossen Festhalten von Δ bei W₀ zeigt, ob die Rechnung überhaupt eine neue Information liefert.

### Zusatzprobe mit verschwindender Ausgangsdifferenz

In einer getrennten Probe setzen wir bei W₀ einmalig w₈ = w₉ und bestimmen κ als zusätzliche Unbekannte. Dabei erhält man für N25 rund 104,982228 und für N26 rund 106,141352 bei m = 4. Diese bewusst vorbereiteten Zustände testen einen Vorzeichenwechsel. Die Wahl der Gleichheit am Ausgang liefert keine unabhängige Begründung für die Grösse der Steifigkeit.

| Ordnung | W | Vorhersage Δ in 10⁻¹⁰ | Vollrechnung in 10⁻¹⁰ | Mehr Gewicht bei |
|---|---:|---:|---:|---|
| N25 | 2042 | −1,6455594267 | −1,6455594270 | 8 |
| N25 | 2054 | +1,6455222778 | +1,6455222781 | 9 |
| N26 | 2042 | −1,6279146752 | −1,6279146755 | 8 |
| N26 | 2054 | +1,6278779277 | +1,6278779280 | 9 |

Alle vier Zusatzfälle halten die Grenze der Steller ein. Die Veränderung ist klein. Ein unverändertes Übertragen des Ausgangswertes hätte in allen vier Fällen genau null ergeben.

### Die 28 Vergleiche

| Ausgangsmodell für jeweils beide Ordnungen | Geprüfte W | Innerhalb der Stellgrenze | Ausserhalb |
|---|---|---:|---:|
| κ = 128, m = 4 aus #536 | 2035, 2036, 2060, 2061 | 8 | 0 |
| κ = 64, m = 4 aus #536 | 2036, 2060 | 0 | 4 |
| κ = 80, m = 3 | 2036, 2060 | 0 | 4 |
| κ = 112, m = 5 | 2036, 2060 | 0 | 4 |
| κ = 144, m = 3,5 | 2036, 2060 | 4 | 0 |
| Gleiche Ausgangsgewichte, m = 4 | 2042, 2054 | 4 | 0 |

**16 zulässige Fälle.** In allen 16 stimmt die prognostizierte Reihenfolge. Der grösste absolute Fehler in Δ ist kleiner als 2,58 · 10⁻¹⁹. Ein unverändert übernommener Ausgangswert hätte in jedem dieser Fälle einen Fehler von mindestens 1,62 · 10⁻¹⁰. Die vier Steller erfüllen max |pᵢ| ≤ 10⁻⁷.

**12 verworfene Kontrollen.** In allen zwölf stimmen Vorzeichen und prognostizierte Grenzverletzung ebenfalls. Die grösste Stellkraft liegt jeweils über 1,05 · 10⁻⁷. Diese Lösungen zählen nicht als physikalisch zulässige Bestätigungen. Über alle 28 numerischen Vergleiche bleibt der Fehler in Δ unter 4,03 · 10⁻¹⁹.

Es handelt sich um eine interne Modellprüfung. Die Regeln entstanden explorativ, vier Vergleichspunkte waren aus #536 bekannt. Die Zusatzprobe wurde getrennt ergänzt. Das Festhalten der Prognosen innerhalb des reproduzierbaren Rechenablaufs ersetzt keine externe Blindprüfung.

## 7 · Rechengenauigkeit und Beweisumfang

Die Eingaben werden auf 30 Nachkommastellen gerundet. Jede Intervallrechnung umfasst den halben Rundungsschritt und den Radius 10⁻⁴⁰ der Ausgangslösung. Exakte Brüche und nach aussen gerundete Divisionen schliessen die Fehler ein. Die Auswertung verwirft Intervalle, die eine benötigte Division durch null oder eine unklare Zuordnung der Ordnung zulassen.

**Wie empfindlich ist die Auslese?** Bei den zwei Hauptfällen aus #536 genügt eine Nachrundung auf elf Nachkommastellen, um das Vorzeichen von Δ im Ausgangszustand zu sichern. Bei zehn bleibt es mit dieser Methode offen. Selbst mit 16 Nachkommastellen sind die Intervalle für κ noch rund 0,00334 breit und für c bis zu 0,000645. Die kleinen Vorhersagefehler des Transfers setzen die hohe Rechengenauigkeit der synthetischen Messpakete voraus. Ein entsprechendes experimentelles Auflösungsvermögen ist nicht belegt.

### Einschluss auf dem ganzen Intervall

Für feste Parameter ist G quadratisch in den Unbekannten. Damit hat M G(y,W) in λ höchstens Grad vier. Fünf rationale Auswertungen bei 0, ±1/2 und ±1 bestimmen alle Koeffizienten. Ihre Betragssumme begrenzt das Residuum. Die Ableitung entlang y hat höchstens Grad zwei. Die Beiträge der Parameterunsicherheit gehen über κ, κm und die drei Lasten κm(a,b,c) ein. Die Rechnung begrenzt diese Beiträge separat und verwendet für die Änderung der Ableitung quer zur Kurve die Schranke aus der Volumenwirkung.

    F(x) = x − M G(x,W)             Radius r = 10⁻¹¹
    Q = obere Schranke für ‖I−M ∂G‖∞ auf dem Würfel um y
    E = obere Schranke für ‖M G(y,W)‖∞
    Q < 0,0042        E < 2,02 · 10⁻¹⁴        E+Qr < r

Damit existiert für jedes reelle W im untersuchten Intervall und jeden Parametersatz im jeweiligen Einschluss genau eine Lösung im betreffenden Würfel. Q < 1 sichert zugleich die Invertierbarkeit der quadratischen Matrix M. Der kleinste Abstand entlang einer Kausalrelation bleibt über 0,09. Ausserhalb von Z bleiben alle Gewichte positiv und kleiner als eins. Die Stellergrenze wird gesondert ausgewertet.

Eine zweite, komponentenweise Schranke Eᵢ+Qᵢr ergibt für die gesamte Kurve einen Fehler in Δ unter 1,50 · 10⁻¹⁸ und im Kontrast unter 3,95 · 10⁻¹⁶. Die Einzelvergleiche in Abschnitt 6 sind enger. Globale Eindeutigkeit und die Stabilität einer zeitlichen Entwicklung sind damit offen.

### Was Lean und Mathlib prüfen

Lean 4.24.0 prüft 58 neue Sätze. Frueh behandelt die Rückwirkung, die Inversion, den Positivitätswiderspruch und die Schranke für eine Zusatzreaktion. Zweig beweist die Eindeutigkeit der Seitenastauslese unter den Regularitätsbedingungen. Parameter leitet die Material- und Randdaten aus den Gleichungen ab. Transfer beweist die algebraische Entwicklung der Vorhersage und die Schranke für gleiche Eingaben. Zertifikat kontrolliert im Lean-Kernel die 28 gerundeten Tabellenzeilen mit ganzzahliger Skalierung, darunter die Vorzeichen, die Stellgrenze und eine Fehlerschranke von 10⁻¹⁴.

Die Intervallwerte aus #527, die konkrete Zuordnung der Matrixzeilen, die Newton-Rechnungen und die feineren numerischen Schranken prüft Python mit rationaler Arithmetik. Der Lean-Beweis umfasst die analytischen Folgerungen unter ihren angegebenen Voraussetzungen. Die vollständige numerische Kette ist nicht im Lean-Kernel formalisiert.

## 8 · Physikalische Konsequenz

Die Kette 7 bis 10 kann keine innere Kraft dazu verwenden, den fehlenden Nettobeitrag auszugleichen. Bei der Summation verschwindet jede solche Kraft paarweise. Das erklärt, warum eine neue Wahl von κ, m, a, b oder c bei unveränderter Vorgeschichte den Widerspruch nicht behebt.

**Der nächste entscheidende Versuch ist die unabhängige Bestimmung des Nettobeitrags an 7.** Soll die alte Geschichte bestehen bleiben, müsste ein zusätzlicher Austausch mit einem anderen Teil der Dynamik aus dessen eigener Bilanz folgen. Bei einer Änderung allein in r₇ ist die notwendige Grösse in Abschnitt 2 angegeben. Sie als freie Zahl einzusetzen wäre wieder eine Kalibrierung. Alternativ müsste eine eigenständige Anfangsdynamik die geänderten frühen Werte erzeugen, bevor die Ausgänge gelöst werden.

Bis dahin gibt es eine bedingte Vorhersage beim Wechsel von W und einen Ausschluss für die alten Referenzgeschichten. Eine autonome Vorhersage aus den ursprünglichen X6-Anfangsdaten bleibt offen. **P3 bleibt auf HOLD.**
