# X6-SCALE N499–N538 · Zwei freie Uhren und die Last der früheren Orte

Variante II mit gesetztem Λ = 0. Alle Zeiten und Reaktionen sind Modellgrössen. Die älteren Schrittangaben beziehen sich auf [N459–N498](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e5ae89a99a159ffb38bf09429ca3acb3e5768d20/research/rax_cqg/dust_collapse/x6_scale_n459_n498_v1_0/pruefung/Herleitung.md).

## N499 · Was müsste eine Kette leisten?

Geprüft wird eine endliche, unverzweigte Folge T₀ = X, T₁ = Y, …, Tₕ mit h ≥ 1. Nur der unmittelbare Vorgänger ist jeweils direkter Elternort ab T₁. X hat wie in N459 mindestens zwei ausgewählte r-Äste. Vor der Auswertung fordern wir strikte Ordnung, innere Gewichte und verschwindende Einzelreaktionen aller frei variierbaren neuen Uhren, einschliesslich des letzten Orts. Eine einzelne notwendige Gleichung kann die Familie ausschliessen. Ihr Bestehen allein genügt nicht.

## N500 · Wie entsteht die Reaktion?

Sei tⱼ die Zeit von Tⱼ, dⱼ = tⱼ−tⱼ₋₁ > 0, x = t₀, y = t₁. Mit kᵢⱼ strikten Zwischenorten und C = (1, −9, 16, −8), danach null, gelten für neue Orte

    mⱼ = 137/2 + Σᵢ≺ⱼ C[kᵢⱼ](tⱼ−tᵢ)²,     sⱼ = (∂mⱼ/∂tⱼ)/2,
    wⱼ = mⱼ/L,   L = 280576/531,            0 < mⱼ < L.

Die eingesetzte Wirkung je neuer Spalte ist 16−1024(mⱼ/L)². Ihre Summe nach tⱼ abgeleitet und mit L²/4096 multipliziert ergibt

    Rⱼ = −mⱼ sⱼ + Σₐ₌₁…min(4,h−j) C[a−1] mⱼ₊ₐ (tⱼ₊ₐ−tⱼ).

Frühere Spalten enthalten keine spätere Zeit. Für einen Nachfolger mit mehreren direkten Eltern wäre die Zahl der Zwischenorte erneut zu zählen.

## N501 · Der erste Nachfolger

Nach N470 gilt für n gewählte Äste s₁ < (1−9n)d₁ < 0. Ohne Nachfolger ist R₁ positiv. Ein einzelnes Z = T₂ ergänzt bei gleicher Präparation genau +m₂d₂. Auch nach freier Neueinstellung bleibt R₁ für h = 2 strikt positiv, solange Ordnung und innere Gewichte gelten.

## N502 · Der erste negative Beitrag

Mit T₃ kommt bei Y der Term −9m₃(d₂+d₃) hinzu. Ein Vorzeichenwechsel einzelner Summanden ist noch kein Gleichgewicht. Die entscheidende Gleichung liegt nun bei T₃ selbst.

## N503 · Das dritte Glied nach X

In der Vergangenheit von T₃ sind T₂, Y, X und die rᵢ mit 0, 1, 2 und 3 Zwischenorten wirksam. Folglich

    s₃ = d₃ − 9(d₃+d₂) + 16(t₃−x) − 8 Σᵢ(t₃−rᵢ)
       < −8d₃ − 9d₂ + (16−8n)(t₃−x) < 0.

Das letzte Vorzeichen nutzt n ≥ 2 und jedes rᵢ < x. Für h = 3 folgt R₃ > 0.

## N504 · Wo endet der kurze Ausschluss?

Auch für h = 4 gilt R₃ = −m₃s₃ + m₄d₄ > 0. Damit scheitern **null bis drei Nachfolger hinter Y** in jeder der 48 Kontaktformen selbst bei beweglichen alten Uhren. Ab h = 5 kann ein negativer Beitrag auch T₃ erreichen. Der Beweis entscheidet diese Fälle nicht.

## N505 · Warum die letzte Zeit keine Nullstelle auswählen kann

Für j ≥ 4 liegen nur vier wirksame Vorgänger in der Kette. Aus 1−9+16−8 = 0 folgt

    sⱼ = −dⱼ₋₁ + 8dⱼ₋₂ − 8dⱼ₋₃.

Daher ist sₕ unabhängig von tₕ. Bei positivem Gewicht muss dₕ₋₁ = 8(dₕ₋₂−dₕ₋₃) gelten. Dann ist mₕ konstant in tₕ. Die Gleichung am Endort allein lässt jedes geordnete tₕ zu, sofern die Masse im zulässigen Bereich liegt.

## N506 · Kontrolle mit einer flachen Endspalte

Setze je ein r der Referenzstämme, x = 2,70 und (d₁,d₂,d₃,d₄) = (0,01, 0,02, 0,08, 0,01). Mit den Referenzintervallen für ℓ und v aus N458 ergeben sich 43 < m₀ < 44 und 50 < m₁ < 51. Für die folgenden Spalten liefert Einsetzen exakt m₂ = 79,1947, m₃ = 52,2884 und m₄ = 68,5056. Es gilt s₄ = 0, aber s₃ = −15,22 und R₃ = 796,514504. Der Test isoliert die Endbedingung, ohne eine Lösung für X zu verlangen.

## N507 · Welche Bedingung bleibt davor?

Für h ≥ 5 verlangt Rₕ₋₁ = 0 zusätzlich sₕ₋₁ > 0 und dₕ = mₕ₋₁sₕ₋₁/mₕ. Ohne Neueinstellung einer bereits stationären letzten Uhr scheitert sogar jeder einzelne Kettenanbau beliebiger Länge, denn er erhöht ihre Reaktion um mₕdₕ > 0. Das lässt eine gemeinsame Neuberechnung offen.

## N508 · Sattel für jede längere stationäre Kette

Für h ≥ 4 und sₕ = 0 gilt ∂sₕ/∂tₕ = 0 und ∂sₕ/∂tₕ₋₁ = −1. Im Block der letzten zwei Zeiten hat die Hesse-Matrix der gewichtseliminierten Wirkung deshalb den Enddiagonaleintrag null und beide Nebendiagonaleinträge 4096mₕ/L². Ihre Blockdeterminante ist −(4096mₕ/L²)² < 0. Jeder etwaige gemeinsame stationäre Punkt ist damit ein Sattel, sofern beide Zeiten unabhängig in einer offenen Umgebung variieren dürfen. Dies schliesst ein lokales Minimum oder Maximum aus. Existenz bei h ≥ 5 und dynamische Stabilität bleiben offen.

## N509 · Was ändert eine Verzweigung hinter dem direkten Leser?

Beim alten direkten Leser bleibt der eigene Beitrag zu R_Y aus N470 positiv. Sei Z neu und Y sein direkter Vorgänger. Selbst wenn Z weitere, mit Y unvergleichbare r-Eltern erhält, liegen zwischen Y und Z null Orte. Der Zusatz zu R_Y lautet +m_Z(z−y) > 0. Bei einer Gabel aus zwei unvergleichbaren direkten Nachfolgern addieren sich zwei positive Terme. Dies gilt für jede nichtleere Antikette solcher Nachfolger ohne weitere Ergänzung. Die andere reine Fortsetzung mit zwei neuen Orten ist die Kette, die an N503 scheitert. Ein weiterer direkter Zugang **zum Nachfolger** hilft hier also nicht.

## N510 · Wechsel der Eltern des Lesers

Jetzt endet der Aufbau bei Y. Unter den sechs r-Orten gehen n nach X, mindestens einer aus jedem Stamm. Y erhält X und j weitere, bislang unbenutzte r als Eltern. Die übrigen r bleiben unverbunden mit X und Y. Die 360 beschrifteten Anordnungen aus N478 haben 2 ≤ n ≤ 5 und 0 ≤ j ≤ 6−n. Die Referenzzeiten mit r = 1,8 führten dort zu null zulässigen stationären Lesern. Gesucht ist jetzt ein Gegenbeispiel zur Verallgemeinerung auf andere Präparationen. Das lokale Kriterium verlangt strikte Ordnung, 0 < m_X,m_Y < L und beide neuen Einzelreaktionen null. Es stellt keine Bedingung an die stationäre Einstellung der alten Uhren.

## N511 · Eine geänderte Präparation

Die Suche variierte die Abstände zwischen ℓ, q und r. Ein einfacher Fund lässt q = 1,7 und die alten ℓ- und k-Zeiten unverändert. **Nur die sechs r werden auf 2,5 gestellt.** Diese Wahl stammt aus der Suche. Sie ist keine Vorhersage. Die alte Präparation wird damit von aussen geändert und anschliessend festgehalten. Für ℓ und v gelten die Referenzintervalle aus N498. Unter den n Eltern von X ändere man eine r-Zeit um e. Die übrigen r, auch die j zusätzlichen Eltern von Y, bleiben auf r. Definiere

    s = (r−9q+32ℓ−16v)/8,   d = x−s,   u = y−s,
    α = 1−9n+8j,   β = n[9(s−r)+16(q−ℓ)].
    B(t) = (t−r)²−9(t−q)²+32(t−ℓ)²−16(t−v)²,
    C(t) = −9(t−r)²+16(t−q)²−16(t−ℓ)².

Hier ist s ≈ 2,758205 die stationäre Kontaktzeit ohne Leser und ohne Eingriff.

## N512 · Zwei Gleichungen für zwei neue Uhren

Der gestörte r-Ort ist direkter Vorgänger von X und hat genau einen Zwischenort vor Y. Die zusätzlichen r-Eltern von Y tragen je B(y) bei. Daher

    m_X = 137/2 + n B(x) − 2e(x−r) + e²,
    m_Y = 137/2 + (y−x)² + n C(y) + j B(y) + 18e(y−r) − 9e²,
    R_Y = −m_Y [αu − β − d + 9e],
    F = −R_X = (8nd−e)m_X − (y−x)m_Y.

Bei positivem m_Y und α ≠ 0 gibt R_Y = 0 exakt u = (β+d−9e)/α. Nun genügt eine Nullstelle von F entlang dieses Graphen.

## N513 · Welche Anordnungen scheitern weiterhin?

Für e = 0 gilt s > r. Bei y ≤ s ist die halbe Ableitung der Lesermasse aus N470 um 8j(y−s) ergänzt und bleibt negativ. Bei y > s ist β+d > β−(s−r) > 0, also muss α positiv sein. Für n ≥ 3 ist α ≤ 1−9n+8(6−n) ≤ −2. Für n = 2 bleiben nur j = 3 und j = 4. Von den 360 Anordnungen scheitern damit 315 unabhängig von der X-Gleichung. Für die übrigen gibt es neun Wahlen des ersten Elternpaars und jeweils vier oder eine Wahl der zusätzlichen r. Die gleich präparierten Äste liefern identische lokale Spalten für gleiche (n,j), auch wenn je nach Auswahl verschieden viele Zusatzeltern pro Stamm beteiligt sind.

## N514 · Existenznachweis für alle 45 übrigen Anordnungen

[gegenprobe.py](gegenprobe.py) wählt mit rationalen Mittelpunkten durch Halbierung in 0 ≤ d ≤ 1/20 ein enges Intervall. Erst danach prüft das Programm mit den gesamten Eingabeintervallen strikt F(links) < 0 < F(rechts). Auf dem ganzen kleinen Intervall prüft es positive, innere Gewichte und die Zeitordnung. Für jede zulässige gemeinsame Wahl von ℓ und v folgt die Existenz aus Stetigkeit. R_Y verschwindet kraft der Einsetzung. Eine direkte Rechnung über die Vorfahrenmengen kontrolliert beide Spalten und Reaktionsreste separat. Vor k liegen aus Sicht der wirksamen Spalten keine benötigten älteren Beiträge, denn schon zwischen h und X über ein r liegen sechs Orte.

| n | j | Anordnungen | x | y | m_X | m_Y |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 36 | 2,781811 | 3,632718 | 41,616075 | 18,472653 |
| 2 | 4 | 9 | 2,762974 | 3,165055 | 41,607523 | 7,896206 |

Gerundete Werte für e = 0. Mindestens drei Zusatzeltern sind in dieser Präparation und diesem Vergleichsraum erforderlich und ausreichend, sofern n = 2. Die Zählung betrifft die beiden neuen Uhren. Kein allgemeines Minimum für andere Zeiten oder Ordnungen folgt daraus.

## N515 · Eingangskontrolle in beiden Richtungen

Wir ändern jeweils den ersten an X angeschlossenen r-Ort aus A oder B um ε = ±0,001 oder null. Gekoppelt gilt e = ε. Zur Kontrolle wird genau dessen Kante nach X entfernt, ohne ihn unter die Zusatzeltern von Y zu nehmen. Damit gilt n = 1 und e = 0 in den beiden Spalten. Der Eingriff an der alten Uhr bleibt erhalten. Andere r des Senders können Y weiter erreichen. Geprüft wird die Abhängigkeit von diesem einzelnen Eingang. Jede Ordnung wird gegen ihre eigene unveränderte Eingabe verglichen. Bei auf den jeweiligen Nullwerten gehaltenen x,y ist Δm_Y = 9e[2(y−r)−e]. Bei erneuter Lösung beider Gleichungen ergeben sich folgende Kontraste, in beiden Richtungen gleich.

| j | ε | Gehalten | Neu gelöst | Entkoppelt, beide Modi |
|---:|---:|---:|---:|---:|
| 3 | −0,001 | −0,020397927 | −0,020321032 | 0 |
| 3 | +0,001 | +0,020379927 | +0,020280384 | 0 |
| 4 | −0,001 | −0,011979992 | −0,011935474 | 0 |
| 4 | +0,001 | +0,011961992 | +0,011906863 | 0 |

## N516 · Ist die bedingte Lösung entartet?

Auf dem Graphen R_Y = 0 gelten dy/dx = 1/α und dm_Y/dx = −2(y−x). Es folgt

    dF/dx = 2(8nd−e)² + 8n m_X + 2(y−x)² + (1−1/α)m_Y > 0.

Dies gilt in den eingeschlossenen Intervallen, auch bei der entkoppelten Kontrolle mit α > 1. Dort ist die Nullstelle eindeutig. Nach Elimination der Gewichte beträgt die zweite y-Ableitung der Wirkung −4096αm_Y/L². Die Krümmung nach weiterer Elimination von y ist −4096(dF/dx)/L². Damit ist der Zeitblock der gekürzten Wirkung bei festen alten Uhren negativ definit. Da die ungekürzte Wirkung in den reinen Gewichtsrichtungen positive Krümmung hat, ist die bedingte Lösung insgesamt ein Sattel. Eine Bewegungsgleichung folgt daraus nicht.

## N517 · Wo bleibt eine äussere Last?

Bei unveränderter neuer Präparation der Stämme und vorgegebenen alten Zeiten vergleiche man den Zustand vor und nach Hinzufügen von X und Y. An jedem der j zusätzlichen r-Eltern entsteht ΔR_r = m_Y(y−r) > 0. An jedem k-Ort eines zu X führenden Astes gilt ΔR_k = −8m_X(x−v) < 0. Der Leser ist von dort vier Zwischenorte entfernt und leistet an diesem k keinen Beitrag. Die alten Reaktionen können also selbst bei zwei frei stationären neuen Uhren nicht alle unverändert bleiben.

## N518 · Umfang der Gegenprobe

[gegenprobe.json](gegenprobe.json) enthält die Anzahlen, acht Intervallsätze unter `roots` mit Schlüssel n,j,1000e und 24 Kontrollen unter `tests`. Die Zweige sind abwechselnd A, B nummeriert. Die ersten zwei r führen vor der Entkopplung nach X, die nächsten j nach Y. Sender 0 und 1 wählen den ersten Eingang des jeweiligen Stamms, E ist 1000ε. `fixed` und `adjusted` geben die Kontraste an, `held_RY` die Reaktion bei gehaltenen Uhren. Die Residuen nach Neueinstellung stammen aus dem direkten Spaltentest. Intervallgrenzen werden nach aussen auf 10⁻¹⁸ gerundet und als Brüche ausgegeben. Die Kontrollrechnungen verwenden dieselben Modellannahmen. Die frühere Nullzählung bei r = 1,8 bleibt gültig. Die neue Präparation erlaubt bedingte stationäre Auslese, ihre Herstellung und die Übernahme alter Lasten bleiben offen.

## N519 · Welche Teile des Modells werden jetzt mitgerechnet?

Nach dem lokalen Fund prüfen wir die ganze Ordnung. Je Stamm erzeugt Order.stem(6) des unveränderten N498-Kerns 99 Orte. Die ersten vier Gewichte je Stamm bleiben 1/8. Sonst setzt der Kern die inneren Gewichte nach der jeweiligen Spaltengleichung ein. Die alten Zeiten sind vorgegeben. Sechs r haben die neue Präparation, alle übrigen Zeiten stammen aus N498. X und Y ergänzen die 198 Orte. Die streng lokale Zeitordnung fordert spätere Zeiten nur entlang der Relationen. Die gefundenen Leser liegen vor der Gesamtfront p ≈ 4,696. Eine Geburt erst nach allen alten Zeiten leisten sie nicht.

## N520 · Bestehen die 45 Lösungen in der vollen Ordnung?

[familie.py](familie.py) übernimmt die rationalen Zeitintervalle aus N514 bei e = 0 und baut jede beschriftete Ordnung auf. Der Kern zählt alle Zwischenorte über die transitive Vergangenheit und berechnet Gewichte und Reaktionen neu. Alle 45 Fälle erfüllen die Gewichtsgrenzen, die 36 Zielgleichungen und die Lastgrenze 25 000. Die Einschliessungen für R_X und R_Y enthalten null bei Beträgen unter 10⁻¹⁰. Grundlage der Existenz ist der Vorzeichenwechsel in N514, nicht die Grösse der numerischen Reste.

## N521 · Bleiben die alten Uhren im selben Zustand?

Wir vergleichen mit denselben zwei neu präparierten Stämmen ohne X und Y. Die ersten 59 Reaktionen je Stamm und die 18 Zielreaktionen je Stamm werden nicht berührt. Jeder benutzte Ast hat sechs betroffene Orte r, q, zweimal ℓ und zweimal k. Bei j = 3 ändern sich 30 alte Reaktionen pro Fall, bei j = 4 sind es 36. Das sind andere Orte als die 36 Ziele. Intervalle der Änderungen an diesen Orten schliessen null strikt aus.

## N522 · Zweite Berechnung des Falles mit vier Zusatzeltern

[bilanz.py](bilanz.py) bestimmt für j = 4 die Zeiten nochmals ohne Zugriff auf die rationalen Ergebnisdateien. Es setzt die analytische Leserzeit ein und halbiert mit der vollen 200-Orte-Reaktion −R_X im Intervall 0,003 ≤ d ≤ 0,006 bis zur Breite 10⁻¹⁵. Das Modell prüft in beiden Richtungen die gekoppelte und die um eine Kante reduzierte Ordnung bei je drei Eingaben und zwei Modi. Das ergibt 24 Datensätze inklusive identischer Kontrollen. Die identische Nullpräparation der Modi wird wiederverwendet.

## N523 · Wirkung einer einzelnen Änderung

| Eingabe | Uhren | Δm_Y | R_X | R_Y |
|---:|---|---:|---:|---:|
| 0 | beide | 0 | 0 | 0 |
| +0,001 | gehalten | +0,01196199 | +0,04645675 | −0,07117351 |
| +0,001 | neu gelöst | +0,01190686 | 0 | 0 |
| −0,001 | gehalten | −0,01197999 | −0,04646519 | +0,07095803 |
| −0,001 | neu gelöst | −0,01193547 | 0 | 0 |

Beide Sender ergeben dieselben Werte. Ohne die gewählte Eingangskante bleibt Δm_Y null. Die übrigen Zweige des Senders bleiben mit Y verbunden. Die maximale absolute Reaktion in diesen 24 Rechnungen beträgt gerundet 22 324,013. Der Vergleich betrifft m_Y. Die Änderung des Modellgewichts beträgt Δm_Y/L. Der Eingriff kommt direkt in der Vorfahrensumme vor. Weder eine experimentelle Ablesevorschrift noch ein dynamischer Prozess, der die Zeiten nachstellt, ist hergeleitet.

## N524 · Beispiel der verteilten Last

Für die gekoppelte Nullpräparation mit j = 4 gibt die Tabelle die Änderungen pro Ort an. Die Werte sind gerundet. Bei ℓ und k gilt jeder Betrag zweimal pro Ast.

| Weg des Astes | r | q | ℓ | k |
|---|---:|---:|---:|---:|
| über X | −36,321 | −212,955 | +642,405 | −543,468 |
| direkt zu Y | +5,251 | −104,115 | +190,820 | −128,538 |

Zwei Äste führen über X und vier direkt zu Y. Festhalten bei gleichem früherem Zustand erfordert lokal die Gegenänderung −ΔR. Bereits das Herstellen der neuen Präparation gegenüber r = 1,8 wäre eine eigene Aufgabe. Die Tabelle isoliert nur den nachfolgenden Anbau.

## N525 · Trägt die Gesamtbilanz?

Für Fᵢⱼ = mⱼ C[k](tⱼ−tᵢ) erhält Rᵢ den Beitrag +Fᵢⱼ und Rⱼ den Beitrag −Fᵢⱼ. Fᵢⱼ selbst kann negativ sein. Bei festen Gewichten steht Lwⱼ anstelle von mⱼ. Daher ist Σᵢ Rᵢ = 0 für jede dieser Ordnungen. Nach Subtraktion der jeweiligen Ausgangsordnung folgt Σ_alt ΔR = −R_X−R_Y. Bei neu gelösten Zeiten verschwindet die Summe trotz der Änderungen aus N524. Bei gehaltenen Zeiten und +0,001 ist sie rund +0,02471676. Diese Identität ist eine Folge der gemeinsamen Zeitverschiebung. Sie bilanziert keine physikalische Energie.

## N526 · Können alle bisherigen Uhren gleichzeitig frei werden?

In jedem Stamm endet ein zusätzlicher Ort p an den sechs e-Orten seiner Zieltripel. Jeder weitere Vorfahr von p ist Vorfahr aller sechs e und hat daher mindestens sechs Zwischenorte bis p. Sein Koeffizient verschwindet. Solange p keine Nachfolger erhält, gilt also exakt

    R_p = −m_p Σᵢ₌₁…₆ (t_p−t_eᵢ) < 0.

Das Vorzeichen gilt bei jeder strikten Neuordnung der Zeiten entlang derselben Relationen und positivem Gewicht. Es gilt auch für frei veränderte e-Zeiten. An der Präparation aus N522 ist R_p ≈ −5 657,166 je Stamm. Dieser Befund betrifft bereits den Ausgangsstamm. X und Y verursachen die p-Last nicht. Der Kern kontrolliert die aktiven Vorfahren und die Gleichung in den 24 Rechnungen.

## N527 · Welche Aufgabe lässt sich damit abbrechen?

Ein simultaner innerer stationärer Punkt mit **allen** Uhren unabhängig frei ist ausgeschlossen, solange mindestens ein solches p maximal bleibt. Eine numerische Suche nach dieser Nullstelle wurde deshalb nicht ausgeführt. Jede reine Verlängerung hinter Y, die p unberührt lässt, erbt diesen Ausschluss, auch wenn die neuen Gleichungen für sich offen sind. Wird p als Randuhr festgehalten, entfällt seine freie Gleichung. Auch eine neue Kante ab p oder eine Zwangsbedingung verändert die Aufgabe. Der Beweis entscheidet nicht, ob nur die übrigen früheren Uhren bei gehaltenem p nachgestellt werden können.

## N528 · Was fehlt zur Autonomie?

Die 45 Lösungen entlasten die beiden neuen Uhren gleichzeitig. An den früheren Orten bleiben Randreaktionen. Es fehlt ein Modell für deren Träger, die Kosten der Präparation und die zeitliche Entwicklung bei einer Störung. Eine Bewegungsgleichung oder physikalische Arbeit ist durch die stationäre Wirkung allein nicht definiert. Für die Auswahl einer Geburt trennen wir daher im folgenden Vergleich die Wirkung eines Vorschlags von seiner Realisierung und kehren zur unveränderten Referenz r = 1,8 zurück.

## N529 · Können beide Seiten dieselbe Belastung sehen und trotzdem verschieden oft Erfolg haben?

Wir nehmen die Schicht aus N488–N498 ohne Leser als separaten Kontrollversuch wieder auf. Alte Zeiten sind vorgegeben. Jeder der drei r-Orte von A kann mit jedem der drei von B über ein eigenes, zu den übrigen neuen Orten unvergleichbares X verbunden werden. Ein vorgeschlagenes Paar kostet zwei Links. Ab jetzt enthält jeder Vorschlag **genau drei verschiedene Paare**. Der ganze Vorschlag gelingt, wenn kein Elternort öfter als einmal benutzt wird. Das ist eine zusätzliche Kapazitätsregel. Die sechs Links zählen vor der Ablehnung. Mit Wiederverwendung wären laut N490 alle diese Vorschläge zulässig.

## N530 · Welchen Wert weist die Wirkung einem Vorschlag zu?

Jede neue Spalte hat bei der symmetrischen Referenz denselben stationären Zeitpunkt x★ = b/8. Mit b = r − 9q + 32ℓ − 16v und a = r² − 9q² + 32ℓ² − 16v² liefert N460 für zwei Äste die Modellmasse m = 137/2 + 2(a − b²/8). Mit 1,65467793 < ℓ < 1,65467794 und 1,13025358 < v < 1,13025359 aus dem Referenzkern folgt 43 < m < 44 < L/8. Der Kern gibt nach Einsetzen des inneren Gewichts w = m/L den Einzelbeitrag s = 16 − 1024w² > 0. Die neuen Spalten haben keinen Einfluss auf die Vergangenheit der anderen. Die Änderung der Wirkung ist daher bei jedem Vorschlag genau 3s, auch bei Überbelegung. Das ist ein Vergleich an festgehaltenen alten Uhren. Eine freie gemeinsame Lösung folgt daraus nicht.

## N531 · Welche Vorschläge sind bis auf Vertauschungen gleich?

Ein Einsatzvektor nennt in fester Reihenfolge die Benutzungszahlen der drei Elternorte einer Seite. Für die Klassifikation sortieren wir seine Ziffern absteigend und erlauben auch Stammtausch. Die 84 Dreiermengen aus neun Paaren bilden vier Bahnen.

| Profile beider Seiten | Zahl | Erfolg |
|---|---:|---|
| 111 und 111 | 6 | ja |
| 111 und 210 | 36 | nein |
| 210 und 210 | 36 | nein |
| 111 und 300 | 6 | nein |

Für 111 und 111 gibt es sechs Bijektionen. Für 111 und 210 wählen wir die Seite mit Doppelbelegung, den doppelt und den einfach benutzten Ort und den allein zugeordneten Partner, also 2·3·2·3 Fälle. Für 210 und 210 wählen wir beidseits die unbenutzten und die doppelt benutzten Orte, also 6² Fälle. Die restlichen sechs sind Sterne. [regel.py](regel.py) erzeugt zu jedem Vertreter alle Bilder unter den 72 Vertauschungen und vergleicht die Mengen mit der direkten Aufzählung.

## N532 · Welche Daten sollen übereinstimmen?

Auf jeder Seite verlangen wir 111 mit Wahrscheinlichkeit 1/2 und jede der sechs Anordnungen von 210 mit Wahrscheinlichkeit 1/12. Beide Gesetze wählen innerhalb einer Bahn gleichverteilt. Sie sind daher unter unabhängigen Zweigvertauschungen und Stammtausch invariant.

* Gesetz A wählt immer die Bahn 111 und 210.
* Gesetz B wählt mit je halber Wahrscheinlichkeit die Bahn 111 und 111 oder die Bahn 210 und 210.

In A ist die Seite mit 111 gleichverteilt. In B tragen beide Seiten dasselbe sortierte Profil. Die Verteilung jedes einzelnen Stamms erfüllt in beiden Fällen exakt die Vorgabe.

## N533 · Erkennen zwei beobachtete Paare den Unterschied?

Jedes Paar erscheint mit Wahrscheinlichkeit 3/9. Es gibt 18 ungeordnete Kombinationen zweier verschiedener Paare mit gemeinsamem Elternort und 18 ohne gemeinsamen Elternort. Innerhalb jeder Klasse sind die Kombinationen symmetrisch. Die erwartete Zahl gemeinsam ausgewählter Kombinationen mit geteiltem Elternort ist 1, denn jede Seite liefert mit Wahrscheinlichkeit 1/2 genau eine solche Kombination. Unter den drei gewählten Paaren gibt es insgesamt drei Kombinationen. Damit gelten in beiden Gesetzen für gleichzeitige Auswahl **1/18 mit gemeinsamem Elternort und 1/9 ohne gemeinsamen Elternort**. Zusammen mit den Einzelwerten bestimmt das jede Zweierverteilung. Der Code prüft jede der 36 Kombinationen einzeln in Bruchrechnung.

## N534 · Was sieht der alte Stamm?

Bei festem Referenzzustand ist der Zuwachs des alten Reaktionsvektors auf Seite A gleich d₁u₁ + d₂u₂ + d₃u₃. Dabei ist d der Einsatzvektor und uᵢ der Beitrag einer Verbindung am i-ten r-Ort. Für jeden alten Vorfahren hängt der Beitrag vom lokalen Intervall, dem Zeitabstand und der gemeinsamen Masse m ab. Der gewählte Partner im getrennten anderen Stamm ändert keine dieser Grössen. Dasselbe gilt auf B. Also haben beide Gesetze für jeden Stamm sogar dieselbe Verteilung des **gesamten lokalen Reaktionsvektors am vorgeschlagenen Aufbau**. Dies gilt vor der Kapazitätsentscheidung. Wer die akzeptierten Schichten oder beide Seiten gemeinsam sieht, hat mehr Information.

## N535 · Wie weit können die Erfolgsraten auseinanderliegen?

Seien E und F die Ereignisse, dass A bzw. B das Profil 111 trägt. Erfolg bedeutet E ∩ F. Beide Randwahrscheinlichkeiten sind 1/2. Daher liegt die Erfolgswahrscheinlichkeit zwischen 0 und 1/2. Gesetz A erreicht 0, Gesetz B erreicht 1/2. Jede Mischung erhält die oben genannten Daten und erreicht den entsprechenden Zwischenwert. Die Schranken sind scharf. Unter diesen Bedingungen reichen der Wirkungswert, exakt sechs Links, alle Zweierverteilungen und selbst beide getrennt bekannten Stammverteilungen zusammen nicht zur Bestimmung der Erfolgsrate aus.

## N536 · Welche Zusatzannahme würde eine Auswahl liefern?

Eine Vorschrift, die jeder beschrifteten Dreiermenge allein nach ihrem Wirkungswert dasselbe positive Gewicht zuweist und dann normiert, liefert 6/84 = 1/14 Erfolg. Sie erfüllt die lokale Vorgabe aus N532 nicht. Beschränkt man schon den Auswahlraum auf vollständige Paarungen, erzwingt Symmetrie die Gleichverteilung auf sechs Möglichkeiten und der Erfolg ist eins. Lässt man bei unveränderten Referenzzeiten die leere Schicht zu und minimiert die eingesetzte Wirkung über alle 512 Schichten aus N490, gewinnt wegen s > 0 allein die leere Schicht. Jede dieser Vorschriften erfordert eine eigene Entscheidung über Auswahlraum, Mass oder Vergleichsregel. Der Vergleich verwendet den ausgewiesenen Beitrag einschliesslich der Konstanten je neuem Ort.

## N537 · Wie finden sich die Partner?

Die unabhängigen Zweigvertauschungen wirken transitiv auf den neun Paaren. Eine deterministische, unter diesen Symmetrien unveränderte Auswahl ist leer oder voll. Eine feste Dreierauswahl ist damit ausgeschlossen. Die Zufallsgesetze oben setzen einen gemeinsamen Kandidatenraum voraus. Solange ein isolierter Stamm nur seine eigene Vergangenheit kennt, erhält er dieselbe Eingabe mit und ohne den getrennten zweiten Stamm. Eine rein lokale Funktion dieser Eingabe kann keinen nachweislich existierenden fremden Partner bestimmen. Eine globale Erweiterungsregel oder zusätzliche gemeinsame Daten bleiben möglich.

## N538 · Was bleibt für die Geburtsrate offen?

Schon bei einem sicher unternommenen Versuch unterscheiden sich die mittleren Zahlen akzeptierter neuer Orte unter A und B mit 0 und 3/2. Eine zusätzliche unabhängige Freigabe mit Wahrscheinlichkeit α multipliziert diese Mittelwerte mit α und verändert zugleich die mittleren Vorschlagskosten. Das Argument mit α betrifft ein freies Budget. N535 galt bei festem Budget. Keiner dieser Vergleiche liefert eine physikalische Zeitskala, den Träger der alten Lasten oder ein Gesetz für die nächste Schicht. Die Herleitung einer autonomen Rate aus den geprüften Daten bleibt offen.
