# N119–N128 nachrechnen

ZIP entpacken und im Ordner X6_SCALE_N119_N128 mit Python 3.12 ohne Zusatzpakete ausführen.

    python3 -IBS verify.py

Alle Eingaben sind enthalten. Referenzumgebung Python 3.12.16. Der Prüfer vergleicht Inventar, SHA-256, sechs unabhängig startbare Testausgaben und Spitzenwerte aus drei Rechenwegen. Die Skripte verwenden ganze Zahlen und Brüche. PASS bedeutet auch, dass negative Resultate reproduziert wurden. Referenzlauf.txt zeigt den separat ausgeführten Test der [Vorserie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/14990cc30f98a7f21a3797430b3a280a814a8481/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0). Sie ist für die neue Prüfung nicht erforderlich.

[Entscheidungen](Entscheidung.md) verlinkt alle Herleitungen. Jeder Teilordner enthält test.py und Lauf.txt. u bezeichnet in speicher die Eingangswelle, in stabil die Stelllast. In kontrolle verwendet die separate Rückleitungsprobe die doppelte Energieeinheit. Für eine bytegleiche Kopie aus dem übergeordneten Ordner python3 -IBS X6_SCALE_N119_N128/pack.py ausführen.
