# X6 · Freie Fortsetzung und Entladung an Ereignis 10

## 1 · Welche Fortsetzung wird untersucht?

Die Ordnungen mit N = 25 und 26 enthalten kein Ereignis in der strikten Zukunft von 10. Um die Frage ohne Eingriff in die Vergangenheit zu testen, fügen wir einen neuen maximalen Ort X hinzu. Die Nummer 11 ist bereits vergeben. Eine zulässige Vergangenheit ist eine nach unten abgeschlossene Teilmenge der bisherigen Ordnung. Ihre maximalen Elemente sind die direkten Vorgänger von X.

Die vollständige Aufzählung der Vergangenheiten mit 10 ergibt für N25 vier mögliche Mengen direkter Vorgänger, nämlich {10}, {10,21}, {10,23} und {10,24}. Bei N26 kommen {10,23,24} und {10,25} hinzu. Wir wählen in beiden Ordnungen den Fall {10}. Damit ist die strikte Vergangenheit von X genau die inklusive Vergangenheit von 10 mit 22 Ereignissen. Eine weitere Auswahl aus alten Seitenzweigen ist in diesem Fall ausgeschlossen. Für die anderen möglichen Fortsetzungen gilt der folgende Ausschluss nicht automatisch.

Die aktiven Zeitanteile sind 7, 8, 9 und 10. Sie haben 3, 2, 1 und 0 strikte Zwischenereignisse bis X. Damit lauten die Koeffizienten der unveränderten Eingangsregel

    c = (−8, 16, −9, 1+g),       g = 3/2⁴⁰.

Der Zusatz g setzt die bisherige Trägermenge auf der direkten Kante fort. Die Kontrolle lässt ihn im ganzen Intervall von null bis zu diesem Wert variieren. Die Zahl 19 im lokalen Wirkungsterm bleibt wie in #553 fest. Die Zahl der Vorgänger ist 22. Für eine reine gleichförmige Kette mit Schritt eins gilt −8·4² + 16·3² − 9·2² + 1 = −19.

Der frühere Endkontakt bei 10 gehört zum abgeschlossenen Protokoll. Seine damalige Endkraft wird weder entfernt noch erneut eingeprägt. Das Experiment setzt die Geschichte mit einer lokalen Eingangsregel fort. Es optimiert die gesamte zuvor abgeschlossene Randwertaufgabe nicht erneut. Neue Ereignisse, die Fortführung des Trägers und die Wahl des Zweigs sind Modellannahmen.

## 2 · Vollständig reagierende neue Zelle

Bekannt sind die vier Zeiten, der Materialwert u = U₁₀, die Steifigkeiten κ, H und die Gewichtsskala S = w₇. Der mitgeführte Speicher ist für den ersten Schritt der Feldlösung keine Quelle. Die neu zu bestimmenden Grössen sind d = t_X − t₁₀, das Gewicht w = S(1+v) und der Materialwert U. Für a aus {7,8,9,10} setzen wir

    rₐ = t₁₀ − tₐ
    A = Σ cₐ rₐ                 D = Σ cₐ rₐ²
    P₁ = A + g d                 P₂ = D + 2A d + g d²
    p = κ(U+1−d)                 μ = H(U−u).

Das Zeichen U+1 steht für die Addition der Zahl eins. Für neue Zeitlast L und Endkraft B lauten die drei stationären Eingangszeilen nach Eliminieren der Kontaktfedern

    p − w P₁ + L = 0
    κ(U−v) = S(19+P₂)/2
    μ = p + κ(U−v) + B.

In der Hauptrechnung sind L und B gleich null. Die Lasten an 8, 9 und 10 bleiben beliebig innerhalb der vorbereiteten Bereiche. Es wird kein Sollwert für die neue Reaktion übergeben. Insbesondere stammen d, w und U aus derselben Lösung. Mit a(d) = S(19+P₂)/(2κ) folgt bei B = 0

    U(d) = [H u + κ(1−d+a(d))]/(H−κ)
    w(d) = S[1+U(d)−a(d)]
    F(d) = κ(U(d)+1−d) − w(d)P₁ + L.

Die Gleichung F(d) = 0 ist höchstens kubisch. Bei g nahe null werden die äusseren Nullstellen numerisch problematisch. Die Ordnung allein liefert kein Suchfenster von beispielsweise 5 000 Einheiten.

### Eindeutigkeit

Es gelten H > 2κ und

    U′ = (−κ+S P₁)/(H−κ)
    w′ = S[−κ−(H−2κ)S P₁/κ]/(H−κ)
    F′ = κ(U′−1) − w′ P₁ − g w.

Da P₁ mit d nicht abnimmt, ist w′ nicht zunehmend. Über allen 56 Lastbereichen wird w′(0) < 0 und w(5) < 0 geprüft. Jede Lösung mit d > 0 und w > 0 liegt also vor d = 5. Dort ist F streng fallend. Die Werte bei 0,9 und 1,1 haben entgegengesetzte Vorzeichen. Der eindeutige Schnittpunkt wird durch Intervall-Newton eingeschlossen und erfüllt 0 < w < 1. Bei den Hauptversuchen gelten

    0,98041 < d < 1,00901
    0,00385 < w < 0,00397.

Die zweite Rechnung im Raster verwendet die ursprüngliche kubische Gleichung aus dem eingebetteten Empfänger mit erweiterten äusseren Suchfenstern bis ±10²⁴. Sie prüft drei getrennte Nullstellenbereiche, das Gewicht, alle drei ursprünglichen Gleichungen, die Kontaktkräfte und die Federwege. Die erste Rechnung stützt die Eindeutigkeit ausschliesslich auf die physikalischen Ungleichungen. Die alte Suchgrenze ±5 000 allein hätte hier zu einem falschen Abbruch geführt.

## 3 · Vorzeichenbeweis ohne numerische Wurzelsuche

Am Materialkanal 10 steht vor X der Impuls x < −7. Eine Abnahme von |x| verlangt 0 < μ < −2x. Es gilt sogar der entgegengesetzte strikte Befund

    μ < −0,001.

Der Beweis berücksichtigt zusätzlich |L| ≤ 10⁻⁶ und 0 ≤ g ≤ 3/2⁴⁰. Alle folgenden Voraussetzungen werden direkt an den ursprünglichen 56 Eingangsboxen aus #554 kontrolliert. Mit m = H/κ gelten

    −1,025 < A < −0,908       D < −16
    −0,0197 < u < 0,009       4 < m < 4,001
    H > 400                   κ > 104.

Nehmen wir μ ≥ −0,001 an. Dann ist U = u + μ/H > −0,020. Aus (m−2)U = m u + 1 − d − v folgen mit d > 0 und v > −1 die obere Grenze U < 1,019 und mit p = w P₁ − L die Schranke d < 2,04. Hier genügt zunächst p > −1,025−10⁻⁶. Daraus folgt P₁ < −0,907, also p < 10⁻⁶ und d > 0,979. Somit

    P₂ < −16 − 2·0,908·0,979 + (3/2⁴⁰)·2,04² < −17,77.

Die Gewichtszeile erzwingt w > 0,00385. Die drei Eingangszeilen ergeben zusammen

    μ = w P₁ − L + S(19+P₂)/2
      < −0,907·0,00385 + 10⁻⁶ + S(19−17,77)/2
      < −0,001.

Dies widerspricht der Annahme. Die engere Intervallrechnung ergibt für die Hauptregel −0,002050 < μ < −0,001779. Bei einer weiteren linearen Fortsetzung mit demselben direkten Materialkontakt wirkt die nächste Zelle auf X. Sie erreicht den Materialkanal 10 nicht mehr. Eine Entlastung durch blosses Abwarten entlang dieser Kette ist deshalb ebenfalls ausgeschlossen. Zeitkontakte können länger aktiv bleiben.

## 4 · Lokale Energiebilanz

Auf der Bank von #554 bezeichnen x und y die bisherigen Impulse des Materialkanals 10 und des Materialgegenrotors. Es gilt x < 0 < y. Der freie neue Kontakt hat T_X = V_X = 0. Seine neuen Eigenimpulse sind exakt null, daher wird an diesem Schritt kein zusätzlicher belegter Rotor benötigt. Die alten Rotoren bleiben erhalten. Die zeitlichen Zuwächse lauten

    Fₐ = −cₐ w (d+rₐ) + 1[a=10] p.

Der Zeitgegenrotor erhält L. Für L = 0 bleibt seine Energie gleich. Im Materialsektor entstehen x + μ und y − μ. Bei Iₜ = Iᵤ = 1 ist damit

    ΔEᵤ = μ(x−y+μ)
    ΔEₜ = Σ Fₐ(Pₐ+Fₐ/2)
    C = [Σ (cₐ w (d+rₐ))² + p² + μ²]/(4H)
    ΔVorrat = −ΔEᵤ − ΔEₜ − ρ C.

Hier bezeichnet Pₐ den bisherigen Zeitimpuls. Die beiden Federn am direkten Vorgänger haben getrennte Wege. Es gilt K = 2H und ρ ist der Wärmeanteil beim Entspannen. Die Wärme wird mitgeführt. Vor dem Kontakt muss die Energie für die Reserve, das Spannen und die positive Übertragungsarbeit reichen. Die exakte Annahmeregel aus #554 prüft sämtliche Hubphasen. Mit E₀ = 64 und einer Einheit Reserve bleibt der Bedarf aller vier Kontakte einschliesslich vorangegangener Wärme unter 44,029.

| Grösse am freien Folgekontakt | Untere Schranke | Obere Schranke |
|---|---:|---:|
| Materialenergieänderung | 0,01471 | 0,01633 |
| Zeitenergieänderung | −0,17666 | −0,01512 |
| Zunahme des Vorrats bei ρ = 1/16 | 0,000054 | 0,16041 |

Die Vorzeichen des Gesamtergebnisses folgen aus der gemeinsamen Auswertung pro Lastbereich. Ein Zusammenzählen der voneinander unabhängigen äussersten Tabellengrenzen wäre dafür zu grob.

### Beispiel mit gegenläufigen Lasten

N25, W = 2042, feste Endkraft bis 10. An den Orten 8, 9 und 10 liegen die Zeitlasten (+10⁻⁶, −10⁻⁶, 0) an. Der neue Ort X ist unbelastet.

| Messgrösse | Modellwert |
|---|---:|
| Zeitabstand d | 1,008873073 |
| Gewicht w | 0,003966492 |
| Materialwert U | 0,008838713 |
| Impuls 10 vor X | −7,108214245 |
| Impuls 10 nach X | −7,109994437 |
| Materialenergieänderung | +0,014725413 |
| Zeitenergieänderung | −0,015138879 |
| Wärme bei 1/16 Verlust | +0,000002158 |
| Zunahme des Vorrats | +0,000411308 |

### Sensitivität der Trägheit

Mit unverändertem Iₜ = 1 ist der kritische Wert für Iᵤ gleich ΔEᵤ(1)/(−ΔEₜ−ρC). Oberhalb gewinnt der Vorrat Energie, unterhalb verliert er Energie. Bei ρ = 1/16 und Iᵤ = 0,98 wechselt das Vorzeichen in allen sechs Varianten mit vorbereiteter Restkette bei N26. In den übrigen Fällen bleibt es positiv. Auch mit dieser Trägheit ist hinreichend Energie für alle Kontakte vorhanden. Die Impulsänderung μ ist von dieser Wahl unabhängig. Die Reserveentwicklung ist somit empfindlicher als der Ausschluss einer Entladung bei 10.

## 5 · Was eine passend gewählte Endkraft bewirken würde

Nur zur Diagnose erzwingen wir μ = −x durch U = u − x/H und lösen Zeit- und Gewichtszeile erneut. Aus 0 < w < 1 folgt d ≤ 1+U−A/κ < 2. Auf diesem Bereich ist die neue Zeitgleichung streng fallend. Die aktuelle Endkraft müsste

    B_ziel = −x + δ,       δ = −wP₁ − S(19+P₂)/2

betragen. Alle 56 Bereiche liefern 0,00190 < δ < 0,00219 und 7,1066 < B_ziel < 7,1167. Daraufhin trägt der neue Ort V_X = −B_ziel = x−δ. Der Gegenrotor hat y+δ. Die Materialenergie steigt gegenüber dem Zustand unmittelbar vor X um δ(y−x)+δ². Der bislang freie Eigenkanal am neuen Ort müsste nun einen Impuls aufnehmen. Diese Variante ist eine rechnerische Gegenprobe mit einer zusätzlichen Adresse. Sie wurde der unveränderten Bank nie als freier Schritt untergeschoben.

## 6 · Zusätzliche mechanische Rückgewinnung nach X

Der folgende Vergleich beginnt erst nach dem freien Kontakt. Er ergänzt die Mechanik von #554 durch eine lokale Schaltregel. Er verändert keine Feldwerte und verwendet weder zukünftige Lasten noch eine gespeicherte Folge entgegengesetzter Impulspakete.

Seien a < 0 < b die Impulse zweier Rotoren desselben Sektors und q > 0 der relative Vorratsimpuls aus #554. Eine feste Übersetzung λ > 0 wird eingekuppelt. In lokaler mechanischer Zeit gelte

    ȧ = λq,       ḃ = −λq,       q̇ = λ(b−a).

Damit sind a+b und (a²+b²+q²)/2 konstant. Beim Weg s = ∫λq dt ändern sich die Impulse zu a+s und b−s. Der Vorrat gewinnt s(b−a−s). Die Kopplung arbeitet ohne Vorgabe eines endgültigen Gegenstosses. Das Abschaltkriterium ist wesentlich.

### Nur Kanal 10 leeren

Wähle a = x+μ und b = y−μ nach X. In allen Fällen ist a+b < 0. Beim ersten Stillstand von Kanal 10 gilt s = −a. Der Gegenrotor hat dann a+b < 0. Er hat seinen eigenen Nulldurchgang bereits passiert. Der Gewinn ist −ab und beträgt zwischen 5,936 und 8,279 Einheiten. Er bleibt während des ganzen Hubs nichtnegativ, denn 0 ≤ s ≤ −a < b−a. Die Bank ist weiterhin belegt.

Für jede der 56 möglichen Restbelegungen und jede weitere der 56 ursprünglichen Dreierfolgen wird die benötigte Endenergie aus der Summe beider Impulsvektoren berechnet. Sämtliche 3 136 unteren Intervallgrenzen liegen über 68,11. Die zweite Folge kann bei 64 Einheiten selbst ohne Wärmeverlust niemals vollständig angenommen werden. Die berechnete Endenergie ist eine hypothetische Anforderung.

### Beide Sektoren leeren

In einer separaten Variante werden innerhalb jedes Sektors jeweils ein positiver und ein negativer Impuls gekoppelt. Die Kupplung löst sich beim ersten Stillstand eines der beiden Rotoren. Der Weg ist s = min(−a,b). Die Endimpulse sind min(0,a+b) und max(0,a+b). Die Leistung in den Vorrat ist bis zum Stopp positiv. Die Summe im Sektor bleibt null. Solange der Sektor nicht leer ist, gibt es damit zwei entgegengesetzte Impulse. Pro Schritt entfällt mindestens ein belegter Rotor. Der letzte Schritt leert mindestens zwei. Bei 15 Zeit- und 5 Materialrotoren einschliesslich der Gegenrotoren sind höchstens 14+4 = 18 Kopplungen nötig. Die Dauer jedes Hubs ist endlich, weil q positiv bleibt.

Die Rechnung koppelt nur durch Intervalle eindeutig als gegenläufig erkannte Rotoren. Bei nicht entscheidbarem Vorzeichen wird der Rest separat begrenzt. In allen Rasterfällen bleibt vor der analytischen Schlussfolgerung eine kinetische Restenergie unter 10⁻⁴⁵. Exakter Stillstand folgt aus dem Argument zur Sektorsumme und der idealen Schaltregel. Die absolute Winkellage wird nicht auf einen früheren Wert zurückgesetzt.

### Wiederholungsgrenze

Ein neuer Prüfzyklus besteht aus den vier Kontakten 8, 9, 10 und X und der vollständigen paarweisen Rückgewinnung. Die frühere Prüfung #554 verwendete stattdessen sechs Kontakte mit vorgegebenem Rückhub. Die Zyklenzahlen beider Protokolle sind daher nicht unmittelbar vergleichbar. Die wiederverwendete Bank ist ein Prüfstand. Die Wiederholung ist keine zeitliche Rückkehr der CST.

Seien R die höchste Beanspruchung des ersten Durchlaufs mit der bereits entstandenen Wärme und D = ρ Σ Cᵢ die Wärme der vier Federsätze. Die Paarentladung erhöht die Spitze nicht. Bei vollständiger idealer Entladung bleibt nur D zurück. Für D > 0 und R ≤ 63 passen genau

    1 + floor((63−R)/D)

identische ganze Zyklen. Beide Seiten der letzten Annahmeschwelle werden mit den Intervallgrenzen kontrolliert. Bei ρ = 1/16 ergeben sich 4 608 bis 14 754 Zyklen. Wenn D = 0, begrenzt das ideale Energiebudget die Wiederholung nicht.

**Physikalische Grenze.** Die Regel nimmt ideale Sensoren für Vorzeichen und Stillstand, eine Auswahl der Paare und verlustfreie Kupplungen an. Ein glatter, eindeutig rückwärts lösbarer autonomer Fluss kann einen invarianten Ruhezustand nicht in endlicher Zeit von aussen erreichen. Hier vermittelt ein diskreter Schaltvorgang den Übergang. Die Speicherung von Schaltinformation, ihre mögliche Löschung und die Rückwirkung eines realen Schalters auf die Felder sind offen. Auch die Feldversorgung und die Bildung des neuen Ereignisses werden energetisch nicht aus X6 hergeleitet.

## 7 · Nachweis über kontinuierliche Lasten

Die acht Präparationen kombinieren N = 25 und 26 mit W = 2042, 2045, 2051 und 2054. Quelle und Bilanz bezeichnen die beiden bisherigen Feldregeln mit bekannter Restkette. Die Varianten 1 und 2 verwenden deren lineare beziehungsweise quadratische Näherung. Eingang bestimmt die Felder direkt aus der Vergangenheit. Diese Unterscheidung bezieht sich auf die Vorgeschichte bis 10. Ab X ist die lokale Eingangsregel für alle identisch.

Jede frühere Last variiert unabhängig zwischen −10⁻⁶ und +10⁻⁶. Die bereits überprüften Boxen aus #554 genügen direkt für den Vorzeichenbeweis. Um zusätzlich die kleine Energiedifferenz sicher zu erkennen, werden gemeinsame lineare Abhängigkeiten von den drei Lasten erhalten. Für die impliziten Zweige werden die gleichen Kontraktionszertifikate wie in #554 neu berechnet und verglichen. Der quadratische Anteil und der zertifizierte Fehler werden symmetrisch in den Intervallrest eingeschlossen. Bei vorbereiteten Polynomen werden die Koeffizienten direkt verwendet.

Für f = f₀+Σfᵢzᵢ und g = g₀+Σgᵢzᵢ mit |zᵢ| ≤ 1 und Intervallkoeffizienten lauten die linearen Terme des Produkts f₀gᵢ+g₀fᵢ. Der restliche Produktterm wird im symmetrischen Intervall mit Radius (Σ|fᵢ|)(Σ|gᵢ|) im konstanten Teil mitgeführt. Frühere Impulse sowie A und D werden damit neu eingeschlossen und mit den vorhandenen Boxen geschnitten. Beim rein eingehenden Feldzweig reichen die ursprünglichen Boxen aus. Alle Intervalle werden nach aussen gerundet.

Die 27 Rasterwörter je Präparation und Verfahren kontrollieren die Implementierung. Alle 2 184 Präfixsiegel werden rekonstruiert. Der Vergleich unabhängiger Intervallrechnungen prüft auf nichtleeren Schnitt. Die stetigen Aussagen folgen aus den Einschliessungen und dem analytischen Beweis. Eine externe Replikation liegt nicht vor.
