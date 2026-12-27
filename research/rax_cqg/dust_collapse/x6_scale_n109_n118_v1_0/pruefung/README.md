# N109–N118 nachrechnen

Das ZIP entpacken und im Ordner X6_SCALE_N109_N118 mit Python 3.12 ohne Zusatzpakete ausführen.

    python3 -IBS verify.py

Referenzumgebung Python 3.12.16. Alle Eingaben sind im Paket enthalten. Exakte Brüche, keine Zufallszahlen. Der Test vergleicht Inventar, SHA-256 und Programmausgaben, ausserdem die zwei unabhängigen Berechnungen der 43 Zeitlasten und der neun nichtlinearen Lasten. PASS umfasst die Reproduktion von Ausschlüssen und Gegenbeispielen. Zur Neuerstellung des ZIP aus dem übergeordneten Ordner python3 -IBS X6_SCALE_N109_N118/pack.py aufrufen.

[Entscheidungen und Herleitungen](Entscheidung.md) · [N118-Plan](probe/Plan.md) · [Ausgangsstand auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0)

Referenzlauf.txt ist das Protokoll der getrennt ausgeführten Vorserie. Deren Dateien werden für die neuen Tests nicht benötigt. Die sechs Verzeichnisse enthalten je test.py und Lauf.txt. skala verwendet zusätzlich die Funktion solve aus rand für die verzögerte Auskunft. Die Zeichen H und G haben in den lokalen Herleitungen unterschiedliche Bedeutungen. Die Tabellen zu N109 nennen die hinzuzufügende Last, die Gegenrechnung nennt die innere Ableitung mit umgekehrtem Vorzeichen.
