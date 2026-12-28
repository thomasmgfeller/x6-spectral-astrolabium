# N205–207 · Welche Verbindungen verrät die Ordnung?

[Prüfprogramm](test.py) · [Vollständige Zählung und Kontrollwerte](Lauf.txt) · [Ausgangsmodell N194–197](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d319a3a19affafc011df8632141c55d3a6e710c6/research/rax_cqg/dust_collapse/x6_scale_n189_n198_v1_0/pruefung/struktur/Herleitung.md)

## N205 · Bis zu drei Orten bleiben die Häufigkeiten gleich

Die ursprüngliche N197-Familie hat **89 Orte**. Hier gehören zu jedem Seitenort p genau zwei direkte Eltern. Der gemeinsame Seitenort mit sechs Eltern aus der 87er-Konstruktion gehört zu einem anderen Versuch. Wir verwenden Variante II mit dem fünfteiligen Stamm, zwei Armen der Länge neun und den fünf Zeilen 00020, 02002, 00600, 20020, 02000. Jede der 18 Ketten besteht aus e, f und g. Ausgewählt sind die sechs Ketten mit Eltern A₇ und B₇.

Die Paarung H der sechs g bleibt bei (01)(23)(45). Je ein h folgt beiden g eines Paares, danach folgen k und ℓ. Die Paarung P der sechs e durch die drei p durchläuft alle 5·3·1 = 15 Möglichkeiten. Die beiden Paarungen können gemeinsame Paare haben. Deren Anzahl heisst q. Für jedes e bleibt die Reaktion aus dessen einzigem p gleich, denn der zweite Elternort von p hat dieselbe Zeit und dieselben älteren Eltern. Kein p liegt in der Vergangenheit eines anderen Ortes. Damit bleibt der Zielausgleich von N197 erhalten.

Das Programm baut jede strikte Vergangenheit als Vereinigung der direkten Eltern und ihrer strikten Vergangenheiten auf. Alle 15 Ordnungen haben das gleiche Histogramm der offenen Intervalle bei 1549 vergleichbaren von 3916 ungeordneten Paaren. Auch die Häufigkeiten aller fünf induzierten Ordnungen auf drei Orten stimmen überein.

| Antikette | Eine Relation | Ein Ursprung, zwei unvergleichbare Nachfolger | Zwei Ursprünge, ein Nachfolger | Kette |
|---:|---:|---:|---:|---:|
| 44128 | 15417 | 39429 | 3282 | 11308 |

Kontrolle der Zählung. Für i, j, k in Geburtsreihenfolge kodieren drei Bits die Relationen i vor j, i vor k und j vor k. Die Kombination mit erster und letzter Relation bei fehlender mittlerer Relation ist durch Transitivität ausgeschlossen. Das Programm zählt für jedes i, j die möglichen k durch Mengenoperationen auf den Zukunftsmengen. Die Summe ist 113564, also die Anzahl aller Dreiermengen.

### Vier Orte reichen zur Unterscheidung der drei Klassen

Ein induziertes K₂,₂ hat zwei unvergleichbare untere Orte und zwei unvergleichbare obere Orte. Beide unteren liegen vor beiden oberen. Die vier Relationen müssen in der Gesamtordnung keine direkten Verbindungen sein. Für jedes unvergleichbare untere Paar zählt der Prüfer die ungeordneten Paare in der gemeinsamen strikten Zukunft und zieht die vergleichbaren davon ab.

| Komponenten oben | q | Anzahl Fälle | K₂,₂ in allen 89 Orten | Spur(C²), gerundet |
|---|---:|---:|---:|---:|
| 10 + 10 + 10 | 3 | 1 | 82293 | 7800947,507 |
| 10 + 20 | 1 | 6 | 82287 | 7725491,169 |
| 30 | 0 | 8 | 82284 | 7687763,000 |

Die Komponenten beziehen sich auf den ungerichteten Vergleichbarkeitsgraphen der sechs Tripel und ihrer Nachfolger. Die Gesamtordnung bleibt zusammenhängend. Vier ist in dieser Familie die kleinste Grösse eines induzierten Musters, dessen **Häufigkeit** die drei Klassen trennt.

Warum genau 3q zusätzliche Vierermengen entstehen, folgt aus der Vergangenheit jedes p. Sie enthält die 19 gemeinsamen älteren Orte und die beiden e. Jedes p ist maximal und kann daher nur oben im Muster stehen. Muster ohne p bleiben fest. Für zwei verschiedene p ist die gemeinsame Vergangenheit genau die Menge der 19 älteren Orte. Für p und einen anderen oberen Ort bleibt der Anteil aus diesen 19 Orten unabhängig von der Wahl der e. Ein unteres Paar aus einem e und einem der 19 Orte wäre vergleichbar. Die zwei e selbst können unten stehen, wenn ihr Partnerort oben neben p ein gemeinsamer Nachfolger beider e ist. Das sind genau h, k und ℓ bei identischer Paarung.

### Rekonstruktion aus der unmarkierten Endordnung

Die vollständige Endordnung enthält mehr Information als die globalen Häufigkeiten. In allen geprüften Ordnungen erkennt das Programm die ausgewählten e als genau die Orte mit **19 strikten Vorgängern und sechs strikten Nachfolgern**. Für zwei verschiedene erkannte e zählt man die gemeinsamen strikten Nachfolger.

| Anzahl | Gemeinsamer Anschluss |
|---:|---|
| 0 | keiner |
| 1 | p |
| 3 | h mit k und ℓ |
| 4 | beide |

Denn f und g gehören jeweils nur einem Zweig. Damit sind beide Paarungen bis auf Umbenennung aus der vollen Ordnung rekonstruierbar. Diese Aussage nutzt die spätere Zukunft der e. Sie liefert keine lokale Auswahlregel bei der Geburt.

## N206 · Statische Krümmung als zweite Prüfung

C ist die reduzierte Hesse-Matrix auf den m = 6 ausgewählten **e-Zeiten**. Das unterscheidet sich von zwei vollständigen Tripeln in N194. Alle anderen Zeiten und die Ordnung bleiben fest, freie Gewichte folgen stationär. Die Wirkung wird wie in N194 durch z²/4096 geteilt. H und P stehen nun auch für die symmetrischen Permutationsmatrizen der beiden Paarungen.

Für einen gemeinsamen Nachfolger j von zwei e trägt der Term −Mⱼ²/4 zur gemischten Ableitung genau −2cᵢⱼcₖⱼ(tⱼ−tᵢ)(tⱼ−tₖ) bei. In Mⱼ sind die einzelnen Abstandsquadrate additiv. Daher hat Mⱼ selbst keine gemischte Ableitung nach verschiedenen e. Ab e gelten für h, k, ℓ die Schichtkoeffizienten 16, −8, 0 und für p der Koeffizient 1. Alle Diagonaleinträge d sind gleich, weil jedes e dieselben Einzelbeiträge erhält. Mit den Zeiten t, v, u der Orte h, k, p relativ zu 13 folgt

    a = −512 t² − 128 v²,    b = −2 u²,    C = d I + a H + b P.
    H² = P² = I,    Spur(H) = Spur(P) = 0,    Spur(HP) = 2q.
    Spur(C²) = m(d² + a² + b²) + 4qab.

Der Unterschied pro zusätzlichem gemeinsamen Paar ist 4ab ≈ 37728,169 und streng positiv. Die Formel gilt algebraisch auch an den exakten N192-Zeiten. Bei festgehaltenen statt nachgeführten Gewichten entfällt der hier benutzte gemischte Beitrag.

Zur Kontrolle rekonstruiert das Programm C direkt aus den zeitabhängigen Termen der Wirkung. Auf jeder Geraden ist sie höchstens quartisch. Die zweite Ableitung folgt exakt aus den Werten an −2δ, −δ, 0, δ, 2δ mit den Faktoren (−1,16,−30,16,−1)/(12δ²). Die gemischten Ableitungen folgen durch Polarisation. Die Gitterweite ist δ = 10⁻¹². Geprüft werden die gemeinsame untere und die gemeinsame obere Zeitecke der N194-Boxen. Diese rationalen Proben kontrollieren die Rechnung und sind keine erneuten Existenzbeweise. Für unbeteiligte g wird kein Zeitwert benötigt. Deren Abstandsquadrate treten in keiner der variierten Zeitableitungen auf.

## N207 · Ein Gegenbeispiel mit acht Zweigen

In einer **separaten Erweiterung** erhöhen wir die Anzahl der Tripel über A₇ und B₇ von sechs auf acht. Alle übrigen Zellen bleiben gleich. Aus 83 Orten vor den Anschlüssen werden 99. Die ursprüngliche Gesamtzahl von 18 Tripeln ist hier bewusst aufgegeben. Die Gewichts- und Reaktionsterme der jeweils gewählten Zweige bleiben gleich, da die hinzugefügten parallelen Ketten keine Zwischenorte auf den bestehenden Relationen erzeugen. Ältere Reaktionen können sich ändern. Dies ist eine Strukturkontrolle ohne Anspruch auf dieselbe Präparation oder eine weitere Wachstumsgeneration.

Bei festem H durchläuft das Programm alle 7·5·3·1 = 105 Möglichkeiten für P. Alle Intervallhistogramme stimmen innerhalb dieser Erweiterung überein. Die fünf Dreierzahlen sind 67672, 19976, 52283, 3800 und 13118 in der Reihenfolge von N205.

| Komponenten oben | q | Anzahl Fälle | K₂,₂ in allen 99 Orten |
|---|---:|---:|---:|
| 10 + 10 + 10 + 10 | 4 | 1 | 112120 |
| 10 + 10 + 20 | 2 | 12 | 112114 |
| 10 + 30 | 1 | 32 | 112111 |
| 20 + 20 | 0 | 12 | 112108 |
| 40 | 0 | 48 | 112108 |

Die letzten beiden Klassen haben identische K₂,₂-Zahlen und dieselbe Spur(C²). Die obere Teilordnung ist über die 19 und sechs Vorgänger- und Nachfolgerzahlen erkennbar. Die verschiedenen Komponentengrössen beweisen daher auch ohne vorgegebene Markierungen, dass die Gesamtordnungen der beiden Klassen nicht isomorph sind.

### Was höhere Spuren in dieser Familie leisten

Für X = C − Spur(C) I/m, R = HP und Z = X² − (a²+b²)I gilt

    Z = ab (R + R⁻¹).
    Spur(Zʲ)/(ab)ʲ = Σₖ binom(j,k) F(|j−2k|),    0 ≤ k ≤ j,
    F(j) = Spur(Rʲ),    F(0) = m.

Das Produkt R durchläuft auf jedem alternierenden Kreis der beiden Paarungen zwei Schritte. Ein gemeinsames Paar zählt als Kreis der Länge zwei. Jeder Kreis mit 2s Zweigen erzeugt zwei Zyklen der Länge s in R. Er bildet eine obere Komponente mit 10s Orten. Bei q = 0 und acht Zweigen ist F(2) im Fall 20 + 20 gleich acht und im Fall 40 gleich null. Daher übertrifft die vierte zentrierte Spur des ersten Falls die des zweiten um **16a²b²**. Das Programm bestätigt dies an beiden Zeitecken.

Allgemein lässt sich aus den geraden Spuren von X bis zur Ordnung m bei bekanntem a und b mit ab ≠ 0 zuerst Spur(Zʲ) für j bis m/2 bestimmen. In der Summe sind die beiden äussersten Terme zusammen 2F(j), der Rest hängt von kleineren Indizes ab. Die Rekursion liefert F(j). Die Zahl nₛ der alternierenden Kreise mit 2s Zweigen folgt anschliessend durch Abziehen der kleineren Teiler aus

    F(j) = Σ_{s teilt j} 2s nₛ.

Die Rekonstruktion stimmt in allen 240 Tests (120 Paarungen an jeweils zwei Zeitecken) mit den direkt gezählten Komponenten überein. Diese Aussage setzt genau zwei perfekte Paarungen mit gleichen lokalen Zeitdaten und bekannten gemeinsamen Koeffizienten voraus. Sie identifiziert keine universelle Raumdimension. Die statische Hesse-Matrix bestimmt ohne Kinetik weder reale Schwingungsfrequenzen noch Teilchen.
