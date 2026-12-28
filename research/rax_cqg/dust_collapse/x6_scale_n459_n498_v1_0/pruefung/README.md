# X6-SCALE N459–N498 nachrechnen

Im entpackten Verzeichnis X6_SCALE_N459_N498 mit Python 3.12 ausführen. Die Standardbibliothek genügt. Keine Netzverbindung und keine Zufallszahlen erforderlich.

    python3 -IBS verify.py

Der Prüfer vergleicht SHA-256, die 40 Abschnitte, drei neu berechnete Datensätze und zwei separate Gegenrechnungen. Die [Prüfbedingungen](Pruefplan.md) enthalten auch die während des Projekts ergänzten Kontrollen. Dies ist keine externe Präregistrierung.

- [Herleitung](Herleitung.md) erklärt die Datenfelder von kontakt.json (N478), zusatz.json (Zusatzprüfung) und wachstum.json (N482, N484, N490, N496). Die Datei wachstum.json enthält zusätzlich den Einzelfall witness, Lastspitzen layer und rules mit rationalen Anteilen und erwarteten bzw. maximalen Kosten. peak_use bedeutet erwartetes Maximum, max_use das Maximum im Träger des Gesetzes.
- [Gegenprobe](Gegenprobe.md) leitet die zusätzlichen Schranken her. Die rationale Kontrolle verwendet keinen Import des Intervallkerns. Die zweite Profilzählung teilt mit der ersten das Eingabemodell.
- [Basis N458](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/f0fda24346b75eda4bdcdf92f93bb81d2f0f7fa3/research/rax_cqg/dust_collapse/x6_scale_n419_n458_v1_0/pruefung) liefert kern.py unverändert. Sein einleitender Kommentar bezieht sich auf eine ältere Prüfung. Das Basispaket wurde separat mit Python 3.12 und Node 24 reproduziert. Der vorliegende Prüfer benötigt kein Node.
- [Entscheid](Entscheidung.md) trennt numerische Befunde, analytische Schranken und offene physikalische Fragen. Code unter Apache-2.0 gemäss LICENSE und NOTICE.
