# N800–N801 · Unabhängige Kontrolle durch Endnormen

[Programm](kontrolle.py) · [Ausgabe](kontrolle.json) · [Prüfplan](Pruefplan.md) · [N623, N641–645](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d17671c759d31d4f32640ee73908f8ce943aa566/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md)

## Welcher Entscheid gilt als Referenz?

Für ein Minimum m von 0 bis 36 wählen wir auf jeder Seite eine Menge von n = 1, 2 oder 3 noch offenen Zweigen. Die Zähler der übrigen Zweige sind m+1. Jede solche Wahl entsteht durch m vollständige Runden und eine beliebige Paarung beider Komplemente. Es gibt je Minimum 9 + 9 + 1 = 19 Zustände. Als letzter Zustand kommt einmal der Stopp mit sechs Zählern 37 und keinen offenen Zweigen hinzu. Die 512 Eingaben sind alle Teilmengen der neun Zellen, unabhängig von ihrer Vorschlagswahrscheinlichkeit.

Wir konstruieren die zulässigen Mengen vor der Energieprüfung. Dazu wählen wir k verschiedene offene linke Zweige und ordnen ihnen eine geordnete Auswahl von k verschiedenen offenen rechten Zweigen zu. Für 1 ≤ k ≤ n gibt dies binom(n,k)² k! Mengen. Summiert über die Zustände erhält man 1 998 Einzel-, 1 332 Zweier- und 222 Dreiervorschläge. Die Stoppzeile wird nur für die vollständige Tabelle abgefragt. Es gibt dort keinen weiteren Versuch im laufenden Protokoll.

## Wie ändert sich die Endnorm?

z ist der alte Sechservektor der Nutzungen und d der Gradvektor der vorgeschlagenen k Zellen. Jedes Zweigende hat seinen eigenen Reaktionszuwachs bᵢ mit disjunktem Träger. Aus N644 folgt ‖bᵢ‖² = κβ, weil ein Kontakt zwei solche gleichen Anteile hat. Die Projektion jedes bᵢ auf den unbelasteten Reaktionsvektor ist durch die Symmetrie gleich. Die Alternativrechnung verwendet deshalb die Differenz zweier ganzzahliger Normquadrate

    ΔQ = ‖z+d‖² − ‖z‖²
    ΔW = k α + β ΔQ/2
    C = ΔQ/2 − k.

Hier umfasst α die nackte Potentialänderung je Kontakt und den linearen Beitrag der Ausgangsreaktion im Träger. βC ist der gesamte Kreuzterm. Weil die Summe der dᵢ genau 2k ist, ist ΔQ gerade. Zwei nacheinander gesetzte Einzelkontakte mit j gemeinsamen Zweigen geben beim zweiten Schritt ΔQ = 2 + 2j, also γ = jβ. Die Normform gilt für die festgehaltene Endlage. Sie spezifiziert weder eine Schaltbahn noch die Bereitstellung der Reserven.

**Diagnose 1.** Als Eingabe dienen die separat kontrollierten Schranken α < −620 und 0 < β < 2 für den festen Aufbau. Jede Komponente erfüllt zᵢ ≤ 37 und dᵢ ≤ 3. Daher ist ΔQ ≤ 77·2k und für k > 0 gilt ΔW < −620k + ΔQ ≤ −466k. Jeder nichtleere Zusatz mit allen Endzahlen höchstens 37 erfüllt also die energetische Bedingung. Das ergibt 339 068 positive Tests, darunter 335 516 nach N616 unzulässige Fälle. Kein zulässiger Fall fehlt. Die übrigen 704 leeren Mengen und 20 676 Grenzüberschreitungen wurden getrennt gezählt. Überlastete Enden sind nur formale Normfortsetzungen.

**Diagnose 2.** Bei nichtleerem Zusatz und erlaubter Endlast prüfen wir ΔQ = 2k(2m+1). Die Differenz ist

    ΔQ − 2k(2m+1) = Σᵢ dᵢ [2(zᵢ−m) + dᵢ−1].

Jeder Summand ist nichtnegativ und verschwindet genau für dᵢ = 0 oder für dᵢ = 1 bei zᵢ = m. Damit ist die algebraische Gleichheit bei den genannten Nebenbedingungen exakt N616. Alle 3 552 Freigaben stimmen überein. Das Gleichheitsgebot benötigt den Sollwert und eine Instanz, die ihn durchsetzt. Die potentielle Energie fällt auch bei positivem Überschuss. Ein durch das vorhandene Bewegungsgesetz erzeugter Entscheid folgt daraus nicht.

## Weitere Gegenproben

* Jede der sechs Komponenten kommt in 3·256 Zellinzidenzen und 3·128 internen Zweierüberschneidungen über alle Vorschläge vor. Damit ist die Summe von C pro Zustand 768 Σᵢ zᵢ + 6·384. Über den gesamten Raum ergeben sich 61 636 608 für C und 3 156 480 für C−2mk. Diese Summen enthalten auch die rein formalen Fortsetzungen.
* Eine zweite Kapazitätszählung baut die 3×3-Matrix zeilenweise auf. Nach jeder Zeile werden nur die Spaltensummen mit ihren Vielfachheiten gespeichert. Keine Zeile oder Spalte darf ihre Restkapazität überschreiten. Für m ≤ 33 passen sämtliche nichtleeren Mengen. Bei m = 34 sind es für n = 1, 2, 3 jeweils 321, 399, 511. Bei m = 35 sind es 60, 119, 264 und bei m = 36 noch 1, 6, 33. Der Stopp trägt null bei. Das Programm prüft die Übereinstimmung nach Bündelgrösse.
* Schon am leeren Start führt {AA, AB} zu ΔQ = 6 statt 4. Die Endenergie fällt, während N616 die doppelte Nutzung links verbietet. Kleinere nichtleere Vorschläge am leeren Start werden alle angenommen.

Die vollständigen Zahlen stehen in der JSON-Ausgabe, nach k geordnete Listen beginnen mit k = 0. Die Spalten fp und fn bezeichnen zu viele und fehlende Freigaben gegenüber N616. Die Kontrolle betrifft die beiden algebraischen Diagnosen. Ihre Häufigkeiten sind weder ein Pfadmass noch Angaben über die Zahl tatsächlich stattfindender Übergänge.
