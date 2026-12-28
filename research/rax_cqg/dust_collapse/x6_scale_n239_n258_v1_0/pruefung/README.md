# X6-SCALE N239–N258 · Offline-Prüfung

Entpacken, in den Ordner dieses Dokuments wechseln und mit Python ab 3.10 ausführen.

    python3 -IBS verify.py

Der Prüfer kontrolliert das Inventar und die SHA-256-Werte, wiederholt alle vier Läufe und vergleicht die Protokolle sowie die Methoden untereinander. Für die unveränderte ZIP-Datei im übergeordneten Verzeichnis dort ausführen (schreibt die gleichnamige ZIP-Datei neu).

    python3 -IBS X6_SCALE_N239_N258/pack.py

[Plan](Plan.md) · [Ausgangstest](Vorserie.txt) · [Entscheidungen](Entscheidung.md) · [Breite](breite/Herleitung.md) · [Tiefe](tiefe/Herleitung.md) · [Ressourcen](ressource/Herleitung.md) · [Gegenrechnung](kontrolle/Herleitung.md)

Die vier Programme liefern alle Zahlen ohne Netz oder Zusatzpakete. Die Links zur Vorgeschichte dienen der Einordnung. Die Vorserie wurde separat geprüft. Ein bestandener Lauf bestätigt auch die erwarteten Abweisungen. Lizenz und Herkunft siehe LICENSE, NOTICE und Plan.
