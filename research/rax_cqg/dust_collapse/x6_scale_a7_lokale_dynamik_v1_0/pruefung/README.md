# X6-SCALE · Lokale Dynamik an Ereignis 18

Interne Folgeprüfung zur Axiomenprüfung #577. Stand 19. Dezember 2026. Variante A, N25 und N26. P3 bleibt auf HOLD.

## Ergebnis

Die S2-Vergleichsregel erlaubt die volle A7-Antwort auf einem stationären Zweig selbst bei freigegebener Impulsdifferenz. Die Wahl eines bestimmten Arms und die physikalische Stärke folgen nicht eindeutig aus symmetrischen Anfangsdaten. Der auf die ursprüngliche Tanh-Regel begrenzte Ausschluss bleibt bestehen.

HTML und PDF enthalten den Forschungsbericht. In der HTML-Fassung sind die fünf vollständigen Randvergleiche in Abschnitt 03 einzeln aufklappbar. Die PDF-Fassung hat neun Seiten. Die Markdown-Datei und die eigenständige XeLaTeX-Quelle liegen bei. Keine extern geladenen Skripte. Der PDF-Satz nutzt Latin Modern und Lato.

## Offline nachrechnen

Das gesamte Archiv entpacken, in das Verzeichnis mit verify.py wechseln und mit Python 3.12 ausführen. Getestet mit Python 3.12.16 und der Standardbibliothek. Keine Installation, keine GPU und kein Netzwerk nötig.

    python3 -IBS verify.py

Optional lassen sich die gespeicherten Dateien zusätzlich mit dem Systemwerkzeug abgleichen.

    sha256sum -c SHA256SUMS

Der Prüfer liest nur die mitgelieferten Daten und schreibt keine Ergebnisse zurück. Die acht erzeugten Ergebnisdateien werden im Speicher bytegenau mit den abgelegten Daten verglichen. Ein anderer Python-Stand kann abweichende Rechenvorschläge erzeugen. Die Gültigkeitsbedingungen werden mit Brüchen und ganzen Zahlen geprüft. Die Prüfsummen kontrollieren die Integrität der Dateien im Paket. Sie sind keine externe Beglaubigung.

## Welche Rechnung steht wo?

* zweige.py berechnet bei vier und sieben festen Ausgangsgrössen je einen positiven, neutralen und negativen Zustand. Die Löser starten mit identischen Paaruhren und Impulsen null. Startwerte für andere Felder stammen aus einer auf sieben Nachkommastellen gerundeten Archivlösung mit d gleich 0,002001. Die drei Zweige werden gezielt gesucht. Die Folgeaufgaben mit sieben Randwerten nutzen die auf zwölf Nachkommastellen gerundeten drei Randgewichte der jeweiligen positiven Viererlösung. Diese Wahl ist explorativ.
* bilanz.py prüft zusätzlich den Hesse-Block an 4, die Quellenbilanz, Boxgrenzen, die wirkungsäquivalente Darstellung mit gleichen nominellen Kopplungen und die Unterschiede von Wirkung und Endreaktion. Für die 44 S4-Vergleiche läuft eine neue Existenzprüfung mit den vollständigen Pflichtgradienten.
* trennung.py zertifiziert 22 Archivzustände und 22 neue Lösungen bei umgekehrter Uhrenordnung und unveränderten Impulsen. Die neuen Sollzeiten liegen ausserhalb der S1-Tabelle. Die stationären Gleichungen der konkurrierenden Uhrenwahl sind unter den Berichtsannahmen ausgeschlossen.
* transfer.py verwendet für die Prognose nur die sieben früheren Uhrzeiten samt Fehlergrenzen, danach erfolgt der Vergleich mit den archivierten Leserzeiten. Die Gegenrechnung prüft auch die Rückwirkung einer feldabhängigen Kalibrierung.
* zentrierung.py kontrolliert die kleinere Referenzwurzel eines symmetrischen Lesers und alle 44 Ungleichungen für eine konstruierte glatte Vergleichsregel.
* Quellen.json enthält die Herkunft und die SHA-256-Werte der sieben Dateien im Ordner quellen. Die Dateien wurden mit den Mitgliedern des S4-Archivs aus der veröffentlichten Studie #577 abgeglichen. Die Rolle der Quellen und die besondere Auswahl des Lesers sind aus dem Projekt übernommen.

## Ergebnisdateien und Leseschlüssel

* Tabelle.csv und Zweige.json enthalten die zehn Randaufgaben und die verworfene Zusatzrechnung. Modus 4 hält vier Ausgangszeiten und drei Impulsbedingungen fest. Modus 7 hält die vier Zeiten und drei Ausgangsgewichte fest, alle Hilfsimpulse sind frei. Die Koordinate s ist der Aufteilungsparameter, P die Differenz π20 minus π17. h_c_durch_h_Zentrum bezeichnet die gerundete Einschliessung am Zentrum. Die gemeinsame strikte Schranke für die ganzen Boxen wird separat im Code geprüft. J_T gehört zum letzten Ereignis.
* Zentren_neu.json enthält für jede Rechnung alle Zeiten, dann alle Gewichte nach Ereignisnummer, zuletzt die vier Hilfsimpulse in der Reihenfolge 15, 17, 20, 22. Der Boxradius in den freien Koordinaten ist 10 hoch minus 58. Das unzulässige Zentrum 26_8.45_4_+1 dient als Negativkontrolle. Die letzte Spalte der Kennung benennt die gewählte Aufteilung. Im neutralen Fall wird das Hilfspolynom bei festem s gleich null verwendet. Der Symmetrie- und Eindeutigkeitsbeweis steht in Abschnitt 07.
* Paarvergleich.json vergleicht den positiven mit dem neutralen Zweig bei allen sieben festgehaltenen Ausgangsdaten. Die Intervalle für die Differenzen werden vor der Dezimalrundung gebildet.
* Trennversuch.json enthält nach aussen gerundete Schranken je Präparation und Ordnung sowie die Kennungen der neuen Zentren, die beim erneuten Lösen verglichen werden.
* Kontrollboxen.json, Transfer.json und Zentrierung.json dokumentieren die getrennten Existenz-, Vorhersage- und Schwellenprüfungen.

Das Paket ist eine projektinterne rechnerische und analytische Untersuchung. Die Programme prüfen endliche Rechnungen und Ungleichungen. Die allgemeinen Beweise sind im Bericht ausgeführt. Es gibt keinen Nachweis für globale Eindeutigkeit, einen kausalen Auswahlmechanismus, physikalische Stabilität oder die Übertragbarkeit auf grosse Ordnungen. Die angegebenen Zeiten sind dimensionslose Modellwerte.
