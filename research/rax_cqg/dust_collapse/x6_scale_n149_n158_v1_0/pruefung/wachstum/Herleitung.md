# N155–N157 · Welche Geburten lassen die Daten zu?

[Prüfer](test.py) · [Ausgabe](Lauf.txt) · [Ausgangspunkt N146](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/84982a9bccf90ce07c361fd4c2f0b0d57dfce3e0/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/pruefung/rand/Herleitung.md)

Die Konstruktionen sind explorativ und verwenden den bekannten Vergleich aus N146. Wir trennen die Ordnung der 41 Orte, das serielle Erzeugen einer Liste und drei externe Raumzeiten. Keine der drei Rechnungen liefert bereits eine physische Dynamik.

## N155 · Zwei Regeln aus den Elternvergangenheiten

Gegeben ist die Gabel mit 23 Orten, fünf gemeinsamen Orten einschliesslich F und zwei Armen zu je neun Orten. Wir setzen als Möglichkeit **eine einzige zusätzliche Schicht** bei Uhr 13. Für jedes ungeordnete Paar unvergleichbarer Orte p, q seien X und Y deren Vergangenheiten einschliesslich des jeweiligen Orts. Schreibe i = |X ∖ Y| und j = |Y ∖ X|. Diese beiden Zahlen sind genau die Elternränge, denn der gemeinsame Stamm fällt weg.

Für vorab gewähltes σ = +1 oder −1 erzeuge gleichzeitig

    Cᵢⱼ = [xⁱ yʲ] x⁵y⁵(x−1)²(y−1)²(x−y)²
    mᵢⱼ = max(0, σ Cᵢⱼ)

neue Maxima mit strikter Vergangenheit X ∪ Y. Diese Menge ist nach unten abgeschlossen. Jedes Maximum hat genau p und q als direkte Eltern. Die Uhrzeit 13 ist strikt später als alle Elternuhren. Das stationäre Gewicht jeder neuen Spitze ist wie in N146 z[2(i+j)−11/2]/4096. Jede Umbenennung transportiert die Vergangenheiten bijektiv, erhält i, j bis auf Vertauschung und damit die Vielfachheiten. Der Prüfer kontrolliert zusätzlich den Armtausch und eine Umbenennung quer über Stamm und Arme mit umgekehrter Eingabereihenfolge.

Bei σ = +1 entsteht I, bei σ = −1 entsteht II. Die Entscheidung über die Anzahl an einem Paar hängt bei dieser vorgegebenen Schicht nur von den beiden Elternvergangenheiten und der gewählten Regel ab. Die Konstruktion setzt die Schicht, die Paarbildung und das Vorzeichen voraus. Sie erklärt weder das Zusammentreffen der Elterninformationen noch die physische Auslösung oder die Wahl des Vorzeichens. Die Regel ist für diesen einen Übergang definiert.

### Warum eine einzelne deterministische Geburt schwieriger ist

Der Armtausch lässt das Präfix invariant. Bei einer umbenennungskovarianten deterministischen Einzelwahl ohne weitere Markierung muss die neue Vergangenheit unter diesem Tausch fest bleiben. Also ist i = j erforderlich. Der Tausch lässt sich anschliessend auf die neue Spitze fortsetzen, indem er sie festhält. Induktiv sind entlang dieses Wegs nur diagonale Elternpaare möglich. I benötigt 18 ausserdiagonale Spitzen, II benötigt acht. Damit ist in dieser Klasse **keine** der beiden Schichten durch deterministische Einzelwahl erreichbar. Vorausgesetzt sind hier die unveränderte alte Ordnung, feste Felder ohne asymmetrische Zusatzdaten und das Anfügen genau der unvergleichbaren Spitzen des Zielpaars.

### Stochastische Serialisierung und Gewichtung

Bei vorgegebenem σ kann man zu jeder Elternkategorie h die noch unbesetzten Plätze zählen. Nach k Einfügungen wähle h mit Wahrscheinlichkeit (mₕ−nₕ)/(18−k), wobei nₕ die schon erzeugte Anzahl ist. Die Verteilung ist umbenennungskovariant. Diese Serialisierung verwendet **das gesamte bisherige Präfix** mit allen schon eingetragenen Spitzen. Deren Existenz ist aus den beiden Elternkegeln allein nicht abzulesen. Die Reihenfolge ist eine Hilfskonstruktion und stiftet keine Kausalbeziehungen zwischen den neuen Spitzen.

Der Prüfer durchläuft alle Belegungen 0 ≤ nₕ ≤ mₕ bei unterscheidbaren alten Armen. Auf jeder Stufe summiert er die Pfadgewichte mit gemeinsamem Nenner 18!/(18−k)! und prüft Normierung. Die zweite Zählung gibt jeder Elternfolge Gewicht eins. Mit B = ∏ₕ mₕ! hat jede solche Folge bei festem σ die Wahrscheinlichkeit B/18!, also gibt es 18!/B Folgen. Die Verteilung für σ selbst bleibt offen.

| Grösse | I | II |
|---|---:|---:|
| Vielfachheiten pro belegtem Elternpaar | sechsmal 1, sechsmal 2 | sechsmal 2, einmal 6 |
| Belegungen einschliesslich Start und Ende | 46 656 | 5 103 |
| Folgen von Elternpaaren | 100 037 089 152 000 | 138 940 401 600 |
| B bei punktweise festgehaltenem Präfix | 64 | 46 080 |
| Grösse der Automorphismengruppe | 128 | 92 160 |

**Warum die letzte Zeile exakt ist.** Alle alten Orte haben Nachfolger, die 18 Spitzen bilden genau die Menge der Maxima. Jeder Automorphismus erhält also die alte Gabel als Menge. Auf dieser Gabel gibt es nur die Identität und den Armtausch. Beide lassen sich wegen der symmetrischen Häufigkeiten fortsetzen. Bei punktweise festgehaltenem Präfix kann jede Klasse gleicher Vergangenheiten unabhängig permutiert werden. Weitere Permutationen sind unmöglich. Die Gruppengrösse ist deshalb 2B. Auch die Uhr- und Gewichtsbelegung aus N146 ist unter diesen Vertauschungen invariant.

Bei Gleichgewichtung aller Beschriftungen der jeweiligen 41 Orte hat jede Klasse 41!/(2B) Vertreter. Das Verhältnis I zu II ist damit 720 zu 1. Dasselbe Verhältnis erhält man beim gleichförmigen Zählen der Elternfolgen beider Varianten zusammen. Bei gleicher Masse je unbeschrifteter Klasse erhält man dagegen 1 zu 1. Diese Alternativen sind getrennte Konventionen. Sie dürfen nicht als zwei unabhängige Faktoren multipliziert werden. Die bedingte Serialisierung oben ist für jede Variante schon auf eins normiert.

## N156 · Welche Dichte macht Zählen aussagekräftig?

Wie in N148 sei das äussere Vergleichsmodell räumlich homogen und konform flach mit ds² = a²(−dη² + d𝐱²), a > 0. In vier Dimensionen hat das Volumenelement den Faktor a⁴. Für die Zahlendichte n pro physischem Vierervolumen ist die Koordinatenintensität λ = n a⁴. Damit bestimmt eine bekannte Intensitätsfunktion bei **zusätzlich** bekanntem n den Skalenfaktor a = (λ/n)^(1/4) und das räumliche Volumen einer Koordinateneinheitszelle a³.

Als Testfamilie normiere a(0) = n(0) = 1 und setze n = a^(−β). Bei vorgegebenem λ ≡ 1 erzwingt β ≠ 4 den konstanten Wert a = 1, etwa für β = 0 oder 3. Für β = 4 passt jede positive Funktion a. Die Bedingung an λ ist hier eine exakte Funktionsvorgabe und wesentlich stärker als eine einzelne endliche Zählung. Die 18 Spitzen aus N155 liefern weder das physische Vierervolumen noch ein Gesetz für β. Eine Herleitung der Dichte bleibt offen.

## N157 · Auch die vollständige erste Hälfte reicht bei freier Dichte nicht

Wir verschärfen die [externe Vergleichsprobe N148](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/84982a9bccf90ce07c361fd4c2f0b0d57dfce3e0/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/pruefung/geburt/Herleitung.md). Auf 0 ≤ η ≤ 1 setze für s ∈ {−1, 0, 1}

    u = max(0, 2η−1),   f(u) = 5u⁴−4u³,
    aₛ(η) = 1 + s f(u)/2,   nₛ(η) = aₛ(η)⁻⁴.

Alle drei Geometrien und Dichten stimmen auf dem gesamten Intervall bis η = 1/2 überein. Am Übergang verschwinden f, f′ und f″, die Fortsetzungen sind zweimal stetig differenzierbar. Aus f′(u) = 4u²(5u−3) folgen die Extremwerte −27/125 und 1, also 1/2 ≤ aₛ ≤ 3/2. Positive konforme Faktoren erhalten die Kausalordnung derselben Koordinatenpunkte. Wir verwenden in allen drei Fällen **denselben** Koordinatenpunktprozess mit Intensität eins. So stimmen auch die Zählungen in jeder gemeinsamen Koordinatenregion überein. Die Gleichheit von Intensitäten allein würde keine Gleichheit sämtlicher Punktgesetze garantieren.

Weil ∫₀¹ f(u) du = 0, liest eine mitbewegte Uhr bei η = 1 in allen drei Fällen die Gesamtzeit 1 ab. Spätere Zwischenablesungen können sich unterscheiden. Aus f(1) = 1 folgen die Endwerte

| s | n(1) | V(1)/V(0) |
|---:|---:|---:|
| −1 | 16 | 1/8 |
| 0 | 1 | 1 |
| 1 | 16/81 | 27/8 |

Der Prüfer vergleicht zusätzlich je 101 rationale Punkte. Die Identität nₛ aₛ⁴ = 1 auf dem gesamten Intervall folgt aus der Definition. Der Vergleich prüft ausschliesslich die Informationsfrage. Ob diese Geometrien vorgegebene dynamische Feldgleichungen erfüllen, wurde nicht untersucht. Weder die 41er-Gabel noch ein Staubkollaps wurde in diese Raumzeiten eingebettet. Autonome Dichte- und Volumenrechnung aus X6 bleiben NOT_RUN. P3 HOLD.
