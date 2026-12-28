# N209–N218 reproduzieren

Im entpackten Ordner X6_SCALE_N209_N218 oder im Verzeichnis pruefung starten. Python 3.12, nur Standardbibliothek, keine Netzabfragen, keine Zufallszahlen.

    python3 -IBS verify.py

Erwartet werden PASS für alle vier Läufe und die Gegenvergleiche. Der Prüfer kontrolliert Dateiliste und SHA-256. Er vergleicht reproduzierte Protokolle, die Zählung und Werte für vier Aufbauten auf Ausgabegenauigkeit. Die Beweise und Geltungsbereiche stehen in den Herleitungen. Negative Befunde sind erwartete Testergebnisse. [Plan](Plan.md) · [Entscheidung](Entscheidung.md)

Für einen bytegleichen Neubau im Elternordner der entpackten Kopie ausführen

    python3 -IBS X6_SCALE_N209_N218/pack.py

Vorserie.txt wurde vor den Änderungen im Projektstamm am angegebenen Git-Stand separat erzeugt. Dieser Schritt ist für den Offline-Test nicht nötig.

    git rev-parse HEAD
    python3 -V
    D=research/rax_cqg/dust_collapse
    sha256sum "$D/model_contract_v0_1/CONTRACT.md"
    (cd "$D/x6_scale_n199_n208_v1_0" && sha256sum -c SHA256SUMS && python3 -IBS pruefung/verify.py)
