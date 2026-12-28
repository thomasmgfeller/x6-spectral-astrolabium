# NS21–NS30 · Vorab festgelegte Auswertung

Ausgangsstand ist die Revision `4470fe81afbbd403a60e4a7e32f6e7df0656bf75`. Die erste Revision auf dem Arbeitszweig enthält die ausgewählten Methoden, Generatoren und die Prüfsummen vor der Auswertung. Sie enthält keine Resultate. Die Trennung der Rollen ist projektintern. Es handelt sich weder um eine externe Präregistrierung noch um eine unabhängige Replikation durch Dritte.

## NS21–NS25 · Verdeckte synthetische Signale

Eine Rolle entwickelt die adaptive Schätzung anhand eigener Beispiele und des veröffentlichten NS20-Verfahrens. Eine andere Rolle legt ohne Einsicht in den Kandidaten die verdeckte Erzeugung, Paarung, Wertung und Entscheidungsregel in [blind.js](blind.js) fest. Zufallswerte und Testantworten werden dem Entwickler vor Abschluss nicht gezeigt. Die Prüfsumme des geheimen Startwerts steht in [freeze.json](freeze.json). Der Startwert selbst wird mit den Resultaten offengelegt. Vor dem Wertungslauf werden die Programme per SHA-256 fixiert. Die Auswertung erfolgt auf gültigen Messreihen ohne Zukunftszugriff des Detektors. Änderungen nach dem Lauf wären als eigene explorative Auswertung auszuweisen.

Die Auswertung zählt auch beobachtete Fehlalarme vor einer Sperre. Eine Enthaltung ist keine erfolgreiche Negativentscheidung. Werden die festgelegten Bedingungen verfehlt, bleibt der Kandidat als Forschungsoption neben dem bisherigen Verfahren verfügbar. Eine Betriebsfreigabe ist in keinem Fall Gegenstand des Vergleichs.

## NS26–NS29 · Messkanäle und Eingriffe

Die Vergleichsregel erhält Zeitreihen und den vorher festgelegten Zielindex. Sie erhält keine Kennzeichnung der simulierten Ursache. Die Regeln des Mehrkanalverfahrens und der unabhängige Versuchsaufbau [interventions.js](interventions.js) werden vor dem ersten gemeinsamen Lauf fixiert. Der Generator verwendet die vereinbarte Messanordnung und Effektgrössen. Er bildet Ausbreitungswege durch einzelne Rechenschritte ab. Seine Konstruktion ist dem Prüfmodell verwandt. Ein Treffer kann daher nur dessen interne Plausibilität stützen.

- Fünf einzeln veränderte Stellen sind Quelle, Messort, Primärsensor, Leitung und gemeinsamer Wandler. Ein unabhängiger Abgriff misst vor der Primärleitung. Der zweite Sensor sieht den Messort, der Referenzkanal nur Änderungen im Wandler. Der Quellenmonitor steht vor dem Messort. Jeder Kanal erhält unabhängiges synthetisches Rauschen mit Standardabweichung eins. Das Zeitraster ist exakt.
- Zwei Signaltypen, je 32 Wiederholungen und beide Richtungen zu gleichen Teilen. Der Impuls beträgt acht Standardabweichungen. Die Pegeländerung beträgt 0,8 Standardabweichungen für 128 Werte. Index 640 ist vorgegeben. Es gibt 512 Referenzwerte und 832 Werte insgesamt. Es erfolgt keine Suche nach der besten Lage.
- Sieben gepaarte Bedingungen mit denselben Rauschwerten. Vollständiger Aufbau, kein Abgriff, fehlende Kalibrierbestätigung, unerkannte Verzögerung des zweiten Sensors um zwölf Schritte, unerkannte Abschwächung des Abgriffs auf ein Achtel, gleichzeitige gemeinsame Störung aller Kanäle sowie reines Rauschen. Die drei Störfälle verletzen bewusst die angenommenen Voraussetzungen, bei weiterhin gesetzter Bestätigung. Eine unbekannte Störung ist in der Praxis nicht durch eine Checkbox auszuschliessen.
- Pro Bedingung und Signalart zählen wir korrekte und falsche Einzelkandidaten, offene Gruppen, Widersprüche und Enthaltungen. Der Nenner bleibt 160. Bei Rauschen gilt jeder Einzelkandidat als falsch. Bei gemeinsamer Störung ist nur die Übereinstimmung mit dem ursprünglichen Eingriff zählbar, eine einzelne vollständige Erklärung existiert dort nicht.
- Ein korrektes Einzelergebnis bei vollständiger Information ist erwünscht. Ohne Abgriff müssen Sensor und Leitung ununterscheidbar bleiben. Ohne Kalibrierbestätigung erwarten wir vollständige Enthaltung. Jeder falsche Einzelkandidat wird offengelegt. Das Verfahren bleibt an seine Annahmen gebunden.

## NS29 · Rückprüfung am Messarchiv

[applicability.py](applicability.py) übernimmt unverändert die 22 Blöcke mit je 16 384 Werten und den ersten 4 096 Referenzwerten von [NS14](../ns11-20/ARCHIVE.md). Die Auswahl ist bekannt. Die alte und die neue Zulassung werden verglichen. Ohne Zulassung entfällt die Trefferwertung. Die Aufnahmen haben keine synchronen Zusatzkanäle für den modellierten Aufbau. Wir werden daraus keine Mehrkanalmessungen konstruieren.

## NS30 · Prüfung der Anwendung

Lokale numerische Eingabe und JSON-Wiederholung, sichtbare Auswertungslücken, Ablehnung ungültiger Daten und Anzeige der negativen Ergebnisse sind Teil der Abnahme. Die Weboberfläche bleibt vom Anlageneingriff getrennt. Weder Pegelmeldungen noch Musterübereinstimmungen sind Beweise für physische Ursachen.
