# X6-SCALE N73–N79 · Offline-Nachrechnung

Nach dem Entpacken im Ordner X6_SCALE_N73_N79 mit Python 3.12 ausführen

    python3 -IBS verify.py

Linux, Python 3.12.16, Standardbibliothek, keine Zufallszahlen oder Netzverbindung. Sechs selbständige Programme prüfen exakte Brüche, ganzzahlige Aufzählungen und rationale Einschliessungen. Erwartet wird am Schluss PASS N73–N79 mit N80 NOT_RUN und P3 HOLD. PASS betrifft die technische Reproduktion einschliesslich negativer Ergebnisse. Die Argumente für unendliche Familien und reelle Parameter sind in den Herleitungen zu prüfen. Keine Formalisierung in einem Beweisassistenten.

[Entscheidungen](Entscheidung.md) · [Referenzlauf der Vorserie](Referenzlauf.txt)

| Thema | Herleitung | Code | Erwartete Ausgabe |
|---|---|---|---|
| N73 und N74 · Wann muss die Messung reagieren? | [Text](n73_74/Herleitung.md) | [Python](n73_74/test.py) | [Protokoll](n73_74/Lauf.txt) |
| Interne Gegenrechnung zu N72–N74 | [Text](kontrolle/Herleitung.md) | [Python](kontrolle/test.py) | [Protokoll](kontrolle/Lauf.txt) |
| N75 und N76 · Wie viele Arme kann eine innere Uhr tragen? | [Text](n75_76/Herleitung.md) | [Python](n75_76/test.py) | [Protokoll](n75_76/Lauf.txt) |
| N77 und N78 · Was kann auch eine vollständige Kenntnis der Zukunft offenlassen? | [Text](n77_78/Herleitung.md) | [Python](n77_78/test.py) | [Protokoll](n77_78/Lauf.txt) |
| N79 · Wann zwingt die klassische Lichtreichweite die Gabel aus dem Gleichgewicht? | [Text](n79/Herleitung.md) | [Python](n79/test.py) | [Protokoll](n79/Lauf.txt) |
| N79 · Interne Kontrolle durch partielle Variation der Gabelzeit | [Text](kontrolle79/Herleitung.md) | [Python](kontrolle79/test.py) | [Protokoll](kontrolle79/Lauf.txt) |
