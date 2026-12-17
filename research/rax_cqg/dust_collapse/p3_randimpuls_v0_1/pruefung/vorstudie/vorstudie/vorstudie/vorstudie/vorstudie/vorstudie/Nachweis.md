# Eichung aus der strikten Vergangenheit von 8

## 1. Was unabhängig ist

Das Experiment trennt drei Fragen. Kann ein Beobachter mit ausschliesslich frühen Messkanälen die Materialsteifigkeit im vollständigen Gleichgewicht bestimmen? Ist das auch in einem abgeschnittenen Anfangswertmodell möglich? Und reicht die gewonnene Genauigkeit bei einer anderen Last für die Gewichtsablesung aus?

Als früh gilt die strikte kausale Vergangenheit P von 8. Beide Ordnungen geben nach transitivem Abschluss dieselben 19 Ereignisse und dieselben 71 gewichteten Terme innerhalb von P. Es gilt

    P = {0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22}.

Insbesondere gehört 22 dazu und 21 fehlt. Die Kennung allein sagt nichts über die zeitliche Reihenfolge. Kausale Zugehörigkeit ist noch kein Nachweis, dass ein Sensor seine Meldung rechtzeitig an einen gemeinsamen früheren Empfänger übertragen kann.

**Satz zum Schnitt.** Beschränkt man die Wirkung auf Terme mit vollständigem Träger in P, hält die frühe Präparation fest und fügt keine neue Endbedingung ein, dann ist die so erhaltene Wirkung unabhängig von κ. In modell.py tritt κ nur in den vier Feldstufen an 8, 9, 10 und T = N−1 einschliesslich ihrer Quellen auf. Auch der von t₇ abhängige erste Feldterm enthält die Stufe 8 und fällt weg. Die Volumenterme in P, die Last an 3 und die frühen Steller enthalten kein κ. Damit sind die Gleichungen für jede Wahl von κ identisch. Bei κ-unabhängiger Auswahl des Zustands kann auch eine Folge rein interner Eingriffe κ nicht unterscheiden. Der Satz behauptet weder die Existenz eines abgeschnittenen Gleichgewichts noch eine Unmöglichkeit für Modelle mit einem zusätzlichen frühen Materialgesetz.

Die folgende Inversion verwendet dagegen die frühen Zeilen des **vollständigen stationären Systems**. Darin hängen frühe Zeilen auch von ausgehenden Kanten ab. Diese Rückwirkung liefert die Information. Eine dynamische Signalübertragung in die Vergangenheit folgt daraus nicht.

## 2. Zugelassene Messungen und Annahmen

Die Eichung erhält bei W = 2042 nur 16 freie Zeitmarken aus P, die acht Gewichte an 4, 11, 12, 13, 14, 16, 18 und 19 sowie die Fehlergrenzen. Verfahren B ergänzt drei Anzeigen der Stellerkräfte an 15, 17 und 22. Die Last W, das Fallkennzeichen, N, κ, der Trägheitsparameter m, die Quellen, die Feldvariablen und sämtliche Messungen ausserhalb von P fehlen in der Eingabe. Die bekannten Alternativen N25 und N26 werden beide geprüft.

Vorausgesetzt sind die korrekten Kantenkoeffizienten C, der gemeinsame Zeitmassstab und die Bezugswerte t₀ = 0, t₁ = 1, t₂ = 2 + 32/K. Für die Gewichte gelten w₀ bis w₃ = 1/8, w₇ = s, wᵢ = 0 an den vier Stellern Z = {15,17,20,22}, sonst 0 < wᵢ < 1. Auch das vorgegebene Endgewicht w_T = 2⁻²⁰ ist Teil des Modells. Es ist eine späte Randannahme. Die Aussage ist nicht auf eine unbekannte Endbedingung übertragbar. Es gilt 50 ≤ κ ≤ 160. Die festen Konstanten s und τ stehen als exakte Brüche in eichung/struktur.json.

Mit K = 2²¹ und vⱼ = tⱼ − τⱼ gilt für die Stellerkraft

    Pᵢ = K [vᵢ − (Σⱼ∈Z vⱼ)/5]   für i in Z,
    Pᵢ = 0                         sonst.

Verfahren A bildet diese Kräfte aus den Messintervallen der Zeiten. Ein gemeinsamer Zeitfehlerradius ε verursacht pro Steller eine Unsicherheit bis (7/5)Kε. Bei B wird die Kraft vor der Zeitrundung aus dem hochgenauen Gleichgewicht gebildet und separat gerundet. Das modelliert ein zusätzliches Instrument. Aus den bereits gerundeten Uhren lässt sich dieser Auflösungsgewinn nicht ableiten. Die vierte Kraft an 20 wird nicht als Messkanal gebraucht.

## 3. Elf verborgene Momente aus elf frühen Zeilen

Für Zeilen i in R = {4,11,12,13,14,15,16,17,18,19,22} entfällt der direkte Feld- und Lastterm. Zeile 3 mit externer Last und Zeile 7 mit direktem Randfeld sind ausgeschlossen. Die internen Beiträge sind

    Jᵢ(P) = Σₐ,ⱼ∈P (δᵢₐ − δᵢⱼ) Cₐⱼ wⱼ (tⱼ − tₐ).

Da P nach unten abgeschlossen ist, können fehlende Beiträge nur über ausgehende Kanten eintreten. Die fünf Gruppen G sind die einzelnen Ereignisse 8, 9, 10, 21 und die Gruppe ab 23 bis vor T. Letztere enthält bei N26 die beiden Ereignisse 23 und 24 mit identischen Spalten auf R. Pro Gruppe bezeichnen u_g die Gewichtssumme und z_g die Summe von wⱼtⱼ. Weiter sei z_T = w_T t_T. Jede Zeile erfüllt damit

    Σ_g Cᵢg z_g + CᵢT z_T − tᵢ Σ_g Cᵢg u_g
        = Pᵢ − Jᵢ(P) + CᵢT w_T tᵢ.

Das ist ein lineares System in sechs Zeitmomenten und fünf Gewichtssummen. Unsichere Zeiten erscheinen auf beiden Seiten. Sei B die exakte Inverse der Koeffizientenmatrix im Mittelpunkt der Zeitintervalle, b die Mitte der rechten Seite und r deren komponentenweiser Radius. Mit Zeitradien εᵢ und sicheren Obergrenzen L_g für u_g gilt für jede kompatible Lösung y

    |y − B b| ≤ |B| h,
    hᵢ = rᵢ + εᵢ Σ_g |Cᵢg| L_g.

Einsetzen der wahren Gleichung in die Mittelpunktgleichung und die Dreiecksungleichung liefern die Schranke. Im ersten Durchgang ist L_g die Anzahl der Gruppenmitglieder. Im zweiten wird sie mit der ersten Obergrenze für die Gewichtssumme verkleinert. Es wird keine Invertierbarkeit beliebiger gestörter Matrizen vorausgesetzt. Ein singulärer Mittelpunkt lässt die ganze κ-Spanne offen.

Aus 22 ≺ T folgt zwingend z_T > w_T t₂₂. Selbst der obere Rand für z_T liegt bei der jeweils anderen Ordnung unter oder auf der unteren Grenze der rechten Seite. Damit ist diese Ordnung in sämtlichen ausgewerteten Messpaketen ausgeschlossen. Eine gemessene Endzeit war dafür nicht nötig.

## 4. Materialgleichung ohne vorgegebenes κ

Die ersten drei Gruppen liefern am Eichzustand wⱼ = uⱼ und tⱼ = zⱼ/uⱼ für j = 8, 9, 10. Diese Grössen werden intern rekonstruiert. Setze

    pᵢ = tᵢ − tᵢ₋₁,    dᵢ = wᵢ/s − pᵢ,
    Eᵢ = 19 + Σₐ Cₐᵢ(tᵢ − tₐ)².

Die freie Gewichtszeile eliminiert die Feldvariable qᵢ. Sie ergibt κ(qᵢ − pᵢ + 1) = κdᵢ + sEᵢ/2. Summiert man die Zeitzeilen von i bis 10, heben sich die internen Kanten und benachbarten Feldreaktionen auf. Von der Kette geht keine Kante nach aussen. Für i = 8, 9, 10 bleibt

    κdᵢ = Σⱼ₌ᵢ…₁₀ wⱼ Σₐ ausserhalb {i,…,j−1} Cₐⱼ(tⱼ−tₐ) − sEᵢ/2.

Eine Division erfolgt nur für ein von null getrenntes dᵢ. Alle nutzbaren Intervalle werden mit [50,160] geschnitten, verbliebene Alternativen durch ihre Hülle zusammengefasst. Ist keine Division möglich, bleibt das Ausgangsintervall bestehen. Bei widersprüchlichen Bedingungen wird die Alternative verworfen. Die Lösung ist eine notwendige Schranke für alle kompatiblen Gleichgewichte. Sie behauptet keine Existenz für beliebige Eingaben und keine globale Eindeutigkeit sämtlicher Felder.

**Rechenkontrolle.** schnitt.py setzt die Originalgleichungen an den 126 Zentren der beiden Eichlasten und an 126 absichtlich verschobenen Punkten ein. Ausserhalb des Gleichgewichts ist die Differenz zwischen linker und rechter Seite der letzten Formel genau die Summe der Zeitreste ab i bis 10 abzüglich s mal dem Gewichtsrest an i. Das Programm prüft diese Identität rational und vergleicht die frühen Gleichungen ebenfalls mit dem vollen Gradienten. Der maximale Gleichgewichtsrest der Zentren liegt unter 2 · 10⁻⁶⁷. Mit den Referenzradien gilt dort |d₁₀| ≥ 0,004792590398. Bei A30 und B26 umfassen alle 252 geprüften Momentenvektoren die jeweiligen Referenzzentren.

## 5. Trennung der Lasten und Fehlerprüfung

Für jeden Fall bleibt das Material bei allen Lasten gleich. Die Eichung bei W = 2042 wird vor der Auslese bei W = 2051 abgeschlossen. Bei W = 2054 wird separat neu geeicht. Beide Eichintervalle überlappen in jedem Fall für A30 und B26. Die Kontrolle verbessert das Hauptintervall nicht. Die Lasten sind verschiedene stationäre Stellungen und keine Zeitpunkte.

Bei W = 2051 verwendet das unveränderte Verfahren aus #544 das eingefrorene κ-Intervall und die 14 Zeitmarken an 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 22 mit 19 Nachkommastellen. Es löst die drei obigen Bilanzen diesmal nach w₁₀, w₉ und w₈ auf. Nur wenn das Intervall für w₉ − w₈ null ausschliesst, wird sein Vorzeichen gemeldet. Die Zielgewichte prüfen das Resultat anschliessend. Die Auslese benötigt insbesondere Zeitdaten an 8 bis 10. Sie ist keine Vorhersage vor 8.

**Rundung.** Alle Angaben d bedeuten Nachkommastellen in Modellgrössen. Der Fehlerradius ist ½ · 10⁻ᵈ. Die Referenzradien müssen vollständig in die Zelle passen. Nur beim groben Zusatztest B12 berühren acht Fälle eine halbe Kraftzelle. Für B12 erhalten deshalb alle Kraftanzeigen einheitlich 5 · 10⁻³² zusätzlichen Spielraum. Diese nachträgliche Reserve betrifft keine der beiden Hauptauswertungen. Die Rechnungen verwenden exakte Brüche, nach aussen gerundete Zwischengrenzen auf dem Raster 10⁻⁵² und ausgegebene κ-Grenzen auf dem Raster 10⁻³⁷.

**Beliebige Abweichungen.** Wenn zwei zulässige Zustände dieselbe fehlerbehaftete Anzeige erklären, liegen ihre wahren Kanalwerte höchstens zwei Fehlerradien auseinander. spielraum.py zentriert daher erst nach dem Hauptversuch die Intervalle auf den Referenzen und addiert jeweils den doppelten Fehler sowie den Referenzradius. Für Kraftwerte wird der Referenzradius mit 2K multipliziert. Der gleiche Test umfasst die 14 Zielzeiten. Bei A30 und B26 bleibt für jeden der 63 Referenzfälle das Vorzeichen aller so kompatiblen Zustände eindeutig. Dies ist eine Aussage über unterscheidbare Zustände. Ein konservatives Programm könnte für einzelne verschobene Anzeigen trotzdem offen melden. Ein offenes Intervall belegt umgekehrt noch keine echte Mehrdeutigkeit.

**Echte Mehrdeutigkeit bei 17 Stellen.** Bei W = 2042 liefern V25− und V25+ identische A17- und B17-Pakete. Dasselbe gilt für V26− und V26+. Die mit Referenzradien abgesicherten κ-Abstände übersteigen 2,1858 · 10⁻¹⁴ bzw. 2,6989 · 10⁻¹⁴. Jeder Punktschätzer aus genau diesen Anzeigen muss in mindestens einem Fall des jeweiligen Paars um mindestens die Hälfte des Abstands irren. Damit ist das Fehlerziel 5 · 10⁻¹⁶ auf diesen Paketen unmöglich. Das Argument gilt auch bei bekannter Ordnung, aber nicht pauschal für andere Sensoren, mehrere Lasten oder eine feinere Auflösung.
