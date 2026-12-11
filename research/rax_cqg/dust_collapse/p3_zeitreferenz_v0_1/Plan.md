# 2.4.4 · Interne Festlegung vor dem neuen Transfer

Der Studienstand 1da5def0450230dcd12f4b500a6f3471e66bded3 und die dortigen Lösungen, Falten und Gegenbeispiele sind bekannt. Vorab explorativ geprüft wurden die möglichen Übertragungswege und ein zusätzlicher Rangtest, bei dem auch lokale Gewichte festbleiben. Diese rückblickenden Prüfungen sind kein Blindversuch.

## Primäre Aufgabe

Der Empfänger bei 21 soll bei der Messung entscheiden, ob seine normierte Uhr zwischen 15/32 und 17/32 liegt und ob der unmittelbare Vorläufer auf dem langen Pfad vor 15/32 liegt. Untere und obere Bedingung sowie Vorläufer getrennt melden. Das vollständige historische Trägerkriterium wird getrennt vom Auswerter geprüft. Ausserlokale Bedingungen sind dem Empfänger nicht zugänglich. Stromvorzeichen gesondert vorhersagen. Eine falsche sichere Hauptmeldung gilt als Fehler. Offene Meldungen zählen gesondert und verbleiben im Nenner.

## Zwei instrumentelle Hypothesen

Eine planmässige, vorab am gemeinsamen Vorgänger 2 erzeugte Nachricht enthält die beiden Sollzeiten der Randuhren in Einheiten des frühen Takts (y1−y0), relativ zu y0. Die Sollzeiten erzeugen die Randdaten mit separat gezogenem Abweichungsfehler von höchstens 2^−18. Registrierung vor der Lösung. Der Leser sieht weder die tatsächlichen Randuhren noch den exakten Zeitpunkt der oberen Grenze. Das ist ein neuer passiver Präparationskanal mit Toleranzvertrag, kein aus den Feldgleichungen gewonnener Materiestrom.

Die Übertragung folgt den unmittelbaren Ordnungsbeziehungen. Der Weg von 2 über 15, 16 und 19 nach 21 enthält einen Nullgewichtsort. Eine zusätzliche passive Speicherfunktion ist hierfür Voraussetzung. Für den Modelltest gilt eine maximale Verzögerung einschliesslich Weitergabe von 2^−10 Rohzeiteinheiten pro Link. Ein Vorgang ist rechtzeitig, wenn jeder Abstand die Verzögerung strikt übersteigt. Auch die Verteilung der Vorgaben nach 3, 7 und zum Endort wird geprüft. Ohne nachgewiesene Ankunft oder bei fehlender Kalibrierung bleibt die Meldung offen. Ein separater später Vergleich benutzt am Endort die über positive Orte übermittelte Anzeige 3 und die eigene Enduhr unter der im Modell geprüften Bindung Enduhr = y7. Er ist keine rechtzeitige Information an 21.

Der Zähler ist im einzelnen Versuch affin mit unbekanntem Offset und positiver Verstärkung. Zwei frühe Marken kalibrieren Nullpunkt und Takt. Der gesamte additive Fehler einschliesslich Synchronisation und Rundung ist pro Anzeige auf zwei Zählerschritte begrenzt. Zulässig ist hier nur eine gemeinsame Rate ohne zusätzliche Drift. Rechentests bei niedrigeren Auflösungen sind getrennt auszuweisen. Ein dritter früher Zeitpunkt dient als Prüfpuls in der Vorprüfung mit bekanntem Sollwert. Dieser Puls belegt keine Stabilität bis zur gesamten Messung.

## Stichprobe

Je 32 Basiskonfigurationen aus N25 und N26, zwei Familien, m=20 bis 27. Pro Konfiguration sind folgende Versuche vorgesehen.

- Zwei Lösungen mit denselben gestörten Randwerten. W wird mit einem Faktor 0,80 bis 0,92 multipliziert, y2 um bis zu 2^−17 verändert. Die Sollzeit a für Ort 3 liegt um 19/6 mit einem Offset bis 2^−11, b für Ort 7 um 7 mit Offset bis 2^−16. Unabhängige Restabweichungen bis 2^−18. Kopplung zwischen 62 und 94 mit Archivstart bei 75 oder 90. Beide Startzweige werden gezählt.
- Ein neu bestimmter Anker nahe der oberen Grenze und zwei Varianten mit y3 um ±2^−12 verschoben. Hier gilt b=7, der Einheitsmassstab wird über y0=−5, y1=−4 fixiert. Die Ankerkopplung wird durch ein Randwertproblem am Fensterschnitt bestimmt. Die Varianten behalten exakt die lokalen Uhren des Ankers und ändern ausser y3 die vier späten Gewichte. Es sind gezielte Grenzfälle. Die Referenzpläne liegen vor der Kopplungssuche fest.
- Insgesamt 160 geplante Zustände. Keine nachträgliche Auswahl oder Nachziehung. Wurzeln müssen die rationalen Kontraktions- und Zulässigkeitsprüfungen bestehen. Ausfälle sind auszuweisen. Die statistische Unabhängigkeit der Zustände wird nicht vorausgesetzt.

## Negativkontrollen und Geltungsbereich

Je Primärmeldung werden ein fehlender, ein zu später und ein nicht kalibrierter Kanal geprüft. Für die Uhrenpaare wird zusätzlich der jeweils fremde Fahrplan als unerkannter Zuordnungsfehler eingespeist. Dieser Angriff auf die Voraussetzung wird getrennt von regulären Messungen ausgewertet. Die exakten Anker und nicht unterscheidbare Grenzfälle sollen zum Verzicht auf eine Entscheidung führen. Die untere Grenze wird zusätzlich mittels künstlicher Anzeigen geprüft. Die Rate der allein aus den 8 Uhren gezogenen Vorzeichen wird separat nachgerechnet.

## Trennung

SHA-256 über Eingabe, Plan, Generator und Leser vor der erstmaligen Erzeugung der neuen Daten. Ein frischer Zufallswert bestimmt Randdaten und Reihenfolge, danach wird er zur Wiederholung offengelegt. Die Meldungen enthalten keine Fallnamen, Klassen, Modellgrössen oder Lösungen. Der Leser läuft getrennt mit ausschliesslich einer Datenzeile pro Beobachtung im Eingabestrom. Vor dem Auswerten werden die Vorhersagen gehasht. Die Trennung ist intern und programmatisch. Es gibt weder eine unabhängige externe Verwahrung noch eine Verblindung der Erzeugung selbst.
