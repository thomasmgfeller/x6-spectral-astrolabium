# N112 · Was kostet die Rückkehr nach einem einzelnen Ausschlag?

Ein frei eintreffender Einzelimpuls regt wachsende Moden an. Eine speziell geformte äussere Last kann dagegen eine einzelne Armzeit verschieben und gleich danach die ursprüngliche Folge wiederherstellen. Wir bestimmen die dafür nötige Spannweite. Alle Rechnungen beziehen sich auf den gleichförmigen **Arm ohne Querverbindungen** aus [N102](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/pruefung/uhr/Herleitung.md). Der Stationsgraph mit Querwegen aus N103 verlangt eine eigene Stabilitätsrechnung.

## 1 · Die Quelle als zusätzliche Eingabe

Stamm, Gabel F und A₁ bis A₄ behalten ihre Zeiten. Die Zeile j bestimmt Aⱼ₊₄. Wir betrachten beliebig lange Fortsetzungen, ohne eine zweite Bedingung am fernen Ende. Die t sind dimensionslose Zeitfelder. Im Ansatz mit festen Enden würde man alle freien Zeiten gemeinsam bestimmen. Die Symmetrie der dortigen linearen Antwort liefert keine Aussage über die Stabilität des Anfangswertversuchs.

In Einheiten zk der N102-Wirkung ist die zum Halten der gewählten Zeiten nötige additive Last p die Ableitung der negativen reduzierten Wirkung. Bei linearen Antworten x schreiben wir p auch für den linearen Anteil dieser Last. Mit c = (1, −9, 16, −8), Δⱼᵢ = tⱼ − tⱼ₋ᵢ gilt

    Uⱼ = 137/2 + Σᵢ cᵢ Δⱼᵢ²,   G = Σⱼ Uⱼ²/4,   p = ∇G.
    H = ∇²G,   Σ_{d=−4}^4 h_|d| xⱼ₊d = pⱼ.

Nur die Spalten im Einflussbereich der jeweiligen Ableitung werden benötigt. Die ersten Armzeiten greifen auf die äquidistanten Stammzeiten vor F zurück. Auf dem gleichförmigen Arm ist U = 99/2. Pro Spalte ist der Beitrag zu H gleich 2ggᵀ + UK, mit g = ∇U/2 und K = ∇²U/2. Im [Test](test.py) werden die Beiträge nach ihren Abständen summiert. So erhält man 2h = (14616, −9767, 3315, −1520, 664) ab Abstand null.

## 2 · Klassifikation endlicher rationaler Lastfolgen

Setze P(s) = Σₘ p₁₊ₘ sᵐ, X(s) = Σₘ x₅₊ₘ sᵐ mit m ≥ 0. Bei verschwindenden Anfangsstörungen folgt durch Koeffizientenvergleich

    D X = 2P,   D = (1−s)² Q,
    Q = 664 − 192s + 2267s² − 5041s³ + 2267s⁴ − 192s⁵ + 664s⁶.
    Q/s³ = 664y³ − 192y² + 275y − 4657,   y = s + 1/s.

Die Kubik hat positive Ableitung und genau eine reelle Nullstelle zwischen 1 und 2. Jedes der beiden nichtreellen y liefert ein reziprokes Paar mit je einer Nullstelle innerhalb und ausserhalb des Einheitskreises. Ein verbleibender Pol im Inneren erzwingt exponentielles Wachstum entlang einer Teilfolge. Das folgt aus dem Konvergenzradius der Potenzreihe.

Jetzt kommt die Beschränkung auf rationale Lasten ins Spiel. Modulo 7 behält Q Grad sechs. Der Test dividiert durch alle 7 + 49 + 343 = 399 normierten Polynome der Grade eins bis drei über dem Restklassenkörper. Keines teilt Q. Jede Zerlegung hätte einen Faktor vom Grad höchstens drei. Wegen der Irreduzibilität modulo 7 ist Q auch über den rationalen Zahlen irreduzibel. Deshalb muss ein rationales P, das auch nur einen der inneren Pole aufhebt, durch ganz Q teilbar sein. Q(1) = 437. Der Doppelpol bei 1 verlangt für beschränktes x noch eine weitere Nullstelle von P.

| Gewünschte Antwort aus Ruhe | Notwendiger und hinreichender Teiler von P | Kleinste Spannweite |
|---|---|---:|
| Kein exponentieller Anteil, lineare Drift erlaubt | Q | 7 |
| Beschränktes x, konstanter Rest erlaubt | (1−s)Q | 8 |
| x nach endlich vielen Schritten wieder null | D | 9 |

Die Spannweite zählt alle Positionen vom ersten bis zum letzten von null verschiedenen Eintrag einschliesslich möglicher Lücken. Sie gilt für eine endliche, nichtverschwindende Gesamtlast. Für reine Zeitdifferenzen kann schon ein linearer Gang beschränkte Differenzen ergeben. Irrationale Lasten sind von der Teilbarkeitsaussage ausgenommen.

Normiert auf p₁ = 1 liefert P = (1−s)Q/664 den konstanten Versatz 1/332 ab A₅. P = D/664 liefert nur x₅ = 1/332. Beide Folgen können nach Eingang des ersten Impulses aus einem Speicher ausgegeben werden, sofern die folgenden Gesamtlasten frei gesetzt werden dürfen. Dagegen gilt für P = 1 bereits 85 379 950 < |x₃₆| < 85 379 951. Zwei Lösungen mit gleichem Anfang und einem beliebig spät einsetzenden **einzelnen** Unterschied in der Last können daher auf unbegrenztem Horizont nicht beide beschränkt bleiben. Ihre Differenz ist eine verschobene, skalierte Impulsantwort. Das Argument gilt auch für beliebige gemeinsame Anfangswerte der linearen Rekursion.

## 3 · Exakte Rückkehr in der nichtlinearen Wirkung

Nun sei die tatsächliche Zeitänderung nur an endlich vielen Orten von A₅ an ungleich null. Jede der vier Abstandsänderungen pro Spalte habe Betrag höchstens e = 1/256. Für die gemischte Ableitung zwischen j und j+4 trägt einzig die Spalte j+4 bei. Dort gilt mit g aus Abschnitt 1

    H_{j,j+4} = 8U + 2 gⱼ gⱼ₊₄,
    U ≥ 99/2 − 198e − 34e²,
    |gⱼ| ≤ 32 + 8e,    |gⱼ₊₄| ≤ 1 + 34e.

Denn Σ|cᵢ| = 34, Σ i |cᵢ| = 99 und Σ i cᵢ = −1. Damit ist H_{j,j+4} > 300 auf der gesamten geraden Verbindung zur Referenz. Die Gleichung für den jeweils neuesten Wert bleibt lokal eindeutig lösbar.

Seien i und k die erste und letzte geänderte Position. Die Lastzeile i−4 sieht nur die Änderung bei i, die Zeile k+4 nur jene bei k. Integration der strikt positiven gemischten Ableitung entlang der Verbindung zeigt, dass beide Lasten von null verschieden sind. Ausserhalb dieses Bereichs bleibt die Last null. Die Lastspanne übertrifft die Änderungsspanne somit **exakt um acht Positionen**, auch für reelle Änderungen. Ein vorzeitiger Abbruch des Arms mit offenen Endreaktionen wäre eine andere Randbedingung.

Für t₅ = 8 + 1/256 und alle übrigen Referenzzeiten wertet der Test die vollständige Ableitung ∇G an A₁ bis A₉ in Brüchen aus. Die neun Lasten im [Protokoll](Lauf.txt) summieren sich zu null. Die Nachbarzeiten bleiben geordnet und die Gewichte werden mitvariiert. Aus den Lasten bei ±δ und ±δ/2 rekonstruiert der Test den linearen Koeffizienten des kubischen Lastpolynoms exakt und vergleicht ihn mit D/2. Die nichtlinearen Lasten unterscheiden sich vom bloss skalierten linearen Muster.

## Entscheidung

Die unveränderte lineare Fortschreibung ist für freie äussere Einzelimpulse instabil. Die geformte Last realisiert einen ausgewählten Verlauf auf bekannter Referenz. Selbst ein geringfügiger unkompensierter Restimpuls regt im linearen Versuch wieder wachsende Moden an. Weder eine Stabilisierung beliebiger Anfangsfehler noch ein selbständiger physikalischer Erzeuger der Lasten ist damit gefunden. Eine Bilanz der Wirkungsableitungen ersetzt keine Energiebilanz des Erzeugers. Das lineare Wachstum beweist keinen beliebig grossen Ausschlag des nichtlinearen Modells. Alle Prüfungen sind projektintern und explorativ.
