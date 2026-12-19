# X6-SCALE und Python-causets

Dieser lokale Test prüft N25 und N26 aus der öffentlichen [Modell.json](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5f42122e81c9ce957783d8bf2a1b3d30e4ea1ef4/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/pruefung/quellen/Modell.json). Er vergleicht nur die diskrete Ordnung. Weder das Staubfunktional noch die Entstehung eines Zweiges, ein Kontinuumslimes oder ein Experiment sind Gegenstand dieser Gegenrechnung. Es handelt sich um eine interne Prüfung mit externer Software.

## Ausführung

In diesem Verzeichnis mit CPython 3.12.16 und der Standardbibliothek ausführen. Der Aufruf erstellt keine Dateien. Das Ergebnis steht zum Vergleich in Ereignisse.json.

    python3 -IBS ordnungstest.py

Für eine zweite Prüfung mit bereits verfügbarem NumPy den folgenden Aufruf verwenden. Der dokumentierte Lauf nutzte NumPy 2.3.5. Das Ergebnis steht in Matrizen.json.

    python3 -IB ordnungstest.py --matrix

Ein optionales Positionsargument gibt den Pfad zu einer anderen Kopie derselben Modell.json vor. Die Prüfsumme wird in beiden Fällen abgeglichen.

    python3 -IBS ordnungstest.py /pfad/zur/Modell.json
    python3 -IB ordnungstest.py --matrix /pfad/zur/Modell.json

Beide Aufrufe laden die zwei geprüften Module nach Bedarf aus dem lokalen Namensraum causets. Ein anderes, regulär installiertes Paket gleichen Namens kann die Matrixprüfung verhindern. Der Prüfer bricht in diesem Fall ab. Es erfolgen keine Installationen und keine Netzwerkzugriffe. Die Prüfsummenliste SHA256SUMS lässt sich vorab mit `sha256sum -c SHA256SUMS` kontrollieren.

## Vergleich

Der Referenzweg zählt die Zwischenereignisse direkt in der strikten Relation. Der Ereignistest gibt ausschliesslich die daraus ermittelten direkten Vorgänger an CausetEvent und vergleicht die rekonstruierte Ordnung, die Links und die offenen Intervalle mit den ursprünglichen Daten. Er verwendet zwei topologische Reihenfolgen und verschiedene Beschriftungen. Der Matrixweg übergibt an FromFutureMatrix die gesamte transitive Relation mit Zeile für Quelle und Spalte für Ziel. Die automatisch erzeugten Etiketten beginnen bei eins. Vor dem Rückvergleich wird die Reihenfolge der Ereignisse ausdrücklich angegeben.

| Fall | Relationen | Links | N0, N1, N2, N3 | X6-Intervallsumme | Ideale |
|---|---:|---:|---|---:|---:|
| N25 | 190 | 40 | 40, 29, 27, 29 | 46 | 470 |
| N26 | 205 | 45 | 45, 27, 32, 30 | −48 | 506 |

Die X6-Intervallsumme ist N − N0 + 9N1 − 16N2 + 8N3. Hier bezeichnet Nk die Anzahl vergleichbarer Paare mit genau k inneren Ereignissen. Die Berechnung der Ideale und der Intervallsumme erfolgt im Prüfskript. Beide Ordnungen haben Kettenhöhe zwölf Ereignisse und die Quellen 17 und 20 haben die direkten Nachfolger 18 und 22 gemeinsam.

### Drei Kontrollfälle

Die folgenden Beobachtungen gelten für die beigefügte Version und die beiden Ordnungen. Sie werden gesondert geprüft.

- Bei den unvergleichbaren Quellen 17 und 20 liefert die Klassenmethode isLink den Wert True. Diese Methode prüft nur die Leere des Zwischenraums. Im Haupttest ist die Vergleichbarkeit vorab gesichert oder die gerichtete Methode isFutureLink wird eingesetzt.
- FutureOf mit intersect=True liefert für das Quellenpaar eine leere Menge. Die Schnittmenge der beiden Future-Eigenschaften hat neun bzw. zehn Elemente und entspricht der Eingaberelation.
- Bei Übergabe der reinen Linkmatrix an FromFutureMatrix enthält die zurückgelesene FutureMatrix in ursprünglicher Reihenfolge nur 158 bzw. 173 Relationen. Die vollständige Eingabematrix und der separate Aufbau aus direkten Eltern stellen sämtliche Relationen wieder her.

## Herkunft

[Python-causets von Christoph Minz](https://github.com/c-minz/Python-causets) wurde am [Commit 0bad894f](https://github.com/c-minz/Python-causets/commit/0bad894fc868e803f648165e89c26d088ce93d4f) vom 9. November 2026 geprüft. Die drei unveränderten Dateien in causets/ umfassen die Module causetevent.py und causet.py und die Lizenz BSD-3-Clause. Quelle.json weist die vollständigen Git-Objektkennungen und SHA-256-Werte aus. Das übergeordnete Importmodul des Projekts und die Module für Darstellungen oder Zufallsstreuungen sind hier ausgelassen. Die externe Software bestätigt keine physikalischen Aussagen über das X6-Modell.
