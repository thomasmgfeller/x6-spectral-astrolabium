# X6 · Zwei Messimpulse und die Reichweite der Modelluhr

## 1 · Welche Frage geprüft wurde

In #562 scheiterte Fall Z bei X₇ am Zeitvergleich. Bei X₈ hätte der vorgeschriebene Winkelimpuls beide Zeigerpaare in allen 15 Fällen umgekehrt. Hier prüfen wir, ob schwächere Abgriffe bei derselben Auflösung beide Grenzen verschieben. Als Erfolg zählt ein vollständiger, vorwärts ablesbarer Verlauf, dessen Fehlerhülle bei jeder Prüfung von Ereignis 10 bis zum genannten Ort in [−2 %, +2 %] liegt. Ein Abbruch, eine offene Lesegarantie und eine nachgewiesene Überschreitung werden getrennt geführt.

Die Ausführung hat keine äussere Endkraft und keine Zusatzträgheit. Die lokale Kontaktenergie, die bewegten Massen und die Messwärme bleiben erhalten. Der Energieanfangswert ist 64. Die Geschwindigkeitsprobe bei 8 hat β = 1/16. Die Auflösung sämtlicher Anzeigen bleibt 10⁻¹¹. Die alte Winkelkopplung ist K₀ = 1/32, die alte Radkopplung η₀ = 1/8192. Ein Viertel der Winkelkopplung bedeutet K = 1/128. Der einzelne Impuls hängt zusätzlich vom aktuellen Winkel ab.

Mit dᵢ als Feldabstand, Tᵢ als Dauer der drei aktiven Hübe und H als Materialsteifigkeit gilt wie in #562

    R = π/√(8H)          Sᵢ = Tᵢ + R
    ρ₉ = d₉/S₉           εᵢ = ρ₉ Sᵢ/dᵢ − 1.

Das erste Winkelpaar eicht den Gang bei 9, ab 10 wird das zweite Paar verwendet. Die beiden Paare werden bei jedem Abgriff mechanisch belastet. Die Schätzung wird erst nach dem betreffenden mechanischen Kontakt gebildet. Dessen Feldzeit wird dem Leser erst zum Vergleich vorgelegt. Ein positiver Fehler bedeutet eine zu lange geschätzte Spanne. Das 2-%-Band ist ein internes Prüfkriterium. Eine physikalisch unabhängige Eigenzeituhr oder eine Freigabe von P3 folgt daraus nicht.

Die Hauptrechnung übernimmt dieselbe Eichregel je Verlauf. Weil schon die Messung an 9 die mechanische Spanne verändern kann, gibt es zusätzlich einen strengeren Vergleich. Hier wird der Zahlenwert des alten Gangs für dasselbe Feld und dieselbe Lastfolge aus der ursprünglichen Gerätekonfiguration übernommen. Auch diese Rechnung schliesst die Ableseunsicherheit ein. In beiden Varianten bleibt der Gang ab 9 fest.

## 2 · Fälle und Reihenfolge der Versuche

Die 15 Ausgangsfälle aus #562 sind P und Z, W2047 und W2049, N25 und N26 sowie neun Kombinationen bei W = 2050. P und Z verwenden W = 2048, κ = 106 und H = 424 bei U₇ = −17/500 beziehungsweise 0. W2047 und W2049 haben κ = 104 beziehungsweise 108, H = 4κ und U₇ = −1/32. N25 und N26 verwenden die frühen Projektionen früherer stationärer Rechnungen. Die übrigen neun kreuzen κ aus {96, 106, 116} mit H/κ aus {15/4, 4, 17/4} bei U₇ = −1/32.

Plan.json hält die Hauptreihe fest. Zehn Winkelkopplungen werden bei unveränderter Radkopplung an allen 15 Fällen untersucht. Die Nenner von K sind 32, 64, 128, 256, 1024, 16384, 262144, 4194304, 67108864 und 1073741824. Vier davon werden mit den Radnennern 16384 und 32768 gekreuzt. Das ergibt 18 Einstellungen und 270 Folgen bis höchstens X₁₂. Die Möglichkeit eines geringeren Zeitfehlers bei halber Radkopplung war aus einer Vorprüfung in Z bekannt.

Nach dem ersten Versuch wurde in Anschluss.json die Verlängerung für K = 1/64 und 1/128 bei η = 1/16384 bis X₁₇ festgehalten. Diese Verlängerungen gehören zu den bereits gezählten Folgen. Die Kombination K = 1/128 und η = 1/16384 wurde wegen der dort erzielten Reichweite für den Übertragungstest ausgewählt. Eine Aussage über ein globales Optimum ist damit nicht verbunden.

Uebertragung.json legt vor Berechnung der zwölf zusätzlichen Fälle W = 2046, κ aus {100, 112}, H/κ aus {31/8, 33/8} und U₇ aus {−1/40, 0, 1/100} fest. Die Kopplungen bleiben gleich. W und der positive Materialwert erweitern den bisherigen lokalen Bereich. Das vorab gesetzte Übertragungsziel X₁₄ erfüllen sechs der zwölf neuen Fälle. X₁₂ ist die nachträglich festgestellte gemeinsame Reichweite. Alle Präparationen sind gezielte Modellfälle. Die internen SHA-256-Siegel sind keine unabhängig beglaubigten Zeitstempel.

## 3 · Fortsetzung des Felds und Mechanik

Wie in #562 hat X₁ den einzigen direkten Vorgänger 10. Jedes weitere Xᵢ folgt direkt auf Xᵢ₋₁. Diese Kette ist vorgegeben. Je Kontakt liegt die Last unabhängig in [−10⁻⁶, +10⁻⁶]. Für die ersten drei Schritte wird der kubische Löser der Vorstudie verwendet. Ab X₁ wird die skalare Momentengleichung aus #555 mit positiver, eindeutiger Wurzel gelöst. Vorzeichen, Ableitung und Gewicht werden in jeder Zelle geprüft. Die Feld- und Materialgleichungen werden anschliessend am ursprünglichen Zeitursprung kontrolliert.

Alle Feldmomente enthalten nur Differenzen. Um wiederholte Unsicherheit desselben Zeitursprungs zu vermeiden, werden die letzten drei Abstände a, b und c in zeitlicher Reihenfolge direkt mitgeführt. Vier wirksame Zeitkoordinaten relativ zum jüngsten Vorgänger sind

    (−a−b−c, −b−c, −c, 0).

Jede lokale Koordinate wird auf Überlappung mit der entsprechenden absoluten Differenz geprüft. Der neue Materialwert wird zusätzlich mit U_alt + μ/H geschnitten. Dadurch werden die Hüllen enger als bei der wiederholten Differenz zweier langer absoluter Zeiten. Gegenüber #562 werden Zeitspannen, Fehlerintervalle und Sperre an X₈ für die 15 Referenzen auf Übereinstimmung geprüft.

Der Gerätekern übernimmt Impulse und Federenergien. Die Abgriffe beeinflussen die folgenden Kontakte über den Zustand des Geräts. Die Feldregel erhält keine Messwerte zurück. Bei jedem Hub werden Wärme, Zeigerenergie, Spannung, Impulsbank und Rad gegen die Anfangsenergie 64 bilanziert. Die ausgelesene Dauer ist unabhängig vom internen Index der Ereignisse. Der erste Messfehler wird an 10 ausgewertet.

## 4 · Zwei getrennte Wirkungen des Messens

Ist Y der relative Winkel und Ω⁻ die Differenzgeschwindigkeit vor der Ablesung, erhält der Zeiger den Impuls J = KY. Der Abgriff verschiebt die Geschwindigkeiten der beiden Massen gegensinnig. Der Vorwärtsbetrieb erfordert

    Ω⁺ = Ω⁻ − 2J > 0.

Bei Verletzung wird der Stoss nur probeweise berechnet. Ein kleineres K verschiebt die Sperre. Bei η = η₀/2 sperren alle 15 Ausgangsfälle mit K₀ bei X₈ und mit K₀/2 bei X₁₃. Mit K₀/4 sperrt bis einschliesslich X₁₇ kein Fall. Diese letzte Aussage gilt auch für die zwölf weiteren Fälle.

Für die sieben Radabgriffe je Folgekontakt gilt mit Antriebsgeschwindigkeit q vor dem jeweiligen Abgriff

    q⁺ = q/(1+η)          x = η q⁺
    q²/2 = (q⁺)²/2 + qx/2 + x²/(2η).

Der mittlere Term rechts ist die Stosswärme, der letzte die Energie der Radanzeige. Je kleiner η, desto weniger Energie verliert das Rad und desto schwächer ist sein Messsignal. Die ersten sechs Abgriffe verändern die jeweils nachfolgende aktive Halbstrecke. Der siebte beeinflusst die weitere Folge. Bei I = 0 ist der Rücklauf des gerade abgeschlossenen Kontakts unabhängig von der Radgeschwindigkeit.

Im isolierten Eingriff in Fall Z wird bis X₆ die ursprüngliche Uhr vollständig übernommen. Nur bei X₇ wechselt η auf η₀/2. Der Gang, die Winkelkopplung und der gesamte ankommende Zustand sind identisch. Das Fehlerintervall der Anzeige sinkt von [2,0072 %, 2,0095 %] auf [1,9890 %, 1,9913 %]. Alle sieben Radimpulse bleiben vorhanden. Bei dieser Gegenprobe wird der neue Wert von η für das letzte Fenster als bekannt vorausgesetzt.

## 5 · Welche Messfehler eingeschlossen sind

Die Geräteanzeigen werden auf den nächsten ganzzahligen Schritt δ = 10⁻¹¹ gerundet. Der Leser setzt um jede angezeigte Zahl ein Intervall von ±δ. Ein beliebiger Punkt dieses Intervalls ist somit höchstens h = 3δ/2 vom wahren Wert entfernt. Ein Signal muss als ganze Zahl grösser als eins angezeigt werden. Der Nachweis umfasst Rundung und das Leserintervall. Zusätzliche Störungen vor der Rundung, Drift der Komponenten oder unbekannte Kopplungen wären eigene Versuche.

Die Geschwindigkeitsprobe P am Ende von 8 ergibt Ω₈ = 2P/β. Bei einem Folgekontakt i sei k die Zahl der früheren Abgriffe seit einschliesslich 9, ohne den jetzigen Kontakt. Mit konstanter Winkelkopplung folgt je Paar

    Ωᵢ⁻ = 2P/β − 2Σⱼ Jⱼ
    Jᵢ − Jᵢ₋₁ = K Ωᵢ⁻ Sᵢ
    |Fehler der Geschwindigkeit| ≤ (32+2k)h
    |Fehler der Impulsdifferenz| ≤ 2h.

Beide Seiten werden mit diesen Fehlern aufgeweitet und für jeden zulässigen Schritt wird die positive Division durchgeführt. Die beiden Winkelintervalle enthalten die wahre Dauer und überlappen deshalb. Die Eichspanne und die späteren Feldabstände erhalten je ±2h. Für alle kontinuierlichen Lasten werden die Hüllen der vollständigen Leserintervalle berechnet. Für die Nulllast werden unabhängig davon die einzelnen Anzeigen erzeugt und erneut ausgelesen. Die Schätzung erhält keine spätere Feldzeit.

Die Radkontrolle rekonstruiert die aktive Dauer aus sieben Impulsen xⱼ. Setze qⱼ = xⱼ/η. Für jedes der drei aufeinanderfolgenden Paare von Halbstrecken mit j = 0, 2, 4 gelten

    a = qⱼ       b = (1+η)qⱼ₊₁
    c = qⱼ₊₁     d = (1+η)qⱼ₊₂
    ω² = 2[(b²−a²) − (d²−c²)].

Der zweite Unterschied ergibt im Modell nacheinander 2C, zweimal die kinetische Energie der Kontaktimpulse und 15C/8. Für die Zertifizierung darf jede der vier Geschwindigkeiten um höchstens e = (1+η)h/η abweichen. Aus der Energiegrenze q ≤ √128 folgt für den Fehler von ω² die sichere Schranke 16√128 e + 8e². Die exakte Krümmung dient nur im Intervallbeweis als Bezug. Der Anzeigenleser benutzt dafür ausschliesslich die sieben Radwerte.

Der Leser verlangt eine positive untere Krümmungsgrenze und eine aktive Dauer unter der gesamten Dauer. Ein fehlender Nachweis wird als offen geführt. Bei η₀/4 werden tatsächlich 57 der 60 Nulllastfolgen vom bisherigen Leser wegen fehlender positiver Krümmungsgrenze abgelehnt. Für keine der 60 Folgen ist die bestehende Garantie über den gesamten Lastbereich bis X₁ gegeben. Diese Aussage betrifft den verwendeten Leser.

## 6 · Weshalb ein schwächerer Winkelimpuls allein nicht genügt

Solange J ≥ 0 und Ω⁺ > 0 bleiben, erhält das Rad beim Winkelabgriff JΩ⁺. Die Differenzenergie eines Paares mit Einheitsmassen ist Ω²/4. Für jeden Abgriff gilt

    0 ≤ JΩ⁺ = [(Ω⁻)² − (Ω⁺)²]/4 − J².

Die Winkelpaare erhalten nach 8 keine neuen Differenzimpulse. Deshalb ist die Summe der positiven Rückgaben durch ihre anfängliche Differenzenergie begrenzt. Die zusätzliche Geschwindigkeitsprobe bei 8 verringert die verfügbare Energie weiter. Für die in schranken.py geprüften Zustände liegt die Summe der anfänglichen Differenzenergien unter 0,00030. Von jedem zusätzlichen Energieanteil bleibt nach einem Radabgriff höchstens der Faktor (1+η)⁻² übrig.

Damit lassen sich aktive Zeiten unabhängig von der konkreten Stärke zulässiger Winkelabgriffe einschliessen. Die Radverluste werden für jeden Abgriff fortgeschrieben. Für jede Halbstrecke wird zusätzlich die volle noch mögliche Winkelrückgabe zwischen null und der anfänglichen Differenzenergie eingeschlossen. Die neu berechnete untere Zeitfehlergrenze in Z bei X₇ liegt mit den alten Radabgriffen über 2,0082 %. Auch ein beliebig kleiner Winkelabgriff kann diese Grenze bei fortgesetzt zulässigem Betrieb nicht beseitigen.

Für eine konstante Zusatzträgheit I ≥ 0 gilt Rᵢ(I) = √(π²/(8H)+2π²I/Cᵢ). Mit Cᵢ < C₉ folgt Rᵢ′/R₉′ ≥ √(C₉/Cᵢ). Integriert gilt dieselbe Ungleichung für die Zuwächse gegenüber I = 0. Durch Zerlegung der Gesamtquote in ein gewichtetes Mittel aus Grundquote und Zuwachsquote folgt mit f = dᵢ/d₉ und R₀ = π/√(8H)

    1 + εᵢ ≥ min{ (Tᵢ⁻ + R₀)/[f(T₉⁺ + R₀)], √(C₉/Cᵢ)/f }.

Die Rechnung prüft die Voraussetzung über die Kontaktenergien und dass der zweite Wert grösser ist. Die Grenze gilt bei gleicher Radkopplung und Eichung am tatsächlich betriebenen Gerät. Bei halber Radkopplung liegt der direkte Zeitfehler in Z an X₁₅ daher über 2,0331 %. In den beiden zusätzlichen Fällen mit κ = 112 und U₇ = 1/100 liegt er schon bei X₁₃ über 2,0287 % beziehungsweise 2,0169 % für H/κ = 31/8 beziehungsweise 33/8. Die Aussagen gelten, sofern bis dahin eine Vorwärtsablesung möglich ist.

Als reine Ursachenprüfung kann man die Radverluste rechnerisch weglassen. In Z bei X₇ und I = 0 sinkt der direkte Fehler dadurch auf 1,4235 bis 1,4241 %. Der Unterschied zur alten Radkopplung beträgt 0,5841 bis 0,5852 Prozentpunkte, jeweils mit Eichung am betrachteten Gerät. Bei η = 0 fehlen die Radanzeigen. Dieser Vergleich zählt deshalb nicht als bestandene Messung.

## 7 · Was die Reichweite begrenzt

Bei K = 1/128 und η = 1/16384 bleiben alle 15 bisherigen Fälle bis X₁₄ innerhalb von 2 %. An X₁₅ scheitert Z sicher, die 14 übrigen bleiben bis zur geprüften Grenze X₁₇ im Band. Bei den zwölf neuen Fällen liegen alle bis X₁₂ im Band. An X₁₃ scheitern zwei Fälle mit κ = 112 und U₇ = 1/100. An X₁₄ liegen noch sechs der zwölf neuen Modellverläufe innerhalb des Bands. Aufgeteilt nach den drei neuen Startwerten bestehen an X₁₄ vier von vier bei −1/40, zwei von vier bei 0 und keiner bei 1/100.

Alle 27 Folgen lassen sich in dieser Konfiguration bis X₁₇ mechanisch ablesen. Die kleinste eingeschlossene Energiereserve des Antriebsrads liegt über 58. Die gemeinsame Reichweite bis X₁₂ wird durch den Zeitfehler begrenzt. Die Obergrenze an diesem Ort ist 1,9893 % einschliesslich der Anzeigeintervalle. Der Abstand zur Toleranz beträgt damit nur gut 0,0107 Prozentpunkte.

Die Gegenprobe mit dem eingefrorenen früheren Gang ergibt bis X₁₂ ebenfalls 27 von 27. An X₁₃ bleibt mindestens ein sicherer Fehlschlag. Für die bisherigen 15 Fälle bleibt X₁₄ auch in dieser Gegenprobe die gemeinsame Grenze. Zahlenwerte aus beiden Eichungen dürfen nicht nachträglich fallweise kombiniert werden.

## 8 · Rechenkontrollen und Grenzen der Aussage

Die Rechnung verwendet Ganzzahlintervalle mit gerichteter Rundung auf 10⁻⁷². Ausgabepaare werden auf 10⁻²⁴ nach aussen gerundet. Bei Nulllast prüft eine zweite Mechanikrechnung mit Simpson-Integration und Runge-Kutta vierter Ordnung auf 128 und 256 Schritten dieselben Impulslisten und Spannenergien. Neun mechanische Grössen je gültigem Kontakt weichen jeweils um weniger als 10⁻⁸ ab. Dieser Weg überprüft die Mechanik bei vorgegebenem Feld. Die Intervalle über das gesamte Lastgebiet stammen aus der ersten Rechnung.

Die gespeicherten Messfolgen werden in einem zweiten Prozess gelesen. Die Schätzungen werden vor dem Vergleich mit den Zielwerten gebildet. Eine vorgezogene Zielzeit, eine fremde Vorgeschichte, ein fehlender Radwert, eine verschwindende Winkeldifferenz, eine zweite Tempoprobe, eine fehlende Eichung und eine unzulässige Neueichung werden in sieben Gegenproben zurückgewiesen.

Die Abstände und Reaktionen sind Grössen dieses diskreten Modells. Die Instrumente, der lineare Kontakt, das Ablesegesetz, die ergänzte Ereigniskette und die Präparationen sind gesetzt. Die Resultate beweisen weder die Eindeutigkeit dieser Annahmen noch ihre Gültigkeit für beliebige Materialien oder für den physikalischen Staubkollaps.
