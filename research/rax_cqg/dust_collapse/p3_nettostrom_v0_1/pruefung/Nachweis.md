# Der fehlende Nettostrom bei Ereignis 7

X6 · CST-DUST · 15. Dezember 2026 · Herleitung und Prüfung im endlichen Modell

## 1 · Wie viel fehlt und woher könnte es kommen?

**Für die beiden alten Referenzgeschichten lässt sich der nötige Strom aus der Gegenbilanz bestimmen.** Die Rechnung verwendet 16 Uhren und 10 Gewichte bis einschliesslich Ereignis 7. Die Zeiten und Gewichte von 8, 9 und 10 bleiben verborgen. Auch die tatsächliche Wahl zwischen N25 und N26 bleibt zunächst verborgen. Die zwei möglichen Kopplungsmatrizen, die festen Vorgaben und die Sollzeiten sind bekannt.

| Grösse | N25 | N26 |
|---|---:|---:|
| Schwelle für w₈ > 0 aus #537 | 0,201039295055 | 0,201750253374 |
| Nötiger Nettostrom δ | 0,212961043814 | 0,213664487471 |
| Überschuss über die Schwelle | 0,011921748759 | 0,011914234097 |
| Daraus rekonstruiertes w₈ | 0,003305006665 | 0,003302924183 |
| Daraus rekonstruiertes w₉ | 0,004021375961 | 0,004121278169 |
| Differenz w₉−w₈ | 0,000716369296 | 0,000818353986 |

**Die Quelle bleibt offen.** Die Bilanz legt fest, welche Gegenreaktion die Kette braucht. Eine zusätzliche Uhr kann eine Gegenreaktion erzeugen. Ein einziges monoton wachsendes Gesetz des Abstandes von 0 bis 7 scheitert aber am Fallpaar, selbst mit gemeinsamer Vorspannung. Zudem widersprechen die alten Zustände der linearen Kopplung an den drei Stellen 8 bis 10. Ein zusätzlicher Strom allein bei 7 löst dieses zweite Problem nicht.

Das Wort Strom bezeichnet hier die zur Verschiebung der Modellzeiten konjugierte Grösse. Ihre physikalische Bedeutung folgt aus der virtuellen Arbeit in der diskreten Wirkung. Alle Zahlen sind dimensionslos. Die Identifikation mit transportierter Energie, Materie oder einem messbaren Staubstrom ist offen.

## 2 · Die Gegenbilanz aus einer gemeinsamen Zeitverschiebung

Ausgangspunkt ist der zeitabhängige Teil der X6-Wirkung aus [#533](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533). Bei festgehaltener Ordnung und festen Gewichten bezeichnen Cᵢⱼ die dortigen Schichtkoeffizienten einschliesslich der sechs Korrekturen. Ein Paar i ≺ j trägt die Reaktion Fᵢⱼ bei i und die entgegengesetzte Reaktion bei j.

    I = −½ Σᵢ≺ⱼ Cᵢⱼ wⱼ (tⱼ−tᵢ)² + zeitunabhängige Terme
    Fᵢⱼ = Cᵢⱼ wⱼ (tⱼ−tᵢ)
    Jᵢ = ∂I/∂tᵢ = Σⱼ Fᵢⱼ − Σₗ Fₗᵢ
    Σᵢ Jᵢ = 0

J bezeichnet in diesem Bericht immer die reine Volumenreaktion. Die Steller werden separat als p verbucht. In [#536](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/536) war ihr Beitrag teilweise schon in J enthalten. Mit der Kennfunktion χ der Menge Q = {7, 8, 9, 10} verschieben wir diese vier Uhren gemeinsam um h. Die paarweisen Zeitdifferenzen innerhalb von Q bleiben gleich.

    I(t+hχ)−I(t) = h Φ − h²/2 Σᵢ≺ⱼ Cᵢⱼ wⱼ (χᵢ−χⱼ)²
    Φ = Σᵢ≺ⱼ Fᵢⱼ (χᵢ−χⱼ) = Σᵢ∈Q Jᵢ

Die lineare Antwort Φ hängt nur von Paaren ab, die den Schnitt überqueren. Das Randfeld von #536 sieht innerhalb der Kette nur Zeitdifferenzen und liefert bei der gemeinsamen Verschiebung keinen Nettobeitrag. Der alte Steller bei 7 liefert −p₇. Soll ein neuer Austausch an 7 die Gesamtbilanz schliessen, muss seine Reaktion dort −δ sein. Wir definieren δ positiv in Richtung der erforderlichen Kompensation.

    δ = Φ−p₇ = J₇−p₇+J₈+J₉+J₁₀
    δ = −(J₀+J₁+J₂+J_T+p₃+p₇+p₁₅+p₁₇+p₂₀+p₂₂)

Die zweite Zeile folgt durch Summation über das Komplement von Q. Dort gelten für die inneren Ereignisse die bisherigen Zeitgleichungen. Nur die drei Anfangsreaktionen und der zweite Endpunkt T = N−1 bleiben neben den Stellern übrig. Bei den alten offenen Lösungen gilt zusätzlich J₇ = p₇. Bei den gekoppelten Kontrollfällen muss der Term J₇−p₇ erhalten bleiben.

**Die vier äusseren Reaktionen allein würden ein falsches Ergebnis liefern.** Die grösste Kompensation betrifft die Anfangsreaktionen und den Steller bei 3. Der zweite Ausgang trägt eine kleinere Korrektur mit unterschiedlichem Vorzeichen bei.

| Beiträge in der Klammer | N25 | N26 |
|---|---:|---:|
| J₀ | −0,153035050 | −0,151297940 |
| J₁ | +3,401549290 | +3,396912640 |
| J₂ | +0,444580610 | +0,462301850 |
| p₃ | −3,905845669 | −3,920941029 |
| p₇ | −0,000404152 | −0,000429720 |
| Summe auf Z | 0 | 0 |
| J_T | +0,000193926 | −0,000210289 |

Die Nullsumme auf Z gilt für die beiden alten Vorbereitungen. Bei allen übrigen Fällen wird sie neu berechnet. Eine verschiebungsinvariante Erweiterung innerhalb von Q mit freien stationären Hilfsuhren hat ebenfalls verschwindende Summenreaktion. Für einen bleibenden Austausch muss mindestens eine Gegenreaktion ausserhalb von Q liegen oder eine äussere Vorgabe Arbeit leisten.

## 3 · Wie man den Nebenast aus den frühen Daten liest

Die frühe Teilordnung P umfasst 0 bis 7, 11 bis 20 und 22. Die Nummern sind Ereigniskennungen. Vorgegeben sind t₀ = 0, t₁ = 1, t₂ = 2+32/K, K = 2²¹, vier Gewichte 1/8 an 0 bis 3, das archivierte s = w₇, die Nullgewichte auf Z = {15,17,20,22} und H = w_T = 2⁻²⁰. Die Sollzeiten τ stammen aus Reihe H, Index 32. Die Rechnung beginnt mit Jᴾ aus allen Paaren innerhalb von P.

    p₃ = K(t₃−19/6)−(W−2048)        p₇ = K(t₇−7)
    pᵢ = K(zᵢ−Σⱼ∈Z zⱼ/5)           zᵢ = tᵢ−τᵢ auf Z
    rᵢ = pᵢ−Jᵢᴾ                     dᵢ = t₇−tᵢ

Für andere innere Stellen gilt pᵢ = 0. Nur die sieben Restwerte bei 3, 4, 14, 15, 18, 19 und 22 sind für den Nebenast nötig. Die Ausgangsbeiträge bei 14, 18, 19 und 22 sind wegen derselben drei Kopplungskoeffizienten affine Funktionen des Alters d mit identischen Koeffizienten. Bei 14 und 18 fehlt der Nebenast ganz. Wir subtrahieren daher bei 19 und 22 die durch diese beiden Zeilen bestimmte Gerade. Die übrigen drei Zeilen 3, 4 und 15 erhalten keine Beiträge von 8 bis 10.

### Fünf Unbekannte und fünf Gleichungen

Es seien Xⱼ = wⱼ(tⱼ−t₇), A = X₂₁, B = w₂₁, C = Σ Xⱼ und D = Σ wⱼ über die direkten Eltern j von T, sowie E = H(t_T−t₇). Die fünf bereinigten Werte lauten

    y₃  = −8(C+d₃D)
    y₄  = C+d₄D + l(E+H d₄)
    y₁₅ = 16(A+d₁₅B)−8(C+d₁₅D)
    yᵢ  = aᵢ(A+dᵢB)−9(C+dᵢD)+g(E+H dᵢ)     für i = 19, 22
    a₁₉ = 1     a₂₂ = 20225/256
    (l,g) = (−9,16) in N25 und (16,−8) in N26

Die ersten drei Zeilen eliminieren C, E, A. Die verbleibenden Koeffizienten von B und D sind uᵢ = aᵢ(dᵢ−d₁₅) und vᵢ = aᵢ(d₁₅−d₃)/2−9(dᵢ−d₃)+g(d₃−d₄)/l. Ist u₁₉v₂₂−u₂₂v₁₉ ungleich null, gibt es höchstens eine Lösung je Ordnung. Die Intervallrechnung prüft die Nenner. In allen 52 Fällen ergibt die jeweils andere Ordnung t_T < t₄ trotz 4 ≺ T und scheidet aus.

    t₂₁ = t₇+A/B        t_Eltern = t₇+C/D        t_T = t₇+E/H
    J₀ = J₀ᴾ            J₁ = J₁ᴾ                J₂ = J₂ᴾ−8(A+d₂B)
    J_T = −H Σᵢ≺T CᵢT (t_T−tᵢ)

Die Gleichheit der beiden Elternzeiten in N26 verwendet die stationären Elterngleichungen aus [#537](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/537). Beide Eltern haben dieselbe quadratische Gewichtsgleichung. Die Zeitgleichung erzwingt jeweils eine positive Steigung an der Nullstelle. Dafür kommt nur eine der Wurzeln in Frage. Der Leser kennt die zwei möglichen Fortsetzungen des Nebenasts. Er benötigt weder beobachtete Zeiten jenseits von 7 noch die Randparameter, die Zielgewichte oder die Steifigkeit.

## 4 · Rückprüfung an den alten Gewichten

Erst nach Festhalten der Stromwerte wird die Hauptkette rekonstruiert. Aus [#537](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/537) stammen der frühe Zähler R und die Abstandskombination D₀. Eine Reaktion −δ an 7 entspricht r₇ → r₇+δ. Damit ergibt sich

    D₀ = d₁₆+d₁₇+d₂₀−3d₁₁
    R = 4r₁₁ + r₇ + r₁₂+r₁₃ + r₁₄+r₁₈ + B₁₉+B₂₂
    w₈ = (R+δ)/(8D₀)
    v = (r₁₂−r₁₃)/(d₁₂−d₁₃)          w₉ = 2w₈−v/8

B₁₉ und B₂₂ sind die in Abschnitt 3 subtrahierten Werte der Geraden durch 14 und 18. Die fünf früheren Zeilen und die korrigierte sechste Gleichung bestimmen auch die übrigen Zeitmomente und w₁₀. D₀ ist in beiden Fällen positiv. δ überschreitet −R in beiden Fällen. Die Intervalle für alle drei Gewichte und Zeiten enthalten die archivierten Werte.

Das ist eine unabhängige Auswertung der alten stationären Antworten. Sie erklärt, wie der Strom und die Gewichte in diesen Antworten zusammenhängen. Die ursprünglichen Anfangsvorgaben allein liefern diese Messwerte bisher nicht. Eine spätere kausale Entwicklung aus reinen Anfangsdaten ist damit nicht konstruiert.

## 5 · Ein physikalischer Träger und sein Test

Als zusätzliche Modellhypothese koppeln wir eine Hilfsuhr u zwischen der festgehaltenen Uhr 0 und Uhr 7 an. Sie verändert die zugrunde gelegte Kausalordnung und ihre Schichtkoeffizienten nicht. Das ist eine zusätzliche mechanische Variable. Mit der positiven Federkonstanten k und zwei Ruhedauern a und b wird von der Wirkung die Energie V abgezogen.

    ℓ = t₇−t₀
    V = k/2 [(t₇−u−a)² + (u−t₀−b)²]
    ∂V/∂u = 0    ⇒    u* = (t₇+t₀−a+b)/2
    V* = k/4 (ℓ−a−b)²
    δ_Uhr = ∂V*/∂ℓ = k/2 (ℓ−a−b)

Daraus folgen exakt −δ_Uhr an 7 und +δ_Uhr an 0. Die Gegenkraft verlässt den betrachteten Bereich an einem benannten Anker. Soll auch dessen bisherige Reaktion unverändert bleiben, muss der Träger dort seinerseits durch ein äusseres System ausgeglichen werden.

### Prüfung ohne Anpassung an die gesuchte Reaktion

Wir nehmen k = 2²¹ vom bisherigen Steller und a+b = 7 von seiner Sollzeit. Das ist eine prüfbare Wahl für den Zusatzterm. Sie folgt aus keiner bisherigen X6-Gleichung. Am alten Zustand liefert diese Wahl in beiden Fällen das falsche Vorzeichen.

| Prüfung der Hilfsuhr | N25 | N26 |
|---|---:|---:|
| ℓ im alten Zustand | 6,999999999807285 | 6,999999999795094 |
| δ_Uhr bei diesen ℓ und a+b = 7 | −0,000202076 | −0,000214860 |
| Erforderliche Summe a+b bei k = 2²¹ | 6,999999796711808 | 6,999999796028760 |
| δ_Uhr in neu gelöster Geschichte mit a+b = 7 | +0,061324427 | +0,061233064 |

Die letzte Zeile verwendet die feste Präparation aus #536 mit κ = 128 und m = 4. Hier werden alle 41 beziehungsweise 43 Gleichungen nach Elimination von u neu gelöst. Beide Lösungen erfüllen die Stellgrenze. Die Uhr kann einen realen Beitrag innerhalb des Modells erzeugen. Die veränderten Zustände lösen die Aufgabe der unveränderten Referenzgeschichte nicht.

### Ausschluss für jede gemeinsame monotone Antwort

Es gilt ℓ₂₅ > ℓ₂₆ und gleichzeitig δ₂₅ < δ₂₆. Daher kann keine einzige monoton nicht fallende Funktion δ = F(ℓ) beide Punkte treffen. Selbst bei freier gemeinsamer Vorspannung muss mindestens einer der beiden absoluten Fehler grösser als 0,0003517 sein. Die Abstände sind durch rationale Intervalle streng getrennt. Die kleine Differenz der beiden ℓ macht diese Aussage empfindlich gegenüber experimentellem Rauschen.

Der Ausschluss betrifft eine gemeinsame Funktion nur des Abstandes. Er lässt weitere Zustandsvariablen, ein Gedächtnis und von anderen Messgrössen abhängige Kräfte offen. Zwei getrennt angepasste Ruhedauern würden die gesuchten Werte übernehmen und keine unabhängige Herleitung liefern.

## 6 · Warum ein Strom allein nicht ausreicht

Jetzt erlauben wir sogar einen beliebigen Strom bei 7. Die frühen Werte, die bisherigen Volumen- und Stellerkräfte und die Gleichungen an 8 bis 10 bleiben fest. Die Gegenbilanz legt δ fest. Die Eindeutigkeit in Abschnitt 4 fixiert damit die drei Paare aus Zeit und Gewicht. Unabhängig vom Impuls des Randfelds verlangen die lokalen Gleichungen

    eᵢ = tᵢ−tᵢ₋₁−1             ρᵢ = wᵢ/s−1          dᵢ* = ρᵢ−eᵢ
    fᵢ = −Σⱼ₌ᵢ¹⁰ Jⱼ            gᵢ = s/2 [19 + Σₗ Cₗᵢ(tᵢ−tₗ)²]

Im Gesetz aus #536 gilt fᵢ = κ(qᵢ−eᵢ) und gᵢ = κ(qᵢ−ρᵢ). Subtraktion eliminiert das Feld qᵢ. Bei positiver Steifigkeit müssten fᵢ−gᵢ und dᵢ* dieselbe Richtung haben. In allen sechs Zeilen ist das Gegenteil der Fall.

| Erforderliche Steifigkeit (fᵢ−gᵢ)/dᵢ* | N25 | N26 |
|---|---:|---:|
| Ereignis 8 | −0,886575 | −0,884803 |
| Ereignis 9 | −3,718485 | −2,261455 |
| Ereignis 10 | −1,576411 | −1,279008 |

### Auch Kreuzterme reichen nicht aus

Seien uᵢ = qᵢ−eᵢ und vᵢ = qᵢ−ρᵢ. Wir erlauben vier beliebige reelle Koeffizienten A, B, C, D, die auf den drei Gliedern einer Geschichte gemeinsam gelten. Das umfasst unterschiedliche Steifigkeiten, Kreuzterme und sogar unsymmetrische oder singuläre Matrizen.

    fᵢ = A uᵢ + B vᵢ           gᵢ = C uᵢ + D vᵢ
    dᵢ* = uᵢ−vᵢ
    M = Matrix mit den drei Zeilen (fᵢ, gᵢ, dᵢ*) für i = 8, 9, 10

Alle drei Spalten von M wären Linearkombinationen der zwei Vektoren u und v. Also müsste det M = 0 gelten. Die Intervallrechnung ergibt stattdessen

| Test | N25 | N26 |
|---|---:|---:|
| det M, gerundet | −0,189758868456 | −0,127979733897 |
| Mindestfehler bei d* ≈ α f + β g | > 0,2380 | > 0,1769 |

Für die zweite Zeile bildet man den Vektor n = f × g. Das Skalarprodukt von n mit dem Fehler ist für jede Wahl von α und β gleich det M. Daher beträgt der grösste absolute Komponentenfehler mindestens |det M|/Σᵢ|nᵢ|. Diese zweite Schranke betrifft die lineare Darstellung der Takt-Gewicht-Differenz bei festgehaltenen Kräften. Der Determinantentest selbst benötigt keine Invertierbarkeit.

Damit scheitert in jeder Ordnung bereits die gemeinsame lineare Abbildung ohne konstanten Zusatzterm aus den zwei Abweichungen. Der Nachweis setzt voraus, dass der neue Austausch nur an 7 und am äusseren Anker wirkt. Zusätzliche Kräfte direkt bei 8 bis 10, ein weiterer unabhängiger Zustand, ortsabhängige Materialgesetze oder eine veränderte Vorgeschichte würden die Voraussetzungen ändern.

## 7 · Prüfung an 52 Modellzuständen

Das Auswerteprogramm erhält anonymisierte frühe Messpakete und die bekannten Kopplungen innerhalb von P und zum Nebenast. Die Matrixspalten 8, 9 und 10 sowie sämtliche tatsächlichen Zustände ausserhalb von P sind aus seiner Eingabe entfernt. Die Gleichheit der drei Kopplungen für die vier Zeilen der Interpolation wird separat am Modell geprüft. Der SHA-256-Wert der Auslese wird vor dem Vergleich festgehalten.

| Gruppe | Fälle | Prüfung |
|---|---:|---|
| Alte offene Referenzen aus #527 | 2 | Nötige Reaktion und Rekonstruktion der alten Gewichte |
| Stationäre Quellen aus #537 | 12 | Null im berechneten Stromintervall |
| Übertragungen aus #537 | 28 | Null im Intervall, darunter 12 Fälle über der Stellgrenze |
| Neu vorgegebene Lasten | 8 | Je Ordnung −1/4, −1/16, +1/16 und +1/4 wiedergefunden |
| Neue Lösungen mit Hilfsuhr | 2 | Reaktion der abstandsabhängigen Energie wiedergefunden |

Die acht Lasten entstehen durch den Term −b(t₇−t₀) mit vorab gesetztem b. Die zwei Hilfsuhren verwenden die Energie aus Abschnitt 5 mit a+b = 7. Alle zehn neuen Lösungen liegen innerhalb der Stellgrenze. Für die vierzig Nullfälle verschwindet die gemeinsame Reaktion der Kette einschliesslich Steller. Einzelne Jᵢ können dabei erheblich von null verschieden sein. Die zwölf verworfenen Kontrollfälle zählen nur zur mathematischen Prüfung.

### Drei Wege zur selben Grösse

Die Gegenbilanz wird mit der direkten Summe der Beiträge über den Schnitt von Q verglichen. Zusätzlich berechnen wir am vollständigen Zustandszentrum die Änderung der bisherigen Wirkung einschliesslich Steller bei einer gemeinsamen Verschiebung der vier Uhren. Für beide Schrittweiten h = 1/1000 und 1/1024 ergibt der symmetrische Differenzenquotient exakt die direkte Reaktionssumme. Der quadratische Term hebt sich weg.

Alle 52 Intervalle der frühen Auslese umfassen das jeweilige direkte Schnittintervall. Die obere Schranke für die absolute Abweichung bleibt unter 5,57 · 10⁻²¹. Verwendet werden auf 30 Nachkommastellen gerundete Eingaben, ein gemeinsamer zusätzlicher Radius von 10⁻²⁸ und nach aussen gerundete Intervallquotienten. Die neuen stationären Lösungen sind mit einer rational geprüften Kontraktion im Radius 10⁻⁴⁰ eingeschlossen. Der lineare und der quadratische Zusatzterm erhöhen die Lipschitzschranke der Ableitung der Gleichungen nicht.

Bei Nachrundung der alten Referenzen auf 13 Nachkommastellen lässt sich die Stromrichtung noch eindeutig feststellen. Bei zwölf verweigert dieser Intervallalgorithmus die vollständige Auslese. Das ist eine Grenze des eingesetzten Verfahrens. Es handelt sich um interne Modellkontrollen mit bereits gelösten Ausgangszuständen. Eine unabhängige experimentelle Messung steht aus.

### Beweisumfang

Lean 4.24.0 und Mathlib prüfen 59 neue Sätze in fünf Modulen. Schnitt behandelt Variation und Erhaltung, Nebenast die Injektivität des reduzierten Systems, Traeger die zusätzliche Uhr und die Gegenkräfte. Kopplung beweist den Ausschluss durch die Determinante und die Fehlerschranke für ein gemeinsames monotones Abstandsgesetz. Zahlen überprüft im Lean-Kernel die gerundeten 52 Bilanzen sowie die Vorzeichen und Determinanten der gerundeten Referenzwerte.

Python prüft die Zuordnung der konkreten Kopplungen, die rationalen Intervalle, die neuen Newton-Lösungen und die strengeren Zahlenschranken. Die allgemeine Inversion der drei Gewichte und die Elternargumente stammen aus #537. Der vollständige numerische Rechenweg ist nicht im Lean-Kernel formalisiert.

## 8 · Konsequenz für die nächste Messung

**Der benötigte Nettostrom ist innerhalb der alten stationären Geschichten bestimmt. Seine mikroskopische Quelle bleibt ungeklärt.** Die Gegenbilanz benutzt keine Zielgewichte. Die frühen Werte selbst können aber bereits von der stationären Lösung der gesamten Geschichte abhängen. Aus der Möglichkeit, eine Last auszulesen, folgt kein Gesetz, das diese Last vorab erzeugt.

Für die unveränderten Referenzen ist der engste nächste Test eine dritte unabhängige Grösse direkt an 8, 9 und 10. Ein Kandidat h muss für einen linearen Zusatz über die bisherigen beiden Kraftspalten hinausreichen. Dafür muss das Skalarprodukt (f × g) · h von null verschieden sein. Die Grösse h müsste aus einer eigenen X6-Gleichung folgen und vor der Auswertung von d* feststehen. Das blosse Setzen von h = d* wäre zirkulär.

Die andere Möglichkeit ist eine eigenständige Anfangsdynamik, in der sich die Vorgeschichte unter Rückwirkung ändern darf. Die Ergebnisse aus #536 und #537 bleiben für ihre neu gelösten Zustände bestehen. **P3 bleibt auf HOLD.**
