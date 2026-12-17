# Lokale Aufnahme der Gegenkräfte · Herleitung und Prüfgrenzen

## 1 · Die Reaktion kann nicht im alten Ereignis entstehen

In #552 wird die alte Zeitgleichung jedes festgehaltenen Vorgängers a nachträglich ausgewertet. Die Kraft, die man zu dieser Zeile addieren müsste, heisst Rₐ. Nach einer einzigen zusätzlichen Last L an j gilt Σₐ Rₐ = −L. Hier soll diese Reaktion am aktuellen Schnitt entstehen, während der frühere Zustand selbst vollständig fest bleibt. Die Ereignisnummern sind Kennungen. In beiden untersuchten Ordnungen liegt 16 vor 7 und damit vor 8.

Ein einfaches Hindernis legt den möglichen Ort fest. Wähle bei identischer Präparation an 8 die Last +ε oder −ε, mit ε = 10⁻⁶. Ein bereits bei 16 unabänderlich festgelegter Wert z wäre in beiden Fällen gleich. Es gilt

    max(|z−R₁₆⁺|, |z−R₁₆⁻|) ≥ |R₁₆⁺−R₁₆⁻|/2.

Die rechte Seite ist in allen acht Präparationen grösser als 7,23 · 10⁻¹¹ bei fester Endkraft und grösser als 1,2789 · 10⁻⁷ bei der Impulsregel. Die Vorzeichen wechseln. Deshalb kann keine solche Vorfestlegung beide Eingriffe wiedergeben. Die Gesamtsumme allein hat bereits die entsprechende Fehlerschranke ε.

Wir trennen daher ein bleibendes Protokoll am alten Ort von einer mitwandernden Kopie seines Werts. Die Kopie befindet sich am Empfänger. Die Kennung 16 an einer Reaktion sagt, zu welchem Kontakt sie gehört. Sie ist keine Nachricht zurück an 16. Ein Modell, das dieselbe veränderliche Kraft als Eigenschaft des abgeschlossenen Ereignisses verlangt, scheitert an der obigen Schranke.

## 2 · Was lokal verfügbar ist

Der Schnitt ist hier die Grenze zwischen abgelegten Ereignissen und dem nächsten neu hinzukommenden Trägerort. Der Empfänger erhält ein Paket von seinem direkten Trägervorgänger. Für jede noch aktive frühere Zeit tₐ wird mitgeführt, wie viele Ereignisse strikt zwischen a und dem aktuellen Empfänger i liegen. Für die letzten drei Schritte ist dies eine Kette mit jeweils genau einem direkten Vorgänger. Der Zähler steigt nach jedem Schritt um eins. Bei vier oder mehr Zwischenereignissen entfällt der Zeitkontakt. Die bereits aufgenommenen Impulse bleiben erhalten.

    C(0) = 1,  C(1) = −9,  C(2) = 16,  C(3) = −8,  sonst 0.
    cₐᵢ = C(nₐᵢ) + gM · 1[a ist der direkte Trägervorgänger].
    g = 2⁻³⁸,   M = 3/4,   wᵢ = S(1+vᵢ),   S = w₇,   H = κm.

Das Paket ab 7 lässt sich durch Zählung innerhalb seiner 19 bereits bekannten Ereignisse initialisieren. Die Kontrolle mit den beiden vollständigen Ordnungen bestätigt die 11, 8 und 7 aktiven Zeitkontakte an 8, 9 und 10. Die Kontaktregel benutzt weder die Gesamtzahl der Ereignisse noch spätere Lasten. Die Ordnung bleibt für diesen Test die bekannte N25- bzw. N26-Geometrie. Bei mehreren direkten Vorgängern müsste die Zählung zusammenlaufender Vergangenheiten eigens geregelt werden.

Für 16 erreicht der Zähler am Ort 8 den Wert drei. Die Kopie hat dort ihren letzten Einsatz. Der zugehörige Impuls kann nach dieser Aufnahme weiterlaufen, ohne die Zeit von 16 nochmals zu benötigen.

## 3 · Endliche Feder am Empfänger

Betrachte einen Beitrag der ursprünglichen Wirkung der Form −r d²/2 mit d = y−x. Die Eingangsgrösse x ist jetzt eine am Empfänger verfügbare Kopie. Wir führen eine endliche Verschiebung s dieser Kopie und eine lokale positive Steifigkeit K ein. K bezeichnet in diesem Bericht die neue Feder, nicht den alten Zeitsteller. Der Ansatz lautet

    W(s,d) = K s²/2 − b(d−s)²/2,      K > 0,    K+r > 0.

Aus ∂W/∂s = Ks + b(d−s) = 0 folgt bei K−b > 0 der eindeutige stationäre Weg s = −bd/(K−b). Einsetzen ergibt W* = −[Kb/(K−b)]d²/2. Die unveränderte reduzierte Wirkung für alle d erzwingt innerhalb dieses Ansatzes eindeutig

    b = Kr/(K+r),       K−b = K²/(K+r) > 0,
    s = −r d/K,          λ = Ks = −r d,         W* = −r d²/2.

Im Versuch wird s aus der freien Gleichung der Feder berechnet. Die Formel −rd dient der Gegenkontrolle. Es gibt weder eine Tabelle der verlangten Kräfte im Empfänger noch eine Anpassung an eine Lastantwort. Würde man im neuen Kontakt einfach b = r setzen, ergäbe sich bei K > r die geänderte Kopplung Kr/(K−r). Der Ausgleich ist also wesentlich.

| Kontakt | x | y | r |
|---|---|---|---:|
| Frühere Zeit a | tₐ | tᵢ | cₐᵢ wᵢ |
| Zeit des direkten Vorgängers | tᵢ₋₁ | tᵢ−1−Uᵢ | κ |
| Material des direkten Vorgängers | Uᵢ₋₁ | Uᵢ | −H |

Im zweiten Eintrag ist y die aktuelle Zeit minus die Zahl eins und minus Uᵢ. U₇ = A/H steht für die linke Vorgabe. Am direkten Vorgänger wirken zwei Zeitkontakte. Die lokale Haltekraft λ ist die zu addierende Reaktion auf der Eingangsseite im Vorzeichen von #552. Die rückstellende Kraft der isolierten positiven Feder auf ihre Auslenkung wäre −Ks.

Bei der Variation des Gewichts ist die Abhängigkeit von b zu beachten. Es gilt db/dr = K²/(K+r)² und (db/dr)(d−s)² = d². Damit bleiben auch die Gewichtszeile und die Ableitung nach der Trägermenge unverändert. Diese Eigenschaft verhindert eine zusätzliche Kraft auf die Wegverteilung.

Die Wahl K = 2H und 4H prüft dieselbe Reaktion bei verschiedenen Wegen. Der zweite Weg ist halb so gross. Die positive Feder speichert im quasistatischen Ansatz K s²/2 = λ²/(2K). Dieser Ausdruck ist nur ein Teil der Wirkung. Für r > 0 ist der zweite Term von W negativ. Die positive Krümmung in s garantiert die Eliminierbarkeit bei festem d. Sie beweist weder die Stabilität der gesamten Wirkung noch eine passive Energieversorgung. Ein ausschliesslich positives quadratisches Energiemodell mit stabil eliminierten Hilfsfreiheiten kann den negativen Einzelterm für r > 0 nicht so erzeugen, weil sein reduziertes Minimum ebenfalls nichtnegativ wäre.

## 4 · Wo der Impuls bleibt

Die drei Kontaktarten werden je Empfänger zur eingehenden Wirkung Gᵢ addiert. Hinzu kommen −19 wᵢ/2, −κ(Uᵢ−vᵢ)²/2 und +Lᵢ tᵢ. Die äussere Endkraft wird separat behandelt. Bei festem Eingang werden die Federn und die Gewichtszeile stationär gestellt. Die Ableitung nach dem kopierten Eingang liefert die zur früheren Wirkung gehörige Last. Wir postulieren einen vorwärts weitergegebenen Impulsträger mit einem Schritt als Zeiteinheit. Damit wird die Haltekraft numerisch zum Impulszuwachs.

Für den einzelnen Kontakt entspricht dies der erzeugenden Funktion F₂(x,P⁺) = x P⁺ + Gᵢ bei festgehaltenen aktuellen Feldargumenten. Aus P⁻ = ∂F₂/∂x und x⁺ = ∂F₂/∂P⁺ folgen

    x⁺ = x,       P⁺ = P⁻ − ∂Gᵢ/∂x = P⁻ + λ.

Es bewegt sich der Impuls der lokalen Kopie, deren Bezugswert bleibt unverändert. In der kombinierten Vorschrift wird der partielle Gradient vor Einsetzen einer feldabhängigen Auswahlregel gebildet. Eine kanonische Dynamik des gesamten offenen Systems wird daraus nicht abgeleitet. Ein vergangenes Protokoll wird nie ein zweites Mal variiert. Würde man den Eingang mit dem alten Ereignis identifizieren und dieses mitvariieren, kehrte das ursprüngliche Randwertproblem zurück.

Sei pᵢ = κ(Uᵢ + 1 − tᵢ + tᵢ₋₁). Die Summe der am Empfänger auf den Zeitkanal a entfallenden Federreaktionen und die Reaktion des Materialeingangs lauten

    λₐᵢ = −cₐᵢ wᵢ(tᵢ−tₐ) + 1[a=i−1] pᵢ,
    μᵢ = H(Uᵢ−Uᵢ₋₁).

Der aktuelle Ort bringt zwei neue Komponenten mit. Sie sind die negativen partiellen Ableitungen nach tᵢ und Uᵢ und werden direkt aus den Kontaktkräften auf der beweglichen Seite berechnet.

    Tᵢ = wᵢ Σₐ cₐᵢ(tᵢ−tₐ) − pᵢ − Lᵢ,
    Vᵢ = −H(Uᵢ−Uᵢ₋₁) + pᵢ + κ(Uᵢ−vᵢ).

Die Zeitkomponenten des alten Schnitts erhalten jeweils λₐᵢ. Die neue beginnt mit Tᵢ. Beim Material erhält der Vorgänger μᵢ, der neue Ort Vᵢ. Die Endkraft −B U₁₀ ist nicht in Gᵢ enthalten. Daher ist beim exakten Endabschluss V₁₀ = −B. Der Materialanteil wird getrennt geführt. Für ihn gilt die folgende Summenformel nicht.

    Σₐ λₐᵢ + Tᵢ = −Lᵢ,
    Σ P nach Schritt i − Σ P vor Schritt i = −Lᵢ.

Dies folgt aus der Verschiebungsinvarianz aller Zeitdifferenzen und gilt auch für andere Lastfolgen und Feldwerte. Die Bilanz allein ist deshalb kein Beleg für die richtige Verteilung. Der Speicher startet mit null für die Beiträge ab 8. Eine gemeinsame Anfangsbelegung fällt beim Vergleich zweier Läufe weg. Kein Lastwert wird nachträglich als Ausgleich auf einen ausgewählten alten Ort geschrieben.

Bei einer Einzelstörung ab j bleiben die Eingänge bis j−1 gleich. Am Ende ist für jeden festen Zeitkanal a die Differenz seiner Impulse

    ΔPₐ = Σᵢ≥ⱼ Δλₐᵢ
        = 1[a=j−1] κ(ΔUⱼ−Δtⱼ)
          − Σᵢ≥ⱼ cₐᵢ [wᵢ Δtᵢ + Δwᵢ(tᵢ−tₐ+Δtᵢ)].

Die unmarkierten Werte sind die unbelasteten. Der Ausdruck ist genau Rₐ aus #552. Beim Materialvorgänger für j > 8 ergibt sich H ΔUⱼ. Die Zeitimpulse an später neu angelegten Orten verschwinden am Ende des Einzelversuchs bei den exakten Restgleichungen. Bei weiteren Lasten dürfen solche Beiträge offen bleiben. Zwischensummen dürfen daher nicht mit den abschliessenden Reaktionen der alten Schnittfläche verwechselt werden.

## 5 · Kann die Zelle auch ihr Feld selbst erzeugen?

**Vorige Felder als Anschlussprüfung.** Bei Quelle und Bilanz bestimmt der Löser aus #551 aus den früheren Zeiten und der aktuell eintreffenden Last das neue Tripel (t,v,U). Er benutzt die vorgesehene Restkette mit zunächst null gesetzten späteren Lasten. Quelle hält B fest. Bilanz erhält die Zeitzeile des unmittelbaren Vorgängers und lässt B frei. Der Empfänger sieht nur das heutige Tripel, die Last und seinen früheren Zustand. Es gibt keinen Eingang für Sollkräfte. Alle 832 Zeitkomponenten und 64 zusätzlichen Materialkomponenten der 96 Vergleiche mit #552 haben überlappende Intervalle. Die grösste obere Schranke für eine Differenz der Zeitreaktionen ist kleiner als 1,79 · 10⁻³¹. Diese Prüfung betrifft die exakte Realisierung für dieselben Felder.

**Rein eingehende Zelle.** Im Verfahren Eingang werden Tᵢ = 0, die Gewichtszeile und Vᵢ = −Bᵢ gefordert. Bᵢ ist null, ausser wenn am aktuellen Ort die Endkraft anliegt. Dies ist die gerichtete Auswahl aus #550. Der aktuelle Schritt braucht keine Information über die Anzahl der noch folgenden Zellen. Der reduzierte Löser schliesst die drei reellen Wurzeln der kubischen Zeitgleichung ein und wählt die einzige mit vorwärts gerichteter Zeit und zulässigem Gewicht. Für alle 312 verschiedenen Eingabesituationen dieses Verfahrens löst direkt.py zusätzlich das gleichzeitige System aus t, v, U und sämtlichen Federwegen bei beiden Steifigkeiten. Das ergibt 624 lokale Lösungen mit jeweils 12 bis 16 Variablen. Sie starten bei einem Zeitschritt eins, v = U = 0 und spannungsfreien Hilfskoordinaten. Die reduzierte Lösung wird erst danach zum Vergleich berechnet.

Sei z das berechnete Zentrum, F der gemeinsame Gradient und R eine näherungsweise inverse Jacobi-Matrix. Auf dem Würfel mit Radius q = 10⁻⁴ werden mit äusserer Rundung ε ≥ ‖RF(z)‖∞ und δ ≥ sup ‖I−R DF‖∞ geprüft. Überall gilt ε + δq < q und δ < 1,51 · 10⁻⁶. Der Fixpunktsatz sichert Existenz und Eindeutigkeit im jeweiligen Würfel. Jeder Lauf wird auf einem kleineren Würfel erneut geprüft. Es gibt in keinem der 624 Fälle eine unverträgliche Feld- oder Federkomponente.

Der Preis für diese streng örtliche Auswahl ist eine andere Feldgeschichte. Im Beispiel N25, W = 2042 weicht die Zeit an 10 bereits unbelastet um −0,07639818 von der Lösung mit fester Quelle ab. Der Mechanismus hält die Vergangenheit auch dann fest, er stellt die stationäre Vorgeschichte und ihre Fortsetzung damit allein nicht wieder her.

## 6 · Vorbereitung einer lokalen Feldantwort

Als dritter Versuch wird die bekannte dreigliedrige Fortsetzung einmal **vor** Wahl der Lasten ausgewertet. Die acht Präparationen stammen aus N25 und N26 mit W = 2042, 2045, 2051 und 2054. Der unbelastete Ausgangspunkt wird wie in #552 aus den frühen Zeiten und den kalibrierten Materialparametern einschliesslich B rekonstruiert. Diese einmalige Vorbereitung gilt hier auch für die Näherung der Impulsregel. Es werden keine späteren Vergleichszeiten oder eingelesenen Lastantworten verwendet.

Sei F der alte Gradient, J seine Ableitung im unbelasteten Zustand. Für eine Richtung l der drei Lasten schreibe x = x₀ + εu + ε²v + …, wobei v in dieser Formel den zweiten Koeffizienten aller Zustandsgrössen bezeichnet. Die schon früher festgelegten Komponenten von u und v werden übernommen. Auf den noch freien Zeilen werden die Gleichungen für den jeweils verbleibenden Block gelöst.

    Ordnung eins       J u + l = 0,
    Ordnung zwei       J v + [J(x₀+u)−J(x₀)]u/2 = 0.

Die Last steht nur auf den bereits berührten Zeitzeilen. Bei der Impulsregel kommt die Zeile des Vorgängers mit dessen früherer Last sowie eine freie Endkraft als weitere Unbekannte hinzu. Die zweite Formel folgt exakt aus der affinen Abhängigkeit der Hesse-Matrix. Die unbekannten Fortsetzungswerte werden bei jedem Schritt verworfen. Durch Einsetzen der Einheitsrichtungen und ihrer Paarsummen erhält man die linearen Koeffizienten und durch Subtraktion die gemischten quadratischen Koeffizienten. Die Invertierbarkeit der verwendeten Blöcke wird über den Defekt einer Näherungsinversen geprüft.

Im laufenden Versuch empfängt jede Zelle allein ihre vorab berechneten Koeffizienten für t und U. Sie setzt die bis dahin tatsächlich eingetroffenen Lasten ein und berechnet vᵢ = Uᵢ − S(19+Σ cₐᵢ(tᵢ−tₐ)²)/(2κ) aus der aktuellen Gewichtszeile. Der Kontaktmechanismus bleibt derselbe. Weder eine spätere Last noch ein Gleichungssystem für spätere Orte muss nun aufgerufen werden. In den Koeffizienten steckt weiterhin die vorab bekannte Geometrie der Kette.

Über die 27 Lastfolgen je Präparation und alle drei Zwischenstände ergeben sich folgende aufgerundete obere Schranken für den maximalen absoluten Unterschied zur jeweiligen bisherigen Regel. P umfasst hier sämtliche aktuellen Zeitimpulse des Schnitts.

| Vorbereitete Regel | Fehler in t, linear | Fehler in t, quadratisch | Fehler in P, linear | Fehler in P, quadratisch |
|---|---:|---:|---:|---:|
| Feste Quelle | 7,45 · 10⁻²⁰ | 2,22 · 10⁻³⁰ | 1,49 · 10⁻¹⁷ | 2,33 · 10⁻²⁸ |
| Impulsregel | 7,57 · 10⁻¹¹ | 6,58 · 10⁻¹⁶ | 2,11 · 10⁻¹¹ | 1,80 · 10⁻¹⁶ |

Die linearen Maximalfehler sind schon in einzelnen tatsächlich ausgewerteten Fällen nach unten begrenzt. Zusammen mit den oberen Schranken der zweiten Ordnung folgt in allen vier Vergleichen eine Verringerung um mehr als den Faktor 100 000. Die Aussage gilt für das diskrete Versuchsraster. Sie ist weder ein Fehlerbeweis für alle Zwischenlasten noch eine Aussage zur erreichbaren Messgenauigkeit realer Uhren.

## 7 · Wie viel Information muss am Schnitt erhalten bleiben?

Ein Speicher für die Summe reicht für die Ortsverteilung nicht aus. Im Leitfall bei fester Quelle erzeugt die Folge (+10⁻⁶, −10⁻⁶, 0) die Endsumme null. Der Kanal zu 16 behält dennoch etwa −7,31595 · 10⁻¹¹. Bei der Impulsregel sind es etwa −1,27893 · 10⁻⁷. Die letzte Last mit Kontakt zu 16 war bereits an 8. Alle sechs möglichen Anordnungen von Plus, Minus und Null zeigen in den sieben Verfahren am Leitfall eine nicht verschwindende lokale Reaktion.

Für die beiden früheren Feldregeln lässt sich ein schärferer Satz zeigen. Halte die Präparation fest und betrachte die drei Ausgänge (ΔP₁₆, ΔP₁₂, ΔP₁₄) nach 10 als Funktion der drei unabhängig wählbaren Lasten (L₈,L₉,L₁₀). Die letzte aktive Zeitkopplung dieser Kanäle erfolgt jeweils an 8, 9 und 10 mit Koeffizient −8. Deshalb ist die Ableitung im ungestörten Zustand untere Dreiecksmatrix. Für das jeweils letzte Paar (a,j) ist der Diagonaleintrag

    8 [ wⱼ ∂tⱼ/∂Lⱼ + (tⱼ−tₐ) ∂wⱼ/∂Lⱼ ].

Die direkte Differentiation der jeweiligen Restgleichungen bestätigt die linearen Koeffizienten der Vorbereitung. Die Intervallprodukte der drei Diagonaleinträge liefern über alle acht Präparationen

| Feldregel | Untergrenze für den Betrag der Determinante | Rang |
|---|---:|---:|
| Feste Quelle | 2,52 · 10⁻¹³ | 3 |
| Impulsregel | 0,0204 | 3 |

Die lokalen Lösungszweige sind durch die invertierbaren Jacobi-Matrizen differenzierbar. Würde sich die Abbildung der drei Lasten auf diese drei Ausgänge über einen differenzierbaren Speicher mit d reellen Werten und eine differenzierbare Auslese faktorisieren, hätte die zusammengesetzte Ableitung Rang höchstens d. Also ist d ≥ 3. Das betrifft eine alleinige Rekonstruktion aus dem Speicher bei festem Anfangszustand, ohne weitere mitgeführte lastabhängige Daten. Der Satz zählt weder Bauteile noch Bits und fordert keine drei zusätzlichen Grössen, wenn die vorhandenen Felder bereits die nötige Information tragen.

## 8 · Materialmarkierung und Kausaltests

In beiden Ordnungen haben sämtliche 13 geprüften Wege den Endabschnitt 7 → 8 → 9 → 10 gemeinsam. Wenn der frühere Teil fest bleibt, ändert sich der Weggradient auf jedem dieser Wege um denselben Beitrag

    c = −(g/2) Δ Σᵢ₌₈…₁₀ wᵢ(tᵢ−tᵢ₋₁)².

Für jede zulässige Umverteilung mit Σ δy = 0 verschwindet c Σ δy. Der Hilfsmultiplikator der Summenbedingung könnte um −c verschoben werden. Dies ist eine andere Darstellung der gleichen Wegbedingungen und erfordert keinen neuen Eintrag in der Vergangenheit. Die Federelimination lässt die Ableitung nach der Trägermenge unangetastet. Der Impulsträger erhält keine eigene Farb- oder Wegkopplung. Damit sind die bisherigen Ströme bei vorgegebener Wegmenge und ausgeschaltetem Leser weiterhin zulässig.

Die passive Farbe aus #550 wird bei 2 eingeführt. Die zwei Pfade über 16 erhalten r/16 und (1−r)/16. Für r = 0, 1/4, 1/2, 3/4, 1 und acht Präparationen stimmen die 40 archivierten bzw. wiederholten Präfixprüfungen bis 16 und die 1 700 Kantenvergleiche. Die Reserve auf jedem der beiden Wege bleibt grösser als 0,02354. Die gemeinsamen Kostenänderungen wurden für die 96 Einzelversuche geprüft. Diese Erhaltung betrifft eine passive Markierung. Eine physikalische Identifikation des markierten Anteils als Staubmasse ist offen.

Im neuen Versuch erhält ein isolierter Rechenprozess pro Aufruf nur die lokale Nachricht, den aktuellen Impulsträger und den bisherigen Eingangsstand. Den Elternprozess erreichen ein neuer Eintrag und ein neuer Zustand. Die alten Daten bleiben unverändert. Für jeden der acht Fälle und jedes der sieben Verfahren werden alle 27 Wörter aus −10⁻⁶, 0, +10⁻⁶ mit Länge drei abgearbeitet. Das sind 4 536 Schrittauswertungen. Die 3 + 9 + 27 verschiedenen Präfixe je Fall und Verfahren ergeben 2 184 geprüfte Präfixe. Bei Wiederholungen wird der Feldeingang der beiden Referenzregeln wiederverwendet. Die Aufnahme wird jedes Mal neu ausgeführt. Die serialisierten Antworten gleicher Präfixe stimmen byteweise überein. Der Kausalitätsgrund ist die rein vorwärts gerichtete Abhängigkeit der Regel. Der Rastertest kontrolliert deren Umsetzung.

## 9 · Forschungsstand

Die Aufnahme ist unter den genannten neuen Annahmen lokal und algebraisch exakt. Sie erklärt, wie die erforderliche Reaktion am Empfänger entsteht, ohne einen früheren Wert umzuschreiben. Die alte X6-Wirkung legt weder die Existenz eines solchen Impulsträgers noch dessen Energiequelle fest. Aus der Kontaktregel allein folgt auch keine Auswahl zwischen der festen Quelle und der Impulsregel.

Als nächster Test sollte der Träger eine eigene Energie und eine endliche Kapazität bekommen. Bei mehreren Eingriffen mit verschwindender Gesamtlast ist dann zu prüfen, welche lokalen Impulse und welche Energie nach dem letzten Kontakt verbleiben. Die Grösse und der Energieaustausch des Speichers müssen vor dem Eingriff festliegen. Ein nachträgliches Ausgleichen mit externen Kräften würde die Frage offen lassen.
