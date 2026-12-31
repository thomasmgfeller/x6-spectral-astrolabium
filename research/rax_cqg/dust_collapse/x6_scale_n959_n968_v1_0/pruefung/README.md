# N959–N968 offline prüfen

ZIP entpacken. Im Paketordner mit CPython 3.12 und Standardbibliothek ausführen.

    python3 -IBS verify.py

Der volle Lauf kann mehrere Minuten dauern. Er prüft SHA-256, den bei N963 festgeschriebenen Nachweisstand, die Schrittfolge, 82 übernommene Dateien, 35 frühere Rechnungen und vier neue Programme. Mit --kurz entfallen die 26 ältesten Neuberechnungen. Die Prüfsummen bleiben aktiv. Ein erfolgreiches REPLAY bestätigt die Reproduzierbarkeit des STOP. Es ist kein PASS der Hypothese.

[Plan](Pruefplan.md) · [Kraft](Kraft.md) · [Energie](Budget.md) · [Gegenprobe](Kontrolle.md) · [Auslese](Paare.md) · [Entscheid](N963.md) · [Abschluss](Entscheidung.md) · [Laufdaten](lauf.json)

[Stand #699](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/fa972b1e758ee0c087c4f0a38f3879e4852a7902/research/rax_cqg/dust_collapse/x6_scale_n949_n958_v1_0/pruefung). Dessen Prüfplan heisst hier Plan953.md, die damalige Prüfsummenliste N958.sha256. Historische Listen enthalten auch dortige Berichtsteile und frühere Laufsteuerungen. Nur die in beleg.py und replay.py bestimmten Eingaben werden übernommen. Die aktuelle SHA256SUMS umfasst alle Dateien des Prüfverzeichnisses ausser sich selbst. Die Commitverweise in lauf.json dienen als externe Anker. Eine Prüfsumme ist keine Signatur.
