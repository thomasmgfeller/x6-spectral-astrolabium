# N46 · Was die Endlasten genau verraten

## Festgelegte Familie

Die sechs Arme tragen je die Skalenzeiten u = (17,32,48,56), optional über einer gemeinsamen Wurzel bei 0. Ein einfacher Graph G auf den sechs Armen gibt eine einzige neue Schicht vor. Jedes Paar in G erzeugt genau ein maximales Kind bei 64 über beiden Spitzen. Alle Kinder sind paarweise unvergleichbar. Die alten Zeiten und Gewichte bleiben Randdaten.

N45 verwendet t = hu mit h² = 19/3528, b = 1/8, k = 2048. Für i vor j liefert die Zahl der strikt dazwischenliegenden Ereignisse den Koeffizienten cᵢⱼ aus (1,−9,16,−8,0,0,…). Für andere Paare gilt cᵢⱼ = 0. Verglichen wird

    I = gD + M + A,                     D = N − Σᵢⱼ cᵢⱼ,
    M = −Σⱼ wⱼ Fⱼ/2,                    A = k Σⱼ neu (wⱼ−b)²/2,
    Fⱼ = 19 + h² Σᵢ cᵢⱼ (uⱼ−uᵢ)².

Nur die neuen Uhren und Gewichte werden frei variiert. Der Zusatz A auf dieser Schicht bleibt eine Modellannahme.

## Aussage und Beweis

Bei explizit identifizierten alten Armen stimmen Wirkungsanteile und sämtliche alten Uhrreaktionen zweier solcher Erweiterungen genau dann überein, wenn die Gradvektoren gleich sind. Bei beliebig umbenennbaren Armen genügt und erfordert dies Gleichheit der sortierten Gradfolgen. Das betrifft ausschliesslich die Vergleichsdaten, nicht die Isomorphie der Ordnungen.

Die Vorgänger eines Kindes liefern pro Arm C = (−8,16,−9,1) und δ = (47,32,16,8). Zwischen dem alten Ereignis und dem Kind liegt kein Ereignis des anderen Arms. Bei gemeinsamer Wurzel liegen zwischen ihr und dem Kind acht Ereignisse. Ihr direkter Beitrag verschwindet. Es gilt Σ C = Σ Cδ = 0 und Σ Cδ² = −3528. Deshalb ist F = −19 und das stationäre neue Gewicht w = b+F/(2k) = 493/4096. Die neue Uhrableitung verschwindet. Andere Kinder verändern diese Spalte nicht. Für m Kanten und Grad dᵣ des Arms r gilt exakt

    (ΔD, ΔM, ΔA) = m (1, 19w/2, k(w−b)²/2),
    ΔJᵣ/h = dᵣ w (−376,512,−144,8),      ΔJ_Wurzel = 0.

J bezeichnet die Uhrableitung von I. Der Vektor pro Inzidenz ist ungleich null. Daraus folgt die Rückrichtung, aus 2m = Σ dᵣ die Hinrichtung. Alte Gewichtsableitungen ändern sich nicht, da die alten Spalten unverändert bleiben. Der Beweis gilt auch bei anderen Armzahlen mit derselben Präparation und denselben Paarregeln. Eine andere Zielzeit pro Kind könnte weitere Informationen eintragen. Gleiche Wirkung allein reicht schon hier nicht für gleiche Randreaktionen. Beispielsweise ersetzt man in K₃,₃ über den Teilen 012 und 345 die Kante 03 durch 01. Die Kantenzahl bleibt neun, die Grade von 1 und 3 ändern sich.

## Vollständige Auszählung

Die Höhe über den Minima identifiziert die Kettenspitzen und die darüberliegende Schicht auch bei isolierten Armen. Aus den beiden unmittelbaren Vorgängern jedes Kindes folgt eine Kante. Damit entspricht jede Isomorphie der Ordnung einer Armpermutation, die die Kantenmenge abbildet. Umgekehrt setzt sich eine solche Permutation eindeutig auf die Ordnung fort. Die Einfachheit schliesst austauschbare doppelte Kinder aus.

Das Programm zerlegt alle 2¹⁵ = 32 768 Masken in disjunkte Bahnen. Jede Bahn wird von einer kleinsten Restmaske aus mit allen 720 Permutationen erzeugt. Die Bahngrösse mal Stabilisatorgrösse ist jeweils 720. Die Spaltensummen in Einheiten w ergeben 6 944 benannte Reaktionsmuster. Die 156 Graphklassen fallen in 102 verschiedene sortierte Gradfolgen.

| Klassen je Gradfolge | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Zahl der Gradfolgen | 72 | 16 | 6 | 6 | 2 |

Die beiden grössten Gruppen haben die Grade 112233 und 223344. Selbst die zusätzliche Dreieckszahl trennt dort nicht alle Klassen. Bei Grad zwei sind der Sechserkreis und zwei Dreiecke möglich. Ihre Komplementgraphen sind Dreiecksprisma und K₃,₃. Dies ergibt auch ohne Auszählung die Vollständigkeit der kubischen Liste, da jeder einfache 2-reguläre Graph eine Vereinigung von Kreisen der Länge mindestens drei ist. Die 10 Darstellungen von K₃,₃ und die 60 des Prismas entsprechen Stabilisatoren von 72 und 12. Diese Zahlen bezeichnen Beschriftungen, keine physikalischen Gewichte.

Für alle 70 kubischen Graphen berechnet der Test zusätzlich unmittelbar aus sämtlichen Vorgängerintervallen beide vollen Ordnungen und vergleicht sie mit dem jeweils leeren Anschluss. Bei 33 Ereignissen ergibt sich (D,M,A) = (27,−48796579/1204224,3249/16384), bei 34 mit Wurzel (28,−57155363/1204224,3249/16384). Alle 140 Fälle erfüllen die geforderten Zuwächse. Die Rechenprüfung der stationären Enden liefert keine Präparationsregel für die alten Daten und kein Wachstumsgesetz.
