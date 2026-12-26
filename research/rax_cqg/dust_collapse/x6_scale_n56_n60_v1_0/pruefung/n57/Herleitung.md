# N57 · Die neun Gleichungen lassen kollektiv Spielraum

Sei B die 9 × s Matrix mit Bᵢg = 1 für ein Kind i der Gruppe g, sonst 0. Der Einfachheit halber bezeichnet t die neun Kinderzeiten und U die s vierten Zeiten. Halte Arme, Gruppen und die Anlaufregel aus N56 fest. Die ersten drei Zeiten und alle Gewichte sind damit Funktionen von t bzw. von t und U. Offene Randreaktionen dürfen sich ändern.

## Vom Einzelrest zur Summe

Mit den vier Koeffizienten C = (1, −9, 16, −8) gilt innerhalb eines Strangs

    rᵢg = L_g − A_g tᵢ,   A_g = Σ Cₖ wₖ,   L_g = Σ Cₖ wₖ uₖ.
    Rᵢ(t,U) = Σ_g Bᵢg rᵢg.

Bei zwei verschiedenen Zeiten kann ein einzelner Strang beide Reste nur bei A_g = L_g = 0 beseitigen. Das würde auch die mittlere Reaktion null setzen. Die positiven A_g an beiden möglichen Mittelwurzeln in N56 schliessen dies dort aus. Die neun ursprünglichen Kinder haben ohne Stränge für alle zulässigen t verschwindende Uhrenreaktionen, weil je Arm Σ c = Σ c T = 0. Sie behalten Gewicht 493/4096. Keine Gleichung fixiert hier die 25 Eingangsreaktionen.

## Ableitung am synchronen Punkt

An tᵢ = 64 mit U_g = 64 + d x ist rᵢg = d F(x) für die in N59 definierte Funktion F. Mit H = 19/3528 und d = 144/35 erhält man einschliesslich der Gewichtsänderung

    ∂R/∂U = β B,   β = −8 [531 − H d²(96 x² + 4 x + 11)] /4096.

Auf (5,6) ist β negativ, auf (9,11) positiv. Die Monotonie und die rationalen Endwerte sichern das Vorzeichen. Ein gemischter synchroner Zweig multipliziert jede Spalte mit ihrem eigenen von null verschiedenen Faktor. Der Rang bleibt gleich.

Das Programm eliminiert BBᵀ mit Brüchen. In allen neun Fällen sind die neun Pivots positiv und B Q = I mit Q = Bᵀ(BBᵀ)⁻¹. Alle Gleichungen sind glatt und die Zulässigkeitsgrenzen strikt. Der Satz über implizite Funktionen ergibt für jede hinreichend kleine Änderung der neun Zeiten eine lokale Lösung. Bei festem t ist die Lösungsmenge nahe dem geprüften Punkt eine Mannigfaltigkeit der Dimension s−9, also je nach Klasse 30 bis 72. Der Satz gibt keinen numerischen Radius an.

Für einen einheitlichen Zweig schränkt U = U* + Q a die Variation auf neun Richtungen ein. Dort ist die Ableitung nach a gleich β I. Dies liefert lokal genau eine Lösung in dieser gewählten Ebene. Die Normierung ist eine Zusatzentscheidung. Auch N60 mit gerundetem konstantem Ausgangswert benutzt diese Ebene, denn Bᵀ 1 = 5 · 1. Die Überdeckung ist global bekannt. Weder ein lokaler Nachrichtentransport noch eine Wahl der Ausgangsgeometrie folgt aus der Inversion. Setzt man den lokalen Mittelabschluss weiterhin voraus, gilt stattdessen der Ausschluss aus N56.
