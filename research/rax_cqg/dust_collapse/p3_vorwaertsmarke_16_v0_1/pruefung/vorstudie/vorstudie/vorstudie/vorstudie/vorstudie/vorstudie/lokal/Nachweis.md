# Vierzehn Zeitmarken bei bekannter Steifigkeit

## Ablesung am Ende der Kette

Als zweite Auslesemethode verwenden wir die drei Zeit- und drei Gewichtszeilen der Kette bei 8, 9 und 10. Der Leser erhält die Zeiten an 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20 und 22. Die Nummern sind Kennungen in der Ordnung. Alle dreizehn anderen Ereignisse sind strikte Vorgänger von 10. Das Programm prüft die Übereinstimmung der beteiligten Koeffizienten für N25 und N26. Der Leser braucht daher keine Wahl zwischen den beiden Ordnungen. Er verwendet die feste Konstante s = w₇, die gegebene Zeiteinheit und ein Intervall für die Steifigkeit κ > 0. Er benötigt weder die Trägheit noch die Quellen a, b und c, die Feldwerte oder eine Messung von w₈ bis w₁₀.

Die Gleichgewichte sind bereits berechnet. Die Eingaben liegen in der kausalen Vergangenheit von 10 oder bei 10. Die Übertragung und Speicherung der Zeitmarken und die physikalische Verfügbarkeit von κ sind zusätzliche Voraussetzungen. Insbesondere ist die Auslese am Zielzustand keine Vorhersage vor Ereignis 8. Die Eingabe von κ im Test stammt aus dem Parametersatz der Geschichte und wird mit einer vorgegebenen Genauigkeit gerundet.

## Dreieckssystem

Es gelten pᵢ = tᵢ − tᵢ₋₁, gₐⱼ = Cₐⱼ(tⱼ−tₐ), Uⱼ = Σₐ gₐⱼ und Eⱼ = 19 + Σₐ gₐⱼ(tⱼ−tₐ). Fehlende Kanten tragen null bei. Für i = 8, 9, 10 gilt

    Jᵢ = −Uᵢwᵢ + Σⱼ₌ᵢ₊₁…₁₀ gᵢⱼ wⱼ,
    fᵢ = κ(wᵢ/s − pᵢ) + sEᵢ/2,
    Jᵢ + fᵢ − fᵢ₊₁ = 0,   f₁₁ = 0.

Der letzte Index von f bezeichnet hier das Ende der Summe, keine Feldstufe am Ereignis mit Kennung 11. Die zweite Zeile folgt aus der freien Gewichtsbedingung wie in rekonstruktion/Nachweis.md. Ausserhalb der Kette gibt es keine ausgehende Kante von 8, 9 oder 10. Beim Summieren der Zeilen von i bis 10 heben sich alle inneren Kantenbeiträge und die inneren f-Terme auf. Es bleibt mit h = s/κ

    (1−hUᵢ) wᵢ = s pᵢ − hs Eᵢ/2
                   + h Σⱼ₌ᵢ₊₁…₁₀ wⱼ (Uⱼ − Σₗ₌ᵢ…ⱼ₋₁ gₗⱼ).

Die Summe in der Klammer lässt sich direkt über die verbleibenden Kanten bilden. Wir bestimmen der Reihe nach w₁₀, w₉ und w₈. Ein gemeinsamer Zeitversatz fällt aus allen Formeln heraus. Sowohl das Modell als auch die Einheit der Zeitabstände bleiben vorausgesetzt.

## Fehler und Entscheidungen

Alle Grundrechenarten werden auf abgeschlossenen Intervallen mit rationalen Grenzen durchgeführt. Die Multiplikation bildet die Hülle der vier Eckprodukte. Für die Division muss der Nenner strikt positiv bleiben. Über alle 55 Fälle und die 37 geprüften Kombinationen einschliesslich κ im vollen Intervall [50,160] liegen die Diagonalfaktoren zwischen 0,988327 und 1,009249. Diese Regularität gilt für die ausgewerteten Zellen. Sie zeigt keine globale Eindeutigkeit des Feldmodells.

Das Programm rundet die Messwerte jeder Stufe einzeln zur nächsten Rasterzahl. Die Fehlergrenzen der Referenzzentren sind einbezogen. Jede Rundungszelle hat als Radius die halbe Schrittweite. Die aktuellen Zeiten und das κ-Intervall genügen zur Berechnung. Erst nachher werden die D-Grenzen mit den gespeicherten Referenzwerten samt Radien verglichen. Enthält die Hülle von w₉ − w₈ null, bleibt die Entscheidung offen. Alle abgegebenen Entscheidungen stimmen mit der Referenz überein.

| Nachkommastellen Zeiten | Nachkommastellen κ | Von 51 entschieden | Von 4 neuen entschieden |
|---|---|---|---|
| 17 | nur [50,160] | 2 | 0 |
| 17 | 6 | 39 | 0 |
| 17 | 12 | 47 | 4 |
| 19 | 14 | 47 | 4 |
| 19 | 15 | 51 | 4 |

Bei der Rundung auf 19 und 15 Stellen liegen alle 55 Anzeigen günstig genug für eine Entscheidung. Für **beliebige** zusätzliche Abweichungen von den wahren Werten ergibt sich eine eigene Rechnung. Wenn der Zeitfehler höchstens ε und der Fehler von κ höchstens δ beträgt, liegt jede um die gestörten Anzeigen gelegte Auswertungszelle in den doppelt so breiten Zellen um den wahren Zustand. vergleich.py rechnet mit den Radien 2ε bzw. 2δ zuzüglich der bekannten Referenzradien. Bei ε = 5 · 10⁻²⁰ und δ = 5 · 10⁻¹⁷ bleiben alle 55 Ergebnisintervalle von null getrennt. Bei δ = 5 · 10⁻¹⁶ liefert diese konservative Prüfung 47 der 51 und alle vier neuen Entscheidungen. Fehlende Zertifikate belegen keine Unmöglichkeit.

Das hier angegebene Fehlerbudget gilt für die gesamte Abweichung je Kanal. Ein allfälliger Rundungsfehler ist darin unterzubringen. Die Auflösung wurde an bekannten Fällen untersucht und ist weder ein allgemeines Minimum noch eine Aussage über vorhandene Uhren oder Messgeräte.

## Nachrechnung und Einzelabfrage

    python3 -I -B -S lokal/kette.py

In kette.json bedeuten die Schlüssel unter counts die Nachkommastellen der Zeiten und von κ. Der Zusatz frei bezeichnet [50,160]. Die D-Grenzen unter cases sind ganze Vielfache von 10⁻³⁵, nach aussen gerundet. Mit der Option --lesen erwartet das Programm JSON von der Standardeingabe. Die Felder zeiten, zeitfehler, kappa und kappafehler enthalten die 14 Werte in der oben genannten Reihenfolge und die absoluten Fehlergrenzen. Für hohe Präzision sind Dezimalstrings zu verwenden. Ein Beispiel steht im Ordner beispiele. Die Funktion prüft die Rechenvoraussetzungen, aber nicht die Existenz eines zugrunde liegenden Gleichgewichts.
