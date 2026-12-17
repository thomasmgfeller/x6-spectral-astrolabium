# Aktive Eichung über die gemischte Kraftantwort

**Ergebnis.** In beiden Ordnungen lässt sich das Gewicht an 4 durch vier Messwerte einer zusätzlichen Modellsonde bestimmen. Aus dem ursprünglichen stationären Beobachtungsvertrag folgt die Verfügbarkeit einer solchen Sonde nicht. Die Messungen und die Geräteeigenschaften sind synthetisch.

## Welche Eingriffe die Sonde benötigt

Ausgangspunkt ist dieselbe Gleichgewichtslösung bei W = 2042 wie im Zusatzversuch von #541. Die Sonde verändert genau eine Grösse und hält den übrigen Zustand fest. Für jeden Ausschlag wird derselbe Ausgangszustand benötigt. Die beiden Reaktionen sind F₃ und F₄ mit Fᵢ = ∂S/∂tᵢ. Eine gegensinnige Haltekraft kann durch ein gemeinsames negatives Vorzeichen im Gerätegewinn berücksichtigt werden.

Der Koeffizient C₃₄ ist in N25 und N26 exakt 1. Der zugehörige Summand der Wirkung ist −w₄(t₄−t₃)²/2. Das Randfeld enthält weder t₃ noch t₄. In der Wirkung steht ausserdem +(W−2048)(t₃−19/6). Bei festen übrigen Koordinaten gilt daher exakt

    ∂ₜ₄F₃ = ∂ₜ₃F₄ = w₄       ∂_W F₃ = 1.

Beide Differenzen sind für endliche Hübe exakt linear. Für die erste Messung wird t₄ um ±h verschoben und F₃ ausgelesen. Die zweite Messung variiert W um ±d und liest ebenfalls F₃. Es gelten h = 1/16 und d = 1/128. Für ein Gerät mit y = g F + b und gleichbleibendem g ≠ 0 ist

    w₄ = (d/h) (y₊ − y₋) / (r₊ − r₋).

Hier sind y und r die Ausschläge der ersten und zweiten Messung. Der Nullpunkt darf sich zwischen den Paaren, jedoch nicht innerhalb eines Paars ändern. Die Referenz kommt aus einer bekannten externen Last. Die Messung benötigt die Skalen von W und t sowie die Kopplung der Last an 3. Als formale Kreuzkontrolle liefert eine Variation von t₂ um ±h dieselbe Referenz wegen C₂₃ = 1 und w₃ = 1/8. In der ursprünglichen Studie bleibt t₂ fest.

Beim reziproken Versuch wird t₃ um ±h verstellt und F₄ gemessen. Der Referenzschritt bleibt unverändert. Dies vermeidet die Deutung einer Wirkung eines späteren auf ein früheres Ereignis als kausale Nachricht. Dafür ist ein identischer Gerätegewinn an beiden Anschlüssen nötig. Wegen K = 2²¹ erfordert diese Variante eine grosse zusätzliche Haltekraft an 3. Für die Zeitverschiebungen beträgt der kleinste betroffene Abstand auf den direkten Ordnungsrelationen vor dem Eingriff mehr als 0,70. Die geprüften Hübe respektieren die Ordnung. Die Reaktionen an den vier ursprünglichen Stellern P bleiben bei unveränderten Stellerzeiten gleich. Das begrenzt nicht die zusätzlichen Haltekräfte an anderen Koordinaten.

Die vollständige Ausgangsgeschichte enthält die Rückwirkung des Randes. Die Simulation bildet die Reaktionen aus den betreffenden Wirkungstermen. Sie greift auf interne Gewichte einschliesslich w₄ zu, wie für ein synthetisches Messgerät erforderlich. In den Zeilen 3 und 4 kommen auch Seitenäste vor. Der Leser erhält nur die vier Anzeigen an 3 bzw. 4. Weder die Reaktionssimulation noch der Leser verwenden die Zustandswerte an 8 bis 10. Das Festhalten der Umgebung, die getrennte Adressierung von 4 und 5 sowie die Reproduzierbarkeit des Ausgangszustands sind zusätzliche Annahmen. Es gibt hier keinen Nachweis ihrer kausalen oder physikalischen Realisierbarkeit.

## Fehlerbudget

Für die effektiven halben Hübe in beiden Paaren werden relative Abweichungen bis u angenommen. Der additive Anzeigefehler pro Wert, geteilt durch |g|, sei höchstens e in Krafteinheiten. Unterschiede der halben Ausschläge, nach Abzug der Idealwerte, betragen höchstens h·u·w₄ + e bzw. d·u + e. Da die halbe Referenz im Betrag mindestens d(1−u)−e erreicht, folgt aus der Quotientendifferenz

    |ŵ₄−w₄| ≤ [2u·w₄+(d/h+w₄)·e/d] / [1−u−e/d].

Es werden u = 10⁻¹⁰ und e = 5·10⁻¹³ angesetzt. Bei allen 35 Fällen gilt 0 < w₄ < 0,012, einschliesslich des Einschlussradius 10⁻⁷⁰ aus den separaten Gleichgewichtsprüfungen. Der obere Fehler beträgt damit weniger als 1,117·10⁻¹¹. Dieses Budget ist eine bedingte Spezifikation und keine gemessene Geräteleistung. Unbekannte Querantworten durch unvollständiges Festhalten und unterschiedliche Verstärkungen bleiben ausserhalb dieser Schranke.

- In allen 31 Archivfällen liegt der Abstand zur nächsten Rundungsgrenze für neun Nachkommastellen über 1,822·10⁻¹¹. Die Zusatzwörter bleiben unter dem gesamten Fehlerbudget erhalten.
- Die vier neuen Zeugen liegen nur rund 10⁻¹² von dieser Grenze entfernt. Im fehlerfreien Fall stimmen die Neun-Stellen-Wörter paarweise überein. Bei einer zulässigen Störung der zwei ersten Anzeigen um entgegengesetzt gerichtete e kann das Wort wechseln. Eine konkrete Anzeige mit g = 3/2, b = −7/5 und zwölf Nachkommastellen reproduziert nur eines der vier idealen Neun-Stellen-Wörter. In diesem einen Gerätetest unterscheiden sich die beiden Ausgaben jedes Paars. Die garantierte Unterscheidung folgt daraus nicht, weil auch der fehlerfreie Fall erlaubt ist.
- Bei zehn Nachkommastellen trennt die Sonde beide konkreten Paare für alle Fehler im angesetzten Budget. Eine allgemeine Genauigkeitsschwelle lässt sich daraus nicht ableiten.

## Gegenkontrolle bei gelöster Halterung

Nur t₃ werde nach dem Eingriff freigegeben, die übrigen Koordinaten bleiben starr. Die Gleichung F₃ hängt affin von t₃ ab. Ihre Steigung ist −Λ mit

    Λ = K + Σᵢ Cᵢ₃ w₃ + Σⱼ C₃ⱼ wⱼ > 2·10⁶.

Die Korrektur δt₃ = F₃/Λ setzt F₃ exakt auf null. Damit verschwinden die beiden Kraftunterschiede und der Leser erhält 0/0. Eine Zeitmessung der vier Verschiebungen würde in diesem speziellen Ein-Koordinaten-Versuch den Faktor Λ herauskürzen. Die Fehlerrechnung oben gilt nur für die Kraftsonde. Bei vollständiger Stationarität verschwinden ebenfalls beide unkompensierten Reaktionen, sofern die betreffenden Zeiten frei sind. Die zusätzliche Sonde ersetzt keinen Nachweis der Prognose bei völlig freier Rückwirkung.

## Reproduktion

Im Hauptverzeichnis des Pakets genügt `python3 -I -B -S caltest/eichung.py`. Die Rechnung benutzt Brüche und vergleicht die gespeicherte JSON-Datei byteweise. A_R_12 und B_R_12 sind Anzeigewerte in Einheiten 10⁻¹². Die letzte Zahl in w4_9 und w4_10 benennt die Zahl der Nachkommastellen. margin9_lower_units_1e_minus20 ist der konservativ abgerundete Abstand zur nächsten Grenze in Einheiten von 10⁻²⁰. robust9 und robust10 prüfen die hinreichende Fehlerschranke. Der gesonderte Störversuch im Skript belegt einen tatsächlich möglichen Wortwechsel bei jedem der vier neuen Zeugen.
