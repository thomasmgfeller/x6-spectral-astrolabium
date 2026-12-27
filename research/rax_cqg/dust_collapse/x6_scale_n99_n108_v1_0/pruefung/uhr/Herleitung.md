# N101–N103 · Welches Ende einer Uhr darf man festhalten?

Die beiden Versuche verwenden dieselbe Wirkung und dieselbe ungestörte Gabel. Im ersten halten wir beide Enden fest. Im zweiten geben wir die ersten Takte vor und berechnen die späteren. Die Antworten unterscheiden sich bereits in erster Ordnung. Alle Zahlen beschreiben ein dimensionsloses Modell. Die Enddaten, die Quelle und die Ablesung einer Feldänderung werden von aussen gewählt.

## N101 · Eine regelmässige Folge und ihre Grenze

Wir verlängern die ungestörte [N68-Gabel in der Beschreibung von N80](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4b9115af4a137a57ae143f28a32446009a4e6823/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md). Auf die vier gehaltenen Stammorte L mit Zeiten −5/4, 0, 1, 2 folgt F bei 3. Danach laufen zwei getrennte Ketten A, B mit je n+4 Orten bei 3+i für i ab 1. Die einzigen Vergleiche ergeben sich transitiv aus diesen Ketten. Pro Arm werden die Zeitgleichungen an den ersten n Orten gestellt, dazu die Gleichung an F. Gewichte variieren ab F bis einschliesslich beider Enden. Die Stammgewichte sind 1/8, ihre rein internen Beiträge bleiben unverändert.

Für z = 1062/137, k = z/4096 und c = (1,−9,16,−8) zählt d den Abstand rückwärts auf der eindeutigen Ahnenkette. Schreibe Δⱼd für die Zeit an j minus jene am d-ten Vorfahren. Die N80-Einzelwirkung und ihre exakte Gewichtslösung lauten

    Dⱼ = Σ_{d=1}^4 c_d Δⱼd²
    Sⱼ = −wⱼ(19+z Dⱼ)/2 + 1024(wⱼ−1/8)²
    Uⱼ = wⱼ/k = 137/2 + Dⱼ
    S_red/(zk) = Konstante − Σ_{j ab F} Uⱼ²/4.

An F ist U = 33. An jedem Armort gilt U = 99/2, weil Σ c_d d² = −19. Auf den Armen heben sich die eingehenden und ausgehenden Beiträge je freiem Ort auf. An F liefert der Stamm 3·33 und jeder Arm −99/2. Alle variierten Gleichungen sind damit für beliebiges n erfüllt. Auf einem ungestörten Arm wiederholen sich die lokalen Differenzen und Gewichte. Ein Gerät, dessen Zustand nur diese unveränderten vier Differenzen und das aktuelle Gewicht umfasst, unterscheidet die inneren Orte nicht. Ein Zähler könnte sie markieren, benötigt dazu eine Fortschreibungsregel. Weder hat sich ein unabhängig tickendes materielles System ergeben noch ist die Folge in Eigenzeit geeicht.

### Wann verschwindet das lokale Maximum?

Setze H = −∂²S_red/(zk). Für gⱼ = ∇Dⱼ/2 und Kⱼ = ∇²Dⱼ/2 trägt jede Spalte 2gⱼgⱼᵀ + UⱼKⱼ bei. Der erste Term erfasst die Rückwirkung der Gewichte. Auf den freien Variablen lautet H_FF = 14630. Pro Arm stehen für die Abstände 0 bis 4 einschliesslich der entsprechenden Verbindungen zu F die Werte

    h = (7308, −9767/2, 3315/2, −760, 332).

Andere Einträge verschwinden. Der [Prüfer](test.py) konstruiert H direkt aus den Vorfahren und vergleicht die Einträge. Die symmetrische Elimination in der Reihenfolge F, A₁ bis Aₙ, B₁ bis Bₙ hat für n = 1 bis 32 ausschliesslich von null verschiedene rationale Pivots. Ihre Vorzeichen zählen per Kongruenz die positiven und negativen Eigenwerte.

| Freie Zeiten pro Arm | Negative Eigenwerte von H auf den freien Orten |
|---|---:|
| 1–21 | 0 |
| 22 | 1 |
| 23–32 | 2 |

Die Grenze bei 22 wurde bei der Suche entdeckt und anschliessend exakt nachgerechnet. Da H für kleinere n als Hauptuntermatrix erhalten bleibt, gibt es **für jedes n ab 22** mindestens eine negative und eine positive Richtung. Der stationäre Punkt wechselt damit in der reduzierten Zeitwirkung vom strikten lokalen Maximum zum Sattel. Die Lösung selbst bleibt bestehen. Die volle Wirkung hat schon zuvor positive Gewichtskrümmung. Diese Grenze betrifft die Zahl freier Zeiten je Arm bei genau dieser Randeinspannung. Sie ist keine allgemeine Grössengrenze für X6.

## N102 · Ausgleich oder vorwärts laufender Impuls?

Füge zur normierten Wirkung den Testterm ε Σ pᵢ tᵢ hinzu. Der externe Antrieb p verändert die Gleichung am jeweiligen Ort. Schreibe xᵢ = ∂tᵢ/∂ε bei ε = 0. Dann gilt auf den freien Zeilen Hx = p.

**Gleichgewicht bei festen Enden.** Halte alle vier letzten Zeiten je Arm fest. Für n = 1 bis 32 ist der lineare Operator invertierbar. Daher existiert nach dem impliziten Funktionensatz lokal auch ein glatter stationärer Zweig. Die Antwortmatrix ist symmetrisch. Eine solche Matrix kann nur dann auf allen Quellen ausschliesslich vorwärts in der strikten Ordnung wirken, wenn alle Nebendiagonalen verschwinden. Bereits für n = 1 bewirkt p an A₁ mit Betrag eins

    x_F  = 9767/118437791
    x_A₁ = 332269871/1731086753256
    x_B₁ = 95394289/1731086753256.

Ein früherer und ein unvergleichbarer Ort ändern sich beim erneuten Lösen. Auch für jedes geprüfte n bis 32 sind die Antworten an F und Bₙ auf eine Einheitsquelle an Aₙ von null verschieden. Diese Vergleiche stationärer Lösungen beschreiben keine physische Übertragung in die Vergangenheit oder zwischen den Armen.

**Anfangswertversuch.** Halte F und die ersten vier Armzeiten unverändert. Damit bleibt die F-Gleichung erfüllt. Gib die Endwerte zur Berechnung frei und verlange weiterhin die Armgleichungen für j = 1 bis n. Die vier Endorte tragen offene Reaktionen. Löse an jedem Arm in aufsteigender Reihenfolge

    332 x_{j+4} = p_j − Σ_{d=−4}^3 h_|d| x_{j+d}.

Bei gleichen Eingaben wie oben für n = 1 antwortet nun zuerst A₅ mit 1/332. Die Ableitung von U an A₅ ist −1/166. B bleibt unverändert. Dasselbe gilt für eine Quelle an A₁ bei längerem Versuch. Jeder Schritt ist auch lokal nichtlinear für kleine Störungen bei festem endlichem Horizont lösbar, da die Ableitung nach dem jeweils neuesten Feld bis auf das Vorzeichen 332 beträgt. Die Wahl dieser Anfangsdaten ist zusätzlich. Ein autonomer Sender oder Empfänger fehlt.

**Grenze des Vorwärtsversuchs.** Die lineare Rekursion im homogenen Arm hat für xⱼ = rʲ und y = r + 1/r das Symbol

    2 Σ_{d=−4}^4 h_|d| r^d = (y−2) (664y³−192y²+275y−4657).

Multiplikation mit r⁴ und neun exakte Werte prüfen die Identität bis Grad acht. Die Ableitung der Kubik ist strikt positiv, die reelle Nullstelle liegt zwischen 1 und 2. Die beiden nichtreellen y liefern jeweils ein reziprokes Paar r ausserhalb und innerhalb des Einheitskreises, da dort auf dem Kreis y reell wäre. Der Impuls trifft die wachsenden Moden. Die erzeugende Funktion der Folge ab x₅ für p₁ = 1 lautet

    Σ_{m≥0} x_{5+m} s^m = 1 / Σ_{d=−4}^4 h_|d| s^(4−d).

Das Nennerpolynom hat wegen der Symmetrie die erwähnten Nullstellen, der Zähler hebt keine auf. Die Folge hat also einen Konvergenzradius unter eins und wächst entlang einer Teilfolge exponentiell im Betrag. Der [Lauf](Lauf.txt) ergibt für n = 32 bis einschliesslich A₃₆ eine maximale absolute Ableitung von rund 8,54·10⁷. Das ist eine Empfindlichkeit am ungestörten Zustand. Eine gleich grosse endliche Auslenkung oder ein nichtlinearer Zusammenbruch ist damit nicht bewiesen.

## N103 · Was trägt der Rand?

Berechne H nun einschliesslich aller gehaltenen Zeilen. Jede Zeilensumme ist null, da die Spalten nur Zeitdifferenzen enthalten. Die zusätzlich nötigen äusseren Lasten sind dort (Hx)ᵢ. Bei einer Quelle der Stärke eins summieren sie sich auf −1. Beim statischen Versuch für n = 1 verteilen sich die Änderungen auf den Stamm und die beiden Endgruppen wie folgt

    L     −35538804/118437791
    A    −284235765/473751164
    B     −47360183/473751164.

Bei der Vorwärtslösung liegt die ganze Gegenlast auf den vier A-Endorten. Die Stamm- und B-Lasten ändern sich nicht. Dies schliesst die lineare Reaktionsbilanz. Die Lasten sind Ableitungen nach Modellfeldern. Um sie als physische Energien zu deuten, fehlen insbesondere der Zeitmassstab und dynamische Freiheitsgrade für den Antrieb und die Halterungen.

**Zusätzlicher Erhaltungstest im Inneren eines Arms.** Für zwei benachbarte Ausschnitte der linearen Folge bilde über alle Paare, die den Schnitt j überqueren,

    Wⱼ = Σ_{i≤j<k, k−i≤4} h_{k−i} (xᵢ x_{k+1} − x_{i+1} xₖ)
    Wⱼ − W_{j−1} = xⱼ p_{j+1} − x_{j+1} pⱼ.

Die zweite Zeile entsteht durch Wegfall der gemeinsam überquerten Paare und Einsetzen beider Gleichungen. Sie gilt im einheitlichen Arm, wo die Zeilen j und j+1 vollständig vorliegen. Ohne Antrieb bleibt W konstant. Bei Startwerten x₀ bis x₇ mit genau x₃ = 1 und sonst null ist W₃ = 9767/2. Mit genau x₁ = x₅ = 1 ist W₃ = −760. Ein Einzelimpuls aus Ruhe ergibt durchgehend W = 0 trotz wachsender Antwort. Die Kontrolle setzt hierfür p₁₃ = 1 und sonst null.

Eine positiv definite zeitunabhängige quadratische Erhaltungsgrösse auf dem **vollen achtwertigen linearen Transferzustand** würde alle Potenzen der freien Fortschreibung beschränken. Die wachsenden Moden schliessen sie aus. Zusätzliche Felder, eingeschränkte Anfangsdaten oder eine andere Dynamik sind von dieser Aussage nicht erfasst. Eine positive physische Energie mit Quelle, Kanal, Detektor und Rand sowie eine übertragbare Eigenzeit sind weiter offen. Ein astronomischer Signaltest ist aus diesen Versuchen nicht abzuleiten.
