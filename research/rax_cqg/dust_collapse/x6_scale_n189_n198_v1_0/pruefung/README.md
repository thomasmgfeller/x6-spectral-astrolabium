# N189–N198 nachrechnen

Im entpackten Ordner X6_SCALE_N189_N198 oder hier in pruefung ausführen, getestet mit CPython 3.12.16 unter Linux. Keine Installation, Netzabfrage oder Zufallszahl erforderlich.

    python3 -IBS verify.py

Der Prüfer kontrolliert die Dateiliste und SHA-256, reproduziert vier Protokolle und vergleicht die Einschliessungen der verschiedenen Rechenwege. PASS bestätigt die Reproduktion einschliesslich der Ausschlüsse. [Entscheidungen](Entscheidung.md) · [Plan](Plan.md). Die Unterordner enthalten je Herleitung.md, test.py und Lauf.txt.

Für einen bytegleichen Neubau im Elternordner des entpackten Pakets ausführen

    python3 -IBS X6_SCALE_N189_N198/pack.py

[Vorserie.txt](Vorserie.txt) entstand separat am angegebenen Quellstand im Projektstamm. Die Vorserie ist keine Laufzeitabhängigkeit.

    git rev-parse HEAD
    python3 -V
    D=research/rax_cqg/dust_collapse
    (cd "$D/x6_scale_n179_n188_v1_0" && sha256sum -c SHA256SUMS && python3 -IBS pruefung/verify.py)
    head -3 "$D/x6_scale_n159_n168_v1_0/pruefung/code/Lauf.txt"
    sha256sum "$D/model_contract_v0_1/CONTRACT.md" "$D/x6_scale_n159_n168_v1_0/pruefung/code/Lauf.txt"
