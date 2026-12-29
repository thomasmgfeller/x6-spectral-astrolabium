# X6-SCALE N579–N618 · Wer übernimmt die Rückwirkung?

29. Dezember 2026 · Variante II · Λ = 0 gesetzt · interne Modellprüfung. Eine Uhr ist hier eine Zeitvariable tᵢ an einem Ereignisort. Frei stationär heisst Rᵢ = 0. Wird sie festgehalten, muss eine Stütze die Gegenreaktion liefern. Das Betragslimit 25 000 gilt je Ort in Modelleinheiten. Die drei Untersuchungen bei r = 2,5 benutzen unterschiedliche Randbedingungen. N609 beginnt einen eigenen Versuch bei r = 1,8.

[Definitionen und Ausgangszustände N499–538](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/227c9e7b90d44f0b5ce362835e33c9247f88afbf/research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/pruefung/Herleitung.md) · [Vorstudie N539–578](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/227c9e7b90d44f0b5ce362835e33c9247f88afbf/research/rax_cqg/dust_collapse/x6_scale_n539_n578_v1_0/pruefung/Herleitung.md) · [Entscheidung](Entscheidung.md)

## N579 · Kann ein zweiter Ort die Last zurücknehmen?

Aus N514 und N539 übernehmen wir beide Stämme mit je 99 Orten, sechs r-Zeiten bei 2,5 und das bereits stationäre Paar X,Y. Alle 200 Zeiten bleiben fest. Ein neues Paket enthält genau zwei Orte mit p ≺ z₁ ≺ z₂. Für jedes direkt an z₁ angeschlossene p verlangen wir seine eigene Nullreaktion. Auch z₁ und z₂ sollen frei stationär sein. Die 36 Zielreaktionen und die ersten 59 Reaktionen pro Stamm sind geschützt. Es gelten die innere Gewichtslösung 0 < m < L = 280576/531 und die Lastgrenze 25 000. Alle übrigen alten Reaktionen werden beim konstruktiven Test einzeln bilanziert.

## N580 · Wie viele Möglichkeiten gibt es?

Die alten Eltern beider Orte stammen aus den beiden p, sechs r und X,Y. Wir zählen direkte Eltern ohne redundante Kanten. Die erste Menge U ist eine Antikette und enthält mindestens ein p. Für den zweiten Ort kommen zu z₁ die Elemente einer Antikette V hinzu. V darf leer sein und muss U samt dessen Vergangenheit meiden. Ein alter Nachfolger eines Elements von U darf dagegen in V liegen. Alle alten Zeiten liegen höchstens bei P = t_p. Jede solche Kombination ist daher mit t₁ = P+d und t₂ = P+e für 0 < d < e zeitlich geordnet.

[paar.py](paar.py) durchsucht für jede der 45 beschrifteten Präparationen beide Potenzmengen der zehn Anschlüsse. Die 11 043 ersten Fälle aus N544 ergeben zusammen **280 935** Kombinationen. Das ist eine Zählung vor der Gewichtsprüfung. Der folgende Ausschluss behandelt ganze Zeitbereiche.

Als Gegenprobe markieren wir jeden alten Anschluss mit 0, 1 oder 2, je nachdem, ob er Vorfahr von keinem, nur dem zweiten oder beiden neuen Orten ist. Die Werte fallen entlang der Ordnung schwach ab. Die Maxima der beiden Schwellenmengen bestimmen die direkten alten Eltern nach Entfernen redundanter Kanten. Die beiden p erlauben fünf Belegungen mit mindestens einer 2. Für die Marken x,y an X,Y zählt man je Präparation 5 · 3^(4−j) Σ_{x=0}² (3−x)² Σ_{y=0}ˣ (3−y)^j. Das ergibt 6285 für j = 3 und 6075 für j = 4, also 36 · 6285 + 9 · 6075 = 280 935.

## N581 · Das Vorzeichen am alten Ende

Zwischen p und z₂ liegt genau z₁, da p im alten System maximal ist. Der Koeffizient wechselt von 1 auf −9. Mit b und a aus N541 für die erste Spalte gilt nach Anbau

    ΔR_p = m₁ d − 9m₂ e,
    R₁ = −m₁(b+ad) + m₂(e−d).

Vorher ist R_p kleiner als −5657. Jede Lösung müsste daher ΔR_p > 5657 erreichen. Das zweite Glied der ersten Gleichung wirkt dieser Entlastung entgegen.

## N582 · Ein getroffenes Ziel kann die Entlastung verhindern

In 9702 ersten Fällen bleibt ein Ziel vom Typ e zur Zeit null mit Koeffizient −9 aktiv. Für dieses Ziel liegen vor z₂ mindestens p und z₁ im offenen Intervall. Das einzige mögliche positive Gegenglied benutzt den Koeffizienten 16. Andernfalls ist der Zielerhalt unmöglich. Bei Erhalt folgt zwingend

    16m₂(P+e) = 9m₁(P+d),
    m₂ e = (9/16)m₁ e(P+d)/(P+e) > (9/16)m₁ d.

Die strikte Ungleichung folgt aus P(e−d) > 0. Somit ist ΔR_p negativ. Dieses Argument braucht keine Stationarität der neuen Uhren.

## N583 · Die übrigen ersten Spalten

Bei abgeschirmten Zielen ist m₁ = c + 2bd + ad². Die Intervallrechnung zählt die Zwischenorte direkt über die transitiven Vergangenheiten. Die Fälle zerfallen nach der ersten Spalte wie folgt.

| Bedingung | Erste Fälle | Mit zweiter Elternwahl | Folge |
|---|---:|---:|---|
| Ziel aktiv | 9702 | 268 029 | N582 |
| c,b,a negativ | 171 | 369 | m₁ < 0 |
| b < 0, a = 0 | 90 | 972 | R₁ > 0 |
| b > 0, a ≥ 8 | 1080 | 11 565 | N584 |

Die Zeile mit negativer Steigung setzt für den Reaktionsvergleich beide Massen positiv voraus. Die zweite Uhr verstärkt dort die bereits positive Reaktion der ersten.

## N584 · Warum eine freie erste Uhr das Problem verschärft

In der letzten Zeile verlangt R₁ = 0 die Gleichung m₂(e−d) = m₁(b+ad) > 8m₁d. Damit folgt aus N581 sogar ΔR_p < −71m₁d. Der Widerspruch entsteht vor der Prüfung von R₂, der Lastobergrenze und weiterer Einzelreaktionen. Der Beweis benutzt an z₂ nur die Kausalordnung und die Positivität von m₂. Er überträgt sich deshalb auf zusätzliche alte Eltern ausserhalb des gezählten Vorrats am **zweiten** Ort, solange p vorher maximal war und die erste Spalte unverändert bleibt.

## N585 · Eine Teilaufgabe mit echter Lösung

Bleibt das alte Ende gestützt, können beide neuen Uhren gleichzeitig frei sein. Wir wählen die Nummerierung ab null. X hat Eltern 83 und 182, Y hat X, 90, 189 und 196. Für z₁ wählen wir 98, 197, X, 90, 97, 189 und 196. Für z₂ wählen wir z₁ und Y. Die zweite Spalte enthält für jeden Vorfahren von z₁ einen zusätzlichen Zwischenort. Die direkte Zählung liefert mit gerundeten Koeffizienten

    m₁ = c + 2bd + 17d²,      c ≈ 42,964462628, b ≈ 22,940054627,
    m₂ = h + 2ke − 2e² + (e−d)²,  h ≈ 19,362944638, k ≈ 9,563518913.

Hier bezeichnen h und k lokale Polynomkoeffizienten. Die Rechnung benutzt durchgehend die ungerundeten Intervalle aus dem Kern und den N514-Einschlüssen in gegenprobe.json.

## N586 · Nullstelle beider Reaktionen

Aus R₂ = −m₂(k−e−d) = 0 wählen wir e = k−d. Dann ist m₂ = h + d² + (k−d)². Für die erste Uhr reicht die einzige Gleichung

    F(d) = m₁(b+17d) − m₂(k−2d) = 0.

F ist stetig, F(0) liegt bei −74,259 und F(0,1) bei +155,906. Die linke Grenze dient nur als Polynomwert. Die Intervallhalbierung behält entgegengesetzte Vorzeichen bei und schliesst eine innere Nullstelle auf höchstens 10⁻¹³ ein. Die Prüfung aller Nebenbedingungen erfolgt auf diesem kleinen Intervall. Es ergeben sich d ≈ 0,033375971 und e ≈ 9,530142942. Die Existenz beruht auf dem Vorzeichenwechsel.

## N587 · Was die alten Uhren dafür übernehmen

Die direkte Nachrechnung mit allen 202 Orten ergibt t₁ ≈ 4,729023872, t₂ ≈ 14,225790843 und die Massen 44,514693064 und 110,187683087. Alle Gewichte sind zulässig. Der grösste Reaktionsbetrag liegt bei 22 324,013. Kein Beitrag trifft die 118 geschützten frühen Orte oder die 36 Ziele. Von den 200 alten Reaktionen ändern sich genau 36. [paar.json](paar.json) enthält sämtliche Änderungen mit Index und Vorher-Nachher-Werten.

| Ort | Vorher | Nachher |
|---|---:|---:|
| beide p, je | −5657,166010 | −15 106,619621 |
| X | 0 | 20 262,449531 |
| Y | 0 | 1167,226135 |

Die Summe bleibt wegen paarweise entgegengesetzter Beiträge null. Die zuvor freien Uhren X,Y würden nun beide Gegenkräfte benötigen.

## N588 · Reichweite und Abbruch

Die gemeinsame Freistellung von p und den beiden neuen Uhren scheitert bei dieser ersten Elternklasse selbst mit der zusätzlichen inneren Ordnung. Eine weitere Zeitsuche für diese Fälle entfällt. Die Teilkonstruktion belegt, wie die freie Stationarität am neuen Ende mit einer grösseren Last am alten Ende einhergehen kann. Sie gibt keinen Ablauf zur Herstellung der neuen Orte an. Ein erst am zweiten Ort angeschlossenes p, andere erste Eltern, längere geordnete Pakete und bewegte frühere Zeiten bleiben ausserhalb des Satzes.

## N589 · Was geschieht nach dem Loslassen?

Wir testen die Bewegung nach einer bereits hergestellten Präparation. Zwei Stämme mit je 99 Orten und r = 2,5 starten aus der Ruhe. Als Kontrolle bleiben sie getrennt. In zwei weiteren Versuchen führen die jeweils ersten r zu X. Danach erhält Y zusätzlich zu X entweder die übrigen vier r (j = 4) oder alle bis auf den dritten des ersten Stamms (j = 3). Die Startzeiten von X,Y kommen aus den Einschliessungen zu N514 in [gegenprobe.json](gegenprobe.json). Damit untersuchen wir je einen Vertreter der beiden Typen. Der Versuch setzt die bekannten Paare voraus und benötigt keinen erfolgreichen Anbau hinter p.

## N590 · Bewegungsgleichung und Anfangswert

Wir übernehmen die mechanische Zusatzannahme aus N552 mit Vorzeichen +R. Alle Uhren laufen nun frei, auch die ersten 59 je Stamm. Die vier festen Gewichte je Stamm bleiben 1/8. Alle übrigen Gewichte folgen bei jeder Auswertung ihrer stationären Formel. Wir wählen zunächst Einheitsträgheiten und keine Stütze nach der Freigabe. Ableitungen beziehen sich auf den Hilfsparameter λ.

    t″ = R(t),    t(0) = t*,    t′(0) = 0.

Die Ordnung bleibt fest. Im Inneren ist das Feld polynomial. Der Anfangswert legt die lokale Lösung eindeutig fest. Die Summe der Geschwindigkeiten bleibt null, denn jeder Beitrag zu R tritt paarweise mit entgegengesetztem Vorzeichen auf. Die Mechanik besitzt die Energie Σ(tᵢ′)²/2 − L² S/4096. Dieser Versuch erklärt weder die Herstellung der Anfangslage noch die Wahl der Ordnung.

## N591 · Die Gewichte bewegen sich mit

Für den Vorgänger i in Spalte k seien c der Schichtkoeffizient, d = tₖ − tᵢ und δd = uₖ − uᵢ für eine Richtung u. Die Spalte trägt c mₖ d zu Rᵢ und dessen Negatives zu Rₖ bei. Die Ableitung ergibt

    δmₖ = 2 Σᵢ c d δd,      δ(c mₖ d) = c (δmₖ d + mₖ δd).

Bei festem Gewicht gelten stattdessen mₖ = L/8 und δmₖ = 0 in der Kraft. [uhren.py](uhren.py) baut alle Spalten aus den Vergangenheitsmengen neu auf und vergleicht jede Anfangsreaktion mit dem ursprünglichen Kern. Für die Jacobi-Matrix J = DR folgt bei Start aus der Ruhe R′(0) = 0 und R″(0) = J(t*)R(t*). Eine verschwindende Anfangsreaktion garantiert daher noch keine dauerhafte Stationarität.

## N592 · Ein gesichertes Zeitintervall

Für H = 10⁻⁶ legen wir um jede Startzeit ein Intervall mit zusätzlichem Radius 12 500 H². Im Produkt B dieser Intervalle bleiben alle direkten Zeitabstände positiv und alle Gewichte strikt zwischen null und eins. Die Intervallrechnung ergibt in allen drei Versuchen |Rᵢ(B)| < 22 325. Bei einem ersten Erreichen des Randes bis H wäre die Verschiebung durch zweimaliges Integrieren höchstens 22 325 H²/2 und damit kleiner als der Radius. Auch die Geschwindigkeiten bleiben beschränkt. Somit existiert die Lösung im gesamten Fenster und die Lastgrenze 25 000 bleibt eingehalten. Das kurze Fenster dient dem Nachweis der Anfangsreaktion, es ist keine Schätzung der maximalen Laufzeit.

## N593 · Wie wird die Bahnaussage geprüft?

Für 0 < λ ≤ H liegt 2(t(λ) − t*)/λ² im Intervallvektor R(B), weil die integrierten Beschleunigungen nach dieser Normierung ein gewichtetes Mittel bilden. Integration der Ableitung entlang der geraden Verbindung von t* zu t(λ) liefert damit

    2 [R(t(λ)) − R(t*)] / λ² ∈ J(B) R(B).

Rechts steht eine Intervallauswertung mit der Formel aus N591. Sie schliesst das ganze Fenster ein, ohne eine Taylorreihe abzuschneiden. [uhren.json](uhren.json) enthält für jeden Ort die Beschleunigung und diese normierte Änderung als Intervall mit beiden Grenzen in Millionsteln. Die separat gerundeten Anfangswerte dienen nur der Lesbarkeit. Die exakte Null an Zielen und an X,Y zu Beginn beruht auf den Existenzargumenten des Vorläufers.

## N594 · Welche Bedingungen gehen verloren?

In allen drei Versuchen verlassen sämtliche 36 Zielreaktionen für jedes positive λ im Fenster die Null. Auch die Reaktion am alten Ort 5 (A1, Zählung ab null) ändert sich strikt nach unten. Bei beiden gekoppelten Präparationen werden R_X und R_Y sofort negativ. An p des ersten Stamms bleibt R unter −5 600. Die Uhren können sich also bei zulässigen Gewichten und Lasten bewegen, doch der geforderte Zielerhalt scheitert bereits beim Loslassen.

## N595 · Was bewirkt der Kontakt selbst?

Weil auch der getrennte Aufbau seine Ziele verliert, vergleichen wir die Bahnen bei demselben λ. Die Ausgangswerte der Zielreaktionen stimmen überein. An mindestens 30 Zielen bei j = 3 und allen 36 bei j = 4 trennen sich die Intervalle aus N593 von der Kontrolle. Für die übrigen sechs ist damit keine Gleichheit bewiesen. Am ersten f-Ziel des ersten Stamms (Ort 60) kehrt sich die Richtung um.

| Aufbau | Einschluss für 2 ΔR₆₀ / λ² |
|---|---:|
| Ohne Kontakt | 1 517 025 bis 1 524 447 |
| j = 3 | −624 609 bis −617 179 |
| j = 4 | −1 004 195 bis −996 766 |

## N596 · Kann eine andere Trägheit den Unterschied löschen?

Nun seien die alten Trägheiten Mₖ beliebig positiv, diagonal und in beiden Vergleichsläufen gleich. Sogar zusätzliche Kräfte mit identischem Anfangswert an den alten Orten sind erlaubt, sofern die Bahnen von rechts zweimal stetig differenzierbar und anfangs in Ruhe sind. Die Zielreaktionen Rᵢ selbst bezeichnen weiter die X6-Grösse. X und Y haben keine direkten Beiträge an den Zielen. Deshalb bleibt dort die gesamte Funktion der alten Zeiten gleich. Mit bₖ als kontaktbedingtem Lastzuwachs am alten Ort k ergibt sich

    Rᵢ″(0, gekoppelt) − Rᵢ″(0, getrennt) = Σₖ Jᵢₖ(t*) bₖ / Mₖ.

Diese Gleichung braucht keine Annahme über die Beschleunigungen von X,Y. Die Beschränkung auf gleiche anfängliche Hilfskräfte ist wesentlich.

## N597 · Vorzeichen jedes einzelnen Beitrags

Die Nachrechnung zerlegt die Summe nach k. Ohne gemeinsame wirksame Spalte der beiden Orte ist Jᵢₖ strukturell null. Für jeden angeschlossenen Zweig und jedes seiner beiden Zieltripel verbleiben genau folgende Beiträge. Die Vorzeichen werden einzeln durch Intervalle geprüft, siehe contact_terms im Protokoll.

| Ziel | Anzahl von null verschiedener Produkte Jᵢₖ bₖ | Vorzeichen aller dieser Produkte |
|---|---:|---|
| e | 2 | positiv |
| f | 4 | negativ |
| g | 4 | positiv |

Daher kann keine Wahl positiver diagonaler Trägheiten den Anfangskontrast an diesen 30 bzw. 36 Zielen aufheben. Für diese Verallgemeinerung gilt die Aussage lokal bei λ = 0. Die feste Fensterlänge aus N592 wurde nur für die freie Bewegung mit Einheitsträgheiten geprüft.

## N598 · Vom statischen zum dynamischen Test

Selbst wenn eine vorbereitete Gegenkraft die getrennten Stämme exakt in Ruhe hält, verliert die gekoppelte Präparation mit derselben anfänglichen Gegenkraft die angeschlossenen Ziele für hinreichend kleine positive λ. Das folgt direkt aus N596–597, weil die zweite Ableitung in der ruhenden Kontrolle null ist. Eine statische Neulösung würde diesen Übergang nicht belegen. Die Bewegung unter der gewählten Mechanik lässt zudem neue Anschlüsse auf frühere Orte zurückwirken. Eine nach der ursprünglichen Ordnung rein retardierte Regel ergibt sich daraus nicht. Ein Träger, der schon anfangs anders reagiert, andere Anfangsgeschwindigkeiten oder ein veränderter Aufbau bleiben gesondert zu prüfen.

## N599 · Welche Arbeit kostet der Wechsel?

Wir wechseln von der freien Bewegung zu einem Hilfsmodell mit gemeinsamem Träger. Der Ausgangszustand besteht aus den zwei präparierten Stämmen bei r = 2,5. Endzustand ist jeweils eine der Ordnungen X vor Y aus N589 mit j = 3 oder 4 weiteren Y-Eltern. Diese beiden Versuche haben verschiedene Geräteparameter. Wir erzeugen hier keine Nachfolger von p. Gefragt ist, ob ein einziges vorbereitetes Gerät während eines Übergangs alle Einzelreaktionen kompensieren und die Umschaltarbeit aufnehmen kann.

## N600 · Wo bleiben die zwei neuen Freiheitsgrade?

Wir reservieren X und Y bereits vor dem Schalten als zwei bewegliche Hilfskoordinaten mit den späteren Sollzeiten. Die 198 alten Zeiten, beide Reservezeiten, ein gemeinsamer Anschluss u und eine interne Schaltkoordinate s haben positive Einheitsträgheiten. Vor dem Übergang zählen die Reserven nicht zur Ordnung. Danach tragen sie die Wechselwirkungen von X und Y. Die konstante Zahl mechanischer Freiheitsgrade erlaubt eine vollständige Bilanz. Wer zwei Koordinaten aus dem Nichts einfügt, müsste ihre Anfangsdaten, Trägheiten und Impulse zusätzlich erklären.

## N601 · Energie der neu aktivierten Orte

Wir übernehmen die Konvention +R aus N552. V₀ und V₁ sind die Potentiale −L²S/4096 der Ausgangs- und Endordnung. V₀ hängt nicht von den Reserven ab. An den vorbereiteten Koordinaten t* bleiben die alten Spalten unverändert. Daher gilt mit den beiden neuen Massen

    ΔV = (m_X² + m_Y²)/4 − 2L²/256.

Die Konstante pro Ort ist für die Kräfte unsichtbar. Beim Wechsel der Ordnung zählt sie mit. Ein anderer Nullpunkt je neuem Ort würde die Umschaltbilanz ändern. Die Wahl hier folgt der ungekürzten Wirkung im Hilfsmodell.

## N602 · Zwei gespeicherte Kraftverteilungen

Für b = 0, 1 sei Fᵇ die volle Reaktion bei t*, mit zwei angehängten Nullen im ersten Fall. Für u* = 0 und κ = 10⁶ setzen wir

    aᵇᵢ = t*ᵢ − Fᵇᵢ/κ,     Uᵇ = κ/2 Σᵢ (tᵢ − u − aᵇᵢ)²,     Wᵇ = Vᵇ + Uᵇ.

Dann verschwindet der Gradient von Wᵇ nach allen Zeiten und u. Am Anschluss nutzt man Σᵢ Fᵇᵢ = 0. Die Vorspannenergie Uᵇ* ist Σᵢ (Fᵇᵢ)²/(2κ). Zu Beginn sind 3 214,41522 Einheiten Federenergie bereitzustellen, zusätzlich zur Präparation der beiden Stämme und des Schalters. Die zweite Kennlinie steckt in den Parametern. Sie ist anfangs energetisch abgeschaltet. Die Konstruktion setzt die spätere Lösung voraus.

## N603 · Kann das vorbereitete Gleichgewicht seitlich ausweichen?

Für eine Verschiebung ξ der Zeiten hat eine freie Spalte m²/4 die zweite Variation (δm)²/2 + m Σ C(ξⱼ−ξᵢ)². Bei festen Gewichten fällt der erste Term weg und m wird durch L/8 ersetzt. Nur negative C können die Krümmung senken. Sei B der grösste Betragssummenwert der negativen Kanten an einem Ort, beide Richtungen mitgezählt. Mit ηᵢ = ξᵢ − δu und (ηⱼ−ηᵢ)² ≤ 2(ηⱼ²+ηᵢ²) folgt für beide Ordnungen

    δ²Wᵇ ≥ (κ − 2LB) Σ ηᵢ²,     B = 212,     2LB < 224 050.

Das sichert positive Krümmung quer zur gemeinsamen Verschiebung bei festem Schaltstand, auch für konvexe Mischungen. Eine Aussage zur langfristigen Stabilität der bewegten Schaltung wäre stärker.

## N604 · Schalten ohne laufende Neueinstellung

Für 0 ≤ s ≤ 1 sei h(s) = 10s³ − 15s⁴ + 6s⁵, ausserhalb konstant 0 links und 1 rechts. Das zweimal stetig differenzierbare Potential W = (1−h)W⁰ + hW¹ enthält keine explizite Entwicklungszeit. Wir setzen T = (Σ tᵢ′² + u′² + s′²)/2 mit Ableitungen nach λ. Die Bewegung folgt für jede Koordinate dem negativen Gradienten. Bei ruhenden t*, u* bleiben diese exakt in Ruhe, da beide Gradienten dort verschwinden. Die Mischphase ist eine zusätzliche mechanische Wechselwirkung ohne Zuordnung zu einer einzelnen diskreten Ordnung.

## N605 · Arbeit und Durchgang

Entlang dieser Lösung gilt ΔW = ΔV + U¹* − U⁰*. Der Schalter startet bei s = 0 mit s′ = √2. Seine kinetische Energie und die Leistung der Kopplung sind

    T_s = 1 − h(s) ΔW,     dT_s/dλ = −h′(s) s′ ΔW.

| j | ΔV | U¹* | ΔW | T_s am Ausgang |
|---|---:|---:|---:|---:|
| 3 | −1 662,94868 | 3 196,24318 | −1 681,12072 | 1 682,12072 |
| 4 | −1 732,84883 | 3 199,71304 | −1 747,55101 | 1 748,55101 |

Beide ΔW sind negativ. Die positive Geschwindigkeit sinkt nie unter √2. Damit erreicht der Schalter s = 1 spätestens nach 1/√2 in λ. Bei Start aus vollständiger Ruhe dagegen bleibt er am Anfang stehen, da h′(0) = 0.

## N606 · Welche Impulse sind erhalten?

Für beliebige Bahnen gilt d(T+W)/dλ = 0. Gemeinsame Translation der 200 Zeiten und von u lässt W invariant. Daher bleibt P = Σ tᵢ′ + u′ konstant, hier null. Der interne Schaltimpuls s′ ist kein Teil dieses Translationsimpulses. Seine Änderung ist das Integral von −h′(s)(W¹−W⁰) über λ und beträgt auf der Sollbahn √(2(1−ΔW)) − √2. Mechanisch lässt sich s als Abstand zweier Massen 2 mit ruhendem Schwerpunkt darstellen. Sie tragen entgegengesetzte Impulse ±s′ bei gemeinsamer kinetischer Energie s′²/2. Diese Bilanz bezieht sich ausschliesslich auf die Hilfsmechanik.

## N607 · Gegenkontrolle und Rückstellung

Nach dem Austritt läuft der Schalter frei weiter. Zum Anhalten müsste eine Senke die gesamte Ausgangsenergie T_s und die entsprechenden Einzelimpulse übernehmen. Bei vollständiger Zeitumkehr durchläuft das konservative System die Schaltung rückwärts und entfernt damit auch die neue Kopplung. Eine Wiederholung mit erhaltenem X,Y brauchte weitere Reserven und eine neue Kraftverteilung. Auch ein linearer Zusatz c zur Energie je neuem Ort verschiebt ΔW um 2c. Für 2c > 1−ΔW reicht die Startenergie nicht zum Durchgang. So lässt sich die Abhängigkeit vom Energieansatz direkt testen.

## N608 · Reichweite der Konstruktion

[traeger.py](traeger.py) berechnet beide Endfelder, prüft die Einzelkräfte, die Krümmungsschranke und die Energie auf zwei Rechenwegen. [traeger.json](traeger.json) enthält die gerundeten Versätze und je elf Schaltstände mit s, h, T_s und s″. Die kontinuierliche Bilanz folgt analytisch. Die Versätze sind für die Rechnung durch die Formeln definiert, gerundete Werte reichen zur exakten Kompensation nicht aus. Die vorbereitete Aktivierung gelingt. Ein lokaler Mechanismus zur Erzeugung der Reserven oder zur Bestimmung der beiden Kennlinien fehlt. Der Ausschluss eines einzigen unveränderten konvexen Trägers aus N556–557 wird durch die schaltbaren Kennlinien nicht berührt.

## N609 · Welche Daten stehen vor der Entscheidung fest?

Wir nehmen den getrennten Versuch von N559 wieder auf. Zwei Stämme mit je 99 Orten haben je drei r-Zweige bei 1,8. Ein vorgeschlagener Kontakt X benutzt je einen Zweig beider Seiten. Es gibt keinen Leser Y. Die bisherige Ordnung, Zeiten und alte Gewichte bleiben erhalten. Jede der 512 Teilmengen G der neun Kontaktmöglichkeiten ist ein Vorschlag. K zählt seine Kontakte. Die lokale Beobachtung jeder Seite sei zunächst nur die Zahl der Einsätze ihrer drei Zweige als geordnetes Tripel. Diese Information über einen Vorschlag setzen wir probeweise als gegeben voraus.

## N610 · Berichtigung zu N565

Bei K = 3 können wir für das Profil 111 einer festen Seite unabhängig zu jedem ihrer drei Zweige einen der drei Gegenzweige eintragen. Unter den 84 gleich wahrscheinlichen Dreiermengen der Referenz trifft dies auf 27 zu. Die Wahrscheinlichkeit ist daher **9/28**, nicht wie im Text von N565 angegeben 5/14. Wegen der dort festgehaltenen lokalen Verteilungen gilt 9/28 auch für die Vergleichsgesetze. Wir bezeichnen die Massen der vier ungeordneten Profilpaare 111/111, 111/210, 210/210 und 111/300 mit M, V, P, S. Die korrigierte Gleichung lautet

    M + (V+S)/2 = 9/28.

Das Profil 300 einschliesslich Vertauschungen hat auf einer bestimmten Seite Masse 3/84. Mit S = 1/14 und M = t ergibt sich V = 4/7 − 2t und P = 5/14 + t. Somit stimmen die veröffentlichte Familie, die Grenzen 0 ≤ t ≤ 2/7 und die Ergebnisse von N566 weiterhin. [auswahl.py](auswahl.py) zählt die Fälle über die maximalen Einsatzhäufigkeiten neu und vergleicht beide lokalen Verteilungen sowie alle Einzel- und Zweierwahrscheinlichkeiten mit der Referenz.

## N611 · Welche Dreierinformation fehlt einer Seite?

Bei K = 3 ist die Summe der sechs Produkte entlang vollständiger Paarungen genau dann eins, wenn beide Seiten das Profil 111 sehen. Jede andere linke Beobachtung schliesst diesen Erfolg aus. Bei links 111 haben Erfolg und Misserfolg bedingt auf K = 3 die gemeinsamen Massen mit dieser Beobachtung t und 9/28 − t. Wer t kennt und nur links beobachtet, muss in dieser Klasse dieselbe Prognose abgeben. Bei gleicher Fehlerbewertung beider Entscheidungen ist die kleinste Fehlerwahrscheinlichkeit bezogen auf alle Dreiermengen daher

    min(t, 9/28 − t).

Für Untergrenze, Referenz und Obergrenze sind dies 0, 1/14 und 1/28. Private Zufallswahl bildet nur Mischungen beider Antworten. Die einseitigen Beobachtungen erlauben keine Schätzung von t vor der Entscheidung, selbst bei beliebig vielen unabhängig erzeugten Vorschlägen mit gleichem Gesetz.

## N612 · Was genügt für eine gemeinsame Entscheidung?

Bei bekanntem K = 3 genügt links ein Bit von rechts, ob rechts 111 vorliegt. Zwei Beispiele zeigen bei der Referenz die Notwendigkeit zusätzlicher Information. Die Paarungen (1,1), (2,2), (3,3) und (1,1), (2,1), (3,3) haben links beide 111. Nur die erste besteht. Eine Stelle, die beide Einsatzvektoren kennt, kann den Test ohne weitere Zufallszahl ausführen. Das Bit setzt eine auswertbare Nachricht über den gemeinsamen Vorschlag voraus. Es wählt weder die konkreten Partner noch das Gesetz der Vorschläge.

## N613 · Was kann die Symmetrie allein wählen?

Im Ausgangszustand wirken die unabhängigen Vertauschungen der drei gleichen Zweige jeder Seite transitiv auf die neun Paare. Jede deterministische, unter Umbenennung kovariante Mengenwahl aus diesem Zustand muss deshalb alle oder keines wählen. Alle neun verletzen die Einmalnutzung je Vorschlag. Selbst eine Regel, die auf einer vollständigen Paarung besteht, muss eine zusätzliche Unterscheidung oder Zufallsquelle einführen. Eine invariante Verteilung auf den sechs vollständigen Paarungen wäre möglich. Ihre Gesamtmasse t folgt daraus nicht.

## N614 · Was ändert ein einzelner Kontakt?

Mit den Zeiten r = 1,8, q = 1,7 und den eingeschlossenen Zeiten ℓ und v aus dem Stamm liefert die Nullstelle der halben Massenableitung für X

    x★ = (r − 9q + 32ℓ − 16v)/8 ≈ 2,670704591,
    m = 137/2 + 2[(x★−r)² − 9(x★−q)² + 32(x★−ℓ)² − 16(x★−v)²]
      ≈ 43,187631877.

Jede Benutzung verändert in jedem beteiligten Zweig genau sechs Reaktionen. Die Beiträge sind m mal Zeitabstand mal Intervallkoeffizient. Die beiden ℓ-Orte und die beiden k-Orte erhalten jeweils denselben Beitrag pro Ort. Die Summe je Zweig verschwindet wegen der Gleichung für x★.

| Ort | Ausgangswert | Änderung je Einsatz |
|---|---:|---:|
| r | −1560,270757 | +37,603669 |
| q | +645,185497 | −377,301893 |
| ℓ | −1287,423327 | +702,076560 |
| k | +678,036630 | −532,227449 |

## N615 · Wie viele einzelne X sind verträglich?

Alle X bleiben untereinander unvergleichbar und benutzen auch bei Wiederholung nur ihre beiden alten Eltern. Die Änderungen aus N614 addieren sich daher linear, unabhängig von der Partnerwahl. Das Betragslimit 25 000 hält für alle vier Zeilen bei null und bei 37 Einsätzen, also auch dazwischen. Der 38. Einsatz erhöht die ℓ-Reaktion von 24 689,409410 auf 25 391,485971. Weitere Einsätze erhöhen sie weiter. Auf einer Seite stehen deshalb höchstens 3 · 37 = **111 einzelne X** zur Verfügung.

Für die Erreichbarkeit prüfen wir drei disjunkte Paare im Wechsel bis zum 111. und probeweise zum 112. X. Der Intervallkern kontrolliert nach jedem Anbau die Ordnung, alle Gewichte und Reaktionen, die geschützten Orte und die 36 Ziele. Beide p bleiben belastet. Die Schranke gilt mit äusserer Stützung. Die 78 Pakete von N578 gehören zum anderen Versuch bei r = 2,5 mit X und Y.

## N616 · Wie lässt sich der veränderte Zustand verwenden?

Wir führen als Zusatzannahme je Zweig einen Zähler seiner bisherigen Nutzungen ein. Jeder neue Versuch zieht unabhängig einen Vorschlag aus demselben Gesetz von N565 mit unveränderter Referenz ausserhalb K = 3. Jede Seite meldet Zustimmung, falls der Vorschlag nichtleer ist und jeder eingesetzte Zweig genau einmal vorkommt und zum bisherigen Minimum seiner Seite gehört. Nur bei beidseitiger Zustimmung werden alle vorgeschlagenen X angefügt und die betroffenen Zähler erhöht. Sonst bleibt der Zustand unverändert. Sobald alle Zähler 37 erreichen, endet der Versuch.

Ausgehend von sechs Nullen unterscheiden sich die Zähler jeder Seite höchstens um eins. Die Seiten haben stets dieselbe Summe und dieselbe Zahl n der Zweige am Minimum. Sobald alle drei Zweige je Seite seit dem letzten Gleichstand benutzt wurden, steigt das gemeinsame Minimum um eins. Der Aufbau behält alle früheren X und ihre Rückwirkungen.

## N617 · Wie lange dauert die Auswahl in Versuchen?

Vor dem zusätzlichen Zählertest haben erfolgreiche Vorschläge mit k = 1, 2, 3 die Wahrscheinlichkeiten a₁ = a₂ = 768/6561 und a₃ = 1792t/6561. Innerhalb jeder Grösse sind alle erfolgreichen Paarungen gleich wahrscheinlich. Bei n verfügbaren Zweigen je Seite muss jede der beiden k-Teilmengen in die verfügbaren Zweige fallen. Für die erwartete Versuchszahl Eₙ bis zum nächsten vollständigen Durchgang gilt mit E₀ = 0 und Summen über k von 1 bis n

    p(n,k) = aₖ [C(n,k)/C(3,k)]²,
    Eₙ = [1 + Σ p(n,k) Eₙ₋ₖ] / Σ p(n,k).

Hier ist der Selbstübergang bei Ablehnung bereits aufgelöst. Für jede der 19 nichtleeren Kombinationen gleich grosser verfügbarer Zweigmengen beider Seiten prüft der Code alle 512 Vorschläge pro Gesetz. Es folgt E₁ = E₂ = 19683/256 und E₃ = 19/(a₁+a₂+a₃). Wegen p(n,1) > 0 gelingt jeder der endlich vielen Fortschritte mit Wahrscheinlichkeit eins.

| t | Erwartete Versuche bis 111 X, exakt 37 E₃ | Gerundet |
|---|---:|---:|
| 0 | 1537461/512 | 3002,85 |
| 1/14 | 4612383/1664 | 2771,86 |
| 2/7 | 4612383/2048 | 2252,14 |

## N618 · Wo endet die kausale Aussage?

Ein neues X sieht in seiner strikten Vergangenheit dieselben beiden Zweige samt Vorfahren, ob diese zuvor null oder 37 Mal benutzt wurden. Kein früheres X gehört dazu. In den alten Zeiten, Gewichten und der Ordnung dieser Vergangenheit ist der Unterschied nicht enthalten. Eine lokale Regel aus genau diesen Daten kann die beiden erforderlichen Entscheidungen für dasselbe Paar bei leerem und vollem Speicher nicht unterscheiden. Die veränderte Reaktion an r würde die Einsatzzahl verraten, enthält aber gerade Beiträge von Nachfolgern. Ihr Auslesen als frühere Eingabe erfordert einen zusätzlichen Übertragungsmechanismus.

Das Protokoll liefert eine genaue, zustandsabhängige Auswahl mit gemeinsamem Vorschlag, Speicher, Entscheidung und äusseren Gegenkräften. Die Anzahl der Versuche ist keine physikalische Zeit. Die Ordnung selbst stellt weder die Mitteilung aus N612 noch die Fortschreibung des Speichers, die Energie der Umschaltung oder die Herkunft des Zufallsgesetzes bereit. Ein selbsttragender Übergang bleibt offen.
