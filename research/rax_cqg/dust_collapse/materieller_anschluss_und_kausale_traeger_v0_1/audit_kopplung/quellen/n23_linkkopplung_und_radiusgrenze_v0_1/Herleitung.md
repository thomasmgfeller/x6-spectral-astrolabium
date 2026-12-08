# Eliminierung am terminalen Empfänger

Alle Uhren in den folgenden Gleichungen sind die rohen Archivuhren Y. Das normierte Fenster wird mit Y₂₂ = Y₃ + t(Y₇−Y₃) eingesetzt. Die beiden Kragenpräparationen werden einzeln geprüft. Das rekonstruierte Ereignis 21 ist terminal, sein Gewicht ist positiv. Seine Uhrzeile erfüllt daher G₂₁/w₂₁ = −Σᵢ kᵢ₂₁(Y₂₁−Yᵢ). Für seine Dichtezeile gilt D₂₁=19+Σᵢ kᵢ₂₁(Y₂₁−Yᵢ)². Die Eingangszeilen stammen aus den Intervallkardinalitäten der transitiven Ordnung.

| Empfänger | Vorgänger mit von null verschiedenem Koeffizienten, in derselben Reihenfolge | Koeffizienten |
|---|---|---|
| 16 | 0, 1, 2, 15 | −8, 16, −9, 1−10⁻¹¹ |
| 19 | 1, 2, 15, 16 | −8, 16, −9, 1 |
| 21 | 2, 15, 16, 17, 19, 20, 22 | −8, 16, −9, −9, 1, −9, 1 |

Setze c=(−8,16,−9,1), V=(Y₂,Y₁₅,Y₁₆,Y₁₉), H=Σ cᵢVᵢ, K=19+Σ cᵢVᵢ². Wegen Σcᵢ=0 entfällt in diesem Teil der Dichtezeile das Quadrat von Y₂₁. Mit x=Y₂₁−Y₂₂>0 und gᵢ=Y₂₂−Yᵢ>0 für i=17,20 ergeben sich zwei Identitäten.

    L = G₂₁/w₂₁ = H + 17x + 9(g₁₇+g₂₀)
    D₂₁ = K − 2H Y₂₁ − 9(x+g₁₇)² − 9(x+g₂₀)² + x²

## Überdeckung ohne Innenfeld-Ansatz

Y₀<Y₁₆<Y₇ ist aus der Ordnung erzwungen. Sei a=Y₁₆. D₁₆=0 liefert aus der ersten Tabellenzeile die kausale Wurzel für Y₁₅=a−sqrt(−[19−8(a−Y₀)²+16(a−Y₁)²−9(a−Y₂)²]/(1−10⁻¹¹)). Die Wurzel muss reell sein und Y₂<Y₁₅<a erfüllen. Für U=(Y₁,Y₂,Y₁₅,a) wird D₁₉ wegen Σcᵢ=0 linear. Es gilt 2(ΣcᵢUᵢ)Y₁₉=19+ΣcᵢUᵢ² und a<Y₁₉<Y₇. Bei einem Nulldurchgang des eingeschlossenen Nenners wird nur mit der ursprünglichen Gleichung getestet. Gegebenenfalls geht die ganze zulässige Uhrhülle in die folgende Prüfung ein.

Beide Prüfer zeigen auf allen nach diesen frühen Bedingungen verbleibenden Teilboxen H>−9/4. Wenn L≤1, gilt 0<17x+9(g₁₇+g₂₀)≤1−H=B. Für B≤0 scheidet die Box aus. Sonst gilt x≤B/17 und x+gᵢ≤B/9. Damit folgt

    D₂₁ ≥ K − 2H Y₂₁ − 2B²/9.

Die letzte rechte Seite wird mit Y₂₁ im Intervall Y₂₂+[0,B/17] eingeschlossen. Jede als D₂₁ entschiedene Box hat eine strikte Untergrenze über 1/2. Alle anderen Blätter scheitern bereits an einer frühen Bedingung oder an L≤1. Der Zweierprüfer verwendet nach aussen gerundete Intervalle auf dem Gitter 2⁻⁶⁴ und überdeckt das ganze Ausgangsintervall ohne Lücken.

Die rational rechnende Gegenprobe verwendet Dreierteilung, um −1 verschobene Momente und eigene Wurzelgrenzen auf 10⁻¹². Sie nutzt 9[(x+g₁₇)+(x+g₂₀)]≤18B/17 und x+gᵢ≤B/9. Die Summe der beiden abgezogenen Quadratterme ist im Betrag damit höchstens 2B²/17. Die Resultate beider vollständigen Überdeckungen stehen in Ergebnisse.json. Die Rechnungen überprüfen eine notwendige Alternative. Es wird keine scharfe Grenze für die beiden Restglieder beansprucht.

## Zusätzlicher quadratischer Linkterm

ΔS=λw₂₁x² bedeutet bei der Archivkonvention Gⱼ=−(∂S/∂Yⱼ)/2 und Dⱼ=∂S/∂wⱼ, dass für eine stationäre Lösung gleichzeitig L=λx und D₂₁=−λx² gelten müssten. Aus der Identität für L folgt (17−λ)x=−H−9(g₁₇+g₂₀)<9/4.

* Für λ=−k≤0 folgt L≤0 und D₂₁=kx²≤(9/4)²k/(17+k)²≤(9/4)²/68=81/1088<1/2. Die vorletzte Ungleichung folgt aus (k−17)²≥0.
* Für 0≤λ≤68/13 ist D₂₁≤0 und L≤(9/4)λ/(17−λ)≤1. Der streng positive Nenner und die Monotonie der rechten Seite gelten im gesamten angegebenen Bereich.

Beide Fälle widersprechen der notwendigen Alternative. Die Herleitung liefert keinen stationären Punkt für grössere λ. Radius und Kugelzentrum kommen im getesteten Zusatzterm nicht vor. Selbst eine künftig nachgewiesene stationäre Lösung würde eine eigene materielle Ausleseregel und unabhängige Kalibrierung erfordern.
