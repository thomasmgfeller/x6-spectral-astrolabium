# X6-SCALE N379–418 nachrechnen

[Entscheidung und alle Herleitungen](Entscheidung.md) · [Basis auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/cf9e899349ca0d6f3d2af94a8af528c94ca44b3a/research/rax_cqg/dust_collapse/x6_scale_n339_n378_v1_0/pruefung)

Im entpackten Ordner mit Python 3.12 und Node.js 24 ausführen. Es genügen die Standardbibliotheken. Kein Netz, keine Zufallsstichprobe.

    python3 -IBS verify.py

Der Prüfer kontrolliert die Dateimenge und SHA-256, die 40 Abschnitte und alle vier Python-Protokolle zeilenweise. Er vergleicht die beiden unabhängigen Folgezählungen, Baumzahlen, Transportkosten und fünf Signalproben. Nur die Scores aus JavaScript erlauben 10⁻¹⁰ relative Abweichung. Der Test mit voller Vorfahrensuche und die Reduktion teilen die Stammgleichungen. T(6) wird zusätzlich über eine geschlossene Formel geprüft. Grössere Fälle benutzen die Reduktion. Keine externe Präregistrierung.

Vorserie.txt enthält die Ausgabe von python3 -IBS verify.py im obigen Ausgangsordner. kern.py stammt unverändert von dort. Sein historischer Modultext bezieht sich auf eine frühere Prüfung. bilanz/signal.js stammt unverändert aus app/causal-lab. LICENSE und NOTICE gelten für den Code gemäss Projektlizenz.

Im leeren übergeordneten Verzeichnis mit dem entpackten Ordner erzeugt folgender Befehl das ZIP bytegleich neu.

    python3 -IBS X6_SCALE_N379_N418/pack.py

Der erwartete Abschluss lautet PASS N379–N418 · interne Reproduktion · P3 HOLD. Die vollständige Erzeugung der Träger, die Kalibrierung und alle P3-Versuche bleiben offen.
