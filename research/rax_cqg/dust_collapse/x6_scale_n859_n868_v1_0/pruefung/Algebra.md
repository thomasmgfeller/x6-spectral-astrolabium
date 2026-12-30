# N859–N861 · Welche Information erreicht W?

[Prüfplan](Pruefplan.md) · [Stamm und Gewichtsvariation](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/984bccf4a0d797012e48e79ab456247ff304f860/research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/pruefung/Algebra.md) · [Ungeschützter Anbau N856](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/984bccf4a0d797012e48e79ab456247ff304f860/research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/pruefung/Bilanz.md)

## N859 · Drei Zwischenorte sind in dieser Familie notwendig und hinreichend

Zwischen Z und W liegen k paarweise unvergleichbare Orte, die alle unmittelbar auf Z folgen und zusammen sämtliche direkten Eltern von W bilden. Für k = 0 gelte Z direkt vor W. Weitere Eingänge gibt es in diesem Teil der Schaltung nicht. Für i ≺ j sei n(i,j) die Zahl der Orte im offenen Intervall und cᵢⱼ = Cₙ mit C = (1, −9, 16, −8), danach null. Für andere Paare gelte cᵢⱼ = 0.

Es gilt n(Z,W) = k und für jeden älteren Vorgänger i ≺ Z genau n(i,W) = n(i,Z) + 1 + k. Alle k Zwischenorte zählen, auch wenn jede einzelne Kette nur einen davon enthält. Der kleinste Wert unter diesen älteren Vorgängern ist 1+k, angenommen an den fünf direkten Eltern von Z. Somit verschwinden alle früheren Koeffizienten genau bei k ≥ 3. Zugleich ist cZW genau bei k ≤ 3 von null verschieden. Nur k = 3 erfüllt beides. Dies beweist die direkte Abschirmung im Schichtansatz. Eine Minimalität unter beliebigen Schaltungen oder eine Abschirmung bei beweglichen Zwischenorten folgt daraus nicht.

## N860 · Die feste Ordnung

Zu den 198 Stammorten und neun verschiedenen Kontakten X kommen Z, drei U und W. Die drei gewählten X mit Indizes in I sowie je ein r am C-Zweig beider Stämme sind direkte Eltern von Z. Keine Auswahl mit einem C-Elternort an einem dieser X ist anwendbar. Jede der beiden zusätzlichen Leitungen muss direkt bleiben. Alle drei U haben als einzigen direkten Elternort Z, W hat genau die drei U. Nur diese Kanten werden an die 208er-Ordnung angefügt. Alle weiteren Relationen folgen durch Transitivität. Anfügen maximaler Orte ändert kein altes offenes Intervall.

Wir schreiben xᵢ = T+hᵢ, z = tZ, u = T+0,53 für jede der drei gehaltenen U-Uhren und y = tW. Am Start gelten hᵢ = 0, z = z₀ = T+0,50, y = y₀ = T+0,55 und alle Geschwindigkeiten sind null. Gleichzeitigkeit der U ist zulässig, da sie unvergleichbar sind. Die Rechnung prüft die strikte Ordnung aller direkten Kanten, einschliesslich z < u < y.

## N861 · Gewicht und Bewegung mit Rückwirkung

Für Variante II mit vorgegebenem Λ = 0 verwenden wir die Stammpräparation von N849. Setze A = 137/2, L = 280576/531, mⱼ = Lwⱼ. Die acht festen Stammgewichte bleiben 1/8. Sonst gilt nach Variation der Gewichtsspalte bei jeder momentanen Konfiguration

    mⱼ = A + Σᵢ cᵢⱼ(tⱼ−tᵢ)²
    Fⱼ = Σᵢ cᵢⱼ(tⱼ−tᵢ)
    Rⱼ = −mⱼ Fⱼ + Σₖ mₖ cⱼₖ(tₖ−tⱼ).

Die letzten beiden Formeln gelten auch für die festen Gewichte. Ein Term des späteren Ortes k in Rⱼ trägt dessen Gewicht. Das erklärt, warum selbst profilabhängige U-Gewichte bei festem u nicht direkt in die W-Gleichung gelangen. Das Gesetz tⱼ″ = Rⱼ + Gⱼ mit äusserer Kraft Gⱼ und Einheitsträgheit ist eine Zusatzannahme in der Hilfszeit λ nach [N590](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/984bccf4a0d797012e48e79ab456247ff304f860/research/rax_cqg/dust_collapse/x6_scale_n579_n618_v1_0/pruefung/Herleitung.md#L91-L97).

### Stammbeiträge und freie Spalten

Für Zweiguhren r, q, ℓ, κ aus dem Stamm definieren wir

    Hₙ(t) = Cₙ(t−r)² + Cₙ₊₁(t−q)² + 2Cₙ₊₂(t−ℓ)² + 2Cₙ₊₃(t−κ)²
    T = (r−9q+32ℓ−16κ)/8
    M = A+2H₀(T).

Die Liste N enthält für jeden über die gewählten X erreichten Zweig die Zahl seiner gewählten X sowie zweimal null für die beiden direkten r. Nicht erreichte Zweige entfallen. Für Pⱼ(t) = Σₙ∈N Hₙ₊ⱼ(t) wird mit Vielfachheiten summiert. Der Index j zählt die zusätzlichen Zwischenorte gegenüber Z. Ein Strich an P bezeichnet die Ableitung nach dem Argument.

    mᵢ = M+16hᵢ²,   Fᵢ = 16hᵢ                    (alle neun X)
    mZ = A+P₀(z)+Σᵢ∈I (z−xᵢ)²
    FZ = P₀′(z)/2+Σᵢ∈I (z−xᵢ)
    mU = A+P₁(u)+(u−z)²−9Σᵢ∈I (u−xᵢ)²
    FU = P₁′(u)/2+(u−z)−9Σᵢ∈I (u−xᵢ)
    mW = A+3(y−u)²−8(y−z)²
    FW = 3(y−u)−8(y−z).

In jeder U-Spalte kommt Z als Zwischenort für die früheren Beiträge hinzu. Die U-Gewichte sind algebraisch frei und können sich bei festen U-Uhren ändern. Mit identischen U-Vorgaben sind sie untereinander gleich. Die W-Spalte enthält weder Beiträge der X noch der Stämme.

### Reaktionen und Stützen

    hᵢ″ = Rᵢ = −16mᵢ hᵢ + 1_{i∈I}[mZ(z−xᵢ)−27mU(u−xᵢ)]
    RZ = −mZ FZ + 3mU(u−z) − 8mW(y−z)
    RU = −mU FU + mW(y−u)                       (je U)
    y″ = RW = −mW FW.

Die drei U liefern zusammen 3·(−9) = −27 an jedem gelesenen X. W wirkt auf Z mit −8 zurück. Ein ungelesenes X bleibt bei Ruhe in T. Die drei gewählten X besitzen identische Gleichungen mit symmetrischen Summen und gleichen Anfangsdaten. Eindeutigkeit erzwingt gleiche Verschiebungen, ohne eine Symmetrie des gesamten Unterbaus vorauszusetzen.

Für jeden Stammort v sei Rᵥ⁰ seine Reaktion bei neun X in T vor dem Anfügen von Z. Ein beliebiges der drei identischen U wird mit U bezeichnet. Dann gilt einzeln

    Rᵥ = Rᵥ⁰ + Σᵢ₌₁⁹ cᵥᵢ[mᵢ(xᵢ−tᵥ)−M(T−tᵥ)]
           + cᵥZ mZ(z−tᵥ) + 3cᵥU mU(u−tᵥ).

Die 118 frühen Reaktionen und 36 Ziele sind durch die Schichtgrenze geschützt. Beide p sind unvergleichbar mit allen neuen Orten. Damit bleiben diese Reaktionen exakt unverändert. Für die übrigen Reaktionen sind Lasten zu prüfen.

Die 198 Stammorte und alle drei U benötigen jeweils Gⱼ = −Rⱼ. In A und B gilt z = z₀+bλ² und GZ = 2b−RZ. In C gilt GZ = 0 und z″ = RZ. Alle weiteren äusseren Kräfte verschwinden. Paarweise Aufhebung sichert ΣRⱼ = 0 und damit ΣGⱼ = Σᵢ hᵢ″ + z″ + y″. Auch bei gleicher vorgegebener Z-Bahn dürfen die erforderlichen Steuerkräfte vom Profil abhängen. Ihre Verfügbarkeit wird vorausgesetzt. Der Leser hat darauf keinen Zugriff.

## Grundlage für N862 · Gleichheit und Trennschranke

Alle Bewegungsgleichungen sind nach Einsetzen der Gewichtsvorschrift und der vorgegebenen Verläufe polynomial. Als System erster Ordnung sind sie lokal Lipschitz-stetig in den Zustandsvariablen. Auf endlichen Zeitintervallen mit eingeschlossenen Positionen bleiben Beschleunigungen und Geschwindigkeiten beschränkt. Ein solcher Einschluss sichert die eindeutige Fortsetzung.

**A.** Bei vorgegebenem z ist y″ = f(y,z) = −mW FW eine geschlossene Gleichung mit demselben u, y₀ und derselben Anfangsgeschwindigkeit für jeden Unterbau. Eindeutigkeit gibt exakt denselben y-Verlauf. Das Argument gilt auch für konstantes z₀. Es benötigt alle drei Stützen. Die Gewichtsvariation an U erzeugt keine zusätzliche Ableitung in RW, da die U-Spalten keine Nachfolgerdaten enthalten.

**B und C.** Sei yᵣ die Lösung mit z ≡ z₀, e = (y−y₀)−(yᵣ−y₀) und d = z−z₀. Der Strich bezeichnet nun die Ableitung nach λ. Mit g = y−z liefert Differenzieren einschliesslich der Gewichtsänderung

    ∂ᵧ f = 5mW−2FW²
    −∂z f = 8mW+16g FW
    e″ = α e − β d,   e(0) = e′(0) = 0.

Hier sind α und β die jeweiligen Mittelwerte der beiden partiellen Ausdrücke entlang der Strecke von (yᵣ,z₀) nach (y,z) zur selben Zeit. Auf jeder einschliessenden Rechteckbox gelten die dortigen Ableitungsschranken also auch für diese Mittelwerte.

Der Hauptrechner kann dieselbe Differenz direkt faktorisieren. Bezeichne die Referenzgrössen mit dem Index r. Durch Subtraktion der Quadrate folgt exakt

    FW−Fᵣ = −5e+8d
    mW−mᵣ = (FW+Fᵣ)e + 8(g+gᵣ)d
    e″ = [5mW−(FW+Fᵣ)Fᵣ]e − [8mW+8(g+gᵣ)Fᵣ]d.

Diese Darstellung benötigt keine Division durch kleine Differenzen. Sie ist auch für d = e = 0 gültig. Die beiden Faktoren müssen einzeln nicht mit den gemittelten Ableitungen übereinstimmen.

Sei σ = ±1 so gewählt, dass σ z″ ≥ a > 0 bis zur Endzeit. Dann ist σ d ≥ a λ²/2. Gelten ausserdem α ≥ 0 und β ≥ B > 0, so erfüllt E = −σ e die Gleichung

    E(λ) = ∫₀^λ (λ−v)[α(v) E(v) + β(v) σ d(v)] dv.

Die Iteration ab der Nullfunktion liefert nur nichtnegative Beiträge. Sie konvergiert auf dem ganzen endlichen Intervall, denn die n-te Potenz des Integraloperators mit Kern (λ−v)α(v) hat Supremumsnorm höchstens ‖α‖∞ⁿ λₘₐₓ²ⁿ/(2n)!. Der erste Beitrag allein liefert deshalb

    −σ e(λ) ≥ B a λ⁴/24.

Damit genügt beispielsweise B ≥ 500 und a > 40. Im Fenster folgt dann |e| > 5,20·10⁻⁷ und |d| > 0,0005. Für den Nullversuch gilt e = 0 durch Eindeutigkeit. Diese Schranken betreffen die zeitgleiche Referenz und setzen die geprüften Einschliessungen voraus. Das Vorzeichen der unbereinigten W-Bewegung wäre als Kriterium ungeeignet. Bei z < u < y ist FW stets negativ und bei positivem Gewicht beschleunigt W auch im Nullversuch positiv.
