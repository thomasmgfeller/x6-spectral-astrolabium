# N238 · Was geschieht, wenn eine Nachricht selbst ein Ereignis ist?

[Prüfer](test.py) · [Protokoll](Lauf.txt) · [Vorgänger N228](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/83ce1658bf990412a429af0e40bb20154d72d52c/research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0/pruefung/kontrolle) · [Zeiteinschliessung N218](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/kontrolle)

Interne Gegenrechnung mit bekannten Modellvorgaben und bekannten Vergleichszahlen. Die beiden Verfahren zur Paarwahl und zur Wirkungsableitung verwenden keine anderen Testprogramme oder Ergebnisdateien. Kein Blindversuch, keine externe Replikation. N238 prüft besonders die konkurrierenden Paarangebote und die Abschlussregel. Die Herkunft der Angebote und freien Anfangsbestände folgt daraus nicht.

## Eine lineare Folge von Abstimmungen verhindert den Zielausgleich

Wir beginnen bei 77 Orten. Als alternative Fortsetzung sollen die beiden g eines bestimmten Paars zunächst ein gemeinsames Ereignis erzeugen. Bis zum ursprünglich vorgesehenen h kann eine beliebige nichtleere endliche Kette solcher Zwischenereignisse liegen. Das erste hat genau die beiden g als direkte Eltern, jedes folgende nur seinen Vorgänger. h schliesst diese Kette zur ursprünglichen Zeit ab. Keine weiteren Abzweigungen unterwegs. Alle anderen Rollen einschliesslich des gemeinsamen p behalten ihre bisherige Anordnung. Wir schreiben Zeiten relativ zu 13 und bezeichnen die ersten beiden neuen gemeinsamen Zeiten einschliesslich h mit a,b. Es gilt x = 1/64 < y < a < b ≤ 1/4 für die f- und g-Zeiten x,y.

Die bisherige e-Reaktion verschwindet am gewählten alten g-Wert durch die Gleichung in gap. e sieht den ersten gemeinsamen Ort mit zwei Zwischenorten f,g und den zweiten mit drei. Alle späteren gemeinsamen Nachfolger sind ausser Reichweite. Mit den Schichtwerten 16 und −8 folgt an jedem der zwei betroffenen e exakt

    M_a = 137/2 + 2[(a−y)² − 9(a−x)² + 16a²],
    M_b = 137/2 + (b−a)² + 2[−9(b−y)² + 16(b−x)² − 8b²],
    R_e = T + 16a M_a − 8b M_b,       T = u₆(137/2 + 6u₆²).

Dabei ist T > 942 gemäss Zeitklammer der Vorserie. Wegen M_a ≥ 137/2 − 18/16 > 0 und M_b ≤ 137/2 + 33/16 < 71 ergibt sich **R_e > 800**. Kein Wahlzeitpunkt in dieser Klasse erhält die 18 Nullbedingungen. Das gilt auch bei anderer Fortführung oberhalb von h, solange kein neuer Beitrag von der Seite hinzukommt. Es gilt nicht für beliebige Nachrichtenordnungen oder abweichende Rollen und Zeiten.

Für genau eine Zwischengeburt in der Mitte zwischen g und h sind sämtliche Gewichte zulässig. Jeder der zwei betroffenen Zweige hat R_e ≈ +970,379154, R_f ≈ −1106,532481 und R_g ≈ −1948,063805. Damit verbleiben zwölf Zielnullen. Alle übrigen 59 alten Reaktionen sind unverändert. Die neue Nachricht trägt selbst R_a ≈ +665,265523, die volle Wirkung steigt gegenüber dem Doppelweg um 32,399812. Das ist eine alternative Planung vor h, keine nachträgliche Änderung. Ein Hilfsverfahren mit Nachrichten ausserhalb der X6-Ordnung bleibt daher eine erhebliche Zusatzannahme.

## Wirkungsprüfung und Kontrollfälle

Die direkte Vorgängerliste wird durch Rückwärtssuche geschlossen. Für jede Spalte j erhöhen wir für jeden ihrer Vorfahren k den Zähler aller Vorfahren i von k um eins. Dadurch erhalten wir nᵢⱼ, einschliesslich paralleler Wege ohne Doppelzählung. Mit c = (1,−9,16,−8,0,…), Dⱼ = Σ c(nᵢⱼ)(tⱼ−tᵢ)² über i ≺ j, Mⱼ = 137/2 + Dⱼ und z = 1062/137 wird ausgewertet

    Lⱼ = 1024(wⱼ−1/8)² − wⱼ(19+zDⱼ)/2,     S = Σ Lⱼ.

Die vier festen Gewichte bleiben 1/8. Für alle freien Gewichte gilt wⱼ = zMⱼ/4096. Der Prüfer kontrolliert die Identität Lⱼ = 16 − 1024wⱼ² an jeder freien Spalte. Seien S(k) die Werte bei um k verschobener Zeit eines einzelnen Ortes mit den zu diesem Polynomwert nachgeführten Gewichten. Das Polynom hat höchstens Grad vier, daher gilt ohne Taylorrest

    R = (4096/z²) [S(−2) − 8S(−1) + 8S(1) − S(2)] / 12.

Am Auswertungspunkt verschwindet der Zusatzterm des Gewichts wegen Stationarität. Die Hilfsverschiebungen sind formale Polynomauswertungen auf fester Ordnung, keine zulässigen Zeitabläufe. Die Summe aller R verschwindet exakt auf dem Gitter. Die Endlasten sind Zeitreaktionen, keine Energien.

| Aufbau | Zielnullen | S | M am Abschluss |
|---|---:|---:|---:|
| 100 Orte | 18 | −646,736568 | 223,296330 |
| 101 mit zweitem p ausserhalb der Vergangenheit von s | 12 | −778,610717 | 223,296330 |
| 101 mit zweitem s | 18 | −813,610218 | je 223,296330 |
| 101 mit einer Nachricht | 12 | −614,336757 | 223,296330 |
| 113 mit einem p über acht e | 24 | −796,291270 | 275,415889 |
| 114 mit zwei p über je vier e und einem s | 24 | −838,926821 | 274,146649 |
| 115 mit zwei p über je vier e und getrennten s | 24 | −762,582884 | je 171,323324 |

Im letzten Fall bleiben die Paare innerhalb der Vierergruppen. Die Endreaktion je s beträgt −7796,524679. Der getrennte Abschluss hebt die Wirkung um 76,343937 gegenüber dem gemeinsamen Abschluss bei denselben p. Anders als eine Kopie mit denselben Eltern sieht jedes s hier weniger Eltern. Der Erfolg der Zielgleichungen bleibt gleich. Die Lasten an den neuen Orten unterscheiden sich.

## Drei feste Sechsergruppen und 18 Zweige

Zwei Gruppen sind verbunden, falls ein h-Paar beide trifft. Für jede Zusammenhangskomponente wird ein s über allen zugehörigen p und r erwogen. Ein s über d Gruppen kennt d p und 3d r. Für jede Gruppe gilt die gleiche Formel wie im Grundfall, da die beiden Doppelwege eines Paars bis k reichen und h sowie die e über die Schichtgrenze hinaus liegen. Also

    M_s(d) = 137/2 + d [M_s(1) − 137/2].

Damit genügt eine repräsentative Ordnung je Komponentenform für die Gewichtsentscheidung. Die unteren Rollen hängen nur von ihrer eigenen Vergangenheit ab. Die Vergleichsfälle verwenden keine Zeitkorrektur.

| Grössen der Komponenten | Orte | grösstes M_s | Ergebnis | perfekte Paarungen |
|---|---:|---:|---|---:|
| 1 + 1 + 1 | 182 | 223,296330 | zulässig | 3375 |
| 2 + 1 | 181 | 378,092661 | zulässig | 457650 |
| 3 | 180 | 532,888991 | w_s ≈ 1,008511, verworfen | 33998400 |

Alle 54 Zielgleichungen und die 59 Vergleichswerte bleiben auch im rechnerisch verworfenen Fall erfüllt. Die zugehörigen Werte im Protokoll gehören dort zum unzulässigen Kandidaten. Für den vollständigen Wahlgraphen mit gleichförmiger, unabhängiger Nachbarwahl U und Wiederholung ist die Endpaarung wegen Permutationssymmetrie der Wahl und fast sicherer Vollendung gleichverteilt, sofern die festen Gruppen die Wahl nicht beeinflussen. Bei mindestens zwei verbleibenden Teilnehmern besitzt jede Runde eine positive, für die endliche Familie nach unten beschränkte Chance, mindestens eine Kante zu bilden.

Mindestens eine vollständig intern gepaarte Gruppe ist genau dann vorhanden, wenn die Gewichte zulässig sind. Eine vorgegebene intern gepaarte Gruppe erlaubt 5!! · 11!! Paarungen. Zwei solcher Gruppen erzwingen die dritte. Die Wahrscheinlichkeit der Gewichtszulässigkeit ist deshalb

    [3 · 5!! · 11!! − 2 · (5!!)^3] / 17!! = 683/51051.

Das Programm prüft dies durch Rekursion über die zuerst freie Position, ihre möglichen Partner und die bisher an Überkreuzungen beteiligten Gruppen. Diese Aussage gilt unter vollendeter Gruppenbildung und vorausgesetzter Ausführung der Abschlüsse. Sie belegt keine lokale Kenntnis der Komponenten.

## Unabhängige Gegenprobe der Wahlrunden

Für jede Menge disjunkter Kanten ist die Wahrscheinlichkeit, dass alle ihre Paare in einer Runde gegenseitig wählen, das Produkt der inversen Knotengrade ihrer Endpunkte. Weitere Paare sind dabei erlaubt. Durch Inversion der Teilmengensummen nach jeder einzelnen Kante berechnet der Test die Wahrscheinlichkeit jeder exakten Paarmenge. Anschliessend werden Enderfolg und mittlere Rundenzahl rekursiv aus den kleineren Restgraphen bestimmt. Die leere Wahl führt zurück zum gleichen Zustand. Ihre Wahrscheinlichkeit p₀ wird durch Division durch 1−p₀ berücksichtigt. Isolierte übrig gebliebene Knoten verhindern den Vollerfolg.

Für K₆ ergeben sich 7360, 7170, 1080 und 15 von 15625 Möglichkeiten mit null bis drei Paaren in der ersten Runde und im Mittel 118459/28101 Runden bis zum Ende. Auf den Pfaden mit 4, 6, 8 und 10 Knoten sind die Vollerfolgswahrscheinlichkeiten 3/4, 17/32, 381/1024 und 34125/131072. Die Wahrscheinlichkeit bezieht sich auf das explizite Wahlverfahren. Andere Wahlgesetze und Zeitpläne sind in dieser Gegenprobe NOT_RUN.

## Fehlergrenzen

Der Prüfer nutzt ganzzahlige Zeiteinheiten 1/(2·10⁴⁰). Die alten g werden durch Vorzeichenwechsel eingegrenzt. Die bekannten Zentren für v,w,u₆ haben Radius 10⁻²⁴ gemäss N218. Die Übertragung von u₆ auf u₄ und u₈ verstärkt den Fehler um weniger als 7 durch die Ableitungsgrenzen 470 und 68. Alle Eingabefehler einschliesslich der Rundung des Mittelpunkts liegen somit unter 10⁻²³. Bei maximal 182 Orten, Abständen unter 21 und |c| ≤ 16 ist der Fehler je M kleiner als 3·10⁻¹⁸. Der Abstand aller Gittergewichte von beiden Grenzen übersteigt 10⁻¹². Mit |M| < 600 an allen freien Spalten folgt aus der linearen Ableitung jedes Abstandsterms ein Fehler je R unter 3·10⁻¹³ und aus der quadratischen Wirkung ein Gesamtfehler unter 10⁻¹⁴. Protokollwerte sind auf acht Nachkommastellen gerundet.

Die exakten Nullbedingungen der unveränderten Zweige folgen aus der Zeitlösung von N218 und den verschwindenden Schichtkoeffizienten aller zusätzlichen fernen Spalten. Beim Wechsel der Seitenblöcke ist der p-Beitrag je e exakt T gemäss der streng monotonen Seitengleichung aus N228. Kleine Gitterreste allein wären kein Existenzbeweis. Alle Versuche betreffen interne Modellprüfungen bei Λ = 0, P3 HOLD.
