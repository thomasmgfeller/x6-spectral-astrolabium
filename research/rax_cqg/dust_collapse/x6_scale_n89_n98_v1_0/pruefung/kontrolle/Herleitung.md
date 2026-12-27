# N90–N91 · Wie lange bleibt die Gabeluhr veränderlich?

Interne Gegenrechnung aus der Einzelwirkung. Ein **Präfix** enthält mit jedem Ereignis alle seine Vorgänger. Wir lösen an jedem Abschluss ein neues stationäres Problem. Diese Folge von Lösungen ist keine Bewegung der Uhr.

## Ansatz und unabhängiger Rechenweg

Die vier festen Stammzeiten sind −5/4, 0, 1, 2. Nur die Zeit 3+u der Gabel F ist frei. Jeder Arm ist eine Kette mit festen Zeiten 4 bis 3+n für die Armlänge n. Verschiedene Arme bleiben unvergleichbar. Alle Gewichte ab F variieren, auch an den offenen Enden. Wie in [N80](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md) gelten für jede dieser Spalten

    z = 1062/137,   k = z/4096,   c = (1, −9, 16, −8)
    D = Σᵢ cᵢ (t − tᵢ)²
    L = 1024(w−1/8)² − w(19+zD)/2
    w = 1/8 + (19+zD)/4096.

Hier zählen die vier nächsten Vorfahren ab dem direkten Elternort. Im betrachteten Graphen sind sie stets eindeutig. [test.py](test.py) setzt die stationären Gewichte in L ein. Es rekonstruiert die gesamte reduzierte Wirkung in Einheiten zk bis auf eine Konstante als Polynom vierten Grades aus den Werten bei 0, ±1, ±2. Ausserhalb des offenen Bereichs −1 < u < 1 sind das reine Auswertungen des Polynoms mit eingefrorener Ordnung. Die Ableitung f ist kubisch. Die Kettenregel liefert wegen der Gewichtsvariation genau die gesuchte Reaktion. Das Programm verwendet keine Nullstellenroutine oder Reaktionsformel aus N87.

Für x > 0 durchläuft u = (x−1)/(x+1) das zulässige Intervall. Die aufsteigenden Koeffizienten von (1+x)³ f(u) sind im Test entweder alle positiv oder wechseln genau einmal von positiv zu negativ. Im zweiten Fall genügt Division durch die kleinste Potenz mit negativem Koeffizienten. Das Ergebnis fällt streng von positiven zu negativen Werten. Es gibt genau eine Nullstelle. Nach 58 Halbierungen ist die rationale Klammer schmaler als 10⁻¹⁶. Jedes Gewicht ist quadratisch in u. Die Prüfung |w(1)−w(−1)| ≥ 2|w(1)+w(−1)−2w(0)| sichert Monotonie auf dem Intervall. An beiden Klammergrenzen prüft das Programm 0 < w < 1.

## Ein einzelner zusätzlicher Ort

Bei festem u bleiben alle alten Spalten unverändert. Hängt man einen Ort in Tiefe j an, ändert sich f um

    Δf = cⱼ (j−u) w_neu/k     für j = 1,…,4.

Die partielle Ableitung nach u betrifft in dieser Spalte nur das Paar mit F. Bei positiver Gewichtung und strikter Ordnung ist Δf von null verschieden. Dieselbe Uhr kann vor und nach dieser einzelnen Geburt nicht beide Gleichungen erfüllen. Ab Tiefe fünf entfällt das Paar. Bei festgehaltenen übrigen Zeiten bleiben f und folglich die Lösungsmenge exakt gleich. Dieser Schutz erfordert, dass nur bestehende lange Arme verlängert werden. Eine neue Tochter direkt an F, zusätzliche freie Zeiten oder andere Randbedingungen würden die Begründung verändern.

Wir zählen alle sortierten Längentupel für ein bis drei Arme der Längen eins bis vier. Von 34 Formen haben 31 genau eine zulässige Lösung. Bei ausschliesslich ersten Armorten fehlt sie, ebenso bei F allein im selben Zeitfenster. [Lauf.txt](Lauf.txt) enthält alle Klammern. Für alle 42 Einzelschritte zwischen lösbaren Formen liegen die Klammern getrennt. Für die Verlängerungen von vier auf fünf und sechs prüft der Code die Gleichheit der Kubiken.

| Abschluss | X = u, gerundet |
|---|---:|
| (2,2) | −0,971351 |
| (2,3) | +0,145091 |
| (3,3) | +0,331839 |
| (2,4) | −0,099192 |
| (4,4) | 0 exakt |

Nach (2,3) genügt eine weitere Geburt. Der kurze oder der lange Arm kann wachsen. Trotz derselben Gesamtzahl unterscheiden sich die beiden stationären Schlusswerte um mehr als 0,431. Die Dreiecksungleichung erzwingt für jeden vor der Wahl unveränderlich gespeicherten Schätzwert in wenigstens einer dieser Fortsetzungen einen absoluten Fehler über **0,2155**. Dies setzt voraus, dass beide Stopps erlaubt sind. Im [ursprünglichen N87-Versuch](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n86_87/Herleitung.md) steht der Stopp nach vier Orten pro Arm fest. Mit vorab bekannter Armzahl und bekannten Zeiten ist der Schlusswert dort vorausberechenbar. Das garantiert keine Stationarität auf jedem Präfix.

## Gegenprobe bei unveränderter Ordnung

Die volle Gabel (4,4) bekommt an beiden Enden die Zeit 7+ε anstelle von 7. Alle anderen Randzeiten bleiben gleich. Das ist eine zusätzliche äussere Änderung. In jeder Endspalte ändert sich w/k um ε(−2+16u), da sich die vier Koeffizienten zu null summieren. Die Ableitung lautet

    f = −664ε + 32ε² − [14630 + 16ε(130+16ε)]u
        + (7122+384ε)u² − 804u³.

Für −0,05 ≤ ε ≤ 0 gilt f(0) ≥ 0, f(0,01) < 0 und auf diesem kleinen Intervall ∂f/∂u < −14000. Die Lösung ist dort stetig in ε. Alle Gewichte bleiben positiv und kleiner als eins, denn w_F/k = 33−6u und die Armwerte w/k weichen um weniger als zwei von 49,5 ab. Die beiden exakten Klammern bei ε = −0,0497 und −0,0493 liefern X über 0,0022796 beziehungsweise unter 0,0022611. Dazwischen liegt der nachgerechnete Mittelwert 0,0022634258… der gleich häufigen Armzahlen eins und drei bei ε = 0. Nach dem Zwischenwertsatz kann eine deterministische Gabel diesen Mittelwert exakt treffen. Das Beispiel ist nachträglich konstruiert. Es gleicht weder die Verteilungen noch die Randdaten an.

**Folge für den Uhrenvergleich.** Ein stationärer Skalar X lässt die Ursache beim Vergleich verschiedener zulässiger Endpräparationen offen. Für einen beobachtbaren Frequenzvergleich braucht man wiederholte, kausal gespeicherte Zeitmarken und ein Übertragungsprotokoll. Die Rechnungen prüfen keine Rückwärtswirkung und keine physikalische Eigenzeit.
