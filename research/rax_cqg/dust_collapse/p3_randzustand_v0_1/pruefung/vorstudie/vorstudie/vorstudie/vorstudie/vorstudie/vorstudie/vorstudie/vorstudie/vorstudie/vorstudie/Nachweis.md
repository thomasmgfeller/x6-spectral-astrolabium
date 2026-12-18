# Endkraft und Randbewegung · Herleitung und Prüfgrenzen

## 1 · Was wird unabhängig bestimmt?

In der Vorstudie #551 stimmten zwei Regeln in der unbelasteten Vorbereitung überein. Unter einer Einzellast kehrte sich das Vorzeichen der direkten Zeitantwort zwischen ihnen um. Hier wird untersucht, welche Kraft am Ende der Kette dazu nötig ist. Die Vorzeichen aus #551 waren bekannt. Dies ist eine interne Herleitung mit anschliessender Reproduktion. Eine neue, unabhängige physikalische Messung liegt nicht vor.

Es gelten die synthetischen Präparationen N25 und N26 mit W aus {2042, 2045, 2051, 2054}. Die Ereignisnummern sind Kennungen. So liegt etwa 16 in der Vergangenheit von 7. Zum Vorhersageprogramm gelangen ausschliesslich die 19 Zeitintervalle der einschliesslichen Vergangenheit von 7 und die kalibrierten Grössen κ, H, A und B. Vorbereitet wird die geordnete Kette 7 → 8 → 9 → 10. Die Geometrie und S = w₇ sind bekannt. Alle Wege führen über die letzten drei Kanten, daher ist dort der Strom M = 3/4 fest. Der Leser ist ausgeschaltet.

Der ausführende Prozess erhält nur drei Dateien, die Geometrie, das Intervallprogramm und den Rechenkern. Das Eingabeformat schliesst zusätzliche Zeitfelder, Lastkennungen, Fallnummern und Referenzantworten aus. Der Kern startet mit t₇ + 1, t₇ + 2, t₇ + 3 sowie verschwindenden Feldern und relativen Gewichtsabweichungen. Er rekonstruiert zuerst den unbelasteten Zustand. Erst nach der Rechnung werden die anderen Lösungen verglichen. Die Eingaben beruhen selbst auf früheren stationären Präparationen. Sie können Informationen über die Randwertaufgabe enthalten.

## 2 · Äussere Quelle und innere Kraft

Es seien H = κm, A = Hα, B = Hβ, vᵢ = wᵢ/S − 1 und eᵢ = tᵢ − tᵢ₋₁ − 1. Für die ankommenden Paare gilt cₚᵢ = Cₚᵢ + gM auf den drei direkten Kettenkanten und cₚᵢ = Cₚᵢ sonst, mit g = 2⁻³⁸. Die Koeffizienten stammen aus der alten Wirkung. Aus modell.py und der Kopplung in kopplung.py von #549 folgt bis auf konstante Terme für i = 8, 9, 10

    Σᵢ [ −19 wᵢ/2 − wᵢ Σₚ cₚᵢ(tᵢ−tₚ)²/2
         + H(Uᵢ−Uᵢ₋₁)²/2 − κ(Uᵢ−eᵢ)²/2 − κ(Uᵢ−vᵢ)²/2 ]
    − B U₁₀ + L tⱼ,     U₇ = A/H.

U₇ ist hier eine Schreibweise für die feste linke Vorgabe. Die Endbewegung meint zunächst die Änderung von U₁₀, der zur Quelle konjugierten Variablen. Die Endzeit t₁₀ wird separat geprüft. Eine Last an j addiert +L zur Zeitgleichung an j. Die übrigen Eingriffe sind null. Bei j = 9 bzw. 10 ist die unbelastete Fortsetzung bis zum jeweiligen Vorgänger bereits festgeschrieben.

Die letzte freie Materialzeile liefert exakt

    B = H(U₁₀−U₉) − κ(U₁₀−e₁₀) − κ(U₁₀−v₁₀).
    ΔB = (H−2κ) ΔU₁₀ − H ΔU₉ + κ(Δt₁₀−Δt₉+Δv₁₀).

Diese Bilanz enthält Nachbarfeld und Gewicht. Der Term −B U₁₀ behandelt B als vorgegebene Quelle. Mit unveränderter Eichung und ohne zusätzlichen Antrieb gilt ΔB = 0. Einzelne innere Kräfte dürfen sich dabei ändern. Die frühere Wirkung legt von sich aus keine Vorschrift für das Einfrieren der Vergangenheit fest.

Wir vergleichen zwei Schliessungen. Bei **fester Quelle** werden alle verbleibenden Koordinaten variiert, die vorherigen bleiben fest. Bei **fester Vorgängerbilanz** bleibt zusätzlich die bisherige Zeitzeile Tⱼ₋₁ unverändert. Dafür darf sich B ändern. Diese zweite Regel ist die Impulsregel aus #551. Der gemeinsame ungestörte Zustand erfüllt beide Vorgaben. Ein geändertes B ist eine zusätzliche äussere Kraft im selben Gleichungssystem.

## 3 · Endliche Lasten und zulässige Kraftantwort

x bezeichnet die noch freien Tripel (t, v, U) ab j. J ist ihre Hesse-Matrix am arithmetischen Mittelpunkt der Zustände vor und nach dem Eingriff. r ist dort die Ableitung der vorangehenden Zeitzeile nach x. Der Gradient ist höchstens quadratisch in x. Daher gilt für endliche Änderungen ohne Restglied

    J Δx = −eₜ L + eᵤ ΔB,      ΔTⱼ₋₁ = r Δx.

eₜ wählt die Lastzeit tⱼ, eᵤ das Feld U₁₀. Die Symmetrie von J und die zertifizierte Invertierbarkeit ergeben

    a = −(J⁻¹)ₜₜ,     b = (J⁻¹)ₜᵤ,     d = (J⁻¹)ᵤᵤ,
    Δtⱼ = a L + b ΔB,       ΔU₁₀ = −b L + d ΔB.

Für alle 24 Kombinationen von Präparation und Ort sind a, b und d im ganzen Würfel ‖Δx‖∞ ≤ 10⁻⁴ positiv. Bei ΔU₁₀ ≠ 0 setze s = ΔB/ΔU₁₀. Aus der zweiten Gleichung folgt bei L ≠ 0, dass s = 1/d unmöglich ist. Durch Einsetzen erhält man

    Δtⱼ/L = a − b² s/(1−ds).
    Δtⱼ/L < 0    genau dann, wenn    a/(ad+b²) < s < 1/d.

Bei ΔU₁₀ = 0 gilt unmittelbar Δtⱼ/L = a + b²/d > 0. Damit liefern die feste Quelle und jede rückstellende Sekante s ≤ 0 eine positive direkte Antwort. Die Tabelle zeigt nach aussen gerundete Hüllen für den gesamten möglichen negativen Sektor über alle acht Präparationen. Die genauen Grenzen hängen vom Zustand und vom Mittelpunkt ab.

| Lastort | Hülle der nötigen Sekanten s | s der Impulsregel bei gleichem Endfeld | ΔB/Δt₁₀ derselben Regel |
|---|---:|---:|---:|
| 8 | 127,20 bis 142,89 | 141,18 bis 142,75 | 70,36 bis 71,15 |
| 9 | 180,99 bis 213,60 | 211,19 bis 213,54 | 140,12 bis 141,69 |
| 10 | 314,96 bis 425,65 | 420,39 bis 425,08 | 420,42 bis 425,11 |

Die beiden rechten Spalten gelten für 0 < |ΔU₁₀| ≤ 10⁻⁶. Das Vorzeichen von s allein sagt hier nichts über Stabilität oder Energieverbrauch eines realen Anschlusses aus.

## 4 · Ein gemeinsames Endfeld erzwingt verschiedene Kräfte

Getrennte Steigungen bei verschiedenen Auslenkungen allein widerlegen kein nichtlineares Gesetz. Für die entscheidende Gegenprobe wird deshalb in derselben Präparation ein gemeinsames h = ΔU₁₀ vorgegeben. Anschliessend werden die Last Lⱼ(h) und die Kraftänderung ΔBⱼ(h) aus den Gleichungen der Impulsregel mit ΔTⱼ₋₁ = 0 bestimmt. Hier werden die Lasten variiert. Die drei Versuche haben dieselbe Endauslenkung, aber im Allgemeinen unterschiedliche Laststärken. Es gehen keine gemessenen Endzeiten in diese Wahl ein.

Im Beispiel N25 mit W = 2042 ergibt sich für h = +10⁻⁶ gerundet

| Ort | Lⱼ in 10⁻⁶ | ΔBⱼ in 10⁻⁶ |
|---|---:|---:|
| 8 | −0,408496 | +141,188 |
| 9 | −0,128557 | +211,192 |
| 10 | −0,565861 | +420,397 |

Über das ganze Band 0 < |h| ≤ 10⁻⁶ gilt 0 < |Lⱼ(h)| < |h|. Die drei Bereiche für ΔBⱼ/h sind paarweise getrennt. Für einen festen Ausgangszustand sind U₁₀ und B vor dem Eingriff dieselben. Eine eindeutige Funktion von U₁₀ allein müsste bei gleichem U₁₀ + h dieselbe Kraft liefern. Der Widerspruch gilt selbst für unstetige Funktionen. Ein Gesetz mit Ortsinformation, Nachbarfeldern, mehreren Variablen oder Gedächtnis bleibt möglich.

Ausserdem ist die Lösung stetig in h und Δt₁₀/h > 1/2. Somit wird jeder Zeitunterschied mit 0 < |Δt₁₀| ≤ 5 · 10⁻⁷ bei allen drei Eingriffsorten erreicht. Wegen der getrennten Bereiche der letzten Tabellenspalte in Abschnitt 3 scheitert ebenso eine gemeinsame Funktion von t₁₀ allein. Dies gilt für eine als Kraft in die Materialzeile eingetragene Vorgabe. Eine geänderte Wirkung mit einem zusätzlichen Beitrag in der Zeitzeile wäre ein anderes System.

## 5 · Analytische Kontrolle an der letzten Zelle

Unabhängig von den gemessenen Antwortwerten lassen sich an 10 beide Vorzeichen mit rationalen Schranken trennen. Dazu werden zwei Lösungen mit identischer Vorbereitung bis 9 verglichen. Ein Querstrich bedeutet den arithmetischen Mittelwert über diese beiden Lösungen. Die Annahmen sind 50 < κ < 160, m > 2, 0 < S < 0,004, 0 < w < 1, 0 < gM < 1 und alle beteiligten positiven Zeitabstände kleiner als 16. Diese Bedingungen gelten in den geprüften Boxen.

Setze t = t₁₀, U = U₁₀, w = w₁₀, ℓ = 1+gM, D = t−t₉, Pᵣ = Σₚ cₚ,₁₀ (t−tₚ)ʳ und P = P₁. Aus den Koeffizienten 16, −9, ℓ für 7, 8, 9 und je −8 für 14, 18, 19, 22 folgen c = P₀ = −24+gM und −656 < P < 0. Die letzten vier Vorgänger liegen vor 7. Ihre negativen Beiträge übersteigen den positiven Term an 7, und −9(t−t₈)+ℓD ist negativ.

Die Gewichtsgleichung liefert w = S(1+U) − S²(19+P₂)/(2κ). Damit ist Δw = S ΔU − S² P̄ Δt/κ. Differenzen der beiden anderen Gleichungen und der Zeitzeile an 9 ergeben exakt

    a₀ Δt + b₀ ΔU + ΔL = 0,          b₀ Δt + d₀ ΔU = ΔB,
    ΔT₉ = (κ−ℓ S D̄)(ρ Δt−ΔU),
    a₀ = −κ−c w̄ + S² P̄²/κ,          b₀ = κ−S P̄,       d₀ = H−κ,
    ρ = [κ+ℓ(w̄−D̄ S² P̄/κ)]/(κ−ℓ S D̄).

Es gilt a₀ < −25,8, b₀ > κ, d₀ > κ und ρ > 1. Mit p = 656 und s₀ = 0,004 ist b₀(ρ−1) kleiner als

    (50+s₀p)/(50−2s₀·16) · 2(1+16s₀²p/50+s₀·16) < 2,3.

Hier wird ausgenutzt, dass (κ+s₀p)/(κ−2s₀·16) mit κ fällt. Es folgt 0 < a₀+b₀ρ < 24+(s₀p)²/50+s₀p+2,3 < 30. Ferner ist 0 < b₀²/d₀−a₀ < 160+(160+s₀p)²/160 < 326, da κ+(κ+s₀p)²/κ im betrachteten Bereich wächst. Für die Differenz zwischen positiver und negativer Last mit ΔL = 2 · 10⁻⁶ folgt

    ΔB = 0     ⇒  Δt =  ΔL/(b₀²/d₀−a₀) >  6,13 · 10⁻⁹,
    ΔT₉ = 0    ⇒  Δt = −ΔL/(a₀+b₀ρ)   < −6,66 · 10⁻⁸.

Beide Bedingungen gleichzeitig erlauben nur ΔL = 0. Die letzte Zelle allein zeigt somit, warum der Unterschied der Vorzeichen nicht durch numerisches Rauschen erklärt wird.

## 6 · Welche Haltekräfte fehlen?

Das Festschreiben des früheren Zustands bedeutet, dass dessen alte Gleichungen nicht mehr sämtlich als freie Stationaritätsbedingungen verwendet werden. Definiere Rₐ als die zur alten Zeitzeile an einem festen Vorgänger a zu addierende Kraft. Da nur die restliche Kette verändert wird, gilt mit i ≥ j und Summe über die an a anschliessenden Koeffizienten

    Rₐ = 1[a=j−1] κ(ΔUⱼ−Δtⱼ)
         − Σᵢ cₐᵢ [ wᵢ Δtᵢ + Δwᵢ (tᵢ−tₐ+Δtᵢ) ].

Die unmarkierten Werte bezeichnen hier die unbelastete Lösung. Für j > 8 ist zusätzlich der feste Materialeintrag Uⱼ₋₁ durch +H ΔUⱼ zu halten. Alle Zeitabhängigkeiten im veränderten Teil ausser der neuen Last sind Differenzen. Ihre Ableitungen summieren sich bei gemeinsamer Verschiebung aller beteiligten Zeiten zu null. Da die freien Zeitzeilen verschwinden, gilt exakt

    Σₐ Rₐ = −L.

Das ist eine Bilanz der zu den Modellzeiten konjugierten Kräfte. Sie ist kein Nachweis der Erhaltung von Staubmasse. Eine Kraft allein am Endfeld kann die fehlende gesamte Zeitreaktion bei L ≠ 0 nicht ersetzen. Das gilt unabhängig von der Wahl der Endkraft.

Für j = 8 und feste Quelle nimmt Ereignis 7 im geprüften Lastband zwischen 99,9654 und 99,9659 Prozent der vorzeichenbehafteten Gegenlast auf. Bei der Impulsregel gilt R₇ = 0 exakt. Dann tragen bei den geprüften Endlasten die zehn Orte 11, 12, 13, 14, 16, 17, 18, 19, 20 und 22 die gesamte Gegenlast. Auch die vier weiteren Kombinationen aus Ort und Randregel erfüllen die Summenidentität. In allen 96 Fällen bleibt mindestens eine frühere Zeile ungleich null, wenn man die Haltekraft weglässt.

## 7 · Kontrolle bei frei reagierender Vergangenheit

Für die Hauptlast an 8 wird das vollständige gekoppelte System von #549 bei g = 2⁻³⁸ und ausgeschaltetem Leser neu stationär gelöst. Das frühere Lastpaar entfällt. Erst nach der Konstruktion der unveränderten Gleichungen wird allein die Zeile an 8 mit +L ergänzt. Der Zusatz ist linear in der Wirkung und ändert die Jacobi-Matrix bei gegebenem Zustand nicht. Je Präparation werden 0 und ±10⁻⁶ mit Radius 10⁻⁴⁸ eingeschlossen. Alle 24 Lösungen erfüllen die bisherige Stellergrenze. Die Ausgangslösungen liegen in den Eindeutigkeitsgebieten der jeweiligen neu konstruierten Fortsetzung.

Für N25, W = 2042 und L = +10⁻⁶ ergeben sich die folgenden Änderungen in Modellgrössen.

| Variante | Δt₈ | Δt₇ | ΔU₁₀ |
|---|---:|---:|---:|
| Quelle und Vorgeschichte fest | +7,145589 · 10⁻⁹ | 0 | −2,369233 · 10⁻⁹ |
| Impulsregel und Vorgeschichte fest | −8,117319 · 10⁻⁷ | 0 | −2,448008 · 10⁻⁶ |
| Gleichgewicht mit freier Vorgeschichte | +7,146066 · 10⁻⁹ | +4,766727 · 10⁻¹³ | −2,369234 · 10⁻⁹ |

Im dritten Fall ändern sich auch t₁₆ um rund +1,00707 · 10⁻¹⁷ und w₁₆ um +2,02524 · 10⁻¹¹. Bei allen 16 von null verschiedenen Lasten hat die freie Zeitantwort an 8 das Vorzeichen der Last und ist betragsmässig etwas grösser als bei fester Quelle und festgehaltener Vergangenheit. Die Änderungen an 7 und 16 sind stets von null getrennt. Das neue Gleichgewicht ist deshalb keine Fortsetzung mit unveränderlicher Vergangenheit. Die Zahlen messen die Empfindlichkeit eines Modellgleichgewichts. Sie belegen keine physikalische Wirkung rückwärts in der Zeit.

## 8 · Numerische Zertifikate und offene Prüfung

Für p = L werden die unbekannten Änderungen durch p geteilt. Für den Versuch mit gleicher Bewegung gilt p = ΔU₁₀. Im ersten Fall wird bei fester Quelle M = J verwendet. Die Impulsregel ergänzt die Spalte −eᵤ für ΔB/p und die Zeile r für ΔTⱼ₋₁ = 0. Beim vorgegebenen Hub kommen die Spalte eₜ für L/p und die Zeile zur Normierung ΔU₁₀/p = 1 hinzu. Die rechte Seite ist −eₜ bei vorgegebener Last und der letzte Einheitsvektor bei vorgegebenem Hub.

Für den normierten Vektor Y mit Zustandsanteil y lautet die Gleichung M(x₀+p y/2)Y = rechte Seite. Die Ableitung nach Y ist M(x₀+p y), weil die zweiten Ableitungen jeder Gradientenkomponente symmetrisch sind. Die Gleichung setzt sich bei p = 0 polynomial fort.

Für den Kandidaten z, die Residualfunktion F und eine numerische Inverse R werden mit nach aussen gerundeten Intervallen auf dem Würfel X mit Radius q geprüft

    ε ≥ ‖R F(z)‖∞,      δ ≥ sup_X ‖I−R DF‖∞,       ε + δq < q.

Die letzte Ungleichung liefert Invertierbarkeit, Selbstabbildung und Kontraktion für z′ ↦ z′−R F(z′). Jede Nullstelle ist relativ zu ihrem Würfel eindeutig. Die Prüfung erfolgt auf einem grossen und einem verfeinerten Würfel. Für die Sektoren genügt die lineare Variante mit Radius oberhalb ε/(1−δ). Die ganzzahligen Intervalloperationen haben Schrittweite 10⁻⁷². Gleitkommawerte werden für die angezeigten Rundungen verwendet.

Alle 72 über das ganze Parameterband geprüften Systeme haben einen gemeinsamen Würfel je System mit δ < 0,03458. Die gleichmässige Kontraktion liefert stetige Lösungen. Die 144 schärfer berechneten Endpunkte liegen jeweils im zugehörigen grossen Würfel. Auch die durch L/p zurücknormierten Hub-Lösungen liegen in den eindeutigen Bilanzwürfeln. Die Haltekräfte und die 96 früheren Lastantworten aus #551 werden nach Öffnen der Vergleichsdaten auf Intervallschnitt und unveränderte frühere Einträge geprüft. Die Schranken umfassen Rechen- und Eingangsunbestimmtheit im angegebenen Modell. Sie enthalten keine Abschätzung des physikalischen Modellfehlers.

**Nächste Entscheidung.** Gesucht ist ein lokaler Mechanismus, der die nötige Reaktion an der Grenze der festgeschriebenen Vergangenheit aufnimmt. Für eine Einzellast an 8 muss er die Summe −L liefern, ohne alte Zustandswerte umzuschreiben. Das blosse Nachtragen der berechneten Rₐ wäre zirkulär. Ein unabhängiger Test muss den Mechanismus vor dem Eingriff festlegen und anschliessend die Einzelbeiträge und die Materialmarkierung an 16 prüfen. Die gemeinsame Auswertung von Masse, Eigenzeit und Arealradius bleibt bis dahin offen.
