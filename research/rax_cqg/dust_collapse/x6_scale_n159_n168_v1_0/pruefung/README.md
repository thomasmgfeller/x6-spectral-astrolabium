# N159–N168 nachrechnen

CPython 3.12, nur Standardbibliothek, keine Zufallszahlen oder Netzaufrufe. Im ausgepackten Verzeichnis X6_SCALE_N159_N168 oder im Unterordner pruefung des Repositoriums ausführen.

    python3 -IBS verify.py

Der Prüfer vergleicht die vollständige Dateiliste und die SHA-256-Werte, führt sieben Rechnungen separat aus und vergleicht deren Ausgaben zeilenweise mit Lauf.txt. Dann verknüpft er unabhängige Rechnungen. In jedem Teilverzeichnis stehen test.py, Lauf.txt und Herleitung.md. Ein PASS gilt auch für die Reproduktion eines Gegenbeispiels.

- [Plan](Plan.md) und [Entscheid](Entscheidung.md)
- [N159/160](reaktion/Herleitung.md) und [N161/164](dynamik/Herleitung.md)
- [N162/163](code/Herleitung.md) und [N165/166](wachstum/Herleitung.md)
- [N167](statistik/Herleitung.md) und die beiden Gegenrechnungen [Rand](kontrolle/Herleitung.md) und [Wachstum](gegenprobe/Herleitung.md)

[Vorserie.txt](Vorserie.txt) enthält die getrennt wiederholten Kontrollen im [Basisstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/). In den dort genannten Ordnern jeweils sha256sum -c SHA256SUMS und python3 -IBS pruefung/verify.py ausführen. Beim Nachtrag liegt verify.py direkt im Ordner. Die alten Pakete sind kein Bestandteil dieses ZIP.

Für ein bytegleiches ZIP in einem frischen Elternverzeichnis python3 -IBS X6_SCALE_N159_N168/pack.py aufrufen. Das Archiv enthält die Quellen und Protokolle, der Bericht steht separat zur Verfügung.
