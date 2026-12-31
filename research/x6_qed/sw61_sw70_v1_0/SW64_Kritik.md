# SW64 · Wie viel Mehrdeutigkeit erreicht C?

[suche64.py](suche64.py) adaptiert die getrennte SW54-Gegenrechnung für die neue Last. Aufruf in diesem Verzeichnis mit `python3 -IBS suche64.py | cmp - suche64.json`. Alle Zeiten im [Datensatz](suche64.json) sind ps, Pegel im Programm mV. Keine Importe der Erfassung oder Freigabe aus SW62.

## Suchverfahren

Auf einer einzelnen Leitung berechne ich die Schwellenzeiten aus den monotonen Exponentialstücken mit Endpegel 2 000 000 / 4023 und Zeitkonstante 1 100 000 / 4023. Für A summiere ich die Beiträge der positiven und negativen Sprünge mit zusätzlichem Pufferpol bei 50 ps. Fünf feste Profile kombinieren Schwellen und Zeitfehler der sechs bisherigen Wege. Die Eingaben enthalten Überlappungen, Ketten bis vier Anregungen, Übergänge um 3 188 ps Abstand, beide Sperrzeiten, Abtastphasen und Randlagen bei START, Takt und ID. Dieselbe Leitungsprüfung gilt für jeden Datenport.

Für C lockere ich sogar die Konstanz der Schwelle. Ein Zeitpunkt t wird nur zwingend hoch, wenn sein ganzes Unsicherheitsintervall t ± 50 im Innern einer Hochphase bei 275 liegt. Hoch ist möglich, sobald dieses Intervall eine Hochphase bei 225 schneidet. Alle übrigen Proben bleiben tief. Ich erweitere die ungewissen Übergänge numerisch um 0,000001 ps und probiere jede Kombination der ungewissen Bits. Die Gleitkommarechnung ist eine Suche. Sie liefert keinen formalen Einschluss der Rechenfehler.

Neun Prüfungen je Fall lassen entweder nichts, einen ganzen Zweig oder A und B zugleich aus. Damit erhält ein stiller Ersatz grösstmögliche Freiheit. Der lokale Test behält notwendige Bedingungen der intakten Aufzeichnungen. Der vollständige Serienabgleich und die Verwahrung entfallen hier. Im START-Test prüfe ich die erste ID, im Datentest die geordnete Taktfolge auch über die 80-ns-Grenze. Erst nach dieser Prüfung vergleiche ich mit den wahren 250-mV-Querungen. Ein Überlebender mit falscher Belegung wäre ein Verdachtsfall für den Gesamtprüfer.

## Befunde

- 2 810 START- und 3 465 Datenprüfungen einschliesslich Profilen und wiederholten Randfällen. Vor dem C-Test überstehen ohne A und B 1 342 Fälle mit falscher Belegung die gelockerten Bedingungen. Mit C bleiben unter dieser Maske 387 Belegungen, alle korrekt. Auch unter den übrigen Masken kein Verdachtsfall. Das sind weder Fehlerraten noch Vollständigkeitsnachweise.
- Bei 4 250 und 7 450 liegen zwei Querungen bei rund 4 441,10 und 7 461,67. C zeichnet sechs hohe Proben ab 4 750 auf. Dasselbe Bild ergibt sich um 30 000 verschoben am Datenport. In beiden Fällen ist nur diese eine C-Folge im erweiterten Test möglich. Der Einzelpuls erzeugt nominell drei. Ersetzt man zusätzlich zu A und B auch C, stimmen lokal alle Beobachtungen mit dem Einzelpuls überein. Dieser gemeinsame Fehler überschreitet SW61.
- Bei Beginn 4 000 und Abstand 3 187 gibt es eine Querung, bei Abstand 3 188 zwei. B speichert beide Male nominell 4 200 bis 10 400 und C sechs hohe Werte ab 4 750. Beide Aufzeichnungen sperren. Die Zusatzinformation begründet das Veto, die Zahl der Querungen bleibt daraus unbestimmt.
- Beim 6-ns-Paar über die ID-Grenze bei 77 000 und 83 000 liefern C und B jeweils zwei getrennte Läufe bzw. Paare. Selbst der Austausch aller drei A/B/C-Bänke beseitigt hier die Inkonsistenz der übrigen Zähler und Zeitpfade nicht.

Die Suche untersucht die elektrische Modellgrenze. Ob Versorgung, Takt und Schreibpfad tatsächlich getrennt bleiben, erfordert eigene Nachweise.
