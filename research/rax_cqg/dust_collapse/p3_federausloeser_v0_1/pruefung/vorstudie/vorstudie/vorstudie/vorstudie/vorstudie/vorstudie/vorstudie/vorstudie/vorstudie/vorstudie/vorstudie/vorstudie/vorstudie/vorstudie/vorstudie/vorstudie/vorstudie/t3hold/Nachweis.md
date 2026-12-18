# Was bei einem aufgeprägten Zeithub an 4 möglich ist

**Satz.** In N25 und N26 liegt für jede unten beschriebene zulässige stationäre Lösung

    3,869227 < t₄ < 3,869375.

Daher unterscheiden sich zwei solche Werte immer um weniger als 0,000148. Schon **ein** Hub von 1/16 aus einem zulässigen Ausgangszustand ist über 422-mal so gross wie diese obere Schranke. Keine der beiden Zielstellungen des starren Zeitversuchs kann unter den folgenden Freigaben ein zulässiges stationäres Gleichgewicht sein. Das gilt für sämtliche Zweige des angegebenen Modells, unabhängig vom Newton-Verfahren und von einer Auswahl der fünf Parameter.

## Geltungsbereich

Es gilt das stationäre Modell aus #541 mit den Anfangswerten t₀ = 0, t₁ = 1, a = t₂ = 2 + 32/K, w₃ = 1/8 und K = 2²¹, der strikten kausalen Zeitordnung, den unveränderten festen Gewichten und den freien Gewichten im offenen Intervall (0,1). Für die Steller gilt |Pⱼ| ≤ 10⁻⁷ und für die Last |W−2048| ≤ 7. Dies umfasst 2042 ± 1/128 sowie 2054 ± 1/128.

t₄ darf fest vorgegeben sein. Ihre Haltekraft bleibt frei. Erforderlich sind die unveränderte Zeitgleichung F₃ = ∂S/∂t₃ = 0 und die freien Gewichtszeilen für 4, 5, 6, 11, 13, 19, 23 und bei N26 zusätzlich 24. Insbesondere bleibt w₄ frei. Eine Zusatzkraft, die nur die Zeitgleichung bei 4 ändert, ist damit ebenfalls zulässig. Ein Eingriff in die Gewichtszeile 4 oder das Festhalten von w₄ läge ausserhalb des Satzes. Aus der Schranke folgt keine dynamische Aussage über Übergänge ohne Stationarität.

## 1. Welche Zeit ist durch t₃ vorgegeben?

In den genannten Gewichtszeilen tritt das Randfeld nicht auf. Mit Eⱼ = −2 ∂S/∂wⱼ gilt

    Eⱼ = 19 + Σᵢ Cᵢⱼ (tⱼ−tᵢ)² = 0.

Die Zeilen 4, 5 und 6 haben dieselben Koeffizienten −8, 16, −9, 1 von 0, 1, 2 und 3. Setze x = t₃. In diesen Zeilen fällt der quadratische Term in tⱼ exakt weg.

    A(x) = 32 − 18a + 2x
    B(x) = 35 − 9a² + x²
    A(x)tⱼ = B(x).

Wegen x > a > 2 ist B(x) > 0. Aus tⱼ > x folgt daher A(x) > 0 und B(x) − xA(x) > 0. Dieser letzte Ausdruck ist bei x = 4 negativ und fällt für x ≥ 4 streng. Somit

    2 < x < 4,       t₄ = t₅ = t₆ = f(x) = B(x)/A(x).

Insbesondere haben zwei zulässige Geschichten mit exakt derselben Zeit t₃ auch exakt dieselben Zeiten t₄, t₅ und t₆ beim jeweiligen W.

## 2. Wie gross können die anderen Zeiten in F₃ sein?

Aus Pⱼ = K(zⱼ−r) und r = Σ zⱼ/5 über vier Steller folgt zⱼ = (Pⱼ + Σ Pᵢ)/K. Mit den vorgegebenen Sollzeiten erhält man t₁₅ < 3,001, t₁₇ und t₂₀ < 5 sowie t₂₂ > 2.

Die Tabelle verwendet jeweils y = tⱼ und r als Abstand von der in der zweiten Spalte angegebenen Schwelle. Eine strikt positive untere oder strikt negative obere Schranke schliesst Eⱼ = 0 im ganzen Bereich aus.

| Zeile | Annahme für den Widerspruch | Schranke | Polynom nach Einsetzen der Schwelle plus r ≥ 0 |
|---|---|---|---|
| 11 | y ≥ 9 | E₁₁ ≥ 19 − 8(y−2)² + 16(y−4)² | 27 + 48r + 8r² |
| 13 | y ≥ 9 | E₁₃ ≤ 19 − 8(y−4)² + 3(y−2)² | −34 − 38r − 5r² |
| 19 | t₁₆ ≥ 5, also y > 5 | E₁₉ ≤ 19 − 8(y−1)² + 16(y−2)² − 9(y−3,001)² + (y−5)² | −0,964009 − 3,982r |
| 23 und bei N26 auch 24 | y ≥ 21 | Eⱼ ≥ 19 + 48(y−5)² − 34(y−2)² | 33 + 244r + 14r² |

Die dritte Zeile begrenzt t₁₆ auf Werte unter 5. Damit liefern in der letzten Zeile die Beiträge von 16, 17 und 20 mit je 16 mindestens 48(y−5)². Die negativen Koeffizienten von 3, 15, 19 und 22 summieren sich auf −34. Alle vier Vorgänger liegen nach Zeit 2, bei 22 folgt dies aus der Stellerschranke. Die weggelassenen Beiträge sind nichtnegativ.

Damit sind t₁₁ und t₁₃ kleiner als 9. Wegen 4 ≺ 11 und der Gleichheit der drei Zeiten sind auch t₄, t₅ und t₆ kleiner als 9. Die Zeiten im Nebenast bei 23 und gegebenenfalls 24 sind kleiner als 21. Diese letzte Schranke betrifft in N25 nur die 23.

## 3. Begrenzung durch die Kraft an 3

Schreibe uⱼ = wⱼ(tⱼ−x) für die in der folgenden Zeile vorkommenden Nachfolger und H = {23} in N25 bzw. H = {23,24} in N26. Aus F₃ = 0 ergibt sich mit den ursprünglichen Vorzeichen

    K(x−19/6) = W−2048 − x − (9−a)/8
                 + u₄ + u₅ + u₆ + 16u₁₁ − 8u₁₃ − 8 Σⱼ∈H uⱼ.

Alle uⱼ sind positiv, die ersten fünf kleiner als 7 und die letzten kleiner als 19. Ferner liegt −x − (9−a)/8 strikt zwischen −5 und 0. Damit

    −7 − 5 − 8·7 − 8·19·|H| < K(x−19/6) < 7 + 19·7.

Die gemeinsamen Grenzen sind −372 und 140. In N25 reicht links bereits −220. Für l = 19/6 − 372/K und b = 19/6 + 140/K ist A(l) > 0 und B(l) > b A(b). Daher gilt auf dem ganzen Intervall [l,b] die Ungleichung f(x) > x. Die Ableitung f′(x) = −2(f(x)−x)/A(x) ist strikt negativ. Einsetzen der rationalen Randwerte ergibt

    3,869227 < f(b) ≤ f(x) ≤ f(l) < 3,869375.

## 4. Was ein kleiner Hub und die Referenz messen würden

Auf der gesamten erlaubten geometrischen Kurve gilt −0,603 < dt₄/dt₃ < −0,602. In der umgekehrten Richtung gilt −1,661 < dt₃/dt₄ < −1,659. Diese Ableitungen der notwendigen Beziehung setzen keinen Existenzbeweis für eine Familie vollständiger Gleichgewichte voraus. Für jeden tatsächlich realisierten glatten Zweig mit entsprechender Parametrisierung sind sie zwingend. Damit ist dt₃/dt₄ negativ. Im Versuch mit nur einer freigegebenen Koordinate betrug die entsprechende Steigung dagegen w₄/Λ > 0.

Wird die W-Referenz bei exakt demselben festgehaltenen t₄ und freiem w₄ gemessen, bleibt t₃ wegen der eindeutigen Umkehrung auf [l,b] unverändert, sofern die Lösungen existieren. Die Differenz im Nenner des Zeitquotienten wäre dann null. Wird t₄ für die W-Referenz freigegeben, ist diese Folgerung hinfällig. Die Schranke lässt eine kleine Bewegung bei freier W-Referenz zu. Sie schliesst einen Kraftversuch an 4 mit kleinen tatsächlichen Zeitverschiebungen ebenfalls nicht aus. In keinem der beiden Fälle kann daraus die Zulässigkeit des grossen vorgeschriebenen Zeithubes folgen.

## Nachrechnung

Im Paketverzeichnis führt `python3 -I -B -S t3hold/grenze.py` die rationalen Kontrollen beider Ordnungen aus. Das Programm liest die veröffentlichten Kanten und Konstanten aus dem Modell, vergleicht die benötigten Zeilen und prüft die Polynomkoeffizienten, die Randwerte und die Ableitungsintervalle. In `grenze.json` stehen die Koeffizienten in aufsteigender Potenz von r. Die Ungleichungsargumente sind oben ausgeschrieben. Dies ist kein maschinenformalisierter Beweis in einem Beweisassistenten.
