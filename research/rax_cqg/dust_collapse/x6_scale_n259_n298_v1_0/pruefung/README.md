# X6-SCALE N259–N298 · Reproduktion

Ordner entpacken. Python ab 3.10, nur Standardbibliothek. Im Ordner dieses Dokuments ausführen.

    python3 -IBS verify.py

Die Prüfung verifiziert die Dateiliste, alle internen SHA-256-Werte und die sechs Ausgaben der Programme einschliesslich Negativkontrollen. Sie vergleicht die Resultate beider Rechenwege für Pfade und Sammelstrukturen. Der Vorserienlauf ist ein archiviertes Protokoll. Die Reproduktion der ZIP-Datei im darüberliegenden Ordner erfolgt mit dem folgenden Befehl. Er schreibt dort die gleichnamige Datei neu.

    python3 -IBS X6_SCALE_N259_N298/pack.py

[Plan](Plan.md) · [Gesamtentscheidung und Vertragsstatus](Entscheidung.md) · [Direkte Kopplung](grad/Herleitung.md) · [Transport](transport/Herleitung.md) · [Störungen](dynamik/Herleitung.md) · [Kontrolle](kontrolle/Herleitung.md) · [Ensembles und ODER](auswahl/Herleitung.md)

Die Rohprotokolle stehen in jedem Unterordner in Lauf.txt und zusätzlich in grad/Basis.txt. Dezimalwerte sind gerundet, wenn keine expliziten Grenzen angegeben sind. Variante II. Λ = 0. P3 HOLD. Siehe LICENSE und NOTICE.
