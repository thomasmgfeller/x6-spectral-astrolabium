# Die Anfangsreaktionen von N25 und N26 sind getrennt

X6 · CST-DUST · 18. Dezember 2026 · Interner, computerunterstützter Nachweis

## Satz

Es gilt Variante A von [Autonomie 5, § 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/685c8fc21b2bd7860e4ca4f52e8fab20b35cbee3/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/Nachweis.md). Sei q = (Reihe, k, W, K, p) gemeinsam vorgegeben. Sei Sₙ(q) die Menge der Tripel J = (J₀,J₁,J₂), für die in Ordnung N die vollständigen Gleichungen mit den angegebenen offenen Ausgängen eine zulässige Lösung haben.

**Für jedes q des unten festgelegten Bereichs ist der Schnitt von S₂₅(q) und S₂₆(q) leer.** Sind beide Mengen nicht leer, gilt für beliebige Elemente

    maxᵢ |Jᵢ²⁵ − Jᵢ²⁶| > 0,00018962,   i = 0,1,2.

Die Zahl ist eine garantierte Untergrenze. Für ihre Optimalität wird kein Anspruch erhoben. Die Aussage legt keine einzelne Komponente fest, die in jedem Paar verschieden sein muss.

## 1. Modell und Geltungsbereich

Die Ereignisse sind 0 bis T = N−1. Die strikte transitive Ordnung E sowie die Sollzeiten τ sind in Modell.json gespeichert. Für i ≺ j zählt r alle Ereignisse strikt zwischen i und j. Die Grundkopplung cᵢⱼ ist der Eintrag mit Index min(r,4) in (1,−9,16,−8,0) ab Index 0. Bei ε = 10⁻¹¹ wird auf (15,16), (16,18), (17,18), (18,7) je ε abgezogen, auf (22,7) wird 89/8 abgezogen und auf (22,21) wird 19969/256 addiert. An fehlenden Kanten gilt cᵢⱼ = 0.

    fᵢⱼ = cᵢⱼ wⱼ (tⱼ−tᵢ)
    Fⱼ = 19 + Σᵢ cᵢⱼ (tⱼ−tᵢ)²
    Gⱼ = Σᵢ cᵢⱼ (tⱼ−tᵢ)
    Jᵢ = Σⱼ fᵢⱼ − wᵢ Gᵢ

Mit s = 2²¹ gelten folgende Bedingungen.

- In H ist 1 ≤ |k| ≤ 32, in G ist 1 ≤ |k| ≤ 6. Nur k ist hier ganzzahlig. W durchläuft das gesamte reelle Intervall [0,4096]. Es gelten K ≥ s und |pᵢ| ≤ 10⁻⁷ für i aus Z = (15,17,20,22).
- t₀ = 0, t₁ = 1 und t₂ = b = 2 + k/s. Auf jeder Relation gilt strikte Zeitordnung. Für i in Z gilt tᵢ = τᵢ + (pᵢ + Σⱼ∈Z pⱼ)/K und Jᵢ = pᵢ. Die Tabelle erfüllt τ₁₇ = τ₂₀.
- w₀ bis w₃ sind 1/8, w₇ = 786361718748578919257229775609 / (2·10³²) und w_T = 2⁻²⁰. Auf Z verschwinden die Gewichte, sonst liegen sie strikt zwischen 0 und 1.
- Fⱼ = 0 an 4,5,6,11,12,13,14,16,18,19,21,23 und zusätzlich bei 24 für N26. J₃ = s(t₃−19/6) − (W−2048), J₇ = s(t₇−7). Die ersten drei J werden verglichen. Die übrigen inneren J ausser den genannten sind null.
- An 8,9,10,T wird weder F noch J vorgeschrieben. Alle vier Ausgangszeiten und die Gewichte an 8,9,10 dürfen sich in den Ordnungen unterscheiden. Die Rechnung benötigt keine obere Schranke für die Ausgangszeiten.

Das ist die geerbte mathematische Klasse. Die Quelle der sechs Kopplungsänderungen, die Physik der Stellgrössen und eine Messvorschrift für J sind zusätzliche Fragen.

## 2. Zeitbereiche und beide Zweigwahlen

Die Einschliessung in modell.py verwendet nur das Modell. Alle Endpunkte sind rational. Für Fⱼ(x) = A x² − 2B x + C gelten A = Σ cᵢⱼ, B = Σ cᵢⱼ tᵢ, C = 19 + Σ cᵢⱼ tᵢ². Bei A = 0 wird die lineare Gleichung gelöst. Sonst werden beide Wurzeln über ganzzahlig eingeschlossene Quadratwurzeln ausgewertet. Ein algebraisch gleichwertiger Quotient über C vermeidet Auslöschung. Die nach aussen gerundeten Intervalle enthalten alle entsprechenden Werte. Verwerfen durch Zeitordnung erfolgt nur, wenn das gesamte Intervall zu früh liegt.

### 2.1 Grobe Grenzen ohne Endwertannahme

Auf Z überdeckt |tᵢ − τᵢ| ≤ 5·10⁻⁷/s sämtliche Impulse und K. Aus den Vorgängerzeilen 16,18,19,21 folgt je eine zeitlich zulässige Wurzel bei 16 und 19. Bei 18 und 21 bleiben zunächst beide. Das Programm prüft diese Aussagen je Tabellenzeile. Es werden für jede Reihe äussere gemeinsame Grenzen gebildet.

Setze z = t₃. Für z ≥ 4 wäre F₄(x) = 3 + 8(x−2)² − 9(x−b)² + (x−z)² bereits bei x = z negativ und für x ≥ z streng fallend. Denn F₄(z) fällt dort in z und ist schon bei 4 negativ. Daher z < 4. Wegen z < tᵢ < t₁₃ für i = 4,5,6 folgt aus F₁₃ = 0

    19 = 8(t₁₃−z)² − Σᵢ₌₄…₆ (t₁₃−tᵢ)² > 5(t₁₃−z)².

Somit sind t₄,t₅,t₆,t₁₃ < 6. Bei 11 und 23 zeigen die äusseren Vorgängergrenzen für x = 25 bzw. 30 jeweils A > 0, Ax > B_max und Ax² − 2B_max x + C_min > 0. Rechts davon gibt es keine Nullstelle. Die Zeile bei 24 in N26 hat dieselben Vorgänger wie 23. Für J₃ gilt deshalb

    |J₃| < 3·6 + 16·25 + 8·6 + 16·30 + 26·4 = 1050.

Insbesondere liegt z in [3,165 bis 3,169]. Dieser Bereich wird lückenlos in 100 Teile zerlegt. Für jedes Teilintervall werden die Wurzeln an 4,5,6,11,12,13,14,23 in dieser Reihenfolge eingeschlossen. Dabei hat jede Zeile nur eine zeitlich zulässige Wurzel und t₂₄ = t₂₃ in N26. Beide Zweige bei 18 und 21 gehen weiterhin in die äusseren Grenzen ein.

Setze Xᵢ = wᵢtᵢ. Die Gleichungen bei 11,12,14 ergeben durch Isolieren des jeweils negativen Ausgangsterms und Weglassen weiterer negativer Beiträge

    8 X₈  ≤ (16+1+26+8)t₇ < 8·7 t₇,
    8 X₉  ≤ (16·7+1+20+8)t₇ < 8·18 t₇,
    8 X₁₀ ≤ (1+16·18+43+8)t₇ < 8·43 t₇.

Dabei sind 26, 20, 43 die eingehenden absoluten Koeffizientensummen. Die Gleichung bei 7 liefert |J₇| < (7+9·18+16·43+120)t₇ < 1000t₇, damit |t₇−7| < 7000/(s−1000) < 0,0034. Für 8,9,10 genügt die untere Grenze 6,9966. Für T genügt t_T > t₂₃ > 6,35.

### 2.2 Erzwungene Wurzel bei 21

Schreibe ν = N−24, L = w_T(t_T−t₂₃) > 0, x = t₂₃−t₂₁, y = t₂₃−t₁₉, z′ = t₂₁−t₁₉, (a,b′) = (c₁₉,T,c₂₁,T). Das Paar ist (16,−9) bei N25 und (−8,16) bei N26. Geprüft werden 1 < x < 1,5, 0 < y < 1,5, z′ > 0,2, G₂₃ > 19 und |G₂₁| < 0,067.

An 23 und gegebenenfalls 24 ist w₂₃ = L/G₂₃ = w₂₄, wobei die Gleichheit mit w₂₄ nur für N26 gilt. Aus J₂₁ = 0 folgt

    w₂₁ G₂₁ = (b′ + ν x/G₂₃)L + b′ x w_T.

Die Klammer hat Betrag über 8 und Vorzeichen b′. Somit gilt 8L+9w_T < 0,067w₂₁ und G₂₁ ist negativ bei N25, positiv bei N26. Bei positivem Leitkoeffizienten und F₂₁′ = 2G₂₁ erfordert N25 die kleinere und N26 die grössere Wurzel.

### 2.3 Erzwungene Wurzel bei 18

Für H₀(u) = w₇(t₇−u) − 9w₈(t₈−u) + 16w₉(t₉−u) − 8w₁₀(t₁₀−u) gilt

    H₀(t₁₄) = w₁₄G₁₄ < 0,
    H₀(t₁₉) = w₁₉G₁₉ − B₁₉ < 0,
    B₁₉ = z′ w₂₁ + (a−9ν y/G₂₃)L + a y w_T
        > 0,2 w₂₁ − 10L − 12w_T > 0,11 w₂₁.

Die letzte Abschätzung nutzt 10L+12w_T ≤ 4(8L+9w_T)/3. Die Intervalle sichern G₁₄ < −10, G₁₉ < −0,99 und t₁₉ < t₁₈ < t₁₄. Da H₀ affin ist, gilt H₀(t₁₈) < 0. Wegen H₀(t₁₈) = w₁₈G₁₈ + εw₇(t₇−t₁₈) ist G₁₈ < 0. Die frühere Wurzel ist erzwungen. Die Rechnung bestätigt t₁₈ < 5,037 und t₁₇ > 4,846.

### 2.4 Enge Intervalle bei festem Stellwortbereich

Aus 8L < 0,067 und G₂₃ > 19 folgt w₂₃ < 1/2000, ebenso w₂₄ bei N26. An 3 sind die positiven Ausgänge 4,5,6,11 und die negativen 13,23 sowie 24 bei N26. Die drei Zeiten an 4,5,6 stimmen wegen identischer linearer Gleichungen überein. Mit den bereits geprüften Intervallen ergeben die positiven Terme höchstens 3(t₄−t₃)+16(t₁₁−t₃) < 32 und die Beträge der negativen Terme einschliesslich w₃G₃ höchstens 8(t₁₃−t₃)+16(t₂₃−t₃)/2000+G₃/8 < 32. Hier ist G₃ > 0.

Für W in [a,b] genügt daher das Intervall

    19/6 + (a−2048−32)/s ≤ t₃ ≤ 19/6 + (b−2048+32)/s.

Bei festgehaltenen frühen Eingaben und gewähltem Zweig werden die zulässigen Wurzeln als Funktionen von t₃ betrachtet. Ihr Definitionsbereich ist durch die Wurzelprüfung auf allen 100 Teilintervallen gesichert. Da die Wurzeln einfach sind, stimmen die Funktionen an den Übergängen überein. Implizite Differentiation liefert

    dtⱼ/dt₃ = [Σᵢ cᵢⱼ (tⱼ−tᵢ) dtᵢ/dt₃] / Gⱼ.

Die Ableitung bei 3 ist 1. Die unabhängigen frühen Werte sowie 16,18,19,21 haben Ableitung 0. Für 4,5,6,11,12,13,14,23 schliessen die geprüften Nenner und Ableitungsintervalle null aus. Der Reihe nach gelten die Vorzeichen −, −, −, +, −, +, +, −. Die beiden äusseren t₃-Werte und die Intervallhülle der frühen Eingaben genügen damit für die Einschliessung. Bei 8,9,10,T stehen in den Datensätzen Hilfswerte für untere Grenzen. Die beliebig grossen späteren Zeiten werden in Abschnitt 4 erfasst.

## 3. Weshalb gemeinsame Impulse die beiden Lösungen koppeln

Setze d = (p₂₀−p₁₇)/ε und gₙ = Σⱼ c₂₀,ⱼ wⱼ. In den Zeilen 17 und 20 sind die Gewichte null. Die Ausgangskoeffizienten unterscheiden sich nur um ε bei 18. Wegen t₂₀−t₁₇ = (p₂₀−p₁₇)/K gilt durch Subtraktion

    p₂₀−p₁₇ = ε w₁₈(t₁₈−t₁₇) − (t₂₀−t₁₇) gₙ,
    w₁₈(t₁₈−t₁₇) − α gₙ = d,    α = d/K.

Es gilt |gₙ| ≤ 67. Wegen w₁₈ in (0,1) und 0 < t₁₈−t₁₇ < 0,191 folgt 0 < d < 0,191/(1−67/s) < 0,2. Das Intervall für α wird auf [0,1/(5s)] erweitert. Die stärkere Schranke d < 0,08 aus Autonomie 5 wird nicht benötigt.

Beide Ordnungen haben dasselbe d. Die Differenz beider Identitäten verschwindet, selbst wenn die beiden freien Gewichte w₁₈ verschieden sind. Das erlaubt den Vergleich ohne Annahme gleicher unbekannter Zustände.

## 4. Trennung durch Linearkombinationen

Für jedes feste Paar aus Reihe und k und jedes geschlossene W-Teilintervall wird ein eigener Satz rationaler Multiplikatoren verwendet. Bezeichne die beiden Vektoren mit Yᴺ und die zusätzliche Zahl mit m. Auf den Ausgangsstellen 8,9,10,T gilt Yᵢᴺ = 0. Für die ersten drei Stellen gilt Y²⁵ = ℓ und Y²⁶ = −ℓ. Setze m₂₅ = m und m₂₆ = −m. Die Summation aller Kanten liefert exakt

    Σᵢ Yᵢᴺ Jᵢᴺ = Σⱼ wⱼᴺ Σᵢ cᵢⱼᴺ (Yᵢᴺ−Yⱼᴺ)(tⱼᴺ−tᵢᴺ).

Ergänze in jeder Ordnung die mit mₙ multiplizierte Identität aus Abschnitt 3. Die rechte Seite mit d fällt bei der Addition beider Ordnungen weg. Die Gewichtskoeffizienten lauten bei lokal unterdrücktem N

    Dⱼ = Σᵢ cᵢⱼ(Yᵢ−Yⱼ)(tⱼ−tᵢ)
         + mₙ·1{j=18}·(t₁₈−t₁₇) − mₙ α c₂₀,ⱼ.

Die genaue Gleichung für ΔJ = J²⁵ − J²⁶ der drei Anfangsreaktionen wird damit

    ℓ·ΔJ = Σₙ [Σⱼ wⱼ Dⱼ
            − Y₃ (s(t₃−19/6) − (W−2048))
            − Y₇ s(t₇−7) − Σᵢ∈Z Yᵢ pᵢ].

Die Nullgewichte entfallen. An jeder Ausgangsstelle j tritt die dortige Zeit nur in der zugehörigen Zielspalte auf, weil alle von dort ausgehenden Kanten ebenfalls an Stellen mit Y = 0 enden. Ihre Steigung Σᵢ cᵢⱼ(Yᵢ−Yⱼ) ist im Zertifikat strikt positiv. Daher ist das Ersetzen der Ausgangszeiten durch ihre unteren Grenzen für eine untere Schranke gültig. Das gilt auch bei T mit festem positivem Gewicht.

Alle Dⱼ der übrigen freien Gewichte werden als affine Ausdrücke in den Zeitvariablen und α minimiert. Sie sind strikt positiv. Die Beiträge der festen Gewichte 0,1,2,3,7,T und der abgezogenen Stell- und Impulszeilen werden zuerst zusammengefasst. Erst dann wird dieser affine Ausdruck minimiert. Das gemeinsame W, die gemeinsamen p und das gemeinsame α kommen darin jeweils einmal als Variable vor. Bei jeder Zeit wird innerhalb ihrer Ordnung der gesamte Koeffizient ausgewertet. Weitere Abhängigkeiten dürfen für die untere Schranke weggelassen werden.

Sei C die so berechnete Untergrenze für den festen Anteil. Wegen positiver freier Gewichte folgt je Zelle

    ℓ·ΔJ > C > 0,
    ‖ΔJ‖∞ > C / (|ℓ₀|+|ℓ₁|+|ℓ₂|).

Die erste Ungleichung widerspricht ΔJ = 0. Es wird keine globale Konvexität der Lösungsmenge vorausgesetzt. Die numerische Suche nach Y und m ist kein Beweisschritt. Ihre Ergebnisse werden als exakte Brüche eingebracht und jede Ungleichung wird erneut berechnet.

## 5. Ergebnisse und Kontrolle

H wird je k in 16 Intervalle der Länge 256 aufgeteilt, G in 32 Intervalle der Länge 128. Beide Endpunkte sind stets eingeschlossen. Das sind 1’024 + 384 = 1’408 Zertifikate für 76 Datenzeilen. Sie überdecken alle reellen Stellwörter zwischen 0 und 4096. Eine Auszählung von einzelnen W-Werten würde dafür nicht genügen.

| Bereich | Kleinste garantierte Untergrenze für die Maximumsnorm, abgerundet |
|---|---:|
| H | 0,000206365194909632 |
| G | 0,000189622082120051 |
| H, k = 32, 2048 ≤ W ≤ 2304 | 0,000857638306879742 |

Die kleinste berechnete Schranke stammt aus G, k = −5, 0 ≤ W ≤ 128. Die kleinste Konstante C über alle Zertifikate liegt über 0,00032781149. Alle 43’648 freien Spalten und alle 11’264 Steigungen sind grösser als 0,00000999. Für den Referenzfall H, k = 32, W = 2048 ist insbesondere

    ΔJ₀ + 0,661616280973590912 ΔJ₁ − 0,034326249431359464 ΔJ₂
       > 0,001454505280341847.

Bei einem gemeinsamen vorhergesagten Tripel für beide Lösungen müsste nach der Dreiecksungleichung mindestens ein Fehler in der Maximumsnorm über 0,00009481 liegen. Das ist eine deterministische Fehlerschranke unter den Modellannahmen.

**Kontrolle der Nichtleere.** Für H, k = 32, W = 2048, K = s und p = (0,−10⁻¹⁴,+10⁻¹⁴,0) werden die beiden unterschiedlichen Tripel aus Autonomie 5 mit den Originalzentren geprüft. Nach Elimination fester Variablen bleiben 33 bzw. 35 Gleichungen. Für das quadratische System R(x) = 0 ist die zentrale Differenz mit Schritt 1 exakt. Eine gerundete Näherung B an die Inverse wird als rationale Testmatrix verwendet. Für jede Zeile l beschränkt Hₗ die Summe der absoluten Hesse-Einträge, mit 8|c| pro Quadratterm und 4|c| pro Flussterm. Im Würfel mit Radius r = 10⁻²⁸ um das Zentrum x₀ gelten

    e = ‖B R(x₀)‖∞ < 10⁻⁷¹,
    q = maxᵢ [Σⱼ |(I−B R′(x₀))ᵢⱼ| + r Σₗ |Bᵢₗ| Hₗ] < 0,000007,
    e + q r < r.

Somit ist x ↦ x−B R(x) eine kontrahierende Selbstabbildung. B ist invertierbar, da ‖I−B R′(x₀)‖∞ < 1. Der eindeutige Fixpunkt im jeweiligen Würfel löst das System. Alle Zeitabstände auf E sind über 0,09, alle Nichtnullgewichte haben zu 0 und 1 einen Abstand von über 9·10⁻⁸. Die beiden Tripel unterscheiden sich in der Maximumsnorm um 0,01772124. Dieser konkrete Abstand ist keine universelle Untergrenze.

**Zusatztest mit geänderten Impulsen.** Bleiben Reihe, k und W gleich, dürfen aber K und p verschieden sein, steht links ℓ·ΔJ + m(d₂₅−d₂₆). Getrennte Minimierung in α und p liefert C′. Alle m sind positiv. Wäre ΔJ = 0, müsste d₂₅−d₂₆ > C′/m > 0,0000017679 gelten. Also muss (p₂₀−p₁₇) in N25 um mehr als 1,7679·10⁻¹⁷ grösser ausfallen als in N26. Das ist nur notwendig. Eine solche Änderung wäre bereits eine andere Präparation. Der zusätzliche Ecktest mit getrennten W in derselben Zelle lässt noch mehr Freiheit und ergibt die schwächere Grenze d₂₅−d₂₆ > 0,00000099255.

## 6. Reichweite

Das Ergebnis betrifft die gemeinsame Verwendung desselben Tripels für beide Fortsetzungen der offenen Variante A. Es beweist keine Existenz in allen Zellen und keine Eindeutigkeit innerhalb einer Ordnung. Bei festem k ist die interne Reaktion der Anfangskette für beide Ordnungen gleich. Die Trennung gilt daher ebenso für die Zusatzreaktionen nach Abzug dieser internen Reaktion.

Die beiden bekannten Lösungspunkte aus Autonomie 5 haben verschiedene Anfangsreaktionen. Das neue Argument erstreckt diese Unvereinbarkeit auf sämtliche zugelassenen vollständigen Lösungen mit gemeinsamen Eingaben. Eine unabhängig begründete Anfangswirkung könnte eine Fortsetzung ausschliessen oder die Gleichungen ändern. Weder eine physikalische Fernwirkung noch eine autonome Erzeugung des Anfangszustands, ein genereller Ausschluss kausaler Dynamik oder die Identifikation mit der Staubeigenzeit folgen daraus. P3 bleibt auf HOLD.
