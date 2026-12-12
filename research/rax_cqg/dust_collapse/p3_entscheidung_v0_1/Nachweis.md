# Entscheidungen über ein geschlossenes Zeitfenster

## 1. Reichweite des Ergebnisses

Die Behauptung betrifft 32 verankerte stationäre Lösungszweige im Modell von Etappe 2.8. In jeder Erklärung ist tᵢ = yᵢ − y₀, insbesondere t₁ = 1. Ein beliebig falsches gemeinsames Wort über die Sollstellung darf mit beiden Erklärungen vereinbar sein (H1). Nur die ganzzahligen Anzeigen a bei 21 und b bei 19 werden benutzt. Die Auflösung G ist vorgegeben. Ein rechtzeitiger unveränderter Transport und eine gemeinsame affine Skala innerhalb jeder Erklärung sind Voraussetzungen. Die Hintergründe werden dem Leser nicht genannt.

    L = (17t₃ + 15t₇)/32        U = (15t₃ + 17t₇)/32
    t = t₂₁                    u = t₁₉
    W = [L ≤ t ≤ U]            Δ = U − t

Für jeden Zweig gilt durchgehend t − L > |Δ|. Das Vorzeichen von Δ entscheidet daher über W. Die Null gehört zur Innenseite. E und V der Vorgängerstudie werden hier nicht gleichgesetzt. Die Resultate für höchstens zwei Takte Fehler gelten einschliesslich beider Grenzen.

Die nachfolgende Klassifikation ist vollständig für die Vereinigung dieser 32 Zweige. Ob eine unbekannte Realisierung zu dieser Vereinigung gehört, ist eine eigenständige Frage. Für die volle stationäre Lösungsmenge fehlt ein globaler Ausschluss weiterer Komponenten. Eine nicht gesicherte Zugehörigkeit oder Eichung führt operativ immer zu «offen».

## 2. Einschluss der stetigen Familie

Für alle Fälle sind Steller A = 19/6 + m/8192 und B = 7, Rückstellkonstante κ = 2²¹ und feste Koeffizienten cᵢⱼ des Archivs vereinbart. Wir verwenden die Wirkung

    S₀ = ½ Σⱼ wⱼ [19 + Σᵢ cᵢⱼ(yⱼ−yᵢ)²]
    Sκ = S₀ + κ/2 [(t₃−A)² + (t₇−B)²].

Die freien Uhren und Gewichte erfüllen die stationären Gleichungen. Zwei weitere Zeilen lauten −(∂S₀/∂yᵢ)/κ + Zielᵢ − tᵢ = 0 für i = 3,7. Die Auswertung der Feldpolynome wird an allen 416 übernommenen Eingaben mit der direkten Ableitung über die Kanten verglichen. Der zweite Rechenweg baut die Gleichungen symbolisch neu auf. Keine Schichtkoeffizienten wurden ausgetauscht.

Der Parameter s ist durch m = 65s/16 definiert. Damit liegt der Untersuchungsbereich |s| ≤ 64/65 im Inneren der komplexen Einheitskreisscheibe. Je Hintergrund erzeugt der Archivalgorithmus eine Taylor-Näherung P vom Grad zehn und eine feste Vorkonditionierung M. Die ganzzahligen Zähler haben Nenner S = 10⁴⁸. Für jedes s werden die freien Koordinaten mit Radien r um P(s) eingeschlossen. Die letzte Parameterkoordinate und die Konstante sind exakt. Der Einschluss selbst beruht nur auf ganzzahligen und rationalen Schranken.

Für F als System der stationären Gleichungen und J als Ableitung nach den freien Variablen wird zeilenweise gezeigt, dass

    |M F(P)| + |I − M J(P)| r
        + |M| sup |J(P + h) − J(P)| r < r,    |h| ≤ r.

Beträge von Polynomen werden durch Summen der Koeffizientenbeträge majorisiert. Die erste Kontrolle darf beim Rest bereits vor M Beträge bilden. Die zweite multipliziert zuerst mit M. Bei beiden liegt das grösste Verhältnis zur jeweiligen Radiuskomponente unter 0,994382. Der Ableitungsanteil ist damit in der nach r gewichteten Maximumsnorm strikt kontraktiv. Insbesondere sind M und J invertierbar. Die Abbildung x ↦ x − M F(x) hat in jeder Box genau einen Fixpunkt. Die gleichmässige Konvergenz der holomorphen Iterierten liefert im Inneren einen holomorphen Zweig.

Sämtliche 13 archivierten Boxen je Hintergrund liegen in den zugehörigen Querschnitten, darunter der Anker und die beiden Enden. Strikte Zeitordnung, Gewichtsbereich, exakte Nullgewichte, Gerätebedingungen, t₇ > t₃ sowie die Toleranzen 2⁻¹⁸ und 2⁻¹³ der Randuhren werden über den ganzen Bereich geprüft. Es gibt keine unbedeckten Teilstücke auf diesen Fortsetzungen. Mögliche Lösungen ausserhalb der Röhren bleiben offen.

## 3. Monotonie und Trennung der Hintergründe

Cauchys Abschätzung auf Kreisen mit Radius 1/200 beschränkt die Ableitung des Restes durch 200r. Damit sind t, u und Δ streng steigend. Für c = 0 und 1 ist ferner u′(t−c) − t′(u−c) > 0, nachgewiesen mit getrennten unteren und oberen Grenzen. Somit steigen auch u/t und (u−1)/(t−1). Es gilt t > u > 1. An den Enden wechselt Δ von negativ zu positiv. In jeder Familie existiert genau ein Übergang s*.

Die Bereiche beider Anzeigen werden zunächst über alle Stellungen zu Rechtecken erweitert. Schon bei G = 2²⁷ sind alle 496 Hintergrundpaare in mindestens einer Koordinate durch mehr als 398 Takte getrennt. Nach Division durch G werden die Fehlerränder bei höheren Raten kleiner. Das erlaubt die Vereinigung der Ergebnisse ohne doppelt gezählte Paare. Der Leser prüft alle 32 Hintergründe. Der Fallname dient nur der Darstellung und der Auswertung nach dem Test.

## 4. Exakte Bedingungen für eine Anzeige

In einer Erklärung gilt zᵢ = o + g tᵢ + eᵢ mit |eᵢ| ≤ 2. Die Anzeigen der beiden Eichmarken sind 0 und G. Mit α = o und β = o + g − G gilt |α|, |β| ≤ 2. Damit ist g > 0 automatisch. Für feste t,u ergibt sich

    (a−Gt, b−Gu) = α(1−t,1−u) + β(t,u) + (e₂₁,e₁₉).

Das zulässige Polygon ist die Summe vier zentrierter Strecken. Seine Kanten sind parallel zu den Erzeugern, denn beim Maximieren einer Linearform ist jede Strecke auf einen Endpunkt festgelegt, ausser die Form verschwindet auf ihr. Es genügen daher die vier Normalenrichtungen. Die Bedingungen sind notwendig und hinreichend.

    (G−4)t ≤ a ≤ (G+4)t
    (G−4)u ≤ b ≤ (G+4)u
    |b − a u/t| ≤ 4
    |b − G − (a−G)(u−1)/(t−1)| ≤ 4

Die letzten zwei Ungleichungen erzwingen eine gemeinsame Eichung für beide Anzeigen. Die getrennten Einzelintervalle allein wären zu gross.

## 5. Vollständige Zählung ohne Rasterannahme

Wir teilen am Übergang s*. Auf jeder Seite durchläuft a alle ganzen Zahlen zwischen der kleinsten unteren und der grössten oberen Projektion. Bei festem a bleibt ein zusammenhängendes Intervall in s. Die drei unteren und die drei oberen Grenzen für b steigen mit s. Für jede reell zulässige erste Anzeige ist der Querschnitt des Polygons ein nichtleeres Intervall. Wegen der Stetigkeit ist die Vereinigung der Querschnitte wiederum ein Intervall. Sein Minimum ist die grösste Untergrenze am linken Ende, sein Maximum die kleinste Obergrenze am rechten Ende. Erst danach runden wir nach innen auf ganze b.

Ein Ende liegt entweder an einer der drei bekannten Stellungen oder bei t = a/(G±4). Im zweiten Fall vereinfacht sich die Untergrenze zu (G+4)u − 4 und die Obergrenze zu (G−4)u + 4. Der Code prüft für alle Zeilen, dass die jeweiligen Ganzzahlgrenzen trotz der nach aussen erweiterten Fehlerintervalle feststehen. Bei festen Stellungen werden die Einzelgrenzen über strikt erweiterte Boxen bestimmt. An der offenen Seite Δ < 0 bleiben damit alle gezählten ganzzahligen Randwerte auch unmittelbar vor dem Übergang möglich. Die Kontrolle mit zwei Stellungen in Abschnitt 6 prüft dies zusätzlich für jeden gemeinsamen Empfang.

Zur schnellen Umkehrung wird u in der Variablen v = (t−t₀)/t₁ durch ein Polynom vom Grad acht dargestellt. t₀ und t₁ sind hier die beiden ersten Koeffizienten der Näherung für t. Die vollständige Komposition mit dem Zeitpolynom liefert eine ganzzahlige Restmajorante durch Summieren aller Koeffizientenbeträge. Zusätzlich werden der Fehler von u und die Wirkung des t-Fehlers über eine Ableitungsschranke für |v| ≤ 2 addiert. Die so eingeschlossene Abweichung beträgt nach Skalierung weniger als 4,72·10⁻¹² Takte. Für die Umrechnung in Potenzen einer ganzzahligen Anzeigedifferenz kommen nachweislich höchstens Σᵢ₌₀⁸ 2^(23i) / 2²⁵⁶ Takte hinzu, wobei der Exponent im Zähler 23 mal i ist. Die Schranke |a−a₀| < 2²³ wird bei jedem Aufruf geprüft. 1’424 direkte Bisektionen ohne das Umkehrpolynom bestätigen ausgewählte Ränder.

Jede Zeile der Zählung steht für ein lückenloses Intervall ganzzahliger b bei festem a und Urteil. Die SHA-256-Werte in Paare.json binden diese Intervallgrenzen in der Reihenfolge a aufsteigend, zuerst aussen, dann innen. Verwendet wird ein Byte für die Seite 0 oder 1 und je acht Byte für a, b unten, b oben in Big-Endian-Reihenfolge ohne Vorzeichen. Das Verfahren zählt mögliche Daten, keine Häufigkeiten aus einem Wahrscheinlichkeitsmodell.

## 6. Unvermeidbarer offener Bereich

Für ein festes Paar (a,b) ist die Menge der möglichen Stellungen ein Intervall. Das folgt aus der Monotonie jeder Grenze in Abschnitt 4. Wenn das Intervall beide Urteile zulässt, enthält es den Übergang. Umgekehrt prüfen wir für jedes ganzzahlige Paar am Übergang an zwei streng gegenüberliegenden Stellungen die Existenz eines gültigen Eichpolygons. Dazu werden unabhängig die Schnitte seiner Randgeraden im Raum von Nullpunkt und Rate geprüft. Die Zeitwerte werden auf 10⁻²¹ gerundet und die Toleranz um die nachgewiesene Rundungsunsicherheit verkleinert. Sämtliche 39’883 gemeinsamen Paare bestehen beide Prüfungen. 21’372 benachbarte Ausschlüsse werden mit erweiterten Toleranzen an den beiden Kontrollstellungen bestätigt.

Die Vereinigung der Intervalle aller mehrdeutigen Paare einer Familie ist zusammenhängend, da jedes den Übergang enthält. Eine Bisektion bestimmt die beiden äusseren Enden. Als innerer Zeuge genügt ein Paar, das über der ganzen Punktbox zulässig ist. Für einen Ausschluss darf kein Paar die erweiterten Grenzen erfüllen. Die Rechnung erfasst auch Intervalle, die bis an die vorgegebenen Stellerenden reichen. Die Breite in m und die Differenz der realisierten Δ-Werte sind für sämtliche 128 Kombinationen jeweils enger als 10⁻¹³ eingeschlossen. Die exakten rationalen Schranken stehen in Grenzen.json.

Innerhalb des ausgewiesenen Bereichs kann mindestens eine zulässige Anzeige zu beiden Urteilen passen. Andere Anzeigen bei derselben Stellung dürfen eindeutig sein. Ausserhalb ist jede vertragsgemässe Anzeige eindeutig. Das gilt nur in der nachgewiesenen Klasse. Die Anteile gleich gewichteter Intervalllängen sind keine Fehlerwahrscheinlichkeiten.

## 7. Kontrollen und konkrete Gegenbeispiele

Je Rate werden 384 bekannte Stellungen, 32 Anker und 256 vorab festgelegte Zwischenpunkte geprüft. Die gewöhnliche Rundung wird für die gesamte jeweilige Zeitbox abgesichert. Der getrennt gestartete Leser erhält nur p, a und b. Er muss bei unbestätigter Eichung oder unbestätigter Klasse offenlassen. Ausserhalb der zulässigen Daten gibt es ebenfalls kein Urteil.

Bei N25_light_25 mit m = 1/2 ist die gerundete Eingabe bei 2²⁷ gleich (698358868, 647352697). Der auf 192 alte Lösungen beschränkte Vergleich findet nur m = 1 mit «innen». Das tatsächliche W ist «aussen». Die stetige Prüfung lässt offen und entscheidet bei allen drei höheren Raten richtig.

Bei N25_heavy_24 liefert m = −2 bei 2³⁷ die gerundete Eingabe (715096179272, 664843535022). Bei m = −2,0036 passt dieselbe Eingabe für o = 1 und g = G + 1/4. Die beiden Δ-Werte sind ungefähr +1,9818862·10⁻⁷ und −7,7948060·10⁻⁹. Das zweite Paar (715096179272, 664843535020) ist sogar für beide Stellungen mit o = 0 und g = G möglich. Der grösste absolute Ablesefehler ist dort kleiner als 1,934 Takte. Damit genügt auch eine ideal bekannte gemeinsame Skala allein bei dieser Fehlertoleranz nicht.

Die 32 historischen Paare stehen unter anderen Randbedingungen. Jedes besitzt bei jeder Rate eine gemeinsame Anzeige trotz entgegengesetzter Urteile. Erzwingt man für je einen solchen Zeugen bei 2²⁷ fälschlich die Zugehörigkeit zur engeren Klasse, erhält man in 13 Fällen ein scheinbar eindeutiges «innen». Bei den anderen 19 Zeugen und allen höheren Raten antwortet der bedingte Leser offen. Das belegt die Notwendigkeit eines unabhängigen Herkunftsnachweises.

## 8. Kausale Prüfung und Status

19→21 ist in allen Modellen ein positiver Link. Die lokale Zeitreserve über 1/1024 beträgt mehr als 0,3634 Modelleinheiten. Eine angenommene 64-Bit-Meldung passt in die zeitliche Schranke der Vorgängerstudie. Im ursprünglichen Hassegraphen geht beim Entfernen der leeren Knoten jedoch jeder Weg von 0 oder 1 nach 19 und 21 verloren. In der neu gebildeten positiven Ordnung erscheint die Kette 0→1→2→16→19→21. Der Schritt 2→16 ist keine nachgewiesene Geräteverbindung. Ein mathematisch vorgegebenes gemeinsames Uhrenpaar liefert weder eine unabhängige physische Synchronisation noch einen gebuchten Energieaufwand.

Bei H2 ändern sich nur die Daten am Ausgang 2→3. 19 und 21 liegen beide ausserhalb der Zukunft von 3. Bei gleichen Anfangsdaten und gleichen übrigen Störungen kann eine eindeutig retardierte Entwicklung dort keine Änderung erzeugen. Dagegen ändern sich auf allen 32 stationären Familien beide Anzeigenzeiten streng mit der Stellung. Ein solcher stationärer Vergleich kann daher nicht als Wirkung dieser isolierten Intervention gelesen werden. Bei einer konsistenten Änderung sämtlicher Ausgänge bleibt die frühere Absicht ohne unabhängige Aufzeichnung unbekannt.

Die operative Entscheidung bleibt offen. Dieselbe gekoppelte Historie mit unabhängig bestimmter Masse, Materialmarken, bilanziertem Fluss und geometrisch geeichter Fläche fehlt weiterhin. P3 bleibt HOLD. Die acht Pilotradien und die 60 Prüfpunkte bleiben NOT_RUN.
