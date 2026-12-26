# X6-SCALE N31–N35 · Nachrechnung

Vollständig entpacken. Im Verzeichnis X6_SCALE_N31_N35 mit Python 3.12 ohne weitere Pakete starten.

    python3 -IBS verify.py

Der Prüfer kontrolliert Dateiliste, Prüfsummen und alle Ausgaben. Jeder Teilordner enthält Plan.md, Herleitung.md, test.py und Lauf.txt. Die im Programm stehenden rationalen Zahlen und endlichen Gitter sind Eingaben. N31 enthält ausserdem die unveränderten Zeugen.json aus dem A7-Archiv. Der archivierte S1-Einschluss ist Voraussetzung. Der ursprüngliche Existenzbeweis wird nicht neu erbracht. N34 startet die unveränderte N26-Rechnung im Unterordner n26 und verwendet N32 und N33. N35 verwendet N33. Die Zusatzprüfung auf dem Viererkreis entstand getrennt von den Rechnungen an den zwei Armen.

Die Prüfpläne wurden intern vor den jeweiligen Versuchen formuliert. Sie sind keine externe Präregistrierung. Nach den ersten Läufen wurden Kontrollzusicherungen im Code ergänzt. Kein verdeckter Datensatz. PASS bedeutet Reproduktion einschliesslich der Ausschlüsse. Keine externe Replikation oder physikalische Freigabe.

Basis ist [main nach PR 635](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5577b93df4be44dec79d2c916deda370b8052974). N31 verwendet die Rekonstruktion der Ordnung aus N26 in angepasster Form. Alle zur Ausführung nötigen Eingaben liegen im Paket. Das ältere Gesamtarchiv bleibt separat verfügbar. Siehe Entscheidung.md für die Änderung vor N35. Die physischen Prüfungen des Modellvertrags bleiben bei 0/60.
