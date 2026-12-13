# Unabhängige exakte Gegenrechnung zur Gewichtsdifferenz

Stand vor der ersten wissenschaftlichen Ausführung, 10. Dezember 2026.

Die Gegenrechnung verwendet ausschliesslich die Python-Standardbibliothek und
importiert weder die Hauptrechnung noch einen geerbten wissenschaftlichen
Rechner. Gemeinsame Eingaben sind die unveränderten Quellregister; die gemeinsame
Ausgabekonvention steht in `../Serialisierung.md`.

Der vollständige Quellmanifest und alle im Anschlussvertrag genannten Pins werden
vor jeder wissenschaftlichen Phase eigenständig geprüft. Jede neue symbolische
Familie beginnt mit einer eigenen 240-Sekunden-Grenze. Ein Wächter prüft jedes
explizite Polynom-Dictionary nach jedem Monombeitrag gegen 200000 Monome. Das ist
keine prozessweite Speichergrenze. Bei einem Familienfehler werden Teilpolynome
und Fehlerstatus erhalten und die andere vorab bestimmte Familie einmal versucht.

Die vier gewählten Originalzeilen werden ohne Normierungsänderung übernommen.
Die eigene rationale Arithmetik konstruiert Originaldifferenz, Exponententransport
und die vorgeschriebene endliche monische Teilung. Zu jeder der vier Identitäten
wird zusätzlich eine vollständige Tabelle aller Koeffizienten beider Seiten
gespeichert. Die Divisionsbeiträge werden termweise erhalten. Die einzigen
zusätzlichen Faktorvergleiche sind B=K und B=−K.

Die Intervallrechnung verwendet eine Vorzeichenfallunterscheidung für Produkte
und eigene exakte skalare binäre Potenzierung für die Endpunkte. Die vollständigen
Potenz-, Produkt-, Term- und Summenintervalle werden in der vorgeschriebenen
Reihenfolge aufgezeichnet. Genau B und E werden für alle 32 Originalfälle
bewertet; das Nullpolynom erhält einen eigenen leeren Auswertungsrecord.

Die synthetischen Kontrollen öffnen keine wissenschaftlichen Quellen. Sie prüfen
alle 784 Produkte rationaler Intervalle mit ganzzahligen Endpunkten von −3 bis 3,
196 Potenzfälle, kubische und quadratische monische Teilung, Zusammenfallen von
Monomen beim Exponententransport, leere Polynome, einen negativen Koeffizienten vor
einer geraden Potenz und die Zurückweisung beider Budgetverletzungen. Erstläufe
schreiben exklusiv; `--check` vergleicht eine tatsächlich neu berechnete Ausgabe
bytegenau mit dem vorhandenen Register und schreibt keine Paketdatei.

Eine interne zweite Implementierung ist keine externe Replikation und kein
formal verifizierter Beweisassistent. Die Gewichtsaussage erlaubt ohne weiteren
Vertrag keine neue C-Rangrechnung und keine physikalische Freiheitsgradzählung.
