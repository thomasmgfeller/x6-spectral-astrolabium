# N109–N110 und N112 · Wie früh muss die letzte Stütze entscheiden?

Eine Stütze an A₁₄ soll ihren endgültigen Wert bereits an diesem Ort festlegen. Wir erlauben ihr den gesamten bis Index 14 bekannten Verlauf, sogar die gleichzeitige Gegenseite. Erst später entscheidet sich, ob beide Stationen bei 16 oder bei 18 enden. Selbst wenn die Stütze bereits weiss, dass 14 **kein** Endpunkt ist, bleiben diese zwei Fortsetzungen möglich.

## Gegenrechnung aus Werten der Wirkung

Wir übernehmen die [Ordnung von N93](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n89_n98_v1_0/pruefung/signal/Herleitung.md) für zwei Arme und Querabstand drei. Der [Prüfer](test.py) schliesst die Pfeile transitiv und zählt für jedes vergleichbare Paar alle strikt dazwischenliegenden Ereignisse. Für Intervallzahlen 0, 1, 2, 3 gelten die Koeffizienten 1, −9, 16, −8, sonst null. Er wertet die ursprüngliche [Einzelwirkung von N80](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md) direkt aus.

Zunächst variiert er für jede Spalte ab F das Gewicht um ±1/64 um null. Die so bestimmte Steigung geteilt durch −2048 ergibt das stationäre Gewicht. Auch die Gleichheit der beiden Werte im gleichen Abstand um dieses Gewicht wird geprüft. Die Hilfswerte um null dienen der Auswertung des Polynoms. Nur das gefundene Gewicht muss zwischen null und eins liegen. Für die B₃-Probe kommt die bereits in [N103](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/pruefung/bilanz/Herleitung.md) berechnete Kontaktableitung als linearer Gewichtsterm hinzu. Das prüft deren Folgen für X6. Die Oszillatorbahnen werden im separaten [Gerätetest](../rand/test.py) geprüft.

Bei den **festgehaltenen** gefundenen Gewichten ist die Wirkung quadratisch in jeder Zeit. Mit h = 1/64 liefert der zentrale Quotient daher exakt

    Rᵢ/k = [S(t+h eᵢ,w) − S(t−h eᵢ,w)] / (2h z k).

Dabei ist z = 1062/137 und k = z/4096. Das Vorzeichen im [Lauf](Lauf.txt) ist das der inneren Ableitung. Die äussere Haltelast in Einheiten zk hat jeweils das entgegengesetzte Vorzeichen. Die erste Zahl je Ort erfasst nur die Spalten ab F wie in N96. Die zweite schliesst die internen Beiträge der vier Stammorte mit w = 1/8 ein. Nur die vier Stammzeilen ändern sich. In beiden Fällen ist die Summe aller Reaktionen null und der Beitrag bis einschliesslich der Armenden −704157/512. An der Gabel F selbst verschwindet die Reaktion.

## Scharfe Grenze für eine sofortige Zusage

Für die gleichförmig fortgesetzten Stationen ohne Zusatzkopplung ergeben sich folgende äussere Lasten.

| Letzter Index | Haltelast A₁₄ geteilt durch zk |
|---|---:|
| 14 | 293403/1024 |
| 15 | 577915/2048 |
| 16 | 737953/2048 |
| 17 | 8891/64 |
| ab 18 | 0 |

Ab Index 19 liegen zwischen A₁₄ und jedem späteren Ort derselben Seite mindestens vier Zwischenorte. Auf der Gegenseite liegen schon vor B₁₉ die vier Orte A₁₅, A₁₆, B₁₇, B₁₈ im offenen Intervall. Weitere Spalten können A₁₄ also nicht mehr ändern. Die bereits vorhandenen Gewichte hängen nur vom jeweiligen Vergangenheitsintervall und den festgehaltenen Zeiten ab.

Die Distanz zwischen den Fällen 16 und 18 ist doppelt so gross wie **737953/4096**. Nach der Dreiecksungleichung verfehlt jede gemeinsame Zahl mindestens einen dieser Fälle um mindestens diesen halben Abstand. Die Mitte dieses Intervalls erreicht die Schranke für sämtliche Zeilen. Dies gilt für den maximalen absoluten Fehler im angegebenen Massstab. Auch eine Zufallswahl mit derselben Verteilung in beiden Fällen kann den grösseren der zwei erwarteten Absolutfehler nicht senken, wie die gemittelte Dreiecksungleichung zeigt.

Damit scheitert die sofortige exakte Zusage bei offenem Ende dieser Familie. Ein bekannter Endplan, eine spätere Korrektur oder ein dynamisch veränderter Zeitverlauf liegen ausserhalb des Tests. Die vollständigen Lösungen dürfen unterschiedliche äussere Ausgabedaten haben. Der Vergleich zweier solcher Lösungen stellt keinen rückwärts laufenden Nachrichtentransport dar.

## N112 · Kontrolle des nichtlinearen Ausflugs

Für den getrennten, gleichförmigen Arm aus [N112](../stabil/Herleitung.md) verschieben wir nur A₅ um ε = 1/256. Wir werten für jede der neun Lasten das Negative der reduzierten Wirkung in Einheiten zk aus. Bis auf eine Konstante lautet es Σ Uⱼ²/4 mit Uⱼ = 137/2 + Dⱼ und Spalten A₁ bis A₁₃. Die vier Stammzeiten vor A₁ folgen hier in Einerschritten rückwärts ab F bei 3. Bezeichnet f die Änderung dieses Ausdrucks als Funktion einer zusätzlichen Verschiebung am geprüften Ort, so ergibt sich die Last als

    [f(−2ε) − 8 f(−ε) + 8 f(ε) − f(2ε)] / (12ε).

Die Formel ist für jedes Polynom bis Grad vier exakt, wie Einsetzen der Potenzen zeigt. Alle neun Werte stimmen mit der direkten Gradientensumme in N112 überein. Sie summieren sich zu null. Diese Gegenrechnung bestätigt den präparierten Ausflug und lässt die Stabilität gegenüber abweichenden Lasten offen.
