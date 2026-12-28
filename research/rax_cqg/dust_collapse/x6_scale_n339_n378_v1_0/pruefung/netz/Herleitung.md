# N369–378 · Welches Netz existiert schon vor der Wahl?

[Plan](Plan.md) · [Versuch](test.py) · [Zahlen](Lauf.txt) · [Gegenrechnung](kontrolle.py) · [Kontrolle](Kontrolle.txt)

## N369 · Kann jeder seinen Nachbarn ohne Rangliste bestimmen?

Jeder Stamm erhält eine eigene Marke aus M möglichen Werten. Der Prüfer kennt K ≥ 2 und stellt alle ungeordneten Paare bereit. Jeder Eingang behält den grössten kleineren und den kleinsten grösseren Wert samt Herkunft. Bei Gleichstand der beiden verglichenen Werte bricht der Versuch insgesamt ab. Ein zusätzliches Freigabesignal müsste den erfolgreichen Abschluss aller Listen belegen. Eine gegenseitige Wahl gibt genau eine ungerichtete Kante aus.

Bei verschiedenen Werten sind die beiden Extrema eindeutig. Zwei Werte sind genau dann gegenseitige Nachbarn, wenn kein dritter dazwischen liegt. Die Ausgabe ist der Pfad in aufsteigender Folge. Eine Sortierung benutzt nur die Kontrolle. Minima und Maxima sind von der Reihenfolge unabhängig. Der Endbefund ist unter Umbenennung kovariant, wenn Marken und Adressen mitwandern. Die Information über dritte Stämme verlässt die Klasse von N336.

## N370 · Wo versagt die Auswahl?

Für M = K von zwei bis sechs wurden sämtliche Wörter mit einer Sortierung verglichen, zusätzlich in umgekehrter Folge mit Wiederholung. Genau K! Wörter bestehen die Regel. Für (3,1,2,0) bestehen alle 720 Reihenfolgen der sechs Angebote. Bei (0,1,1,2,3) wird die Kollision abgewiesen. Solange alle Angebote geprüft und Ausgaben zurückgehalten werden, kann eine vorläufige Zuordnung bei gleichem Abstand auf derselben Seite keinen Gleichstand entscheiden. Ein verborgenes numerisches Vorrecht ist damit ausgeschlossen. Der Abbruch bei jedem Gleichstand ist unsere Vorschrift. Die Notwendigkeit für K ≥ 5 folgt nur in der Symmetrieklasse N304.

## N371 · Wie viel Zufall genügt bedingt?

Unter unabhängigen uniformen Marken mit M = 65 536 zählen wir die injektiven Wörter M!/(M−K)! unter M hoch K gleichwahrscheinlichen Wörtern, für K ≤ M. Darüber ist die Chance null. N367 prüft den Quotienten auf einem zweiten Weg. Für K = 128 erreichen 16 Bit pro Stamm rund 88,3288 %, für 512 nur 13,5158 %. Für mindestens 99 % bei K = 128 sind erstmals 20 Bit nötig, da jeder Faktor 1−i/M mit M wächst. Dies betrifft nur die Auswahl bei vollständigem Zugriff. Die Rechnungen mit 20 Bit beanspruchen keine entsprechende Uhrenpräzision. Die Beispiele (40503 j + 23) modulo 65536 erzeugen aufgrund des ungeraden Multiplikators verschiedene Testwerte. Sie sind deterministische Funktionsproben, keine autonome Zufallsquelle.

## N372 · Kann das Verfahren sein Ende erkennen?

Die Bücher führen für jeden Partner ein Empfangsbit. Wiederholungen eines unveränderten Angebots bleiben wirkungslos. Es gibt K(K−1) solche Bits zusätzlich zu den Marken, den zwei Kandidaten pro Stamm und den Adressen. K = 128 erfordert 8 128 Paarangebote und 16 256 gerichtete Sichtungen. Ein Vergleich mit dem eigenen Wert und höchstens einer mit dem gespeicherten Kandidaten genügen je Sichtung. Rückmeldungen und Abschluss sind Zusatzleistungen.

Beim Auslassen je eines Paars für K = 4, 8, 16 und 32 verweigert die Vollständigkeitsprüfung stets die Freigabe. Ohne sie ändert sich bei verschiedenen Marken die Ausgabe genau für die K−1 fehlenden Nachbarpaare. Ein übersprungener direkter Nachbar kann keine gegenseitige Ersatzkante herstellen, weil die Gegenseite ihn noch sieht. Schon (1,3) erfordert eine Kante, die bei späterer 2 unzulässig ist. Kann jedes Präfix der Zweiereingabe identisch in einer Fortsetzung mit verspäteter 2 auftreten, ist eine unwiderrufliche korrekte Ausgabe mit garantierter endlicher Wartezeit unmöglich. Bekannter Teilnehmerkreis, Frist oder Abschlussnachweis ändern diese Voraussetzung.

## N373 · Wie lässt sich der Zugriff im Modell darstellen?

Explorative Rechnung mit den Spalten aus N345, Variante II, Λ = 0. Die drei r-Uhren tragen je Stamm dieselbe Marke a als 1,8 + a·2⁻²⁶ mit Fehlern bis 2⁻²⁸. Runden in Rasterschritten liefert deshalb a. Ausser diesen Eingängen bleiben die Zeiten exakt wie festgelegt. Das feine Raster, die Lesbarkeit der gemeinsamen Vergangenheit und die Unterscheidung der Anschlüsse sind Zusatzdaten.

Jeder Stamm erzeugt vier P aus seinen vier Ausgängen bei p+jτ für j = 1,…,4, p = t(p), τ = 1/256. Zu jedem Paar entstehen vier unvergleichbare W bei p+5τ mit allen acht P als Eltern. Je Stamm folgen vier T bei p+6τ mit allen W seiner Paare als Eltern. Für jede gewählte Kante folgt ein O bei p+7τ mit den acht T beider Enden als Eltern. Die vier gleichzeitigen Kopien in W und T sind gesetzt. Für K = 2 haben alle T dieselben Eltern. Zuordnung und Anzahl folgen hier ausdrücklich aus der Präparation.

Die T können die Marken ihrer Eingänge vergleichen, sofern die eigene Herkunft bekannt ist. Der Code baut die zu einer erfolgreichen Wahl gehörige Ordnung von aussen auf. Er erzeugt weder die Vergleicher noch ein Protokoll zur globalen Freigabe aus der Wirkung. Bereits W hat jedes Paar in Kontakt gebracht. Das dichte Zugriffsnetz und der dünne Ausgabepfad müssen getrennt bleiben.

## N374 · Stimmen volle und reduzierte Rückwirkung überein?

Setze d = K−1, B = Kd/2 und A = 137/2. Ab W hat jeder indirekte Vorfahr mindestens vier Zwischenorte durch die jeweilige parallele Gruppe. Daher tragen nur direkte Eltern bei. Für die Spaltenmassen und Reaktionen ergibt sich mit h ∈ {1,2} als Ausgabegrad

    M_W = A + 60τ²,    M_T = A + 4dτ²,    M_O = A + 8τ²
    ΔR(P_j) = 4d(5−j)τ M_W
    R(W) = (8M_T − 20M_W)τ
    R(T) = (h M_O − 4d M_T)τ
    R(O) = −8τ M_O.

Die 60 sind zweimal die Summe der ersten vier Quadrate. In jeder Spalte hebt sich der Zufluss gegen den Abfluss auf. Zum Stamm samt P kommt pro freiem Ort mit Masse M der Wirkungsbeitrag 16−1024(M/L)², insgesamt mit Vielfachheiten 4B, 4K und d. Das Archiv enthält Vollrechnungen für K = 2, 3, 4, 5, 8, 12 und 16. Intervallvergleich für alle Reaktionen und die Wirkung ergibt keinen Widerspruch. Eine getrennte rationale Rechnung baut ab P die Vorgängerrelationen für sechs Grössen nochmals auf. Für grosse K verwenden wir die Formeln, keine vollständige Simulation.

## N375 · Wann übersteigt das Lesen die Lastgrenze?

Die Intervallrechnung über alle r schliesst die alten Orte und P ein. Sie gibt grob ab 7 313 eine sichere Verletzung. Die unabhängige Gegenrechnung verengt diese Schranke. Für P_j zur Zeit t = p+jτ ist die Anfangsreaktion −M·H. Hier ist M die Spaltenmasse aus N345 und H die entsprechende Summe der einfachen Zeitabstände mit denselben Koeffizienten. Der p-Term trägt jτ bei, die drei r-Zweige je die Abstände zu r, q, ℓ und v mit Faktoren 1, −9, 32 und −16. Alle Abstände sind positiv. Getrennte Extremwerte nach Vorzeichen schliessen die beiden positiven Faktoren ein. Die Kernintervalle für p, ℓ und v liegen innerhalb der verwendeten rationalen Grenzen. Die nachfolgende Änderung von P₁ steigt mit jedem weiteren Stamm um exakt 1122319/262144.

| K | Ergebnis bei vollständiger, kollisionsfreier Eingabe |
|---:|---|
| 2 bis 7 310 | Last unter 25 000. Bei 7 310 ist R(P₁) höchstens 24 995,8271. |
| 7 311 | Mit den Marken 0 bis 7 310 höchstens 24 999,0370 an P₁. Ersetzt man die höchste Marke durch 65 535, dort mindestens 25 000,1082. |
| 7 312 bis 65 536 | Bereits bei 7 312 mindestens 25 003,1835 an P₁ für alle Marken. Danach steigt die Untergrenze weiter. |

Die Anfangswerte begrenzen die negative Seite. P₂ bis P₄ bleiben bis 7 312 unter der Schranke. W,T,O liegen bis dort im Betrag unter (4·7311+2)·69τ. Die unveränderten früheren Reaktionen bestehen den Test einschliesslich der neuen P-Beiträge. Gewichte von W,T,O liegen im zulässigen Bereich, da ihre Spaltenmassen positiv und bis K = 65 536 kleiner als L sind. Das ist eine Grenze für diesen Aufbau und die gesetzte Norm. Bei so vielen Stämmen ist Kollisionsfreiheit selbst äusserst selten.

## N376 · Wie viel kostet der Vergleich mit N337?

Die Ordnung besitzt 107K + 4B + d Orte und ab den vier Stammanschlüssen 16K + 64B + 8d Links. Für jeden P gehen d Einheiten auf jeder Eingangskante ein, dann je eine an seine 4d Kinder. Jedes W empfängt acht und gibt acht ab. Jedes T behält 4d−h und versorgt je Ausgang eine Kante mit einer Einheit. Die O empfangen je acht. So werden genau 16Kd Anfangseinheiten gebraucht, wenn jede P-W-Kante mindestens eine ganze Einheit verlangt und keine spätere Einspeisung gestattet ist. Die Einheiten sind ein zusätzlicher Buchungsposten ohne Energiekalibrierung.

| K = 128 | N337 | Hier |
|---|---:|---:|
| Orte | 13 689 | 46 335 |
| Paarangebote | 10 795 über sieben Ebenen | 8 128 in einer Ebene |
| Startvorrat | 2 048 | 260 096 |
| Ergebnis | gemeinsamer Schluss | 127 Pfadkanten |

Hier entstehen 523 256 zusätzliche Links. 259 080 Einheiten bleiben bei T und 1 016 bei O. Der Faktor 127 im Vorrat folgt unter den jeweiligen Flussregeln. Die Aufgaben und die Darstellung der Angebote sind verschieden. In N337 blieben die Vergleiche ausserhalb der Ordnung. Hier fehlen weiterhin die Kosten der Informationsverarbeitung, Ausführungssperren und Rückstellung. Das Ausgabemodell hat keinen gemeinsamen Schlussort.

## N377 · Welche Störungen erkennt das Causal Lab?

[sicht.js](sicht.js) ruft das unveränderte signal.js aus dem Causal Lab auf. Je Durchlauf mit K = 16 werden 120 Angebote plus zyklisch 0 bis 7 Wiederholungen angenommen. Vier synthetische Lastreihen mit 512 Werten und 128 Referenzwerten prüfen den Aufruf. [Protokoll](Sicht.txt) mit nullbasierten Indizes. Ohne Zusatz kein Alarm. +40 bei Index 192 ergibt dort einen lauten Alarm. +2 ab 256 ergibt den ersten leisen Alarm bei 279. Die Kombination liefert beide. Die Änderungen wurden gezielt eingesetzt. Eine Ersetzung bei unveränderter Zahl wie N347 ist auf diesem Kanal prinzipiell unsichtbar.

Wegen der Periodizität und der fehlenden Messzeitachse ist dies ausschliesslich eine Funktionsprobe. Die Referenz- und Rauschannahmen aus NS11–30 rechtfertigen keine statistische Bewertung dieser Folge. Es gibt hier keine geeignete unabhängige Messreihe für einen Mehrkanaltest. Sämtliche mathematischen Entscheidungen sind vom Detektor unabhängig.

## N378 · Welche Aussage bleibt?

Der Speicher kann auf einem vollständig bereitgestellten Kommunikationsnetz die Auswahl von der Bearbeitungsreihenfolge lösen. Die Last der dafür präparierten Kontakte ist endlich überprüfbar. Eine autonome Entstehung der Kontakte selbst folgt daraus nicht. Wir brechen diese Deutung ab. Als nächstes wäre zu prüfen, ob ein bereits kausal begründeter dünner Zugang mit lokal überprüfbarem Abschluss genügt. Dazu müssen auch Weiterleitung, fehlende Nachrichten und die Rückwirkung des Abschlussnachweises bilanziert werden. P3 bleibt HOLD.
