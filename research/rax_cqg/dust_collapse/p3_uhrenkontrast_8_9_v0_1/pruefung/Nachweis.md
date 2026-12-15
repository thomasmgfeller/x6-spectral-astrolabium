# Was verraten die Uhren über Ereignis 8 und 9?

X6 · CST-DUST · 15. Dezember 2026 · Interne mathematische Modellprüfung

## 1 · Ergebnis und Bedeutung

Für beide markierten Ordnungen lässt sich aus den Uhrdaten eine dimensionslose Zahl bestimmen, die exakt dem relativen Gewichtsunterschied entspricht. Weder die Gewichte bei 8, 9 und 10 noch deren Summe noch die offenen Gleichungen F₈ und F₉ werden in den Uhrenleser eingesetzt. Das Verfahren verwendet die X6-Kopplungen und die dokumentierten Bedingungen der Bezugsuhren.

    C₈₉ = (w₈ − w₉)/(w₈ + w₉)
        = (ℓ₈₉ − ℓ₇₈)/(ℓ₈₉ + ℓ₇₈).

Die erste Zeile ist die Zielgrösse. Die zweite Zeile ist ihre geometrische Bedeutung auf dem isolierten Weg 7–8–9. Die Längen entstehen aus der Reaktion der Wirkung auf zwei kontrollierte Zeitänderungen. Ein dritter Ausdruck in Abschnitt 3 verwendet nur die Zeiten der fertigen Geschichte und die Modellstruktur. Dass alle drei Ausdrücke übereinstimmen, ist der zentrale Satz Modell.agreement.

| Referenz | N25 | N26 |
|---|---:|---:|
| C₈₉ aus den Uhrdaten | −0,09777940 | −0,11022787 |
| ℓ₇₈ / ℓ₈₉ = w₉ / w₈ | 1,216753 | 1,247767 |
| w₈ − w₉ in den archivierten Einheiten | −0,0007163693 | −0,0008183540 |

Bei 9 liegt das Gewicht also um rund 21,68 % beziehungsweise 24,78 % über dem Gewicht bei 8. Der Kontrast selbst ist auf die Summe normiert. Die absolute Differenz erfordert eine Einheit, etwa die bekannte Stellerkonstante K. Sie ist keine gemessene Massendifferenz.

**Reichweite.** Die Widerstandsmetrik gilt auf drei Ereignissen für zwei getrennt ausgelesene positive Kopplungen. Die Uhrenauswertung benötigt eine vollständige stationäre Geschichte. Eine physikalisch geeichte räumliche Länge, eine globale Lorentzmetrik und eine kausal ausführbare Messapparatur sind weiterhin offen. P3 bleibt auf HOLD.

## 2 · Wie ein Abstand aus der Wirkung entsteht

In den zwei Ordnungen haben 7, 8 und 9 jeweils 18, 19 und 20 strikte Vorgänger. Diese Anzahlen identifizieren die drei Ereignisse hier eindeutig. Die Paare 7→8 und 8→9 sind Links, zwischen 7 und 9 liegt genau ein Ereignis. Damit gilt c₇₈ = c₈₉ = 1 und c₇₉ = −9. Die Rückeinträge verschwinden. Reine Zählung der Links ergibt zweimal eins und sieht eine Änderung der Gewichte bei gleicher Ordnung grundsätzlich nicht.

Wir übernehmen die dimensionslose Wirkung aus der Randstudie. Für k strikt zwischen i und j lautet das Schichtgewicht cᵢⱼ zunächst 1, −9, 16, −8 und ab k = 4 null. Der Kandidat subtrahiert 10⁻¹¹ auf (15,16), (16,18), (17,18), (18,7), ferner 89/8 auf (22,7), und addiert 19969/256 auf (22,21). Das sind Eingaben. Insbesondere ist die Unterscheidung der sonst symmetrischen Stellen 17 und 20 bereits in der markierten Dynamik enthalten.

    I = −½ Σⱼ wⱼ [19 + Σᵢ cᵢⱼ (tⱼ−tᵢ)²]
    Jᵢ = ∂I/∂tᵢ = Σⱼ cᵢⱼ wⱼ (tⱼ−tᵢ) − wᵢ Σₖ cₖᵢ (tᵢ−tₖ).

### Vier Messwerte pro Link

Für i ≠ j verstelle jeweils nur die Zeiten tᵢ und tⱼ um ±h. Alle anderen Felder bleiben fest. Bilde aus der gemessenen Wirkung U = sI + E die gemischte Differenz

    Pᵢⱼ = U(+,+) − U(−,+) − U(+,−) + U(−,−)
         = 4 s h² (cᵢⱼ wⱼ + cⱼᵢ wᵢ).

Die Gleichung ist exakt, sofern der Zusatz E keine gemischte Antwort liefert. Dazu genügen die übernommenen Steller an 3, 7, 15, 17, 20, 22 und ein konstanter Geometrieterm. Bei gleichem positivem Verstärkungsfaktor s und gleicher Amplitude h kürzt sich der gemeinsame Faktor. Der aktive Leser bildet (P₇₈−P₈₉)/(P₇₈+P₈₉). Im Rechentest verwenden wir h = 1/1024, s = 13/7 und eine additive Konstante 11/3. Zwei weitere Amplituden prüfen die Referenzen. Bei einer Messunsicherheit ε pro Einzelwert liegt der Fehler jeder gemischten Differenz höchstens bei 4ε. Der Kontrastfehler beträgt höchstens 8ε geteilt durch die positive gemessene Summe. Zu kleine Ausschläge verschärfen dieses Problem.

### Herleitung der Wegmetrik

Verwende die beiden positiven Mischantworten in gemeinsamer Normierung als Leitwerte g und k. Für die Linkdifferenzen x,y und den gesamten Abfall V = x+y gilt

    E_Weg = g x² + k y²
          = [gk/(g+k)] V² + (gx−ky)²/(g+k).

Die minimale Probeenergie bei gegebenem V hat also den Koeffizienten gk/(g+k). Dessen Kehrwert ist additiv. Die resultierende Widerstandslänge hat auf diesem Weg die Koordinaten 0, 1/g und 1/g+1/k. Der Abstand ist der Betrag der Koordinatendifferenz. Lean konstruiert für diesen Raum eine Instanz von MetricSpace. Die normierte Position von 8 ist k/(g+k) = (1−C₈₉)/2. Die Wahl der positiven Zweilinkform ist eine Projektionsentscheidung. Ihr geometrischer Sinn folgt aus der Minimierung. Ihre Gleichsetzung mit einem Raumzeitintervall wäre eine weitere Hypothese.

Eine wichtige Gegenprobe besteht darin, auch die direkte Kopplung 7→9 aufzunehmen. Sie addiert −9kV². Das Minimum wird für V ≠ 0 strikt negativ, denn gk/(g+k) < k. Für x = 1, y = −1 ist die Form positiv. Bereits diese Dreierform ist indefinit. Deshalb übertragen wir die Metrik des isolierten Wegs nicht auf den gesamten X6-Operator.

## 3 · Rekonstruktion aus Zeiten ohne Eingabe eines Gewichts

Der aktive Versuch ist eine Kontrolle mit simulierten Wirkungswerten. Für eine unabhängige Auslese derselben Modellgrösse nutzen wir, dass die Zeitreaktionen bei gegebenen Zeiten linear in den unbekannten Gewichten sind. Die dabei benötigten Werte sind Zeitabstände, keine Einbettungskoordinaten.

    Hᵢⱼ(t) = cᵢⱼ(tⱼ−tᵢ) − δᵢⱼ Σₖ cₖᵢ(tᵢ−tₖ)
    J = H(t) w.

Setze T = N−1. Die Liste L besteht aus 16,18,19,21,23 bei N25 und enthält bei N26 zusätzlich 24. Die Zeilenliste ist L gefolgt von 7,15,17,20,22. Die Spaltenliste ist L gefolgt von 8,9,10,7,T. Auf Z = (15,17,20,22) sind die Gewichte null. Alle Beiträge aus weggelassenen Spalten verschwinden daher in diesen Zeilen. Das wird für beide Vorgängermasken kontrolliert. Der resultierende Block A hat Grösse 10 × 10 oder 11 × 11. Sein unbekannter Gewichtsvektor sei u.

Die Referenz präpariert für i in L die Reaktion Jᵢ = 0. Bei 7 gilt J₇ = K [t₇−t₀−7(t₁−t₀)]. Bei Z verwenden wir das Stellergesetz aus der Vorgängerstudie mit derselben positiven Konstante K, gemeinsamem Bezug, gleichen Sollzeiten bei 17 und 20, J₁₅ = J₂₂ = 0 und J₁₇+J₂₀ = 0. Aus der Differenz folgt J₂₀−J₁₇ = K(t₂₀−t₁₇). Somit

    A(t) u = K b(t)
    b|L = 0,     b₇ = t₇−t₀−7(t₁−t₀)
    b₁₅ = b₂₂ = 0
    b₁₇ = (t₁₇−t₂₀)/2,     b₂₀ = −b₁₇.

Ersetze in A die Spalte für Ereignis j durch b und bezeichne die Determinante mit Dⱼ. Das ist ein orientiertes Volumen im Raum der Gleichungen. Nach der Cramerschen Regel gilt K Dⱼ = det(A) wⱼ. Damit ergibt sich die Messgrösse allein aus den beobachteten Zeiten und bekannten Kopplungen.

    C_Uhr(t) = (D₈−D₉)/(D₈+D₉) = C₈₉.

Vorausgesetzt sind det(A) ≠ 0 und positive Gewichte bei 8 und 9. Eine gemeinsame Änderung der Uhren t ↦ αt+β mit α > 0 multipliziert A und b mit α. Alle Spaltenvolumina erhalten denselben Faktor. Jede invertierbare gemeinsame Zeilenumformung kürzt sich ebenfalls heraus. Bei einer Umbenennung der Ereignisse müssen Ordnung, Kopplungen, Markierungen und Rollen gemeinsam mitgeführt werden. Der Leser ist intrinsisch in diesem markierten Modell. Die reine unmarkierte Ordnung allein reicht nicht.

Gegenüber der einzelnen Zeitgleichung bei 7 ist die Mehr-Uhren-Rekonstruktion stärker. Eine einzelne Gleichung benötigt zusätzlich die Summe w₈+w₉ sowie w₇, w₁₀ und die Stellerkalibrierung. Das Modul Siebte beweist die entsprechenden Mehrdeutigkeiten. Im quadratischen Block sind selbst w₇, w₁₀ und w_T Unbekannte. Der Leser benötigt weder K noch die Beträge der beiden Impulse. Die Form des Stellergesetzes bleibt eine Voraussetzung.

## 4 · Was die Uhrenauflösung entscheidet

Die zwei Referenzlösungen kommen aus Reihe H bei k = 32, W = 2048, K = 2²¹ und p = (0,−10⁻¹⁴,+10⁻¹⁴,0). Bei beiden Ordnungen ist t₂₀−t₁₇ = 9,5367431640625·10⁻²¹. Damit ist der vollständige Ausleseweg sehr empfindlich. Eine reine Rechenpräzision ist noch keine erreichbare experimentelle Auflösung.

| Uhrdaten der Referenzen | N25 | N26 |
|---|---:|---:|
| Ungerundete Mittelpunkte | −0,09777940 | −0,11022787 |
| 22 Nachkommastellen | −0,09778420 | −0,11023296 |
| 21 Nachkommastellen | −0,09781315 | −0,11026369 |
| 20 Nachkommastellen | kein positives Paar | kein positives Paar |
| Mit Referenzverhältnis und 8 Nachkommastellen | −0,09769635 | −0,11171489 |

Beim Runden der beiden Bezugszeiten auf 20 Nachkommastellen fallen sie zusammen. Der lineare Leser liefert dann unzulässige Vorzeichen. Die Ausgabe wird gesperrt. Die Aussage bezieht sich auf dieses Raster und diese Referenzen. Eine universelle Grenze der Messbarkeit folgt daraus nicht.

### Stabilere Variante mit einer Eichgrösse

Die zweite Variante verwendet das im Modell vorgegebene Verhältnis ρ = w₇/w_T ≈ 4122,800128. Lasse die Zeile 7 weg und fasse die Zeilen 17 und 20 zu ihrem Mittel zusammen. Die verbleibenden Reaktionen sind null. Bezeichne die Spalten 7 und T mit p und q, den restlichen Block mit M. Für die übrigen unbekannten Gewichte v folgt

    M v = w_T (−q−ρp).

Der gemeinsame Faktor w_T kürzt sich aus dem Kontrast heraus. Diese Variante ersetzt die schwierige Zeitdifferenz durch eine unabhängige Modellvorgabe. Bei festem exaktem ρ und Fehlern jeder Eingangszeit bis 10⁻⁸ ist der absolute Kontrastfehler an beiden Referenzmittelpunkten kleiner als 0,0092.

Die Eichung muss selbst geprüft werden. Bei festgehaltenen Zeiten bringt bereits eine Erhöhung von ρ um rund 0,493 % bei N25 beziehungsweise 0,608 % bei N26 den gelesenen Kontrast auf null. Diese Probe ändert nur den eingegebenen Eichwert. Bei einer realen Messung müssten Zeit- und Eichfehler gemeinsam berücksichtigt werden. Der Wert von ρ stammt aus dem Modell. Eine unabhängige physikalische Eichung ist offen.

## 5 · Tauschversuch mit neuen Lösungen

Die entscheidende Gegenprobe ist ein echter Vorzeichenwechsel. Ein Leser, der immer das schwerere Ereignis bei 9 vermutet, würde die beiden Referenzen treffen. Daher berechnen wir zusätzlich Gleichstand und entgegengesetzte Gewichtsordnungen auf beiden kausalen Mengen.

Das Raster wurde nach explorativen Rechnungen ausgewählt. Für jede Ordnung gelten t₉ ∈ {9, 37/4, 19/2}, m ∈ {36,37,38} und s ∈ {−2,0,2}. Die Eingaben sind w₈ = (m+s)/10000 und w₉ = (m−s)/10000. Bei festem m ist die Summe konstant und der Sollkontrast s/m. Es entstehen 54 gekoppelte Aufgaben. Die Sollwerte werden für die Erzeugung der Lösungen verwendet. Die Uhrenfunktion erhält nur die Zeitliste und die Kopplungen. In der kalibrierten Variante kommt ρ hinzu. Die Kontrollfunktion erhält nur acht Wirkungswerte. Diese Prüfung trennt die Eingaben im Code, sie ist keine externe Blindstudie.

Die Anfangszeiten, die Steller, p, die vier Zeiten auf Z und die übrigen festen Gewichte bleiben wie in den beiden Referenzen. Wir lösen die inneren Gewichtsgleichungen und alle inneren Zeitgleichungen einschliesslich der vier vorgegebenen Reaktionen auf Z. Dabei sind t₈, t₁₀, t_T und w₁₀ mitbestimmt. Die ersten drei Zeitreaktionen dürfen variieren. Die Randgleichungen bei 8,9,10,T bleiben wie in der Vorstudie offen. Die Bezeichnung stationär bezieht sich ausschliesslich auf die geforderten Gleichungen.

| Gefundene Lösungen | Anzahl |
|---|---:|
| w₈ kleiner als w₉ | 18 |
| w₈ gleich w₉ | 16 |
| w₈ grösser als w₉ | 13 |
| Wegen negativer Gewichte bei 12 oder 13 verworfen | 7 |

Alle 47 zulässigen Lösungen bestehen beide Uhrenprüfungen und die Kontrolle über die Wirkung. Für die sieben übrigen Fälle belegt die Einschliessung jeweils eine unzulässige lokale Lösung. Die Existenz einer anderen Lösung ausserhalb dieses Würfels bleibt offen. Die 47 Fälle sind ein deterministischer Modelltest. Sie erlauben keine statistische Aussage über eine Grundgesamtheit.

### Ein vollständiger Vorzeichenwechsel

Bei m = 37 und t₉ = 9,25 sind alle sechs Fälle zulässig. Die letzten zwei Spalten verwenden den stabileren Leser bei acht Nachkommastellen. Die exakte Uhrformel und die Wirkungsprobe ergeben jeweils den Sollwert.

| w₈ | w₉ | Sollkontrast | N25 gerundet | N26 gerundet |
|---|---|---:|---:|---:|
| 0,0035 | 0,0039 | −2/37 | −0,053976 | −0,055396 |
| 0,0037 | 0,0037 | 0 | +0,000072 | −0,001257 |
| 0,0039 | 0,0035 | +2/37 | +0,054121 | +0,052886 |

Auf dem gewählten Raster liegen alle von null verschiedenen Sollbeträge bei mindestens 1/19. Für die Zuordnung genügt deshalb das mittlere Band |C| ≤ 1/40, solange der Fehler kleiner als 1/50 ist. Das Band kennzeichnet allein hier Gleichstand. Bei unbekannten kontinuierlichen Gewichten würde es bloss einen nicht aufgelösten Unterschied anzeigen.

| Unabhängige Fehler je Zeitwert um den berechneten Mittelpunkt | Maximale sichere Fehlerschranke für C |
|---|---:|
| Nur Zeiten und Modellstruktur, bis 10⁻²¹ | 0,016933 |
| Mit exaktem ρ, bis 10⁻⁸ | 0,009339 |

Beide Schranken bleiben unter 0,02. Die maximale tatsächlich gefundene Abweichung beim Runden des kalibrierten Lesers auf acht Nachkommastellen der Zeiten beträgt 0,001436. Das Verhältnis der blossen Uhrabstände (t₉−t₈)/(t₉−t₇) variiert dagegen bereits bei Gleichstand von rund 0,441 bis 0,588. Eine Halbierung der Laufzeit wäre daher kein verlässliches Gleichstandskriterium.

## 6 · Was eine physikalische Messung noch verlangt

### Räumliche und kausale Verfügbarkeit

Der reine Uhrenleser benötigt unter anderem die Zeiten bei 10 und T. Dies sind verschiedene Endereignisse ohne gemeinsames späteres Ereignis in den untersuchten Ordnungen. Die Auslese ist daher eine nachträgliche Rekonstruktion der gesamten Geschichte. Der Vierpunktversuch setzt kontrollierte Vergleiche bei eingefrorenen übrigen Feldern und Zugriff auf Wirkungswerte voraus. Die gemischte zweite Ableitung ist symmetrisch. Eine zeitgerichtete Signalübertragung folgt daraus nicht.

Ein zusätzlicher Ausschluss macht diese Einschränkung konkret. Ändert man nur die Ereignisse 8,9,10 und lässt alle anderen Felder sowie die früheren Zeitreaktionen unverändert, dann können selbst frei bewegliche Ausgangszeiten den Gewichtstausch nicht realisieren. Setze uⱼ = Δ(wⱼ tⱼ), vⱼ = Δwⱼ. Der Beitrag an einem früheren Punkt i ändert sich um cᵢⱼ(uⱼ−tᵢvⱼ). Die sechs früheren Zeilen haben auf 8,9,10 jeweils folgende Koeffizienten.

| Zeilenpaar | 8 | 9 | 10 |
|---|---:|---:|---:|
| 11 und 16 | −8 | 0 | 0 |
| 12 und 13 | 16 | −8 | 0 |
| 14 und 19 | −9 | 16 | −8 |

Die zwei Zeiten innerhalb jedes Paares sind verschieden. Das erste Paar erzwingt u₈ = v₈ = 0, das zweite anschliessend u₉ = v₉ = 0 und das dritte u₁₀ = v₁₀ = 0. Bei positiven Gewichten bleiben damit auch die drei Zeiten unverändert. Dieser Satz ist endlich und benötigt keine Linearisierung. Die neu berechneten Tauschfälle sind verschiedene stationäre Lösungen und erlauben Änderungen früherer Felder.

### Unterscheiden ist noch kein Randgesetz

Sei πⱼ = −Fⱼ/2 die offene Gewichtsreaktion der ursprünglichen Wirkung. Ein nur vom normierten Unterschied abhängiger Zusatz kann eine gemeinsame Skalierung beider Gewichte nicht sehen. Bei allen 47 zulässigen Rasterlösungen liegt w₈π₈+w₉π₉ unter −0,43. Das schliesst bei zwei unabhängigen Gewichtsvariationen die vollständige Kompensation durch eine Funktion des normierten Gewichtskontrasts aus.

Auch auf der Tauschgeraden allein reicht ein universeller Zusatz in den beiden Gewichten nicht. Bei w₈ = w₉ = 0,0037 gilt für die benötigte Steigung der ursprünglichen Wirkung bei sonst festen Variablen

| t₉ | N25 · π₈−π₉ | N26 · π₈−π₉ |
|---|---:|---:|
| 9,25 | 484,414510 | 484,203462 |
| 9,50 | 525,370406 | 525,159863 |

Ein und dieselbe Funktion von w₈ und w₉ hat am selben Gewichtspaar nur eine Tauschableitung. Sie kann diese verschiedenen Werte nicht beide aufheben. Das ist eine Aussage über die partielle Variation, keine Ableitung längs des numerischen Lösungsrasters. Kopplungen an weitere Felder sind davon nicht erfasst. Insbesondere gilt die Identität zwischen Zeitleser und Gewichtskontrast auf dem untersuchten Lösungsraum. Sie berechtigt nicht dazu, ihre Ableitungen bei frei veränderten Feldern gleichzusetzen.

**Nächster physikalischer Test.** Eine zusätzliche, kausal erreichbare Auslese müsste bei identischem Gewichtspaar die Zustände mit t₉ = 9,25 und 9,50 unterscheiden und die Differenz der Gegenreaktionen vorhersagen. Das Messgesetz sollte vor dem Vergleich ohne F₈ und F₉ festgelegt werden. Eine gemeinsame spätere Auslesestelle und ein konkretes Übertragungsgesetz fehlen noch.

## 7 · Nachrechnung und Beweisumfang

Lean 4.24.0 mit Mathlib prüft 109 neue Sätze in elf Modulen. Modell verbindet die endliche Zeitvariation aus der Vorstudie mit der Matrix, der Wirkungsprobe und der Wegmetrik. Ordnung prüft beide Vorgängermasken, geschlossene Zeilen, Linkkoeffizienten und Endereignisse. Volumen und Eichung prüfen die lineare Inversion, Basiswechsel und Eichfehler. Puls und Laenge prüfen die isolierte Messung und ihre Grenzen. Siebte, Starre, Grenze und Bereich prüfen die Gegenproben und die Klassifikation. Zertifikat prüft zusätzlich die beiden konkreten, auf 22 Nachkommastellen gerundeten Systeme. Die Verwendung von Mathlib ist keine Formalisierung einer Raumzeit oder einer experimentellen Apparatur.

### Wie die numerischen Aussagen abgesichert sind

Für die Uhrenblöcke werden die Gleichungen mit rationaler Elimination gelöst. Eine invertierbare Zeilenumformung ersetzt Zeile 20 durch 10¹¹ mal die Differenz zu Zeile 17. Bei den Referenzmittelpunkten betragen die Determinanten danach etwa −9,879·10⁹ und −1,918·10¹¹. Das Vorzeichen des Kontrasts hängt nicht von der Zeilenorientierung ab. Die Grössenordnung dieser Determinante ist kein Konditionsmass.

Für die auf 22 Stellen gerundeten Systeme multipliziert zeugen.py A und b mit einem gemeinsamen ganzzahligen Nenner. Zwei ganzzahlige Zeilen u und v erfüllen uA = d e₈ᵀ und vA = d e₉ᵀ mit d > 0. Lean wertet beide Identitäten und die Ungleichungen für ub und vb im Kernel aus. Für jede reelle Lösung von Az = b folgt bei N25 ein Kontrast strikt zwischen −0,097785 und −0,097784, bei N26 zwischen −0,110233 und −0,110232. Die Zeilenbezeichnungen meinen hier die zugeordneten Spalten. Python erzeugt die Matrizen aus den Uhrdaten erneut und prüft die Übereinstimmung. Die Existenz und Regularität der Systeme werden zusätzlich rational geprüft.

Für Zeitänderungen |δtᵢ| ≤ r gilt mit Aᵢ, bᵢ als linearen Zeitkoeffizienten, x = A⁻¹b, Näherungsinverser R und Maximumsnorm

    q = ‖1−RA‖∞ + r ‖Σᵢ |RAᵢ|‖∞ < 1
    yᵢ = R(bᵢ−Aᵢx)
    ‖δx‖∞ ≤ X = r ‖Σᵢ |yᵢ|‖∞ /(1−q).

Die Beträge in den Summen sind komponentenweise. Der Rest in δx gegenüber Σ yᵢδtᵢ ist höchstens qX je Komponente. Mit S = x₈+x₉ ist der neue Nenner mindestens S−rΣ|yᵢ₈+yᵢ₉|−2qX. Die Fehlerrechnung erhält die gemeinsame Abhängigkeit beider Ausgänge von jeder Uhr. Sie begrenzt den Zähler der Kontraständerung durch 2rΣ|x₉yᵢ₈−x₈yᵢ₉|+2SqX und dividiert durch S mal die untere Grenze des neuen Nenners. Die Positivität beider Komponenten wird gesondert geprüft.

### Existenz der 54 lokalen Lösungen

Die 30 beziehungsweise 32 Gleichungen entsprechen den inneren Gleichungen der Randstudie. Statt der vier vorgegebenen Zeiten auf Z sind t₈, t₁₀, t_T und w₁₀ variabel. Die Eingaben w₈, w₉ und t₉ stammen aus dem Raster. Für jeden Mittelpunkt x₀ speichert Stationaer.json die variablen Koordinaten und die Einschlüsse. Sei g das Residuum, A seine Jacobi-Matrix und R eine gerundete Näherungsinverse. Aus der Paarwirkung folgt für jede beteiligte Zeile eine Lipschitz-Schranke L durch Summation von 4|cᵢⱼ| je beteiligter Kante. Für r = 10⁻⁴⁰ wird mit rationaler Rechnung geprüft

    q = ‖1−RA(x₀)‖∞ + ‖R‖∞ Lr < 10⁻¹⁸
    ‖R g(x₀)‖∞ + qr < r.

Damit ist die vorkonditionierte Abbildung im jeweiligen Würfel kontrahierend und bildet ihn in sich ab. Alle Zeitordnungen und Gewichtsgrenzen werden mit Sicherheitsabstand geprüft. Dezimalarithmetik erzeugt lediglich Vorschläge für die Inversen. Die Beweise der Fehler- und Kontraktionsschranken sowie die vier JSON-Tabellen werden in Python mit ganzen Zahlen und Brüchen nachgerechnet. Eine unabhängige externe Replikation steht aus.

## 8 · Quellen und Prüfprotokoll

- [Referenzlösungen und Stellergesetz aus X6 Autonomie 5, PR 527](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/527)
- [Vorstudie zur Emergenz der Metrik, PR 532](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/532)
- [Randwirkung und vollständige Eingabekette, PR 533](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533)
- [Unveränderter Stand der Randstudie auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c8943685dad788fd0fec4638db50f8ff3007303e/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1)
