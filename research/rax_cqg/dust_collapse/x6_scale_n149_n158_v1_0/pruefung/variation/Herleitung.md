# N149–N153 · Wann trennen zweite Ableitungen die Ordnungen?

**Bei den Randdaten aus N146 stimmen die beiden Wirkungen als Funktionen der 40 freien Variablen exakt überein.** Ihre Fortsetzungen auf veränderliche Randzeiten lassen sich unterscheiden. Bei stationär nachgeführten Gewichten lässt sich in der geprüften Klasse sogar die gesamte Tabelle der Elternränge aus Reaktionen an alten Orten zurückgewinnen. Die Rekonstruktion ist eine explorative Erweiterung nach der ersten Auswertung.

[Prüfer](test.py) · [Alle Brüche und Matrizen der Gegenüberstellung](Lauf.txt) · [Ausgangspaar N146](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/84982a9bccf90ce07c361fd4c2f0b0d57dfce3e0/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/pruefung/rand/Herleitung.md)

## N149 · Zweite Variation und zulässige Änderungen

Vier Stammorte mit Zeiten −5/4, 0, 1, 2 und Gewichten 1/8 führen zu F bei 3. Auf F folgen zwei getrennte Ketten mit je neun Uhren bei 4 bis 12. Eine neue Spitze bei 13 hat Eltern Aᵢ und Bⱼ mit 5 ≤ i,j ≤ 9. Die positiven und die negierten negativen Koeffizienten von (x−1)²(y−1)²(x−y)² geben die beiden Tabellen N der Anzahlen pro Elternpaar an, mit Exponenten i−5 und j−5. Je 18 Spitzen, Mehrfachorte zugelassen. Zunächst bleibt die Ordnung selbst fest.

Für e = (a,b) mit a ≺ b sei dₑ = Einheitsvektor b minus Einheitsvektor a, τₑ = dₑᵀt und cₑ = cₘ für m strikte Zwischenorte, c = (1,−9,16,−8), sonst null. Die vollständige N146-Wirkung mit z = 1062/137 ist

    D_b = Σ_{e→b} cₑ τₑ²
    S = Σ_b [1024(w_b−1/8)² − w_b(19+zD_b)/2].

Es summieren alle vergleichbaren Paare. Nur die Zeiten U = (F,A₁,B₁) und die 37 Gewichte J ausserhalb des Stamms sind frei. Für b in J gilt stationär w_b = 1/8 + (19+zD_b)/4096. Die Zeitordnung und die Gewichtsgrenzen sind strikt, daher ist lokal jede Variation in diesen 40 Koordinaten erlaubt. Beide Ordnungen liefern S = 13208915799/38438912 und alle freien Ableitungen null. Die übrigen Ableitungen sind Randreaktionen.

Für Zeitänderungen h und Gewichtsänderungen v liefert zweimaliges Ableiten

    δ²S = −z Σ_{e→b} cₑ [w_b(dₑᵀh)² + 2v_b τₑ dₑᵀh] + 2048 vᵀv
    A = −z Σ_{e→b} cₑ w_b dₑdₑᵀ,    B[:,b] = −z Σ_{e→b} cₑ τₑ dₑ
    H82 = [[A, B], [Bᵀ, 2048 I₄₁]].

Hier und bei A umfasst die Summe auch alle Zielorte b. Der quadratische Taylorterm ist δ²S/2. H78 entfernt die vier Stammgewichte. Hf ist der Hauptblock von H82 auf U und J.

**Identität auf dem gesamten freien Raum.** Alte Summanden bleiben unverändert, weil die neuen Orte maximal sind. Für jede Spitze mit Elternrängen i,j sind die einzigen beitragenden Uhren die Spitze selbst und die letzten vier Vorgänger je Arm bis einschliesslich des jeweiligen Elternorts. Der früheste dieser Ränge ist 2. Sämtliche beteiligten Uhren sind vorgegeben. Damit bleibt D = 2(i+j)−74 selbst bei beliebigen Änderungen von U konstant. Wegen P(t,t) = 0 sind die Anzahlen je Rangsumme in beiden Varianten gleich. Ordnet man die neuen Gewichtsvariablen nach Rangsumme zu, stimmen beide eingeschränkten Polynome für alle freien Gewichte und Zeiten überein. Auch die zulässigen Bereiche stimmen überein. Die Ungleichungen zu den neuen Spitzen betreffen ausschliesslich feste Zeiten. Damit versagen hier auch höhere Variationen ausschliesslich freier Felder als Trennmerkmal.

## N150 · Spektrale Unterscheidbarkeit

Das Trägheitstripel zählt positive, negative und verschwindende Eigenwerte, in dieser Reihenfolge. Alle Zahlen folgen aus symmetrischer rationaler Elimination. Ist ein Diagonaleintrag null, werden Koordinaten vertauscht oder zwei Koordinaten durch gleichzeitige Zeilen- und Spaltenaddition kombiniert. Diese Kongruenzen bewahren die Trägheit und hier auch die Determinante. Ein verbleibender Nullblock liefert die Nullzahl.

| Matrix | I | II | Variationen |
|---|---|---|---|
| H82 | 45, 36, 1 | 46, 35, 1 | Alle Felder einschliesslich Stamm |
| H78 | 41, 36, 1 | 42, 35, 1 | Alle Uhren, Gewichte J |
| A | 15, 16, 10 | 15, 14, 12 | Alle Uhren, Gewichte fest |
| E | 4, 36, 1 | 5, 35, 1 | Alle Uhren, Gewichte J stationär |
| Hf | 37, 3, 0 | 37, 3, 0 | N146, gemeinsame freie Felder |
| A₃ | 1, 1, 1 | 1, 1, 1 | Nur U, Gewichte fest |
| K | 0, 3, 0 | 0, 3, 0 | Nur U, Gewichte J stationär |

Als zusätzliche Kontrolle in den angegebenen Koordinaten stimmen Spur und Spur des Quadrats von H82 überein. Für die Differenz I minus II gilt

    Δtr(H82³) = −64800911715890848354413 / 887428323819338596352.

Die gleiche Differenz entsteht bei A. Bei E trennt bereits Δtr(E²) = −221548248882125401167 / 23086718058496. Umbenennungen permutieren die Koordinaten. Allgemeine Koordinatenskalierungen können die Spurwerte ändern. Die Trägheit bleibt bei invertibler linearer Umparametrisierung erhalten. Die Reihen mit variablen Randuhren sind Diagnosen an einem gehaltenen Zustand, der dort im Allgemeinen kein kritischer Punkt ist.

## N151 · Stationäre Nachführung

Die linearisierte Gewichtsbedingung ergibt v_J = −B_Jᵀh/2048 mit B_J = B[:,J]. Einsetzen liefert das Schur-Komplement E = A − B_J B_Jᵀ/2048 und K = E[U,U]. Die Hilfsmatrix G im Laufprotokoll eliminiert formal alle 41 Gewichtskomponenten im quadratischen Teil, auch die vier vorgegebenen. Sie dient der Trägheitskontrolle für H82.

Bei gemeinsamer Verschiebung von A₉ und B₉ betrachten wir jeweils die Summe der Zeitreaktionen der Ausgangsgruppe s = i+j. Division durch z W_s mit W_s = z(2s−11/2)/4096 erfolgt am Ausgangspunkt. Eine Spitze mit einem Elternrang 9 liefert eingefroren z W_s pro Kontakt. In ihrer Gewichtsspalte hat die Enduhr den Eintrag z und die Spitze 2z. Die stationäre Antwort wird deshalb pro Kontakt mit 1−2z/(2048 W_s) multipliziert.

| Rangsumme | I fest | II fest | I nachgeführt | II nachgeführt |
|---|---:|---:|---:|---:|
| 12 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 |
| 14 | 2 | 0 | 74/45 | 0 |
| 15 | 0 | 4 | 0 | 164/49 |
| 16 | 2 | 0 | 90/53 | 0 |

### Explorativ · Rekonstruktion aus alten Uhren

Halte für diesen Versuch alle übrigen Zeiten fest und führe die 37 Gewichte stationär nach. Für die Ränge k,l = 5 bis 9 der alten Arme seien E_AB die 25 Kreuzableitungen E[Aₖ,Bₗ] und Lₖᵢ = (10−k)c_{i−k}. Es gilt

    A_AB = 0,     E_AB = −(z²/2048) L N Lᵀ,     det L = 5·4·3·2·1 = 120.

Die alten Arme sind unvergleichbar. Nur Spitzen sind gemeinsame Nachfolger mit einer Gewichtsspalte, die beide Arme berührt. Die Beiträge von Aₖ und Bₗ in der Spalte einer Spitze (i,j) sind zLₖᵢ und zLₗⱼ. Summation liefert die Formel. Die obere Dreiecksmatrix L ist invertierbar, damit bestimmt dieser Block N eindeutig. Der Prüfer gewinnt alle 25 Einträge je Variante aus den errechneten Reaktionen durch Rückwärtseinsetzen zurück. Die Aussage setzt die vorgegebene Gabel, die Schichtregel, die Ausgangszeiten und die Beschränkung der Elternränge voraus.

Schon ein Eintrag genügt beim geprüften Paar. In Zeile 9 von N stehen (1,0,1,0,0) bzw. (0,2,0,0,0). Mit dem Zeilenvektor 5·(1,−9,16,−8,0) von L bei Rang 5 folgt

    (2048/z²) E[A₉,B₅] = −85 bzw. +90.

Wer auch U stationär nachführt, erhält bei allgemeinen Randreaktionen zusätzlich die Korrektur −E[:,U] K⁻¹ E[U,:]. Für die obigen Enduhrtests und den Eintrag A₉,B₅ verschwindet sie, weil E[A₉,U] und E[B₉,U] null sind. Der vollständige 25er-Test verwendet festgehaltenes U.

Diese Antworten vergleichen benachbarte stationäre Lösungen. Dazu gehören Änderungen an alten Randuhren bei festgehaltener Erweiterung. Der Modellansatz enthält keine Evolutionsgleichung für die Gewichte, keine Relaxationszeit und keinen retardierten Messprozess für diese Auswertung. Eine Signalübertragung zwischen unvergleichbaren Orten folgt daraus nicht.

## N152 und N153 · Stabilität und Determinanten

Mit eingefrorenen Gewichten gilt A₃ = a [[0,1,1],[1,0,0],[1,0,0]] mit a = 27914139/38438912. Die Differenzrichtung (0,1,−1) ist null. Das Ersetzen der Gewichte durch die stationären Werte entfernt diese Entartung. K ist strikt negativ definit, also ist die stationär reduzierte Zeitwirkung lokal maximal. Die Gewichtsrichtungen allein sind strikt positiv. Hf ist ein Sattel mit Signatur 37−3 = 34. Beide Varianten haben exakt

    det K = −4850605697433272198280712917 / 3549713295277354385408,
    det Hf = 2048³⁷ det K.

Das folgt aus quadratischer Ergänzung im positiven Gewichtsblock. Beide Varianten besitzen gleichen Betrag des lokalen Gaußfaktors bei gleichem Mass und identischer Vorschrift für die Integration. Die Trägheit prüft die statische Krümmung. Für Aussagen über zeitliche Stabilität fehlen kinetische Terme oder eine festgelegte dynamische Fortschreibung.

Bei den vollständigen Uhrvektoren ist die gemeinsame Zeitverschiebung eine Nullrichtung. In H82, H78 und E ist sie die einzige. A hat weitere Nullrichtungen. Diese Matrizen haben Determinante null. Das Festhalten des N146-Randes schliesst die gemeinsame Verschiebung aus. Zusätzliche Nullrichtungen der anderen Probleme dürfen ohne Begründung weder als Eichung entfernt noch in einen Amplitudenvergleich übernommen werden.
