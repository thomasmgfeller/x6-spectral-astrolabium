# X6-SCALE N219–N228 · Prüfpaket 1.0

Im entpackten Ordner mit CPython 3.12 und Standardbibliothek ausführen.

    python3 -IBS verify.py

Der Prüfer kontrolliert die innere Dateiliste, führt vier Programme ohne Netzwerk aus, vergleicht ihre Protokolle und gleicht die gerundeten Ergebnisse zwischen Verfahren ab. Beweise und rationale Schranken stehen in den Herleitungen. Ausserhalb des Ordners erzeugt der Aufruf `python3 -IBS X6_SCALE_N219_N228/pack.py` das identische unkomprimierte ZIP mit festen Dateizeiten. Die äussere Prüfsumme steht im Studienverzeichnis.

[Plan](Plan.md) · [Entscheidung](Entscheidung.md) · [N219–221](lokal/Herleitung.md) · [N222 und N224–227](ressource/Herleitung.md) · [N223 und Umkehrsatz](wirkung/Herleitung.md) · [N228](kontrolle/Herleitung.md)

[Vorserie.txt](Vorserie.txt) dokumentiert den gesonderten Ausgangslauf im Repository. Reproduktion am dort genannten Commit unter Linux aus dem Wurzelverzeichnis mit UTF-8 und CPython 3.12.16, einschliesslich des gespeicherten Variationsprotokolls.

    git rev-parse HEAD
    python3 -V
    sha256sum research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md
    cd research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0
    sha256sum -c SHA256SUMS
    python3 -IBS pruefung/verify.py
    cat pruefung/variation/Lauf.txt

Die neue Rechnung baut die relevanten Fälle selbst auf. Die Vorserie wird zur Offline-Prüfung nicht benötigt. Lizenz und Herkunft siehe LICENSE und NOTICE.
