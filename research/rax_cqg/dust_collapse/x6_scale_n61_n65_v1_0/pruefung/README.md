# X6-SCALE N61–N65 · Offline-Prüfung

Nach dem Entpacken im Verzeichnis X6_SCALE_N61_N65 mit Python 3.12 ohne Internet und Zusatzpakete aufrufen

    python3 -IBS verify.py

Referenz Linux, Python 3.12.16. Der Prüfer vergleicht Bestand und SHA-256, führt sieben Programme aus und vergleicht die Protokolle zeilenweise. PASS bestätigt die Übereinstimmung einschliesslich der negativen Ergebnisse. Referenzlauf.txt dokumentiert die separat nachgerechnete Vorserie.

Lies Entscheidung.md und je Verzeichnis Plan.md, Herleitung.md und Lauf.txt. Eingaben und rationale Konstanten stehen direkt in den Programmen. N65 verwendet die veröffentlichte Plan-ID als Saatwert und lädt den unveränderten N62-Kern. Die Kontrollen in kontrolle und kontrolle63 sind getrennte interne Rechnungen. Reaktionsnormierung je Kapitel beachten. P3 HOLD.
