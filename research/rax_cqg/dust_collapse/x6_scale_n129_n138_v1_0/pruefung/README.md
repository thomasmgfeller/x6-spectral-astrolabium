# N129–N138 nachrechnen

Das Archiv entpacken und im Verzeichnis X6_SCALE_N129_N138 mit Python 3.12 ohne Zusatzpakete ausführen.

    python3 -IBS verify.py

Der Prüfer vergleicht Inventar, interne SHA-256-Werte und vier neu erzeugte Ausgaben. Er gleicht die exakten Grenzen und Kosten beider Rechnungen sowie die zehn Stoppentscheidungen ab. PASS bedeutet, dass sich auch die Ausschlüsse reproduzieren lassen. Referenzumgebung Python 3.12.16. Eine bytegleiche Kopie lässt sich aus dem übergeordneten Ordner mit python3 -IBS X6_SCALE_N129_N138/pack.py erzeugen. Das Zielarchiv wird dabei geschrieben.

[Prüfplan](Plan.md) · [Entscheid](Entscheidung.md) · [Referenzlauf](Referenzlauf.txt) der [Vorserie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c562fb9a81a1c1a1270d6000584d4e75caf6feef/research/rax_cqg/dust_collapse/x6_scale_n119_n128_v1_0). Jedes Teilverzeichnis enthält Herleitung.md, test.py und Lauf.txt. Die Vorserie wird zum Ausführen nicht benötigt.

Im Protokoll bilanz stehen je Zeile nach Sektor und Amplitude die Fälle exakt, 20, 24, 28 und 32 Nachkommabits. Bei Abbruch folgt auf den ersten betroffenen Index der Grund. Bei vollständigem Durchlauf folgt auf 32 das Paar der Markenzahlen. In energie steht 32 für einen vollständigen Lauf. In stabil bezeichnet die Kappe eine Kraftbegrenzung bei idealer Versorgung. Der Vergleich der beiden Versuche erfordert diese Unterscheidung.
