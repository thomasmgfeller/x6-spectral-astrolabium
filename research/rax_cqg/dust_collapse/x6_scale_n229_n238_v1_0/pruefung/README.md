# X6-SCALE N229–N238 · Offline-Prüfung 1.0

Mit CPython 3.12 und Standardbibliothek im entpackten Verzeichnis ausführen.

    python3 -IBS verify.py

Die Prüfung kontrolliert die innere Dateiliste, führt die vier Prüfer aus und vergleicht die Protokolle zeilenweise. Für sechs Fälle werden die volle Wirkung und die Multimengen der 209 neuen Ortszeilen zwischen zwei Verfahren abgeglichen. Die Beweisaussagen und Grenzen stehen in den Herleitungen. Für ein bytegleiches ZIP im übergeordneten Verzeichnis ausführen.

    python3 -IBS X6_SCALE_N229_N238/pack.py

[Plan](Plan.md) · [Entscheidung](Entscheidung.md) · [N229–231](struktur/Herleitung.md) · [N232, N235–236](prozess/Herleitung.md) · [N233–234, N237](bilanz/Herleitung.md) · [N238](kontrolle/Herleitung.md)

[Vorserie.txt](Vorserie.txt) dokumentiert die separate Basisprüfung, nicht für die Offline-Rechnung erforderlich. Zur Wiederholung am dort vermerkten Commit unter Linux mit CPython 3.12.16 aus dem Wurzelverzeichnis ausführen.

    git rev-parse HEAD
    python3 -V
    sha256sum research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md
    cd research/rax_cqg/dust_collapse/x6_scale_n219_n228_v1_0
    sha256sum -c SHA256SUMS
    d=$(mktemp -d)
    unzip -q *.zip -d "$d"
    cd "$d"/X6_SCALE_N219_N228
    python3 -IBS verify.py
    cat wirkung/Lauf.txt ressource/Lauf.txt

Die Prüfer arbeiten ohne zufällige Stichproben. Stochastische Aussagen beruhen auf exakten Zählungen unter den beschriebenen Gesetzen. LICENSE und NOTICE gelten für den Prüfcode.
