# Autonomie 4 · Ein Anfangsgesetz für zwei frühe Zeitabstände

X6 · CST-DUST · Interne Modellprüfung · 14. Dezember 2026

## 1. Frage und Geltungsbereich

Lässt sich die Lücke der ersten drei Reaktionen durch eine eigene Wirkung auf den beiden schon bekannten Zeitabständen schliessen? Wir wählen das Stellwort W vor dem Start. Diese Modellentscheidung umgeht die in Schritt 3 untersuchte Forderung eines später frei wählbaren Eingriffs. Die Frage, ob sich W selbst aus einer Vorgeschichte ableiten lässt, bleibt offen.

Grundlage ist [Autonomie 3, Abschnitte 1 bis 4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1dccfd26df03f58c8c0ecad51f9578604804e2f2/research/rax_cqg/dust_collapse/p3_autonomie_startregel_v0_1/Nachweis.md). Das Paket enthält die unveränderten Eingaben und den vollständigen Prüfer. Untersucht wird Variante A mit den beiden strikten Ordnungen N25 und N26 und nominellen Sollzeiten. Zeiten und Gewichte sind dimensionslos.

- t₀ = 0, t₁ = 1, t₂ = b = 2 + k/2²¹, mit k = ±1,…,±32 in H und ±1,…,±6 in G. W liegt in [0,4096].
- w₀ bis w₃ sind 1/8. w₇ bleibt beim Modellwert. T = N−1 und w_T = 2⁻²⁰. An Z = (15,17,20,22) sind die Gewichte null, sonst strikt zwischen null und eins. Bei 8,9,10,T bleiben die zeitlichen Randreaktionen offen. Die Endzeiten sind keine Eingaben.
- Auf Z gilt Jᵢ = pᵢ und tᵢ = τᵢ + (pᵢ+Σp)/K. Im erweiterten Bereich ist K ≥ 2²¹ und jeder Impulsbetrag ≤ 10⁻⁷. Für die zwei besonderen Impulsvorgaben aus Schritt 3 gilt K = 2ᵐ mit m = 21,32,40 und p = (0,−εd/2,εd/2,0), ε = 10⁻¹¹, d = 1/8 oder b/8. Es gibt 456 Gitterzeilen und 912 Kombinationen mit der Ordnung. Das sind keine unabhängigen Stichproben.
- Die Voraussetzungen für die Gewichtsgleichungen, den Zeitsteller bei 7 und die nominellen Kanäle bleiben unverändert. Die Kontrollen mit W als freiem Eingriff aus Schritt 3 werden hier nicht als Randgleichungen verwendet.

Die alten Referenzzentren dienen nur einer getrennten Plausibilitätsprüfung. Die nominalen τ, Ordnungen und Kopplungen werden im Fortsetzungstest benötigt. Eine eigenständige Erzeugung dieser Modellvorgaben ist nicht Teil des neuen Anfangsgesetzes.

## 2. Präparation vor der Fortsetzung

Für i ≺ j sei fᵢⱼ = cᵢⱼ wⱼ(tⱼ−tᵢ). Jᵢ ist die Summe der ausgehenden abzüglich der eingehenden Beiträge. Die cᵢⱼ folgen aus der Zwischenzahl und den sechs festgelegten Änderungen aus Schritt 3. J ist eine Reaktion der Zeitgleichungen. Eine physikalische Bedeutung als Staubstrom ist nicht nachgewiesen.

Die drei internen Reaktionen des Anfangs sind jˢ = ((1−9b)/8, (b−2)/8, (8b+1)/8). Schreibe δᵢ = Jᵢ−jˢᵢ für die benötigte Abweichung. Die internen Reaktionen summieren sich zu null.

**Hypothese.** Die Präparation liefert zusätzlich den Gradienten einer quadratischen Wirkung mit gleicher Kopplung auf beiden frühen Abständen. Das Vorzeichen entspricht der hier gewählten Konvention für die Kantenwirkung.

    Sₚ = −κ [(t₁−t₀)²+(t₂−t₁)²]/2
    δ = ∇Sₚ = κ (1, b−2, −(b−1)) .

Die Zusatzwirkung ist eine Modellannahme für eine Randquelle. Sie verändert die inneren Bewegungsgleichungen nicht. Die Einheitskopplung κ = 1 ist ein bewusst gewählter Kontrollfall. Im Beweis ist κ beliebig reell. Das Programm quelle.py berechnet J = jˢ+δ und die vier Impulse ohne Zugriff auf Endwerte, Modelltabellen oder Referenzlösungen. Die exakte zentrale Differenz der quadratischen Wirkung prüft alle drei Vorzeichen.

Für κ = 1 ist die Projektion aus Schritt 3

    P = 2δ₀ + 3δ₁ − 9δ₂ = 11 + 12(b−2) > 10,9998 .

Damit erfüllt die Regel die alte notwendige Bedingung P > 4,032 und auch max |δᵢ| > 0,288. Die nächsten Abschnitte prüfen die vollständige Fortsetzbarkeit durch weitere notwendige Bedingungen. Bereits ein Widerspruch genügt zum Ausschluss. Ein Punkt, der alle ausgewiesenen Schranken erfüllt, ist noch keine Lösung.

## 3. Zwei weitere notwendige Ungleichungen

Für alle zulässigen Fortsetzungen im erweiterten Impulsbereich gilt

    A = (4/5)δ₀ + δ₁ + δ₂ > 2,773
    B = −δ₁ − 5δ₂          > 1,707 .

### Beweis durch Kantenbilanzen

Es gelten die nominellen Zeitintervalle aus Daten/Robust.json des Originalarchivs. Sie wurden in Schritt 3 aus den inneren Gewichtsgleichungen, dem Stellerbereich bei 3 und der strikten Ordnung abgeleitet. Dort gehen beide zulässigen Wurzeln bei 18 und bei 21 ein. Für die Herleitung dieser Intervalle wird keine Bedingung δ = 0 benutzt. Insbesondere folgen die a priori Grenzen für t₃ aus F₄, F₁₃, weiteren inneren Gewichtsgleichungen und J₃. Das dort zusätzlich geprüfte alte Vorzeichen ist erst eine Folgerung aus den Intervallen. Der Volltest berechnet diese Ausgangsdaten erneut.

Für A und B wähle jeweils den Vektor y aus der folgenden Tabelle. Die ganzen Tabelleneinträge sind spaltenweise durch den genannten Nenner zu teilen. Alle fehlenden Einträge sind null. Bei N26 ist y₂₄ = y₂₃. Bei N25 ist 24 bereits der Endpunkt T mit y_T = 0.

| Ereignis | A N25 | A N26 | B N25 | B N26 |
|---|---:|---:|---:|---:|
| Nenner | 100 | 100 | 10 | 10 |
| 0 | 80 | 80 | 0 | 0 |
| 1 | 100 | 100 | −10 | −10 |
| 2 | 100 | 100 | −50 | −50 |
| 4 | −307 | −319 | −285 | −299 |
| 5 | −18 | −19 | −285 | −214 |
| 6 | −341 | −348 | −235 | −202 |
| 11 | −521 | −522 | 107 | 120 |
| 12 | −90 | −89 | −113 | −96 |
| 13 | 64 | 66 | 79 | 69 |
| 14 | −18 | −19 | −25 | −24 |
| 15 | 77 | 76 | −142 | −141 |
| 16 | −46 | −53 | −230 | −247 |
| 17 | 524 | 537 | 63 | 81 |
| 19 | −137 | −147 | −197 | −188 |
| 21 | 121 | 1836 | 208 | 1956 |
| 22 | 144 | 156 | 208 | 200 |
| 23 | 390 | −813 | −268 | −160 |

Jede Kante trägt mit entgegengesetzten Vorzeichen zu den beiden Zeitreaktionen bei. Ziehe die internen Anfangskanten ab. Für U = A bzw. B ergibt sich

    U + Σ_{i∈Z} yᵢ pᵢ = Σ_{j≥3, j∉Z} wⱼ Dⱼ ,
    Dⱼ = Σ_{i≺j} cᵢⱼ (yᵢ−yⱼ)(tⱼ−tᵢ) .

Dabei verschwinden die Multiplikatoren an den Stellern 3 und 7 und an allen vier Ausgängen. Die übrigen inneren Zeitreaktionen ausserhalb von Z sind null. Die Ereignisse in L = {7,8,9,10,T} liegen nach 14 oder 23 und daher zeitlich über 6. Eine Kante von L führt nur zu einem weiteren Element von L und liefert keinen Beitrag. Für j in L darf man deshalb tⱼ durch 6 ersetzen, wenn man den Term σⱼ(tⱼ−6) mit σⱼ = Σᵢ cᵢⱼ(yᵢ−yⱼ) separat berücksichtigt. Bezeichne die so berechneten D-Werte mit Dⱼ°.

Nach Zusammenfassung gleicher Zeitvariablen ist jedes Dⱼ° affin. Die untere Schranke über dem Zeitquader entsteht durch Einsetzen des jeweiligen unteren Endes bei positiven und des oberen Endes bei negativen Faktoren. Bei 23 und 24 erfolgt die Prüfung je Zielgewicht. Das Zulassen unabhängiger Zeitintervalle schwächt allenfalls die Schranke.

| Reihe | N | Minimum der unteren Grenzen für Dⱼ° und σⱼ bei A | Entsprechend bei B |
|---|---:|---:|---:|
| H | 25 | 0,270000 | 3,400000 |
| H | 26 | 0,089161 | 1,400000 |
| G | 25 | 0,080123 | 1,707132 |
| G | 26 | 0,060417 | 0,514897 |

Die Zahlen sind nach unten gerundet. Für beide neuen Kombinationen sind sämtliche benötigten Koeffizienten positiv, auch derjenige bei T. Es reicht daher, den Beitrag des festen Gewichts w₃ = 1/8 zu behalten. Für z = t₃ lauten die zwei Koeffizienten

    D₃(A) = (24/5)z + 9 − b
    D₃(B) = 4z − 9 + 5b .

Mit z ≥ 3,165, den äusseren Grenzen für b und dem Abzug 10⁻⁷ Σ_{i∈Z}|yᵢ| bleiben in allen vier Fällen mindestens 2,773997 bzw. 1,707486 nach Abrundung auf sechs Dezimalen. Damit gelten beide behaupteten strikten Ungleichungen.

Die Faktoren wurden explorativ durch lineare Optimierung und Rundung gesucht. Die Prüfer verwenden nur die ausgewiesenen ganzen Zahlen. Die alte Projektion wird getrennt kontrolliert. Bei ihr kann der Koeffizient von T negativ sein und wird deshalb mit w_T berücksichtigt.

## 4. Ausschlüsse und Konsequenzen

**Zwei gleich gekoppelte Abstände.** Für jede Wahl κ ist A = −κ/5 und B = κ(5+4(b−2)). Die erste Bedingung verlangt κ < −13,865, die zweite κ > 0. Die Hypothese ist für alle reellen κ ausgeschlossen. Dies gilt auch bei einer je Fall anders gewählten gemeinsamen Kopplung. Der Beweis hängt nicht von κ = 1 ab.

**Ein einziger veränderter Platz.** Ändert sich nur δ₀, ist B = 0. Bei einer alleinigen Änderung von δ₁ oder δ₂ fordert A ein positives und B ein negatives Vorzeichen derselben Komponente. Ein einzelner zusätzlicher Beitrag an nur einem der drei Plätze reicht im ganzen erweiterten Bereich nicht aus.

**Geschlossene Anfangswirkung.** Jede differenzierbare Zusatzwirkung allein der drei Zeiten, die unter gleichzeitiger Verschiebung aller drei Zeiten invariant bleibt, hat bei festen übrigen Parametern eine Gradientensumme von null. Dieselbe Folgerung gilt bei jeder anderen Regel mit δ₀+δ₁+δ₂ = 0. Es folgt

    δ₀ < −13,865             aus A
    δ₀ + δ₁ = (5A+B)/4 > 3,893
    δ₂ < −3,893    und    δ₁ > 17,758 .

Die Nullsumme allein ist damit nicht ausgeschlossen. Bei einer separierbaren Wirkung −V₁(t₁−t₀)−V₂(t₂−t₁) müssten V₁′(1) < −13,865 und V₂′(b−1) > 3,893 sein. Der Einfluss der beiden frühen Abstände muss entgegengesetzte Vorzeichen haben. Eine natürliche Erklärung dieser Asymmetrie bleibt offen. Diese Aussage setzt voraus, dass alle Zusatzreaktionen aus dieser Wirkung stammen.

## 5. Für die beiden speziellen Impulsstärken müssen sich alle drei Reaktionen ändern

Hier entfällt die Forderung einer geschlossenen Anfangswirkung. Die Aussage gilt für die besonderen p aus Abschnitt 1. Die Anteile w₁₈(t₁₈−1) aus Schritt 3 folgen aus der Differenz der Reaktionen bei 17 und 20, ohne eine Vorgabe für die drei frühen Reaktionen. Es wird weder ein damaliges Ausschlusskennzeichen noch eine seinerzeit angenommene Lösung verwendet.

Setze R = Σwᵢ und V = Σwᵢtᵢ jeweils über i = 4,5,6,16 sowie L₁₈ = w₁₈(t₁₈−1). Die beiden Identitäten der ersten Zeitzeilen gelten auch bei veränderten Reaktionen.

    δ₀ = 2z − 8V
    2δ₀ + δ₁ = (23z+9)/8 − 16R − 8[L₁₈+w₁₉(t₁₉−1)] .

Mit h = 4,001 gilt V < hR. Aus t₁₉ > 1, z ≤ 3,169 und L₁₈ > 0,6915 für beide Wurzeln über alle 456 Zeilen folgt

    βδ₀ + δ₁ < (23/8−4/h)·3,169 + 9/8 − 8·0,6915 = 49153631/32008000 ,
    β = 2−2/h = 6002/4001 > 1 .

Subtrahiere δ₀+δ₁ > 3,893. Es folgt δ₀ < −4,71348. Mit der Summenschranke und B erhält man für alle 912 Kombinationen die folgenden konservativ gerundeten notwendigen Grenzen.

    δ₀ < −4,71     δ₁ > 8,60     δ₂ < −2,06

Die Zahlen sind Änderungen gegenüber jˢ, keine absoluten J-Werte. Die beiden Zeitwurzeln zählen als Alternativen innerhalb derselben Kombination. Verwendet man anstelle von 0,6915 die jeweilige Einzelgrenze, folgt die stärkere Tabelle. Gerundet wird stets nach aussen.

| d | Zeit bei 18 | δ₀ kleiner als | δ₁ grösser als | δ₂ kleiner als |
|---|---|---:|---:|---:|
| 1/8 | früher | −36,16 | 40,06 | −8,35 |
| 1/8 | später | −4,71 | 8,60 | −2,06 |
| b/8 | früher | −78,68 | 82,57 | −16,85 |
| b/8 | später | −15,77 | 19,66 | −4,27 |

## 6. Reichweite und Prüfverfahren

Der erste Rechenweg über die vollständigen Reaktionsvektoren je Einheitsgewicht verwendet Brüche und ganzzahlige Differenzen. Der zweite baut die Kanten aus der Ordnung mit den sechs Korrekturen separat auf und sammelt die Zeitkoeffizienten direkt mit ganzen Zahlen. Beide vergleichen ihre nach unten gerundeten Minima und Reaktionsschranken für vier Fälle mal drei Projektionen. Beide verwenden die Zeitintervalle der Vorstudie. Der Volltest reproduziert diese Intervalle und alle alten Ergebnisdateien. Dies ist eine interne Rechenkontrolle.

Eine getrennte Rechnung an den 3’210 gerundeten Referenzzentren ergibt 2,4029 < J₀+J₁+J₂ < 3,9624. Sie betrifft nur die gespeicherten Punkte. Die zugehörigen Impulse liegen teils ausserhalb des neuen Testbereichs. Eine positive Summe für jede erdenkliche Fortsetzung folgt daraus nicht. Die Zentren werden weder zum Setzen der neuen Quelle noch zum Beweis der beiden Schranken benötigt.

Kein hier gezeigter notwendiger Test liefert eine hinreichende Fortsetzungsbedingung. Eine autonome Quelle ist offen. Ein nächster Ansatz muss die entgegengesetzte Wirkung der beiden Abstände aus einer schon vorliegenden Anfangsstruktur begründen oder eine weitere, unabhängig präparierte Eingangsgrösse samt Bilanz benennen. Eine nachträgliche Anpassung an die erforderlichen Zahlen wäre keine solche Begründung. P3 bleibt auf HOLD.
