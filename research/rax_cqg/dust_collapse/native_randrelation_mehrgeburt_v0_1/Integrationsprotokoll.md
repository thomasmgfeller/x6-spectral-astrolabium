# Zusammenführung der unabhängigen Prüfer

Stand: 8. Dezember 2026. Die drei mathematischen Implementierungen wurden
getrennt aus denselben gepinnten Ausgangsdaten erstellt. Die Haupt-README,
der Anschlussvertrag und der rationale Archivprüfer wurden zusätzlich
wechselseitig gelesen; dabei wurden keine sachlichen Fehler festgestellt.

Im ersten Aufbau des integrierten Prüfers bestanden alle drei Reproduktionen
und der HTML-Vergleich. Der anschließende direkte Registervergleich stoppte,
weil die neuen-neuen Paare unterschiedlich serialisiert waren: Der
Theorieprüfer speichert `[i,j]`, der unabhängige Wirkungsprüfer speichert
`[i,j,"1"]` einschließlich des Koeffizienten. Die Integration vergleicht
seitdem die beiden Ereignisindizes und prüft den zusätzlichen Koeffizienten
separat exakt auf eins. Keine Quelle, Gleichung, Ergebniszahl, Ordnungsrelation
oder Zulässigkeitsbedingung wurde dabei geändert. Die ursprünglichen
Auditregister bleiben erhalten.

Die Zweikomponenten-Folgerung wurde während der Analyse zunächst bei gleichen
Terminaldaten erkannt und anschließend symbolisch auf beliebige jeweils
zulässige positive Terminaldaten verstärkt. Beide Fassungen und das stärkere
divisionsfreie Zertifikat sind in den unabhängigen Registern ausdrücklich
getrennt. Es wurden keine Terminaldaten nachträglich ausgewählt oder
angepasst; der Vergleich benutzt die bereits vorhandene symbolische Familie.

Ein endgültiges PASS wird erst durch den Standardaufruf `alles_pruefen.py`
mit vollständigem Prüfsummeninventar erteilt. Die Prüfungen und ihr
Geltungsbereich sind im Validierungsregister dokumentiert. Eine erfolgreiche
Integration ändert keine physische HOLD-/NOT_RUN-Einstufung.
