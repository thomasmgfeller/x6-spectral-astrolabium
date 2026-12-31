# N949–N958 offline prüfen

ZIP vollständig entpacken. In diesem Ordner mit CPython 3.12 und Standardbibliothek ausführen.

    python3 -IBS verify.py

Der vollständige Test prüft die SHA-256-Listen, rekonstruiert den alten Dateisatz in einem temporären Verzeichnis und rechnet 26 ältere, vier N948- und fünf neue Ergebnisse nach. Mit --kurz entfallen die ersten 26 Neuberechnungen. Deren Eingabedateien bleiben prüfsummengesichert. Der vollständige Lauf benötigt je nach Gerät mehrere Minuten. Keine Netzwerkzugriffe, Zufallszahlen oder zusätzlichen Pakete. Referenzumgebung CPython 3.12.16 auf Linux. REPLAY OK bestätigt die Reproduktion des negativen Entscheids.

[Prüfplan](Pruefplan.md) · [Beschluss](N953.md) · [Abschluss](Entscheidung.md) · [Status und Versionsnachweise](lauf.json)

Die Dateien aus [#698](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c70519efd4a735f77da42567a29e84cba1d8cbdf/research/rax_cqg/dust_collapse/x6_scale_n939_n948_v1_0/pruefung) bleiben für die Rechnung bytegleich. Altplan.md wird nur zur Reproduktion als Pruefplan.md im temporären Ordner eingesetzt. Die historische Liste N948.sha256 enthält auch damalige Berichtsteile und die damalige Laufsteuerung. Die hier verwendete Teilmenge wird in replay.py bestimmt. Die aktuelle SHA256SUMS umfasst alle hiesigen Dateien ausser sich selbst. Der Vertrauensanker für den Entscheid ist der veröffentlichte Commit.
