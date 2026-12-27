# N128 · Wie stark wachsen die alten Moden und wo bleibt der Speicherrest?

Wir prüfen zwei getrennte Gleichungen. Die erste stammt aus dem gleichförmigen Innern der verlängerten X6-Stationen, die zweite aus der neuen Streuregel. [Prüfcode](test.py) und [Lauf](Lauf.txt) verwenden ausschliesslich ganze Zahlen und rationale Brüche. Die Rechnung entstand im selben Team mit Kenntnis der Aufgabenstellung und der N112-Referenzwerte, ohne Import der anderen Teilrechnungen. Eine externe Replikation steht aus.

## Alte Wirkung · untere Schranken ohne numerische Nullstellensuche

Wir übernehmen aus [N112](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/14990cc30f98a7f21a3797430b3a280a814a8481/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/pruefung/quer/Herleitung.md) Graph, Zeiten und die negative reduzierte Wirkung G = Σ U²/4 in Einheiten zk. Die beiden Arme variieren im Verhältnis σ = +1 oder −1. Die Verschiebung L geht einen Schritt zurück. Für jede Verbindung mit Abstand d und Gewicht c gilt D = 1 − εLᵈ mit ε = 1 am eigenen Arm und ε = σ am anderen Arm. Auf dem eigenen Arm stehen für d = 1,…,4 die Gewichte (1, −9, 16, −8), quer für d = 3,4 die Gewichte (1, 16). Im Innern ist

    U = 137/2 + Σ c (d/16)²,     B = Σ c (d/16) D,
    H = U Σ c D*D + 2 B*B.

Der Stern ersetzt L durch L⁻¹. Die Formel folgt durch zweimaliges Ableiten. Die erste Änderung von U ist 2Bx, die zweite ist 2 Σ c (Dx)². Die Verdopplung durch beide Arme entfällt bei Normierung pro Arm. Der Test faltet die Koeffizienten analytisch und erhält alle neun Einträge je Sektor wie in der gemischten Differenzenprüfung.

Für xⱼ = rʲ ergibt die Faltung nach Multiplikation mit r⁴ und Normierung ein Polynom r⁸ + a₁r⁷ + … + a₈. Für die acht Wurzeln mit Vielfachheiten sei Sₙ = Σ rᵢⁿ. Aus der logarithmischen Ableitung von Π(1 − rᵢw) = 1 + a₁w + … + a₈w⁸ folgt durch Koeffizientenvergleich

    Sₙ = − Σ_{j=1,…,min(n−1,8)} aⱼ Sₙ₋ⱼ − n aₙ,    aₙ = 0 für n > 8.

Der maximale Wurzelbetrag ρ erfüllt |Sₙ| ≤ 8ρⁿ. Für n = 256 berechnet der Test exakt folgende Zertifikate.

| Bewegung | Vergleich R | Abrundung von 1000 · abs(S₂₅₆)/(8R²⁵⁶) | Folge |
|---|---:|---:|---:|
| gleichsinnig | 68/25 | 1192 | ρ > 2,72 |
| gegensinnig | 113/100 | 1055 | ρ > 1,13 |

Beide Schranken betreffen den grössten Modenbetrag pro Schritt in der linearen freien Fortschreibung. Sie sind keine Mindestverstärkung jedes Signals. Bei komplexen Wurzeln tragen Real- und Imaginärteil die reellen Lösungen. Eine einzelne Störung aus Ruhe regt das wachsende Spektrum an, denn der Zähler der Impulsantwort aus N112 ist konstant und ungleich null. Zwei vorgegebene Enden, ein verändertes Kraftgesetz und nichtlineare Verläufe liegen ausserhalb dieser Aussage.

## Ersatzdynamik · die fehlende Zeile

Setze a = 3/5, b = 4/5. Mit z₀ = 0, zₜ₊₁ = a zₜ + b uₜ und yₜ = −b zₜ + a uₜ ergibt Ausmultiplizieren für T ≥ 1 und 0 ≤ t,j < T die Matrix M aus T Ausgangszeilen Y und einer letzten Zeile h für z_T.

    Yₜⱼ = 0 für t < j,   a für t = j,   −b² a^(t−j−1) für t > j,
    hⱼ = b a^(T−1−j).

Jede Spalte hat quadrierte Länge a² + b⁴ Σ_{k=0,…,T−j−2} a^(2k) + b² a^(2T−2−2j) = 1. Für i < j steht beim Skalarprodukt an Stelle j der Beitrag −b² a^(j−i). Die Zeilen danach und die Restzeile ergeben zusammen b² a^(j−i), wiederum durch die geometrische Summe. Damit gilt für jeden Horizont

    MᵀM = I,      YᵀY = I − hᵀh,      hhᵀ = 1 − a^(2T).

Ohne den Rest ist der kleinste Singulärwert a^T. Für Eingaben proportional zu hᵀ bleibt vom eingesetzten Quadratbetrag am sichtbaren Ausgang nur der Anteil (9/25)^T. Der Rest liegt im Speicher. Die Wahl dieser extremalen Eingabe dient der Prüfung für ein festes T. Die Regel selbst kennt T nicht. Die beiden Arme verwenden dieselbe Matrix. Das Skalarprodukt der Antworten auf (u, σu) und (v, τv) beträgt (1 + στ) uᵀv. Beide Sektoren bleiben orthogonal und je für sich isometrisch. Der Test skaliert M mit 5^T und prüft die Ganzzahlidentitäten bis T = 12 sowie für T = 32 und 64.

## Belastungsprobe · wer speist eine Rückleitung?

Als weitere Annahme sende auf demselben Arm uₜ₊₁ = k yₜ zurück. Der einmalig vorbereitete Zustand sei (z₀,u₀) = (0,1). Dann gilt je Arm mit Eₜ = zₜ² + uₜ²

    Eₜ₊₁ − Eₜ = (k² − 1)yₜ²,     det [[a,b],[−kb,ka]] = k.

Für |k| ≤ 1 bleibt E beschränkt. Bei |k| < 1 fliesst der fehlende Betrag an der Leitung ab. Bei |k| = 1 ist die Bilanz geschlossen und die Energie bleibt erhalten. Bei |k| > 1 erzwingt das Produkt der beiden Eigenwerte einen Betrag grösser als eins. Für k = 5/4 beträgt bereits der abgerundete Wert von E₆₄ mit obigem Start 1 357 199. Der Verstärker trägt den Zuwachs. Der Test zeigt, warum eine verlustfreie Einzelstation allein keine Stabilität bei beliebiger Rückkopplung garantiert. Keine dieser Leitungen ist als Bestandteil der alten Wirkung nachgewiesen.
