# N619–N658 · Was weiss der nächste Kontakt?

29. Dezember 2026 · Variante II · Λ = 0 vorgegeben · P3 HOLD

[Grundlage N579–N618](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e5e707298069cba3d83994ea64678aa05e341990/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md) · [Entscheidung](Entscheidung.md) · [Prüfplan](Pruefplan.md)

Zwei Stämme mit je drei Zweigen erlauben neun Paarungen. Ein angenommenes Paar fügt einen eigenen Ort X an. Jeder Zweig darf in einer Runde einmal zum Zug kommen. Eine Runde endet, wenn alle sechs Zweige zum Zug kamen. Alle bisherigen X bleiben erhalten. Die Nummer eines Versuchs ordnet die Eingaben an das Verfahren. Zwischen den X entsteht dadurch keine Kausalbeziehung. Alle Versuche hier verwenden r = 1,8. Wir behandeln den Entscheider, den Leser in der Ordnung und das mechanische Hilfsgerät getrennt und prüfen ab N649 ihre Vereinbarkeit.

## N619 · Was soll der Speicher leisten?

Ausgangspunkt ist N616 bei r = 1,8 mit äusserer Stützung. Der Prüfer erhält nacheinander beliebige Teilmengen G der neun benannten Zweigpaare, darunter die leere Menge. Er meldet Annahme oder Ablehnung und aktualisiert seinen Zustand. Bei sechs Zählern auf 37 endet der Versuch. Für den Vergleich von Antwortfolgen antwortet der Endzustand auf jede weitere Frage mit Nein und bleibt stehen. Eine Ablehnung ändert auch sonst nichts. Wir verlangen exakte Antworten für jede Eingabefolge, ohne Zugang zu Verlauf, Uhr, aktueller Gesamtbelegung oder weiteren Daten. Der Vorschlag selbst wird von aussen geliefert.

## N620 · Welche Nachricht entscheidet die Annahme?

Jede Seite sieht ihren Einsatzvektor und weiss, welche ihrer Zweige verfügbar sind. Ihr Ja verlangt mindestens einen Einsatz, höchstens einen je Zweig und ausschliesslich verfügbare Zweige. Das logische Und beider Stimmen entscheidet. Für die Entscheidung links genügt somit ein Bit von rechts. Damit auch rechts fortgeschrieben werden kann, müssen beide Seiten das Ergebnis erfahren, etwa durch Austausch ihrer Stimmen. Der Versuch setzt eine eindeutige Zuordnung der Nachrichten zum selben G voraus.

Am Anfang führen die Mengen {(1,1),(2,2),(3,3)} und {(1,1),(2,1),(3,3)} links beide zum Profil 111. Nur die erste ist zulässig. Ohne weitere Daten kann die linke Seite die Entscheidung nicht treffen. Bei K = 3 gibt es unter 84 Vorschlägen 27 mit diesem linken Profil und sechs vollständige Paarungen. Damit gilt für die gleichverteilte Referenz erneut 27/84 = 9/28 nach N610.

## N621 · Wer wählt die Partner?

Selbst bei beidseitigem 111 und positiver Entscheidung bleiben sechs mögliche Zuordnungen. Kennt der Empfänger nur beide Profile und die Entscheidung, braucht er zur Rekonstruktion einer beliebig vorgegebenen vollständigen Paarung sechs unterscheidbare Meldungen, also mindestens drei Bit fester Länge. Eine Aufzählung der sechs Permutationen genügt. Falls G schon bekannt ist, entfällt diese Nachricht. Für die Fortschreibung der Zähler allein genügen die lokalen Vektoren und die gemeinsame Entscheidung. Die Auswahl eines G aus der Symmetrie bleibt eine andere Aufgabe.

## N622 · Wie werden die sechs Zähler zusammengefasst?

Sei m das gemeinsame Minimum und seien A, B die Mengen der minimal belegten Zweige links und rechts. Beide haben dieselbe Grösse n. Jeder Zähler ist m innerhalb seiner Menge und m+1 ausserhalb. Am Anfang gilt m = 0 und alle Zweige sind verfügbar. Eine Annahme entfernt auf jeder Seite die benutzten Zweige aus ihrer Menge. Sind beide Mengen leer, steigt m um eins und alle Zweige werden wieder verfügbar, ausser bei m = 37. Dann gilt Stopp, kodiert als zwei leere Mengen. Diese Vorschrift beweist die Darstellung durch Induktion und gibt eine vollständige Fortschreibung.

## N623 · Welche Zustände sind erreichbar?

Bei jedem m von 0 bis 36 gibt es für n = 3, 2, 1 genau 1, 9, 9 Mengenpaare. Jedes lässt sich mit Einzelvorschlägen erreichen. Zuerst werden m vollständige Runden durchlaufen, in jeder Runde alle drei Zweige je Seite einmal. Dann paart man die beiden gleich grossen Komplemente der gewünschten Mengen bijektiv und setzt die Paare einzeln ein. Auch der Stopp ist erreichbar. Somit gibt es 37 · 19 + 1 = **704** erreichbare Zustände. Das Argument braucht keine positive Wahrscheinlichkeit für vollständige Dreierangebote.

## N624 · Was lässt sich mit einer Frage unterscheiden?

Die zulässigen Einzelpaare bilden genau A × B. Die beiden Projektionen liefern A und B zurück, das leere Produkt kennzeichnet den Stopp. Verschiedene Produkte lassen sich durch ein Paar in ihrer symmetrischen Differenz unterscheiden. Gleiche Produkte entscheiden jeden einzelnen Vorschlag gleich. Damit gibt es genau **20** verschiedene Antwortfunktionen für die unmittelbar nächste Frage. Das sind 19 aktive Fälle und der Stopp. Eine einzelne Ja-Nein-Antwort benennt die Funktion im Allgemeinen nicht.

## N625 · Warum reichen diese 20 Fälle auf Dauer nicht?

Vergleiche gleiche aktive Mengen bei zwei verschiedenen Minima. Fülle zuerst die verbliebenen n Plätze und danach ganze Runden mit Einzelpaaren, bis der Zustand mit grösserem Minimum stoppt. Der andere hat alle Zweige verfügbar und nimmt noch ein Einzelpaar an. Beide Zustände liefern also verschiedene Antwortfolgen auf dasselbe Wort. Zusammen mit N624 trennt das jedes Zustandspaar. Jeder deterministische Prüfer mit den Eingaben aus N619 benötigt deshalb mindestens 704 Zustände. N622 erreicht die Schranke. Ein fester Binärcode benötigt **10 Bit**, denn 512 < 704 ≤ 1024. Das ist eine Aussage über den gesamten vom Prüfer benutzbaren Zustand. Daraus folgt keine Mindestzahl neuer physikalischer Orte.

## N626 · Wie lang muss eine trennende Folge sein?

Das grössere der beiden verschiedenen Minima beträgt mindestens eins. Bis zu dessen Stopp sind daher höchstens 36 Runden offen. Je ein Vorschlag kann die restlichen Zweige einer Runde vollständig paaren. Eine weitere Frage trennt die Zustände, insgesamt spätestens nach 37 Fragen. Mit Einzelpaaren genügen 109. Beide Grenzen sind scharf. Bei m = 0 und m = 1 mit jeweils allen Zweigen verfügbar sind bis einschliesslich der 108. angenommenen Paarverbindung alle Antworten identisch. Aus dem Zustand m = 1 müssen 108 Verbindungen bis zum Stopp entstehen, höchstens drei pro Frage. Die Unterscheidung gelingt erst mit der Folgefrage. Hier zählt allein die binäre Antwort aus N619, ohne separates Haltesignal.

## N627 · Welche Information bleibt bei der Fortschreibung erhalten?

Ist die Zahl T aller angenommenen Kontakte extern bekannt, gilt vor dem Stopp T = 3m + 3 − n. T liefert m und n. Bei gleichem T verbleiben höchstens neun verschiedene Mengenpaare, alle neun etwa bei T = 1. N624 trennt sie. Vier weitere Bit reichen und sind im schlimmsten Fall nötig. Der Zugriff auf T muss dafür erklärt werden. Ein Zähler der Versuche wäre wegen möglicher Ablehnungen kein Ersatz.

Für festes G hat jeder Folgezustand höchstens zwei Vorgänger. Bei Ablehnung bleibt er gleich, bei Annahme erhält man den Vorgänger durch Subtraktion beider Einsatzvektoren von den sechs Folgezählern. Das Einzelpaar (1,1) führt aus dem leeren Zustand durch Annahme und aus dem so entstandenen Zustand durch Ablehnung zum selben Ergebniszustand. Ein aufbewahrtes Entscheidungsbit behebt genau diese Mehrdeutigkeit bei bekanntem G. Dies bilanziert weder den Speicher für G noch die Arbeit für seine Bereitstellung oder Löschung.

## N628 · Gegenrechnung und kausale Grenze

[info.py](info.py) erzeugt die erreichbaren Zustände durch Breitensuche mit Einzelpaaren. Für alle 704 · 512 = 360 448 Eingaben aus Zustand und Vorschlag vergleicht es Mengenregel und direkte Zählerprüfung. Von 3 552 Annahmen entfallen 1 998, 1 332 und 222 auf K = 1, 2 und 3. Kontrollformel je Zustand und K ist die Zahl der K-elementigen Teilmengen von n zum Quadrat mal K!. Die Zählung gewichtet keine Wahrscheinlichkeiten.

Eine zweite Prüfung startet mit einer Klasse und gruppiert die Zustände nach Antwort und bisheriger Folgeklasse für jede Eingabe neu. Die 479 stets abgelehnten Vorschläge können keine Klasse spalten. [info.json](info.json) enthält die erlaubten Vorschläge je Mengenpaar und die Klassenzahlen ab Wortlänge null. Die Verfeinerung erreicht 704 erstmals bei den beiden Längen aus N626.

Im unveränderten Aufbau N618 sieht ein neues X seine beiden Eltern und ihre Vorfahren. Ein früherer Einsatz desselben Paars ist dort nicht sichtbar. Bereits beim zweiten identischen Einzelvorschlag müsste die Antwort von Ja auf Nein wechseln. Der Prüfer beschreibt deshalb einen Informationsbedarf. Woher das Signal dafür rechtzeitig kommt, bleibt zu prüfen.

## N629 · Ein Gebrauch als Spur

Wir übernehmen die 198 Orte aus N614 bei r = 1,8 und lassen alle alten Zeiten und Gewichte unverändert. Ein erster Kontakt X hat als Eltern je das erste r beider Stämme. Wir fragen, ob ein nächster Ort Y den Gebrauch dieser Zweige in seiner strikten Vergangenheit erkennen könnte. Die Minimalforderung ist X ≺ Y. So liegen X und seine beiden Eltern dem neuen Ort vor. Ein Gerät zur Auswertung, das Wissen über unbenutzte Alternativen und eine Auswahlregel sind damit noch offen. Y bezeichnet hier einen neuen Leseversuch bei r = 1,8.

In den Gleichungen ist m = Lw die skalierte Masse, A = 137/2, L = 280576/531. Eine frei stationäre Uhr braucht R = 0. Wir fordern 0 < m < L für die neuen Orte und |R| ≤ 25 000 überall. Die alten Uhren dürfen weiter gestützt sein.

## N630 · Schreiben ohne Rückmeldung

Mit den Zeiten q, ℓ und v aus dem Intervallkern von N618 hat ein direkt angeschlossener r-Zweig den Beitrag

    B(t) = (t−r)² − 9(t−q)² + 32(t−ℓ)² − 16(t−v)².
    x★ = (r−9q+32ℓ−16v)/8 ≈ 2,670704591.
    M = A + 2B(x★) ≈ 43,187631877.

X allein ist bei x★ frei stationär. Ein zweiter unabhängiger Kontakt zu derselben Zeit auf denselben oder auf zwei anderen Zweigen ist ebenfalls frei stationär. Gegenüber der Ausgangslage ändern sich 12 bzw. 24 alte Reaktionen. Beide Male fehlen X und seine Nutzungsinformation in der Vergangenheit des zweiten Kontakts. Die ungleichen Belegungen unterscheiden sich im vollständigen Zustand. Das zweimalige Belegen derselben Zweige verletzt die Zusatzregel N616 und dient als Negativkontrolle.

## N631 · Eltern eines Lesers

Wir verlangen die direkte Kante X ≺ Y. Bei jedem der vier übrigen Zweige wählen wir als weiteren Elternort r, dessen Vorgänger q oder keinen von beiden. r und q desselben Zweigs wären als direkte Eltern redundant. Es gibt 3⁴ = 81 beschriftete Fälle bei festem X, davon 16 ohne q. Die Anzahlen j der r und i der q ergeben 15 Klassen mit i+j ≤ 4. Die beiden über X erreichten Zweige tragen je −9, 16 und zweimal −8 an r, q und ℓ bei. Bei einem zusätzlichen q tragen q, beide ℓ und beide k die Koeffizienten 1, −9, 16. Die k haben Zeit v. Alle ferneren Vorfahren sind abgeschirmt. Damit ergibt sich

    Q(t) = (t−q)² − 18(t−ℓ)² + 32(t−v)²,
    mY = A + (y−x)² − 18(y−r)² + 32(y−q)² − 32(y−ℓ)² + jB(y) + iQ(y).

[ordnung.py](ordnung.py) zählt für jeden Fall sämtliche Zwischenorte und vergleicht die drei Polynomkoeffizienten mit dieser Rechnung.

## N632 · Was verändert der Lesevorgang?

Schreibe x = x★+h, y = x+d mit d > 0 und c = mY bei x = y = x★ als rechnerischen Achsenabschnitt. Diese Zeitgleichheit ist für die Kante selbst unzulässig. Mit

    a = 8j + 15i − 17,
    b = −18(x★−r) + 32(ℓ−q) + i[(x★−q)−18(x★−ℓ)+32(x★−v)]

folgt durch quadratische Ergänzung

    mX = M + 16h²,    mY = c + 2b(h+d) + (a−1)(h+d)² + d²,
    RX = −16mX h + mY d,    RY = −mY [b + (a−1)h + ad].

Bei h = 0 wird RX strikt positiv. Das gilt bereits aufgrund des direkten Links mit innerem Gewicht, unabhängig von der Elternwahl neben X. Auch eine gemeinsame statische Neulösung erfordert daher h > 0. Wir prüfen im Folgenden den grösseren Bereich h ≥ 0.

## N633 · Zusätzliche r genügen nicht

Für i = 0 gilt b ≈ −17,122988601. Bei j ≤ 2 ist a negativ. Die Klammer in RY ist dann strikt negativ. Bei j = 3 oder 4 ist a gleich 7 oder 15. Das einzige mögliche d für eine freie Enduhr ist d = −[b+(a−1)h]/a. Bei h = 0 ist dort mY = c−b²/a gleich rund −27,881445454 bzw. −18,198830383. Entlang dieser stationären Kurve ist dmY/dh = −2d, weil die partielle Ableitung nach d verschwindet. Für das ganze zusammenhängende Intervall ab h = 0 mit d > 0 bleibt die Masse negativ. Somit fehlt unter allen 16 Elternwahlen schon die zulässige freie Enduhr bei h ≥ 0.

## N634 · Ein früherer Zugriff ändert das Vorzeichen

Mit i ≥ 1 ist b positiv. Ausser bei i = 1 und j = 0 ist a > 1, womit die Klammer in RY positiv bleibt. Die vier beschrifteten Ausnahmen enthalten je ein zusätzliches q. Hier gilt a = −2, b ≈ 14,853668539 und c ≈ 110,268697621. Für festes X bei x★ gibt d = b/2 eine freie Enduhr. Dabei beträgt RX rund 1 638,244 und die Reaktion an einem k des zusätzlich benutzten Zweigs erreicht 32 326,733. Die Betragsgrenze ist verletzt.

## N635 · Eindeutige gemeinsame Neulösung

Im Ausnahmefall gilt für RY = 0 bei innerem Gewicht

    d = (b−3h)/2,    mY = c + 2bh − 3h² + 2d²,    0 ≤ h < b/3.

Die Masse ist auf diesem Bereich positiv. Es gilt dmY/dh = −2d. Das Produkt mY d sinkt daher strikt, während 16(M+16h²)h strikt wächst. Der Intervalltest liefert für die Differenz bei h = 1 ein positives und bei h = 2 ein negatives Vorzeichen. Der eindeutige Schnitt liegt bei h ≈ 1,144049339. Die Nullstelle ist für jede vom Kern eingeschlossene Ausgangslösung eindeutig.

## N636 · Die Last des Ausweichwegs

Die Vollrechnung ergibt x ≈ 3,814753930, y ≈ 9,525514191, mX ≈ 64,129214128 und mY ≈ 205,554375818. Beide neuen Uhren erfüllen die stationären Gleichungen. Von den alten Reaktionen ändern sich 17. Ein k am zusätzlichen Zweig erreicht 28 288,957499. Die vier möglichen q besitzen denselben lokalen Aufbau und dieselbe Ausgangsreaktion an k. Alle vier Lösungen scheitern daher an der Lastgrenze. Ausserdem wäre X vor dem Anschluss bei dieser Zeit mit RX ≈ −1 173,871761 belastet. Eine dynamische Erreichbarkeit folgt aus der gemeinsamen Nullstelle nicht.

## N637 · Gehaltener Leser und Zeitfehler

Mit h = 0, den vier übrigen r und äusserer Stützung des Kontakts und des Lesers genügt ein kleiner Abstand zur Übermittlung der Ordnungsrelation. Drei getrennte Rechnungen in Modelleinheiten ergeben

| d | mY | RX | RY |
|---:|---:|---:|---:|
| 0,009 | 1,040620 | 0,009366 | 17,678042 |
| 0,010 | 1,006659 | 0,010067 | 17,086013 |
| 0,011 | 0,972728 | 0,010700 | 16,495512 |

Bei allen drei Einstellungen ändern sich 36 alte Reaktionen. Der Spitzenbetrag bleibt 22 324,012998. Diese Stichstellen testen den Zeitversatz. Eine Fehlerkorrektur ist nicht enthalten. Die Lage von Y vor der Zeit des unvergleichbaren p ist bei der hier verwendeten lokalen Ordnungsbedingung erlaubt.

## N638 · Grenze der direkten Speicherung

[ordnung.json](ordnung.json) enthält die Klassen und die sieben vollständigen Kontrollaufbauten mit allen geänderten alten Reaktionen in Nullzählung. Der Kern prüft nach jedem Anbau die Zeitordnung, Gewichte, 118 geschützten frühen Reaktionen, 36 Zielreaktionen und die Lastsumme. Beide p behalten ihre bisherige Last.

Die Nutzung wird durch die Kante in der strikten Vergangenheit sichtbar. Zugleich schliesst die Rechnung für diese 81 Fälle die gemeinsame freie Stationarität der beiden neuen Orte unter der Lastgrenze aus. Daher endet hier die Suche nach einem frei lesenden Folgeschritt in dieser Klasse. Zusätzliche Zwischenorte, veränderte alte Zeiten und dynamische Träger bleiben offen.

## N639 · Kann derselbe Schalter zweimal arbeiten?

Wir prüfen eine schwächere Aufgabe als die kausale Fortsetzung. Auf zwei Stämmen mit je 99 Orten bei r = 1,8 setzen wir zwei einzelne Kontakte X₁ und X₂ wie in N614 an. Beide bleiben in der Ordnung unvergleichbar. X₁ nutzt das Zweigpaar (1,1), X₂ zuerst (2,2). Als Belastungsproben prüfen wir stattdessen (1,2) und (1,1) für X₂. Diese beiden Varianten würden am Minimumtest von N616 scheitern. Für jeden Versuch ist die Paarfolge vorgegeben. Nach der ersten Aktivierung bleiben alle Kräfte und die Bewegung des Schalters erhalten.

## N640 · Welche Daten muss das Gerät mitbringen?

Wir übernehmen die Zusatzmechanik mit Kraft +R aus N599–608. Die 198 Stammzeiten und zwei schon vorhandene Reservekoordinaten bilden t. Beide Reserven starten bei x★ aus N614. Am Sollpunkt t* ruhen alle Zeiten und ein gemeinsamer Anschluss u* = 0. Ein interner Weg s beginnt bei 0 mit Geschwindigkeit √2. Alle Trägheiten sind eins. Die kinetische Energie in der Entwicklungsvariablen λ ist

    T = (Σᵢ tᵢ′² + u′² + s′²)/2.

Die Phase s gibt an, welcher Kontakt als nächster aktiviert wird. Die Paarfolge steckt in festen Kopplungen. Ein zusätzliches bewegtes Register wird nicht unterstellt. Herkunft und Herstellung der Stämme, Reserven und Geräteparameter liegen vor dem bilanzierten Start. Die Vorspannung und die kinetische Startenergie werden hingegen vollständig mitgezählt.

## N641 · Woher kommt die Arbeit eines Kontakts?

Für die drei diskreten Ordnungen mit 0, 1, 2 aktiven Kontakten sei Vᵢ(t) = −L²Sᵢ(t)/4096. Inaktive Reserven tragen keine Spalte. Mit Dᵢ = Vᵢ − Vᵢ₋₁ gilt bei t* für i = 1, 2

    Dᵢ* = d = m²/4 − L²/256 ≈ −624,323531808.

Hier ist m = 137/2 + 2B(x★). Auch bei gemeinsamer Nutzung eines Zweigs ändert X₂ keine bestehende Spalte. Fᵢ ist der volle Reaktionsvektor der jeweiligen Ordnung am Sollpunkt, mit Nullen auf inaktiven Reserven. Jeder Zuwachs bᵢ = Fᵢ − Fᵢ₋₁ hat auf beiden Seiten je sechs von null verschiedene Einträge nach N614. An X selbst verschwindet die Reaktion. Alle Vektoren summieren sich über ihre Orte zu null. Die gespeicherten Zahlen in [dynamik.json](dynamik.json) sind gerundet, die Konstruktion verwendet die Formeln.

## N642 · Eine bewegliche Vorspannung

Wir ändern die Mechanik aus N604. Ein einziger Satz Federn hat vom Weg abhängige Ruheversätze. Für 0 ≤ z ≤ 1 sei h(z) = z³(10 − 15z + 6z²), links konstant 0 und rechts konstant 1. Mit h₁ = h(s), h₂ = h(s−1), κ = 10⁶ setzen wir

    F(s) = F₀ + h₁ b₁ + h₂ b₂,       a(s) = t* − F(s)/κ,
    U = κ/2 Σᵢ (tᵢ − u − aᵢ(s))²,
    W = V₀ + h₁ D₁ + h₂ D₂ + U.

Die Bewegung folgt dem negativen Gradienten von W. Die Kopplung an s ist beidseitig. Insbesondere geht die Arbeit beim Verschieben der Ruheversätze in die Kraft auf s ein. Zwischen den diskreten Endlagen ist dies ein Hilfspotential ohne einzelne zugehörige X6-Ordnung.

## N643 · Bleiben frühere Uhren wirklich stehen?

Am Sollpunkt erzeugt der Anteil aus V genau F(s), U liefert −F(s). Die Kraft auf u ist die Summe der Einträge von F(s) und verschwindet. Daher bleiben t*, u* mit Anfangsgeschwindigkeit null exakt in Ruhe. Für feste Phasen ist die Krümmung quer zur gemeinsamen Translation positiv. Die Abschätzung N603 liefert in allen drei Ordnungen den maximalen negativen Kantengrad 212 nach Betragsgewichtung und 2L·212 < κ. Der V-Anteil ist in jedem Abschnitt eine konvexe Mischung zweier Nachbarordnungen. Diese Kontrolle beweist keine Langzeitstabilität der Bewegung. Der Kern prüft Gewichte, Zeitordnung, 36 Ziele, 118 geschützte Orte und die Lastgrenze in jeder diskreten Lage. Die Spitzenlast beträgt rund 22 324,013. Beide p bleiben gestützt.

## N644 · Wie erkennt die Bilanz die Wiederverwendung?

Auf der Sollbahn gilt U* = ‖F(s)‖²/(2κ). Wir schreiben

    α = d + F₀·b₁/κ ≈ −629,986692825,
    β = ‖b₁‖²/(2κ) ≈ 1,696125862,
    γ = b₁·b₂/κ = jβ.

Die identischen Zweige liefern dieselben Projektionen auf F₀ und dieselben Normen für beide Kontakte. Jeder gemeinsame Zweig trägt genau die halbe quadrierte Norm von b₁ zum Skalarprodukt bei. Alle übrigen Träger der Einträge sind disjunkt. Daher zählt j die gemeinsam benutzten Zweige, von 0 bis 2. In der ersten Rampe steigt W relativ zum Start um αh + βh², in der zweiten relativ zur Zwischenlage um (α + γ)h + βh². Der Kreuzterm entsteht allein im Träger. Die Änderung von V bleibt gleich.

## N645 · Durchgang ohne Rücksetzen

Aus α + 4β < 0 folgt für beide Rampen eine mit h fallende potentielle Energie. Die Schaltenergie Tₛ = s′²/2 beginnt bei 1 und nimmt um genau den Verlust von W zu. Die Beschleunigung auf Rampe i ist −h′(s−i+1)[α + (i−1)γ + 2βh]. Somit bleibt s′ ≥ √2 und s erreicht 2 spätestens bei λ = √2. Im disjunkten Versuch ergibt sich in Modelleinheiten

| s | V − V₀ | U | Tₛ |
|---|---:|---:|---:|
| 0 | 0 | 3 140,431207 | 1 |
| 1 | −624,323532 | 3 136,464172 | 629,290567 |
| 2 | −1 248,647064 | 3 132,497137 | 1 257,581134 |

Bei einem oder zwei gemeinsamen Zweigen endet Tₛ bei 1 255,885008 bzw. 1 254,188882. [dynamik.py](dynamik.py) vergleicht die volle Wirkung mit der Spaltensumme und prüft je Rampe elf Stellen. Der kontinuierliche Durchgang folgt aus der Ungleichung.

## N646 · Was trägt den Impuls?

Das Potential hat keine explizite λ-Abhängigkeit. Multiplikation jeder Bewegungsgleichung mit der jeweiligen Geschwindigkeit ergibt (T+W)′ = 0. Die gemeinsame Translation von t und u lässt W unverändert, also bleibt Σᵢ tᵢ′ + u′ = 0. Der innere Impuls s′ wächst um √(2Tₛ am Ausgang) − √2. Zwei Massen der Grösse 2 mit festem Schwerpunkt und Relativweg s realisieren die kinetische Energie s′²/2 mit Impulsen ±s′. Nach der zweiten Rampe laufen sie weiter. Anhalten oder Zurückstellen würde einen weiteren Mechanismus mit eigener Energie- und Impulsaufnahme verlangen.

## N647 · Ausgeschaltete und fehlerhafte Kopplung

Ohne beide Kontakte und ohne Änderung der Vorspannung läuft s mit unveränderter Energie 1. Alle Zeiten bleiben in Ruhe. Bei aktivem Gerät, aber Start aus Ruhe, verhindert h′(0) = 0 den Anlauf. Verschiebt man den Energieansatz um +700 je aktivierter Spalte, reicht die Startenergie selbst für die erste Endlage nicht. Diese Abhängigkeit besteht trotz unveränderter Endkräfte.

Bleibt die zweite Gegenkraft auf (2,2) eingestellt, während die zweite Kontaktspalte (1,2) oder (1,1) nutzt, ist der Rest auf der angenommenen Sollbahn h₂ mal der Differenz beider zweiten Lastzuwächse. Bei h₂ = 1 betrifft er 12 bzw. 24 Orte mit Spitzenbetrag 702,076560. Die Sollbahn scheitert bereits für h₂ > 0. Diese Werte prüfen die Kraft am Sollpunkt, die anschliessende Fehlbewegung wurde nicht integriert.

## N648 · Was hat sich fortgesetzt?

Ein einziges vorbereitetes konservatives Gerät kann unter diesen Annahmen zwei vorgegebene Kontakte nacheinander aktivieren. Die zweite Rampe übernimmt die volle erste Last und Schaltenergie. Der mechanische Weg speichert den Ablauf. Er meldet keine unerwartete Belegung zurück und liegt ausserhalb der X6-Ordnung. Ein kausaler Zugriff beider Seiten, die Bereitstellung zusätzlicher Koordinaten und die autonome Auswahl der Kennlinien bleiben offen. Eine dynamische Erzeugung neuer Freiheitsgrade oder ein geschlossener wiederverwendbarer Speicher ist damit nicht belegt.

## N649 · Kann ein späterer Leser alle bisherigen X aufnehmen?

N638 betrifft einen einzigen Kontakt. Jetzt verlangen wir von einem neuen Endort Z, dass alle k bisherigen X in seiner Vergangenheit liegen. Diese X sind unvergleichbar, gleich spät bei x★ und maximal. Z erhält alle direkt und wahlweise j noch unbenutzte r. Die übrigen r sind durch die X ohnehin erreichbar. Weitere Eltern sind hier ausgeschlossen. Jeder X mit Z als direktem Nachfolger erhielte mZ·(tZ−x★) > 0. Auch wenn Stützen diese Zusatzlast tragen, muss Z für einen freien Leser noch seine eigene Nullgleichung erfüllen. Wir prüfen diese schwächere Forderung.

## N650 · Wie zählen gemeinsam genutzte Zweige?

Schreibe tZ = x★ + D mit D > 0. Im Folgenden ist D der Abstand zur Referenzzeit, auch bei Verschiebung einzelner X. In einem Zweig mit n Einsätzen liegen zwischen r und Z genau n Kontakte. Bei q, beiden ℓ und beiden k erhöht sich die Zahl der Zwischenorte um 1, 2 bzw. 3. Die alten, weiter zurückliegenden Orte haben schon mindestens vier Zwischenorte. Für einen unbenutzten direkt angeschlossenen Zweig gilt n = 0. Ein übergangener Zweig liefert nichts. Mit C = (1,−9,16,−8), ab Index 4 null, gilt

    Hₙ(t) = Cₙ(t−r)² + Cₙ₊₁(t−q)² + 2Cₙ₊₂(t−ℓ)² + 2Cₙ₊₃(t−v)²,
    mZ = A + kD² + Σ Hₙ(x★+D) = c + 2bD + aD².
    RZ = −mZ(b+aD).

Damit genügen die sechs Einsatzhäufigkeiten. Die Zuordnung der Partner hat keinen Einfluss auf diese Spalte. H₀ = B und B′(x★) = 0.

## N651 · Vollständige Prüfung der ausgeglichenen Belegungen

Nach N622 liegen pro Seite nach k angenommenen Kontakten die Zahlen ⌊k/3⌋, ⌊(k+1)/3⌋, ⌊(k+2)/3⌋ bis auf Vertauschung vor. Bei k = 1 sind fünf Werte von j möglich, bei k = 2 drei, ab k = 3 jeweils nur null. [spur.py](spur.py) prüft 117 Typen. Es sind 129 Teilmengen bei je einem festen Profil pro k, keine Zählung der Historien. Für k = 1 gilt N633. Für 2 ≤ k ≤ 11 haben a und b jeweils gleiches striktes Vorzeichen.

| k | a bei j = 0 | b gerundet |
|---:|---:|---:|
| 2 | −34 | −34,246 |
| 3 | −51 | −51,369 |
| 4 | −16 | −21,915 |
| 5 | 19 | 7,540 |
| 6 | 54 | 36,994 |
| 7 | 23 | 10,731 |
| 8 | −8 | −15,531 |
| 9 | −39 | −41,794 |
| 10 | −22 | −27,863 |
| 11 | −5 | −13,931 |

Bei k = 2 bleibt a selbst mit 2 · 8 zusätzlich negativ. Die ungerundeten Intervalltests verwenden das Raster des Kerns. Wegen des Widerspruchs an Z entfällt für diese Typen eine Suche nach zulässigen Gesamtlasten.

## N652 · Ab wann verschwinden die Zweigbeiträge?

Ab k = 12 trägt jeder Zweig mindestens vier X. Alle Hₙ verschwinden identisch. Damit ist mZ = A + kD² und RZ = −mZ kD < 0. Das beweist den Ausschluss bis 111 und algebraisch auch für grössere ausgeglichene Belegungen, falls man die bisherige Kapazitätsgrenze aufhebt. Die Ordnung enthält die Geschichte weiterhin. Ihre Beiträge zur Massenspalte verschwinden wegen der endlichen Reichweite von C. Ein frei stationärer vollständiger Leser dieser Form fehlt schon bei gestützten X.

## N653 · Was ändert eine ausgelassene Verbindung?

Als gezielte Lockerung nehmen wir vier zulässige Einzelkontakte AA, BB, CC, AA. Die beiden Buchstaben bezeichnen jeweils den linken und rechten Zweig. Z erhält direkt den ersten, zweiten und vierten Kontakt sowie die zwei r der C-Zweige. Das CC bleibt in der Ordnung, ist für Z aber unsichtbar. Im Vergleich zum vollständigen Leser fehlt ein X, beide C-Zweige sind nun direkte Eltern. Der für Z sichtbare Einsatz ist beidseits (2,1,0). Die Kontrolle ohne Z lässt alle vier X bei x★ frei. Mit Z folgt

    mZ = A + 3D² + 2(H₂+H₁+H₀)(x★+D),
    a = 17,    b ≈ −4,791715151,    c ≈ 35,843756036.

## N654 · Ein freier Leser belastet seine Quellen

D = −b/17 ≈ 0,281865597 gibt mZ ≈ 34,493136383. Damit ist Z frei und das Gewicht zulässig. Jeder der drei gelesenen Kontakte erhält R ≈ 9,722428484. Der verborgene Kontakt bleibt frei. Die Lastgrenze hält. Das Hindernis aus N651 lässt sich also durch eine geänderte Vorgängermenge bei k = 4 vermeiden. Die Lösung verfehlt die simultane Freistellung bei beibehaltenen Kontaktzeiten.

## N655 · Kann man die vier Gleichungen gemeinsam lösen?

Wir verschieben die drei sichtbaren X auf x★+h. Die Zeiten der Zweige und der unsichtbaren X bleiben fest. Die einzige Änderung der Lesermasse bei festem D ist 3[(D−h)²−D²]. Aus RZ = 0 und den drei gleichen X-Gleichungen folgt

    D(h) = (3h−b)/17,       g(h) = D(h)−h,
    mZ(h) = c + 3h² − (b−3h)²/17,
    F(h) = 16(M+16h²)h − mZ(h)g(h) = 0.

Strikte Ordnung verlangt g > 0. Innere Gewichte erzwingen h > 0. Selbst bei separat wählbaren Verschiebungen muss jedes h dieselbe Gleichung 16(M+16h²)h + mZ h = mZ D erfüllen. Die linke Seite wächst strikt. Daher sind die Verschiebungen gleich. Mit mZ′ = −6g und g′ = −14/17 wächst F strikt im zulässigen Bereich. Dieser ist zusammenhängend, da g und mZ dort fallen und M+16h² steigt. Der Kern bestätigt F(0) < 0 < F(0,05). Die Intervallhalbierung schliesst die eindeutige Lösung ein.

## N656 · Vor und nach dem Anschluss

Die gemeinsame Neulösung ergibt h ≈ 0,013505178, g ≈ 0,270743686, tZ ≈ 2,954953454 und mZ ≈ 34,470747123. Alle X und Z sind nun frei stationär. Die maximale Last beträgt 22 324,012998. Die 118 geschützten Reaktionen und 36 Ziele bleiben erhalten, beide p bleiben belastet. Vor Anschluss von Z tragen die drei verschobenen X je rund −9,332737128. Eine durchgehend freie Entwicklung aus dem ursprünglichen Zustand wurde damit nicht konstruiert. [spur.json](spur.json) dokumentiert die Zwischenlagen, die Vergangenheit und sämtliche durch Z geänderten Reaktionen. Die direkte Kontrolle mit gerundeten Ausgangswerten in [kontrolle.py](kontrolle.py) bestätigt die Lage der Nullstelle numerisch.

## N657 · Derselbe Leser muss entgegengesetzt entscheiden

Vergleiche die vier Kontakte aus N653 mit der zulässigen Verlängerung um BB. Auch dieses zweite BB wird für Z ausgelassen. Z sieht in beiden Fällen genau AA, BB, AA und die beiden C-Anschlüsse mit denselben Vorfahren. Alle Zeiten und Gewichte dieser Vergangenheit stimmen überein, sowohl beim festgehaltenen x★ als auch nach der jeweiligen statischen Neulösung. Das folgt exakt aus den unveränderten Vorgängermengen und N655. Die Reaktionen an früheren Zweigen können sich unterscheiden, weil sie Nachfolger einbeziehen.

| Tatsächliche Belegung je Seite | Noch verfügbare Zweige | Nächster Vorschlag BB |
|---|---|---|
| (2,1,1) | B und C | annehmen |
| (2,2,1) | C | ablehnen |

Für die Regel zählen wir nur die X. Z ist ein zusätzlicher Beobachter. Dieselbe lokale Eingabe verlangt zwei verschiedene Antworten. Ein deterministischer Entscheider aus diesen Daten scheitert an mindestens einer Geschichte. Bei gleich gewichtetem Paar erreicht auch private Zufallswahl höchstens 1/2 Treffer. Dies ist eine konstruierte Gegenprobe ohne Aussage über die Häufigkeit solcher Paare in der Natur.

## N658 · Entscheidung und Abbruch

Die Vorbereitung nach N645 gestattet einen zweiten Übergang aus der ersten mechanischen Endlage. Ihre programmierten Kennlinien liefern die Auswahl bereits mit. Die direkte, vollständige Lesung bei unveränderten X scheitert nach N651–652. Die partielle Lesung nach N655 kann die neuen Gleichungen gemeinsam erfüllen, verliert aber die Information aus N657. Ein autonomer weiterer Übergang aus diesem Teilzustand wurde deshalb nicht simuliert. Die drei Resultate stammen aus verschiedenen Versuchen und ergeben zusammen kein autonomes Gerät.

Offen bleibt ein eigener Übertragungsweg, der etwa die Bestätigung über BB rechtzeitig vor der Entscheidung transportiert. Er müsste zwei unterscheidbare Vorzustände erzeugen und seine Lasten schon während der Übertragung übernehmen. Der Ausschluss umfasst weder alle verteilten Speicher noch bewegliche frühere Zweige. Eine Rate pro physikalischer Zeit, eine kosmologische Aussage und eine Freigabe von P3 folgen daraus nicht.
