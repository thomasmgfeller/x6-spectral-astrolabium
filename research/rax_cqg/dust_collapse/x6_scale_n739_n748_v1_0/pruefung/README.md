# N739–N748 nachrechnen

Das Paket entpacken und im Ordner X6_SCALE_N739_N748 ausführen

    python3 -IBS verify.py

Getestet mit CPython 3.12.16 unter Linux. Die vollständigen Aufzählungen verwenden keinen Zufall und keinen Seed. Die Standardbibliothek genügt. Der Prüfer kontrolliert Dateiliste und SHA-256, erzeugt drei Ergebnisdateien in einer temporären Kopie neu und vergleicht beide Enumerationsergebnisse und die Ordnungszeugen.

- [ordnung.py](ordnung.py) rekonstruiert neun vollständige Ordnungen und vier Bijektionen aus dem unveränderten [Kern](kern.py) des [Referenzpakets](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5681cdecfc0559a87a5055481d0a829b9cc38049/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/pruefung). [Ordnungen und Indexabbildungen](ordnung.json)
- [wege.py](wege.py) zählt Folgen, Inversionen und Quotienten. [Alle Folgen bis zum Endvergleich](wege.json). Matrizen sind neun Ziffern in Zeilenfolge. free bezeichnet den kleinsten Code unter 36 Umbenennungen, root erhält W, staged zusätzlich den Zwischenstand. Die Endung _swap erlaubt zusätzlich den Austausch der Seiten.
- [kontrolle.py](kontrolle.py) arbeitet mit Kantenmengen, Fixpunkten und einer direkten Umbenennung der Wörter. [Gegenrechnung](kontrolle.json)
- [Herleitung](Herleitung.md) und [Entscheidung](Entscheidung.md) trennen die exakten Aussagen von modellabhängigen Interpretationen. [Prüfplan](Pruefplan.md) und [Laufangaben](lauf.json)

Die Integritätsprüfung bestätigt die dokumentierten Dateien. Die inhaltlichen Schlüsse müssen getrennt beurteilt werden. Code unter Apache-2.0, siehe LICENSE und NOTICE.
