# N19 · Was bleibt in der wachsenden Ordnung erhalten?

**Eine mitgeführte, dimensionslose Ladung lässt sich aus der zweischichtigen Saat und einer zusätzlichen Transportvorschrift berechnen. Die Gradsumme allein liefert keine positive, auf jeder Höhe neu ablesbare Defektladung der unten geprüften Form.** In allen 164 Defektfällen unterscheiden sich zwei konservative Transporte trotz identischer Anfangsladungen spätestens auf Höhe 2.

## Ausschluss einer rein gradlokalen Messung

Für den Graphen Gₜ der [N15-Regel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fe8e857eb11959234d36003211a178ef446d8d51/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/pruefung/n15/Herleitung.md) suche man eine auf jeder Höhe gleiche Messvorschrift Q(G) = Σᵥ f(kᵥ), mit kᵥ = Grad(v). Schon die Nullforderung auf einem Kreis erzwingt f(2) = 0. Ein Kind der Kante uv hat im nächsten Graphen Grad kᵤ + kᵥ − 2. Bei einem an den Kreis angehängten Weg bleiben nach Weglassen aller Grade 2 folgende Listen.

| Weglänge d | Höhe 0 | Höhe 1 | Notwendige Gleichung |
|---|---|---|---|
| 1 | 1, 3 | 3, 3 | f(1) + f(3) = 2 f(3) |
| 2 | 1, 3 | 1, 3, 3, 3 | f(1) + f(3) = f(1) + 3 f(3) |

Damit sind f(3) und f(1) null, selbst für vorzeichenbehaftete Werte. Jede Defektsaat dieser Familie hätte Q = 0. Die Forderung eines positiven Startwerts scheitert bereits am ersten Schritt. Der Beweis umfasst weder Dichten mit grösserer Nachbarschaft noch Regeln mit Erinnerung.

## Konstruktive Alternative mit Erinnerung

Die beiden ersten Höhen kodieren die Saat. Der Grad auf Höhe 0 ist erst mit den Kindern auf Höhe 1 bekannt. Setze q₀(v) = (kᵥ − 2)²/2. Blatt und Verzweigung erhalten je 1/2, alle anderen Orte null. Ab Höhe 1 kennt man Gₜ bereits aus der gemeinsamen direkten Elternschaft. Die Regel sieht keine weiter entfernten zukünftigen Ereignisse. Für H = 1 oder H(k) = k definiere

    J(v → {v,u}) = qₜ(v) H(kᵤ) / Σ_{z benachbart zu v} H(k_z)
    qₜ₊₁({v,u}) = J(v → {v,u}) + J(u → {v,u}) + sₜ₊₁({v,u}).

Die Saat ist zusammenhängend und enthält einen Kreis. Der Kantengraph behält beide Eigenschaften, also kommt kein isolierter Ort vor. Jeder Nenner ist positiv. Summation über die Kinder eines Ortes ergibt exakt dessen Ladung. Bei gleichen Anteilen ist q/k der einzige Wert unter der zusätzlichen Forderung, dass alle Ausgänge eines Ortes gleich behandelt werden. Umbenennungen allein erzwingen das nicht. Beide Vorschriften vertauschen mit jeder Umbenennung, da die Nachbarschaften und ihre Grade mitwandern.

Für d = 1 erhält ein Kind auf einer der beiden Kreiskanten am Verzweigungspunkt durch Gleichteilung 1/6, bei Gradgewichtung 1/5. Für d ≥ 2 erhält dieses Kind x zuerst in beiden Fällen 1/6. Seine drei Nachbarn auf Höhe 1 haben die Grade 3, 3 und 2. Der Nachbar y vom Grad 2 auf dem Kreis hat Ladung null. Das Kind {x,y} erhält 1/18 bzw. 1/24. Damit unterscheiden sich die Regeln für die ganze Familie mit Kreislänge mindestens vier. Auch die Wahl der Saat ist frei. Die Alternative max(k−2,0) konzentriert die Einheit am Verzweigungspunkt.

## Schnittsatz mit äusseren Quellen

Betrachte das endliche Diagramm bis Höhe 5. Jeder terminale Ort gibt seine Ladung über einen Ausgang an die Umgebung ab. Für jede nach unten abgeschlossene Ereignismenge I ist die Summe aller von I nach aussen laufenden Ströme einschliesslich dieser Ausgänge gleich der Summe der in I gesetzten Anfangsladungen und späteren Quellen. Zum Beweis summiert man die lokalen Bilanzen über I. Jede innere Kante tritt mit beiden Vorzeichen auf, keine Kante kann aus einem späteren Teil der Ordnung nach I hineinlaufen. Umgekehrt liefert die Differenz des Schnittsatzes für die strikte Vergangenheit eines Ortes und für dieselbe Menge samt Ort gerade die lokale Bilanz. Damit genügt die lokale Prüfung für **alle** solchen Schnitte. Das Diagramm ist eine Buchführung für die vorbereitete Saat, kein Vorschlag zur Erzeugung ihrer ersten Höhe aus der leeren Ordnung.

## Ausführung und Grenzen

[Plan](Plan.md) · [Code](test.py) · [Rohdaten und Lauf](Lauf.txt)

Mit Python 3.12 und `python3 -IBS test.py` werden die 168 Ordnungen auf 91 748 Orten neu gebildet. Die erste Zahlenfolge zeigt D₀ bis D₅ aus N16. Die beiden Bitfolgen vergleichen auf den Höhen 1 bis 5 den gleichteilenden Ausgangsfall mit Gradgewichtung bzw. geänderter Saat. Eine 1 zeigt mindestens eine abweichende Ortsladung.

| Vergleich mit gleichmässiger Aufteilung | 00000 | 01111 | 11111 |
|---|---:|---:|---:|
| Gradgewichtung | 4 | 160 | 4 |
| Verzweigung allein, gleiche Anteile | 4 | 0 | 164 |

Alle fünf Varianten einschliesslich der beiden Quellläufe prüfen jede lokale Bilanz, jede Schicht und alle umbenannten Ströme mit exakten Brüchen. Der externe Eintrag auf Höhe 2 wird zu gleichen Teilen verteilt und erhöht die Gesamtsumme um genau 1/7. In jedem der 336 Quellläufe wird ein positiver Strom probeweise entfernt und die Verletzung erkannt. Zusätzlich werden bei Gleichteilung mit und ohne Quelle für je zwei lineare Erweiterungen die ausgehenden Ströme für jeden nichtleeren Präfix direkt in gemeinsamen ganzzahligen Einheiten summiert. Das ergibt 366 992 Prüfungen mit Wiederholungen.

Der Zahlenwert eins folgt aus der Normierung. Jede gemeinsame positive Skalierung wäre ebenso möglich. Der Kreis ist ein vereinbartes Vakuum. Die Ladung beeinflusst das Wachstum hier nicht. Eine materielle Oberfläche, ein physikalischer Massstab und die Kopplung an die stationären Gewichte von X6 bleiben offen.
