# Globale Eindeutigkeit bei festen Eingangsdaten

**Satz.** In der offenen Variante A aus [Anfangsreaktionen, § 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3e5ecd08595b8366520793f311a0ab09fc94ca33/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md)
gelten Reihe H, k = 32, S = 2²¹, K = 2S, ε = 10⁻¹¹ und
p = (0, −εd/2, +εd/2, 0) in der Reihenfolge (15,17,20,22).
Zugelassen sind gleichzeitig

- 0,0019 ≤ d ≤ 0,0021,
- 2048 ≤ W ≤ 2050,
- |w_T − 2⁻²⁰| ≤ 2·10⁻¹⁰.

Für jedes feste N aus {25,26}, jedes feste d, W, w_T und jedes vollständig
vorgegebene Tripel (J₀,J₁,J₂) gibt es **höchstens eine** zulässige stationäre
Lösung. Der Satz erfasst insbesondere L, B und U. Er besagt für sich allein
keine Existenz. Die Erweiterung beim Endgewicht gehört nur für w_T = 2⁻²⁰
zur ursprünglichen Modellklasse. W bewegt sich innerhalb der ursprünglichen Klasse.

## 1. Zeitbereiche und Wurzeln

Der Nachweis in [Anfangsreaktionen, §§ 2–3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3e5ecd08595b8366520793f311a0ab09fc94ca33/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md) wird bis zur
normierten Zeile an 20 verwendet. Alle dort benötigten Annahmen über d, p, K
und W gelten. Die numerische Festlegung des Endgewichts spielt in diesem Teil
keine Rolle. Die Schranken für t₃ und t₇ vor der Zweigwahl folgen ohne w_T aus
den Gleichungen an 3,4,11,12,13,14,7,23 und den Gewichtsschranken. Bei 23
wird dafür nur F₂₃ benutzt. Für die Zweigwahl gehen
L = w_T(t_T−t₂₃) > 0 und w_T > 0 in die Gleichungen an 23, gegebenenfalls 24,
21 und 19 ein. Unverändert folgt

    8L + 9w_T < 0,067w₂₁,      10L + 12w_T ≤ 4(8L + 9w_T)/3.

Damit bleiben die erzwungenen Vorzeichen von G₂₁ und G₁₈ sowie die Schranke
w₂₃ < 1/2000 und gegebenenfalls dieselbe für w₂₄ gültig. Die engere Grenze
|J₃| < 32 und die Monotonie der inneren Zeiten in t₃ gelten folglich weiter.
Insbesondere liegen S(t₃−19/6) in [−32,34] und |t₇−7| unter 0,0034.
Die Ausgangszeiten an 8,9,10,T erhalten keine künstliche obere Schranke.

## 2. Zwei beliebige Lösungen

Seien ⋆ und ′ zwei Lösungen derselben festen Daten, Δa = a′−a⋆ und
ā = (a′+a⋆)/2. Für jede der vorgeschriebenen Gleichungen Fⱼ = 0 folgt
durch Subtraktion exakt

    Gⱼ(t̄) Δtⱼ = Σᵢ cᵢⱼ (t̄ⱼ−t̄ᵢ) Δtᵢ.

Der Prüfer schliesst die Mittelpunkte mit den vollen Zeitbereichen aus
modell.py ein. Keiner der Nenner enthält null. Die Vorgänger treten in der
Prüfreihenfolge vor ihren Zielen auf, und 7 steht in keiner dieser Zeilen.
Daher gilt ausserhalb O = {8,9,10,T}

    Δtᵢ = ρᵢ Δt₃ + [i=7] Δt₇.

Hier ist ρ₃ = 1. Die übrigen festen Zeiten und die Zeile 7 haben ρᵢ = 0.
Für die F-Zeilen folgt ρⱼ durch dieselbe Rekursion mit ρ anstelle von Δt.
Insbesondere sind Δt₁₆, Δt₁₈, Δt₁₉, Δt₂₁ genau null. Eine Division durch
Δt₃ ist überflüssig. So wird auch Δt₃ = 0 erfasst.

Nur für Lösung ⋆ teilen wir [−32,34] in vier gleich grosse geschlossene
Zellen. Die Monotonie erlaubt je Zelle die Einhüllung der Zeiten tᵢ⋆ durch
die beiden Randwerte. Die zweite Lösung darf in jeder der vier Prüfungen
im gesamten Zeitbereich liegen. Paare aus verschiedenen Zellen sind erfasst.

## 3. Exaktes Differenzsystem

Der Vektor z besteht in dieser Reihenfolge aus SΔt₃, SΔt₇,
den vier Differenzen Δ(wⱼtⱼ) für j = 8,9,10,T und allen Δwⱼ für freie
Gewichte in aufsteigender Reihenfolge. Seine Länge N−4 entspricht der Zahl
der J-Zeilen ausserhalb O. An 3 und 7 werden die vorgegebenen rechten Seiten
subtrahiert, einschliesslich ihrer Zeitabhängigkeit. Ersetze die Zeile 20
durch die Differenz der Zeilen 20 und 17 geteilt durch ε. Wegen
t₂₀−t₁₇ = εd/K und der einzigen Koeffizientendifferenz bei 18 ist deren
Lösungsdifferenz

    (t₁₈⋆−t₁₇⋆) Δw₁₈ − (d/K) Σⱼ c₂₀,ⱼ Δwⱼ = 0.

Flüsse zwischen Ausgängen entfallen. Alle übrigen relevanten Kanten haben
i ausserhalb O. Schreibe uⱼ = tⱼ ausserhalb O und uⱼ = 0 auf O. Dann gilt

    Δfᵢⱼ = cᵢⱼ ( [j∈O] Δ(wⱼtⱼ) + (uⱼ⋆−tᵢ⋆) Δwⱼ
                  + wⱼ′ (Δuⱼ−Δtᵢ) ).

Für feste Gewichte ist Δwⱼ = 0. Am Ende verbleibt die Produktdifferenz
Δ(w_T t_T), da die Endzeit frei ist. Mit Abschnitt 2 entsteht ein homogenes
System Az = 0. Seine Koeffizienten dürfen von beiden Lösungen abhängen.

## 4. Rationale Schranke

A₀ verwendet für tᵢ⋆ und d die Mitten ihrer Intervalle und lässt in der
Flussformel den letzten Summanden weg. Die Spalten der beiden Stellterme
und der Produkte bleiben exakt. Der Prüfer berechnet Y = A₀⁻¹ und prüft
YA₀ = I. Je Zeile von Y bezeichne m den Eintrag an Position 20. Setze den
Eintrag 20 danach auf null und ergänze die fehlenden Einträge an O mit
null. Mit dem entstehenden Vektor y fasse man je Ziel j zusammen

    aᵢⱼ = cᵢⱼ(yᵢ−yⱼ),
    bⱼ = Σᵢ aᵢⱼ ( [j∉O] eⱼ − eᵢ ).

Dabei bezeichnet eᵢ den Koordinatenvektor der Zeit i. Die Koeffizienten
von bⱼ an O sind null. Die beiden ersten Einträge einer komponentenweisen
Majorante H für |Y(A−A₀)| werden durch folgende Summen gebildet,
jeweils über alle Ziele j.

    Σⱼ Wⱼ sup|bⱼ·ρ| / S,        Σⱼ Wⱼ |(bⱼ)₇| / S.

Hier steht Wⱼ für eine obere Schranke von wⱼ′, bei freien Gewichten 1.
Der Prüfer verwendet Intervallrechnung für die erste Summe. Die vier
Produktspalten haben Fehler null. Für eine freie Gewichtsspalte j setzt er

    Bⱼ = bⱼ + [j=18] m (e₁₈−e₁₇),
    H(Gewicht j) = Σᵢ |(Bⱼ)ᵢ| rad(tᵢ⋆) + |m c₂₀,ⱼ| rad(d)/K.

Die Radien sind halbe Intervallbreiten. Diese Formeln geben obere Schranken,
weil die Koeffizienten der Gewichte affin in den Zeiten und d sind.

Für den positiven Vektor r im Prüfer gilt in jeder Zelle

    q = maxᵢ (Hr)ᵢ/rᵢ < 0,385 für N25 und < 0,455 für N26.

Wegen Az = 0 folgt |z| ≤ H|z|. In der Norm maxᵢ |zᵢ|/rᵢ muss z daher null
sein. Die inneren Zeiten stimmen nach Abschnitt 2 überein. Sämtliche
Ausgangsgewichte sind positiv, daher bestimmen die Produkte auch die vier
Ausgangszeiten eindeutig.

**Reichweite.** Wo eine der separaten Existenzrechnungen eine Lösung liefert,
ist sie damit global eindeutig unter den genannten Zulässigkeitsbedingungen.
Dies beweist weder die Eindeutigkeit bei fehlenden Eingangsdaten noch die
dynamische Stabilität, einen lokalen Lösungsalgorithmus oder eine kausale
Erzeugung der Zeit- und Gewichtswerte.

**Kontrolle.** Im Verzeichnis mit modell.py, intervalle.py und Modell.json
genügt `python3 -IBS eindeutigkeit.py`. Alternativ nimmt das Skript den Pfad
zu diesen drei Dateien als Argument. Es verwendet keine Lösungszentren.
