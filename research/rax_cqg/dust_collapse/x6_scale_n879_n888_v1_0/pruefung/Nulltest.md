# N879–N880 · Was bei passiver Belastung lokal messbar bleibt

[Prüfplan](Pruefplan.md) · [Rationale Kontrolle](nulltest.py) · [Schranken](nulltest.json) · [Übernommene Rechnung N876](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6e0e5fc33d18b0de7972dc02b4963f3b52ce6bbe/research/rax_cqg/dust_collapse/x6_scale_n869_n878_v1_0/pruefung/Stufe.md)

Die beiden Kontrollen beziehen sich ausschliesslich auf die unveränderten 216 Orte aus N876. Der neue Wandler ist hier abwesend. Die Ausgangswerte aller Anschlüsse entsprechen der Nennpräparation aus Ruhe. Die Gegenrechnung in stufe.py liefert die Kraftintervalle aus stufe.json in Einheiten 10⁻¹⁰. Ihr erneuter Gebrauch ist eine gemeinsame Voraussetzung der folgenden Beweise. Alle Rechnungen in nulltest.py verwenden Brüche. Die Angaben im Text sind nach aussen vergröbert.

## N879 · Gegenbeispiel für jeden punktuellen Leser am zweiten Empfänger

Die Nullbahn ist die gemeinsame Lösung für konstantes Z bei frei beweglichem W im verlängerten System. Die Lösung der fünf Gleichungen für w, u, s, y und r ist bei vorgegebenem Z eindeutig und vom Unterbau unabhängig. Die beiden Stufen haben dabei je drei identische Ausgänge u bzw. r und drei identische Schieber v bzw. s. Ein kleines δ bezeichnet die Differenz zur Nullbahn. Die Änderung Δ bezeichnet den Unterschied zur eigenen Startanzeige. Da Y aus demselben Startwert läuft, ist δΔY = δy. Bei Einheitsträgheit gilt δp_Y = δy′.

Für C sei b eine Obergrenze von |z″|. Wir setzen l = 0,005 und H = 0,010. Im Quader aus N876 gelten die Zeilensummenschranke D = 4500 nach den fünf Koordinaten, dieselbe Schranke für das Endpaar (y,r) nach diesem Paar und die Eingangsschranke N = 560 nach z bzw. w. Der Quader ist konvex. Integration der Ableitungen entlang der Verbindungsstrecke zum Referenzzustand ergibt für die Maximumsnorm X der fünf Differenzen und die Maximumsnorm B der letzten beiden

    X(t) ≤ ∫₀ᵗ (t−τ)[D X(τ) + N b τ²/2] dτ
    B(t) ≤ ∫₀ᵗ (t−τ)[D B(τ) + N X(τ)] dτ.

Wie in N876 folgt mit q = D H²/2 = 0,225

    X(t) ≤ P t⁴,  P = N b / [24(1−q)]
    B(t) ≤ Q t⁶,  Q = N P / [30(1−q)].

Die Impulsdifferenz folgt direkt aus der Beschleunigung. Aus |δy″| ≤ D Q t⁶ + N P t⁴ folgt durch einmaliges Integrieren

    |δp_Y(t)| ≤ D Q t⁷/7 + N P t⁵/5.

Eine Ableitung der oberen Ortsgrenze allein wäre dafür unzulässig.

### Unabhängige Schranke durch positive Reihen

Als zweite Rechnung iterieren wir beide Integralungleichungen ohne Verwendung von P und Q. Jedes zweimalige Integrieren eines Terms tᵏ/k! liefert tᵏ⁺²/(k+2)!. Der Rest verschwindet durch die faktorielle Schranke bei beschränkter Lösung. Daher gilt

    X(t) ≤ N b Σⱼ≥₀ Dʲ t²ʲ⁺⁴/(2j+4)!
    B(t) ≤ N² b Σⱼ≥₀ (j+1) Dʲ t²ʲ⁺⁶/(2j+6)!.

Der Faktor j+1 zählt die möglichen Verteilungen der j Rückkopplungsterme zwischen den beiden Integralen. Für |δp_Y| ergibt das einmalige Integral über D B + N X die zweite Reihe mit Potenz und Fakultätsindex 2j+5. Bei l sind die Quotienten aufeinanderfolgender Glieder höchstens 2D l²/56 für die Lage und 2D l²/42 für den Impuls. Die Summen lassen sich jeweils geometrisch nach oben abschätzen.

| Schranke bei l über alle Eingaben in C | Betrag von δΔY | Betrag von δp_Y |
|---|---:|---:|
| Kontrolle des N876-Ansatzes | 2,45·10⁻⁹ | 2,29·10⁻⁶ |
| Reihenrechnung | 1,48·10⁻⁹ | 1,78·10⁻⁶ |
| Zulässiger Messfehler | 10⁻⁷ | 10⁻⁵ |

Wähle eine der 232 Nein-Eingaben und eine der 64 Ja-Eingaben. Für jede der beiden Bewegungen sind die Messfehler (−δΔY, −δp_Y) unabhängig zulässig. Beide Messungen liefern dann genau das Paar der gemeinsamen Nullbahn bei l. Selbst bei bekannter Ablesezeit kann kein Leser aus diesem einen Paar in allen Fällen sicher entscheiden. Das gilt auch für jede nichtlineare Kombination wie ein J_Y. Der Einwand am linken Rand genügt zur Widerlegung der Forderung für das ganze geschlossene Fenster. Präzisere Messungen, andere Messgrössen oder Zeitreihen und der neue Kandidat sind davon nicht erfasst. Das Nullpaar bedeutet hier die Anzeige der Nullbahn, die im Allgemeinen selbst von null verschieden ist.

## N880 · Erster Empfänger unter der Last der passiven zweiten Stufe

Die frühere Startbeschleunigung des ersten Empfängers 23,283608 galt für die einzelne Stufe. Der angehängte Empfänger und die drei neuen Schieber üben Gegenkräfte aus. Bezeichne mit m, F die W-Spaltenwerte, mit mₛ, Fₛ die eines Schiebers der zweiten Stufe und mit mᵧ, Fᵧ die von Y. Gemäss der Variation in N876 gilt

    f = w″ = −m F + 3mₛ(s−w) − 8mᵧ(y−w)
    a₀ = f(0) = 23,283608 + 3·68,4334·0,03 − 8·68,4812·0,05
       = 2,050134
    J_W = (w′)²/2 − a₀ [w−w(0)].

p_W = w′ ist der direkt gemessene mechanische Impuls bei Einheitsträgheit. Der Leser benötigt die Startanzeige sowie eine gleichzeitige Messung von Lageänderung und Impuls innerhalb des Fensters. Er benötigt keinen Zeitpunkt als Eingabewert.

### Einschluss des Beschleunigungsunterschieds

Für d = s−w, e = s−u, j = y−w und k = y−r lauten die sechs partiellen Ableitungen von f nach den gemeinsamen Koordinaten

    f_z = −8m − 16(w−z) F
    f_u = 3m + 6(w−u) F + 162 d e
    f_w = 5m − 2F² − 3(mₛ + 2d²) + 8(mᵧ − 16j²)
    f_r = 48 j k
    f_y = −8mᵧ − 16j Fᵧ
    f_s = 3mₛ + 6d Fₛ.

Die Beschleunigungsintervalle Iᵢ aus N876 liefern Δxᵢ/t² ∈ Iᵢ/2 für t > 0. Bei s ist die Schieberkraft durch 1000 zu teilen. Bei vorgeschriebenem Z gilt z″ = 2β. Die Ableitungen auf dem ganzen Quader, integriert auf der Strecke von der Nennlage zur momentanen Lage, liefern

    g = f−a₀,     g(t)/t² ∈ G = Σᵢ fᵢ · (Δxᵢ/t²).

Nach diesem ersten Einschluss lässt sich Δw/t² enger begrenzen durch a₀/2 + G·[0,H²]/12. Wir setzen die Verbesserung zweimal ein. Für jedes Profil hat G festes Vorzeichen. Schreibe B₀ und B₁ für kleinsten und grössten Betrag in G.

### Warum ein kleiner oder negativer Impuls den Beweis nicht entkräftet

Mit v(t) = ∫₀ᵗ g(τ) dτ gilt exakt

    J_W = a₀ ∫₀ᵗ τ g(τ) dτ + v(t)²/2.

Für g > 0 genügt der erste Term als Untergrenze. Bei negativem g muss der zweite Term kontrolliert werden. Setze h = |g| und wähle c ≤ t mit B₁ c³/3 = ∫₀ᵗ h. Wegen 0 ≤ h(τ) ≤ B₁ τ² ist

    (τ−c) [h(τ) − B₁ τ² 1_{τ≤c}] ≥ 0.

Nach Integration fällt der Term mit Faktor c durch die Wahl von c weg. Daher ist ∫₀ᵗ τ h(τ) dτ ≥ B₁ c⁴/4 und v(t)² ≤ (4 B₁ t²/9) ∫₀ᵗ τ h(τ) dτ. Dies setzt kein festes Vorzeichen von w′ voraus. Mit α = 2 B₁/9 bei negativem g und α = 0 sonst folgt

    sgn(g) J_W ≥ (a₀ − α t²) B₀ t⁴/4.

Die rechte Seite bleibt positiv und hat auf [l,H] ihr Minimum an einem der beiden Enden, denn ein innerer kritischer Punkt kann nur ein Maximum sein. Aus |p_W| ≤ a₀ H + B₁ H³/3 folgt für den gesamten Mess- und Rechenfehler die Schranke

    (a₀ H + B₁ H³/3)·10⁻⁵ + 10⁻¹⁰/2 + a₀·10⁻⁷ + 10⁻⁸.

| Fall | Vorzeichen gemessen | Verbleibender Abstand von null, mindestens |
|---|:---:|---:|
| C · Nein, 232 Fälle | + | 5,60·10⁻⁶ |
| C · Ja, ein Elternort, 48 Fälle | − | 8,50·10⁻⁶ |
| C · Ja, zwei Elternorte, 16 Fälle | − | 14,88·10⁻⁶ |
| β = −50 | + | 2,76·10⁻⁶ |
| β = 0 | − | 3,42·10⁻⁶ |
| β = 50 | − | 10,72·10⁻⁶ |
| β = 100 | − | 16,71·10⁻⁶ |

Damit trennt J_W im passiven Aufbau die freie Klasse C binär. Für die vorgegebene konstante Z-Bahn ist J_W ebenfalls negativ. Das Vorzeichen allein liefert daher keine eigene neutrale Nullantwort. Die Berechnung verwendet keine Präparationsfehler und beweist keine autonome Auslösung oder rückwirkungsfreie physikalische Impulsmessung. Die N882-Regel mit gemeinsamer Referenz ist davon getrennt zu prüfen.
