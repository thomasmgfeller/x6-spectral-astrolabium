# Welche Anfangsdaten lassen eine Fortsetzung zu?

X6 · CST-DUST · Autonomie 3 · Interne Modellprüfung vom 14. Dezember 2026

## 1. Präzise Fragestellung

Schritt 2 gab an den 1’070 Referenzmittelpunkten eine lokale Eindeutigkeitsaussage für sieben bekannte Eingangsgrössen bei festem Endgewicht. Daraus folgt weder, dass man diese Grössen vor der Lösung herstellen kann, noch dass der so entstandene Zustand später einen frei wählbaren Eingriff zulässt.

A prüft eine neue Anfangsregel. B startet unabhängig davon bei den bereits bekannten stationären Familien. In B sind die sieben Eingangswerte jeweils die Werte der gewählten Referenzlösung. Sie dürfen von Familie zu Familie und entlang jeder Familie verschieden sein. Keine der Referenzlösungen wird als Erfolg der neuen Anfangsregel gezählt.

### Modell und Voraussetzungen

Verwendet wird Variante A von Etappe 2.15 bei nominellen Sollzeiten mit dem offenen Schnitt aus Schritt 2. E ist die transitive strikte Ordnung in Vorstudie/Eingaben/Modell.json für N = 25 oder 26. T = N−1. Alle Zeiten sind relativ zu Ereignis 0, alle Zahlen dimensionslos. Für jeden Pfeil i ≺ j gilt tᵢ < tⱼ. Bei r Ereignissen strikt zwischen i und j ist cᵢⱼ der Eintrag mit Index min(r,4) der Liste (1,−9,16,−8,0), beginnend bei Index null. Auf (15,16), (16,18), (17,18), (18,7) wird jeweils ε = 10⁻¹¹ abgezogen. Auf (22,7) wird 89/8 abgezogen, auf (22,21) wird 19969/256 addiert.

    fᵢⱼ = cᵢⱼ wⱼ (tⱼ−tᵢ)
    Gⱼ = Σ_{i≺j} cᵢⱼ (tⱼ−tᵢ)
    Fⱼ = 19 + Σ_{i≺j} cᵢⱼ (tⱼ−tᵢ)²
    Jᵢ = Σ_{i≺j} fᵢⱼ − wᵢ Gᵢ

J ist die Kantenreaktion der Zeitgleichung. Eine Identifikation mit Massendichte oder Staubstrom ist nicht begründet.

- t₀ = 0, t₁ = 1, t₂ = b = 2 + k/2²¹. Die Gewichte 0 bis 3 sind 1/8. Das positive Gewicht bei 7 bleibt auf dem Modellwert, w_T = 2⁻²⁰. Für Z = (15,17,20,22) gilt wᵢ = 0, für alle anderen Plätze 0 < wᵢ < 1.
- Vorgegeben sind drei Gesamtreaktionen J₀, J₁, J₂ und vier Impulse pᵢ auf Z. Dort gilt Jᵢ = pᵢ und tᵢ = τᵢ + (pᵢ + Σ_{j∈Z} pⱼ)/K. Die nominalen Werte τ aus Modell.json erfüllen τ₁₇ = τ₂₀. K = 2ᵐ.
- J₃ = 2²¹(t₃−19/6) − (W−2048), J₇ = 2²¹(t₇−7). Das Stellwort W verändert die Sollzeit bei 3. Alle übrigen inneren J verschwinden. Fⱼ = 0 für j ∈ {4,5,6,11,12,13,14,16,18,19,21,23} und bei N = 26 auch für 24.
- Die vier Ausgänge B = (8,9,10,T) tragen keine Forderung J = 0 oder F = 0. Zeiten an allen vier und Gewichte an 8,9,10 dürfen sich ändern. Insbesondere wird in A und für die gesuchte Alternative in B keine Endzeit vorgeschrieben. Nur die historischen Referenzen in B verwenden ihre ursprünglichen Randwerte.
- H umfasst k = ±1,…,±32 und G umfasst k = ±1,…,±6. A prüft m ∈ {21,32,40} und beide Impulsstärken auf dem vollständigen Produktgitter. Der erweiterte Ausschluss gilt für jedes K ≥ 2²¹ auf denselben k-Werten. Die Reihen und Ordnungen sind vorgegebene Modellinformationen. Auch die Sollzeiten stammen aus der Vorstudie. Ihre eigenständige physikalische Erzeugung wird hier nicht behauptet.

## 2. A · Erzeugung der Eingänge

Auf dem Anfang {0,1,2} sind die drei Flüsse 1/8, −9b/8 und (b−1)/8. Die neue Regel verlangt, dass die internen Reaktionen dieses Anfangs zugleich die gesamten Reaktionen in der Fortsetzung sind.

    jˢ = ((1−9b)/8, (b−2)/8, (8b+1)/8)
    ΔJᵢ = Jᵢ − jˢᵢ,   i = 0,1,2
    p = (0, −εd/2, εd/2, 0),     d = 1/8 oder b/8.

Die Forderung ΔJ = 0 ist eine zusätzliche Hypothese. Aus der Kenntnis der drei Zeiten und Gewichte allein folgt sie nicht. Die beiden Impulsstärken verwenden das frühe Gewicht mal den Abstand 0→1 bzw. 0→2. Die Orientierung folgt aus der bekannten Kopplungsdifferenz. Das Programm quelle.py braucht hierzu weder Modell.json noch eine gespeicherte Geschichte, W, eine Zweigwahl oder einen Endwert. Es erzeugt 456 Gitterzeilen, darunter wiederholte Siebentupel, weil m und die Reihe die Quelle nicht direkt verändern. Mit den beiden Ordnungen ergeben sich 912 Kombinationen. Diese Zählung liefert keine statistisch unabhängigen Stichproben.

Das Verfahren ist explorativ. Die Vorarbeiten und Grössenordnungen waren bekannt. Plan.md und Start.csv wurden vor der vollständigen Auswertung erstellt. Der spätere Test aus Abschnitt 4 ist in Zusatz.md ausgewiesen. Die Prüfsummen belegen die Identität der Dateien. Eine unabhängige Zeitstempelung oder verblindete externe Vorregistrierung liegt nicht vor.

## 3. Erste notwendige Bedingung ohne Einschränkung von W

Sei g = Σⱼ c₂₀,ⱼ wⱼ. Der Vergleich beider Kopplungslisten liefert |g| ≤ 67 und

    (1+g/K)(p₂₀−p₁₇) = ε w₁₈ (t₁₈−t₁₇).

Der Nullstart ist unmöglich, da die rechte Seite strikt positiv ist. Für unsere beiden Vorgaben folgt w₁₈ = d(1+g/K)/(t₁₈−t₁₇).

Schreibe z = t₃. Bei 4,5,6 ist die Gewichtsgleichung jeweils dieselbe lineare Gleichung in der gesuchten Zeit s.

    D(z) s = N(z),    D(z) = 2z + 32 − 18b,    N(z) = z² + 35 − 9b².

Für z > b ist N(z) > 0 und deshalb D(z) > 0. Alle drei Zeiten sind gleich. Die Ordnung verlangt N(z)−zD(z) > 0. Diese nach unten geöffnete Parabel ist bei 4 negativ und fällt ab dort. Somit z < 4. Für 3 ≤ z < 4 ist N(z)−5D(z) negativ, denn es ist bei 3 negativ und die Ableitung ist 2z−10. Also s < 5 in diesem Bereich. Die lokalen F-Zeilen bei 16 und 19 lassen jeweils genau eine Zeit nach ihren Vorgängern zu, mit t₁₆ < 5. Bei 18 bleiben beide Wurzeln zulässig.

Setze A = Σ wᵢ und V = Σ wᵢ tᵢ jeweils über 4,5,6,16. Aus den ersten beiden Reaktionen folgt

    ΔJ₀ = 2z − 8V
    2ΔJ₀ + ΔJ₁ = (23z+9)/8 − 16A − 8[w₁₈(t₁₈−1) + w₁₉(t₁₉−1)].

Für ΔJ₀ = ΔJ₁ = 0 muss V = z/4 sein. Bei z ≤ 3 liefert A > 0 die strikte Schranke w₁₈(t₁₈−1) < 78/64. Für 3 < z < 4 gilt A > V/5 = z/20. Dann ist die obere Schranke (23z+9)/64 − z/10 ebenfalls kleiner als 78/64 = 1,21875.

| d | Zeit bei 18 | Einschluss für w₁₈(t₁₈−1) | Ausgeschlossen vor der Zusatzprüfung |
|---|---|---|---|
| 1/8 | früher | [2,6579, 3,4560] | 228 von 228 |
| 1/8 | später | [0,6915, 0,7186] | 0 von 228 |
| b/8 | früher | [5,3158, 6,9119] | 228 von 228 |
| b/8 | später | [1,3830, 1,4371] | 228 von 228 |

Die Rechnung ist für beide Ordnungen identisch. Die spätere Wurzel für d = 1/8 erfüllt diese eine Schranke. Über die Existenz einer Lösung entscheidet sie damit noch nicht.

## 4. Nachträglicher gemeinsamer Ausschluss

Zusätzlich sei 0 ≤ W ≤ 4096. Das bewusst gewählte Testintervall umfasst alle Stellwörter der Vorstudie. Der folgende Beweis braucht keine Beispiele aus Zentren.jsonl. Er verwendet die beiden Graphen und die Modellvorgaben für τ. Er gilt für die 456 Startzeilen und getrennt davon für beliebige vier Impulse mit |pᵢ| ≤ 10⁻⁷ bei K ≥ 2²¹.

### 4.1 Einschluss ohne Vorgabe eines Endwerts

Für den erweiterten Bereich reicht |tᵢ−τᵢ| ≤ 5·10⁻⁷/2²¹ an allen vier Kanalplätzen. Für jedes k werden die Zeitwurzeln zu F₁₆, F₁₈, F₁₉, F₂₁ eingeschlossen. Beide zulässigen Wurzeln bei 18 und bei 21 sind in den Intervallen enthalten. Es gibt keine Fensterselektion. Je Reihe werden gemeinsame äussere Intervalle gebildet.

Für eine Zeile Fⱼ(x) = a x² − 2B x + C gilt a = Σ cᵢⱼ, B = Σ cᵢⱼ tᵢ und C = 19 + Σ cᵢⱼ tᵢ². Bei a = 0 wird die lineare Gleichung gelöst. Andernfalls verwendet das Programm die beiden Wurzeln (B ± √(B²−aC))/a. Für B mit festem Vorzeichen wird die jeweils auslöschungsgefährdete Wurzel gleichwertig als C/(B ± √(B²−aC)) mit entgegengesetztem Vorzeichen im Nenner ausgewertet. Die Ganzzahlwurzel auf einem 10⁻⁶⁰-Raster schliesst die Quadratwurzel nach aussen ein. Alle übrigen Schritte verwenden Brüche und äussere Rasterung.

Aus F₁₃ und z < s < t₁₃ folgt

    19 = 8(t₁₃−z)² − 3(t₁₃−s)² > 5(t₁₃−z)².

Damit s < t₁₃ < 6. Für 11 und 23 sind alle nötigen Vorgänger nach oben beschränkt. Für 11 bei x = 25 sowie 23 bei x = 30 prüft das Programm a > 0, ax > B_max und ax²−2B_max x+C_min > 0. In beiden Fällen liegt rechts davon keine Nullstelle. Bei N = 26 hat 24 dieselben Vorgänger und Koeffizienten wie 23. Aus der Zeile bei 3 folgt nun

    |J₃| < 3·6 + 16·25 + 8·6 + 2·8·30 + 26·4 = 1050,
    |z−19/6| ≤ (2048 + 1050)/2²¹.

Das Intervall [3,165 bis 3,169] überdeckt alle z. Es wird lückenlos in 100 Teilintervalle zerlegt. Auf jedem davon werden nacheinander die Wurzeln bei 4,5,6,11,12,13,14,23 eingeschlossen und alle jeweils früheren Wurzeln anhand der strikten Ordnung ausgeschlossen. Es folgt t₁₄ > 6 und t₂₃ > 6. Damit liegen alle Zeiten in L = {7,8,9,10,T} über 6. Die Zahl 6 dient ausschliesslich als untere Schranke.

### 4.2 Ein überprüfbares Vorzeichen

Für die lineare Kombination der J-Zeilen verwende die folgenden ganzen Zahlen. Nicht aufgeführte yᵢ sind null.

    i     0   1   2     4     5     6    11    12   13    15    16   18   19   21    23
    yᵢ    2   3  −9  −139  −135  −139   −19  −127   43   −39  −112  −24  −15  432  −189

Nur bei N = 26 kommt y₂₄ = −189 hinzu. Die Multiplikatoren wurden mittels linearer Optimierung an gerundeten Beispielen gesucht. Für die Kontrolle reicht der angegebene Vektor aus.

Wegen der entgegengesetzten Reaktionen jeder Kante und nach Abzug der drei internen Anfangsflüsse gilt exakt

    P = 2ΔJ₀ + 3ΔJ₁ − 9ΔJ₂ − 39p₁₅
      = Σ_{j≥3, j∉Z} wⱼ Dⱼ(t),
    Dⱼ(t) = Σ_{i≺j} cᵢⱼ (yᵢ−yⱼ)(tⱼ−tᵢ).

Die Steller bei 3 und 7 und die vier freien Randreaktionen haben alle Multiplikator null. Die übrigen verwendeten inneren Zeilen verschwinden mit Ausnahme der Quelle bei 15. Eine Kante von L in eine spätere Zeile hat dort ebenfalls yᵢ = yⱼ = 0. Daher hängt jede D-Zeile für j ∈ L nur über die eigene späte Zeit von L ab. Ersetze darin tⱼ durch 6 und addiere σⱼ(tⱼ−6) mit σⱼ = Σᵢ cᵢⱼ(yᵢ−yⱼ). Bezeichne den so bei 6 ausgewerteten bzw. sonst unveränderten Koeffizienten mit Dⱼ°.

Alle Steigungen σⱼ sowie sämtliche Dⱼ° der Summe ausser D_T° sind grösser als 32. D_T° wird zusammen mit dem festen Beitrag bei 3 kontrolliert. Die Tabelle zeigt abgerundete untere Schranken für den grösseren Impulsbereich.

| Reihe | Ordnung | D₃°/8 + D_T°/2²⁰ |
|---|---|---|
| H | N25 | > 4,046719 |
| H | N26 | > 4,032406 |
| G | N25 | > 4,046640 |
| G | N26 | > 4,032563 |

Die verbleibenden Beiträge sind nichtnegativ. Somit P > 4,03240. Für beide vorgeschlagenen Impulsstärken und unveränderte Anfangsreaktionen wäre P = 0. Alle 912 Kombinationen sind ausgeschlossen. Auch die 228 zuvor offenen Zeilen können bei diesen Voraussetzungen keine Fortsetzung liefern.

Allgemeiner liefert |p₁₅| ≤ 10⁻⁷ die notwendige Bedingung

    14 maxᵢ |ΔJᵢ| ≥ 2ΔJ₀ + 3ΔJ₁ − 9ΔJ₂ > 4,03240 − 39·10⁻⁷ > 4,032.
    maxᵢ |ΔJᵢ| > 0,288     für i ∈ {0,1,2}.

Die Schranke sagt weder, welche der drei Komponenten wie zu ändern ist, noch dass eine grössere Änderung genügt. Der Widerspruch schliesst die getestete Quellenregel aus. Die alte lokale Eindeutigkeitsaussage für geeignete bekannte Eingänge bleibt bestehen.

### 4.3 Gegenrechnung

schluss.py fasst Beiträge je Zielzeit zusammen. gegenprobe.py baut separat die ganzzahligen Kantenlisten mit dem Rechenkern aus Etappe 2.15 auf. Für je ein Einheitsgewicht berechnet es alle eingehenden und ausgehenden Reaktionen direkt, bildet dann das Skalarprodukt mit y und ändert jede Zeit einzeln von ihrer unteren auf ihre obere Grenze. Die Funktion ist bei festen Gewichten affin. Die Summe der negativen bzw. positiven Differenzen liefert daher die exakten Extrema über dem verwendeten Zeitquader. Die späten Steigungen folgen aus einem direkten Schritt von 6 auf 7. An allen acht Zertifikaten stimmen die Koeffizientenintervalle beider Methoden überein. Sie teilen die vorausgehenden Zeitintervalle und die Modellvorgaben. Dies ist eine interne Rechenkontrolle.

## 5. B · Kann W nach dem Start frei gewählt werden?

**Vergleichssatz.** Wähle einen beliebigen Punkt einer der 1’070 nominellen Referenzfamilien mit −1 ≤ e ≤ 1, t_T = 7 + e/16384. Betrachte eine zweite stationäre Lösung mit derselben Ordnung, demselben k, K, denselben Sollzeiten, denselben festen Gewichten und denselben sieben Eingangsgrössen. Der offene Schnitt bleibt erhalten. Bleiben zusätzlich Zeiten und Gewichte bei 15 bis 22 gleich, dann gilt W′ = W. Die Alternative darf beliebig weit entfernt liegen. Für sie wird weder t_T noch ein Intervall für W′ vorgeschrieben.

Die acht genannten Ereignisse sind genau die mit 3 kausal unvergleichbaren Ereignisse in beiden Ordnungen. Ein deterministisches Modell, in dem Zeiten und Gewichte lokale Zustandsgrössen sind und W erst an 3 unabhängig gewählt wird, müsste bei sonst identischen Anfangsdaten eben diese Zustände unverändert lassen. Für eine rein stationäre Aufgabe mit W als vorgegebenem Parameter besteht diese zusätzliche Forderung nicht.

### 5.1 Die ersten beiden Reaktionen fixieren t₃

Setze U = w₄+w₅+w₆ und α = 23/128. Nutze z,s,D,N aus Abschnitt 3. Schreibe h = z′−z. Da die Beiträge aus 15 bis 22 unverändert sind, folgt aus J₀′ = J₀ und J₁′ = J₁

    U′s′−Us = h/4,     U′−U = αh.

Mit D(z′)s′ = N(z′) gilt daher

    0 = (U + αh)(N + 2zh + h²) − (Us + h/4)(D + 2h)
      = h [ αh² + (U+2αz−1/2)h + 2zU + αN − 2Us − D/4 ].

Die Diskriminante des Klammerausdrucks liegt über allen Referenzboxen unter −0,150. Damit ist h = 0 die einzige reelle Möglichkeit. s und U bleiben ebenfalls fest. Der Schritt verwendet keine Linearisierung in h.

### 5.2 Wiedergewinnung von W

1. Bei 11,12,13,14,23 und gegebenenfalls 24 sind die Vorgängerzeiten der Reihe nach bekannt. Die jeweils zweite Wurzel tⱼ−2Gⱼ/a mit a = Σᵢ cᵢⱼ liegt um mehr als 0,121 vor mindestens einem Vorgänger. Die Ordnung erzwingt die Referenzwurzel. 23 und 24 stimmen bei N26 in der Zeit überein.
2. In J₂ ist nur noch −8w₁₁(t₁₁−b) unbekannt. Die Beiträge aus 4,5,6 hängen nur von U ab. Also ist w₁₁ fest.
3. Für jedes j von 23 bis T−1 gilt Jⱼ = 0 und damit wⱼ = w_T(t_T−t₂₃)/G₂₃. Es ist G₂₃ > 19,47. Nach Einsetzen in J₂₁ = 0 ist der Koeffizient von t_T gleich w_T mal [c₂₁,ᵀ + (N−24)(t₂₃−t₂₁)/G₂₃]. Der Betrag der Klammer ist grösser als 8,938. Also sind t_T und die genannten Gewichte fest.
4. J₁₅ = p₁₅ fixiert t₇ über den Term −8w₇(t₇−t₁₅). Die Zeilen 16 und 17 fixieren danach die affine Funktion w₈(t₈−x) jeweils mit Faktor −8 an zwei verschiedenen Stellen t₁₆ und t₁₇. Das positive w₈ und t₈ sind folglich bekannt.
5. Die Zeilen 18 und 19 liefern H(x) = 16w₉(t₉−x) − 8w₁₀(t₁₀−x) an den verschiedenen Zeiten t₁₈ und t₁₉. Das genügt zur Bestimmung von H(t₁₄). In J₁₄ = 0 bleibt nur −w₁₄G₁₄ unbekannt, mit G₁₄ < −11,54. Damit ist w₁₄ fest. Eine Trennung beider Ausgangsgewichte wird nicht benötigt.
6. J₁₁ = 0 bestimmt w₁₂, da t₁₂−t₁₁ > 0,190. In J₄+J₅+J₆ ist der gemeinsame Eingang −U G₄ bekannt. Nur 3w₁₃(t₁₃−s) bleibt offen und t₁₃−s > 0,942. Das legt w₁₃ fest.
7. Jetzt ist J₃ vollständig bestimmt. Die drei Gewichte 4,5,6 treten darin nur über U auf. Da auch z feststeht, ist W = 2048 + 2²¹(z−19/6) − J₃ unverändert.

### 5.3 Reichweite der Berechnung

Für 446 Familien mit N25 und 624 mit N26 werden die 3’210 Anker bei e = −1,0,1 erneut mit den direkten Modellgleichungen geprüft. Die gleichmässigen Einschliessungen stammen aus dem Rechenverfahren der Vorstudie. Die vorkonditionierte Fixpunktabbildung hat in jeder Box eine Verschiebung am Mittelpunkt mit komponentenweisen Schranken bᵢ und eine Ableitung mit Betragsmajorante M. Für den Radiusvektor r wird b + Mr < r geprüft. Daraus folgen Selbstabbildung und Kontraktion in der mit r skalierten Maximumsnorm. Der maximale Quotient (Mr)ᵢ/rᵢ ist kleiner als 0,000974. Die Vorkonditionierung ist regulär, was über den Defekt des approximativen Inversen geprüft wird. Die Ankerabstände bleiben unter 8,71·10⁻²⁵. Die Abschätzungen gelten für das ganze jeweilige e-Intervall. Unter anderem sind t₁₇−t₁₆ > 0,846 und t₁₈−t₁₉ > 0,021.

Als Plausibilitätskontrolle ergibt die direkte Rechnung an den Referenzen 11,19 < 2ΔJ₀+3ΔJ₁−9ΔJ₂ < 103,45. Die Referenzen besitzen also deutlich andere Eingänge als die neue Startregel. Sie werden in A weder zum Setzen der sieben Werte noch für den Ausschluss benötigt.

## 6. Konsequenz

Die untersuchte Regel scheitert am Vorzeichen einer Bilanz. Kleine Impulsanpassungen in der genannten Box können das nicht beheben. Der zweite Satz schliesst für die Referenzen einen bestimmten freien Eingriff bei unverändertem lokalem Zustand aus. Er beweist weder eine physikalische Rückwirkung in die Vergangenheit noch die Unmöglichkeit aller autonomen Quellen.

Der nächste sinnvolle Test ist die Festlegung der Rolle von W und der Gewichte. Bei vorab festem W muss eine eigene Anfangsgleichung die fehlende Reaktion aus verfügbaren Daten erzeugen und die Schranke aus Abschnitt 4 bestehen. Soll W erst später frei wählbar sein und zählen die Gewichte zum lokalen Zustand, benötigt die untersuchte stationäre Vorschrift eine Änderung, bevor weitere Parameterläufe sinnvoll sind. Eine zulässige autonome Quelle oder ein physikalisches Aussenmodell liegt damit weiterhin nicht vor. P3 bleibt auf HOLD.
