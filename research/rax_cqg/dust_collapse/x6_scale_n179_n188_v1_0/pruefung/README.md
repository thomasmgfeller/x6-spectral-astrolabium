# N179–N188 nachrechnen

Im entpackten Ordner X6_SCALE_N179_N188 oder hier in pruefung ausführen, getestet mit CPython 3.12.16 unter Linux. Keine Installation, Netzabfrage oder Zufallszahl erforderlich.

    python3 -IBS verify.py

Der Prüfer kontrolliert die Dateiliste und SHA-256, reproduziert vier Protokolle und vergleicht die Einschliessungen zweier Rechenwege. PASS bestätigt die Reproduktion einschliesslich der Ausschlüsse. [Entscheidungen](Entscheidung.md) · [Plan](Plan.md). Die Unterordner enthalten je Herleitung.md, test.py und Lauf.txt. Die Geräteproben verwenden zusätzlich Gleitkommazahlen mit im Programm angegebenen Toleranzen. Abweichende Rundungen der letzten Druckstelle können den Textvergleich auf anderen Systemen auslösen.

Für einen bytegleichen Neubau im Elternordner des entpackten Pakets ausführen

    python3 -IBS X6_SCALE_N179_N188/pack.py

[Vorserie.txt](Vorserie.txt) entstand separat am angegebenen Quellstand im Projektstamm. Die Vorserie ist keine Laufzeitabhängigkeit.

    git rev-parse HEAD
    python3 -V
    D=research/rax_cqg/dust_collapse
    (cd "$D/x6_scale_n169_n178_v1_0" && sha256sum -c SHA256SUMS && python3 -IBS pruefung/verify.py)
    head -3 "$D/x6_scale_n159_n168_v1_0/pruefung/code/Lauf.txt"
    sha256sum "$D/model_contract_v0_1/CONTRACT.md" "$D/x6_scale_n159_n168_v1_0/pruefung/code/Lauf.txt"
