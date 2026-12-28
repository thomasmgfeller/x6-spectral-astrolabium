# NS26–NS28 · Welche Spur trennt Sensor und Leitung?

**Versuchsfrage.** An einem bereits gewählten Zeitpunkt bestätigt die Primärspur eine Änderung. Kann eine zusätzliche Aufzeichnung vor der Primärleitung zwischen einem Sensorfehler und einem nachgelagerten Leitungsfehler unterscheiden? Die Antwort hängt vom angenommenen Aufbau, vom Zeitabgleich und von der Empfindlichkeit ab. Das Labor liefert kompatible Erklärungen in einem endlichen Modell. Eine Bestätigung der physikalischen Ursache bleibt offen.

## NS26 · Messaufbau und Datenvertrag

Die Prüfung verwendet ein vor der Auswertung festgelegtes Ereignis. Zwei Sensoren am selben Messort verfügen über getrennte Leitungen und Vorverstärker. Beide Signale erreichen denselben Wandler. Eine konstante Referenz wird über einen weiteren Eingang am Wandler erfasst. Der Quellenmonitor besitzt eine unabhängige Messkette. Ein eigener, rückwirkungsarmer Abgriff unmittelbar hinter dem ersten Sensor, vor dessen Leitung, wird separat aufgezeichnet. Er darf weder dessen Leitung noch den Fehler des gemeinsamen Wandlers teilen.

Die erste Zeile der CSV-Datei enthält Spaltennamen. Zuerst kommen zwingend `time,raw,twin`. Danach dürfen `source`, `blank` und `tap` in beliebiger Reihenfolge je einmal vorkommen. Fehlende optionale Spalten liefern „?“. Die Grundform der vollständigen Kopfzeile lautet

```csv
time,raw,twin,source,blank,tap
```

| Spalte | Bedeutung | Voraussetzung |
|---|---|---|
| time | Zeit oder Abtastindex | Eine gemeinsame, strikt ansteigende und gleichmässige Zeitachse |
| raw | Primärrohwerte am Wandler | Vor der untersuchten nachträglichen Auswertung |
| twin | Zweiter Sensor am Wandler | Separater Sensor und Signalweg, gleicher Messort |
| source | Quellenmonitor | Vor dem lokalen Messort, bekannter Laufzeitunterschied |
| blank | Eingang mit stabiler Referenz | Gleicher Wandler, eigener Eingang mit bekanntem Signal |
| tap | Signal vor der Primärleitung | Eigene kalibrierte Aufzeichnung ausserhalb der Leitung und des Wandlers |

Alle Datenzeilen bestehen aus endlichen Zahlen mit Dezimalpunkt, optionalem Exponenten und Komma als Trennzeichen. Keine leeren Felder, Lücken, nachträglichen Füllwerte oder doppelten Zeitpunkte. Maximal 100 000 Datenzeilen. Die Anwendung begrenzt die Dateigrösse auf 8 MiB. Der Textparser begrenzt zusätzlich auf 8 388 608 Zeichen im JavaScript-String. Rundungsabweichungen des Zeitrasters werden bis zur kleineren der Grenzen 0,001 Schritt und max(10⁻⁹ Schritt, 8 Maschinen-Epsilon × grösste absolute Zeit) akzeptiert.

**Vor dem Bestätigen.** Die Laufzeiten und Polaritäten aller vorhandenen Kanäle müssen vorab unabhängig ermittelt und ausgeglichen sein. Die Abtastung muss mit derselben Zeitbasis erfolgt sein. Für jedes erwartete Ja muss der Kanal einen Impuls von mindestens acht eigenen Referenz-Standardabweichungen oder eine Pegeländerung von mindestens 0,8 über 128 Werte abbilden können. Für ein Nein ist diese Nachweisfähigkeit ebenfalls Voraussetzung. Kanalunabhängigkeit, ausreichende Bandbreite, eine ungestörte Referenz und lineare Übertragung im verwendeten Bereich sind Annahmen. Gleiche Zeitstempel allein belegen keine Synchronisation. Bei ungesicherter Empfindlichkeit eines optionalen Kanals dessen Spalte weglassen. Andernfalls die Bestätigung auslassen. Ohne Bestätigung erfolgt keine Zuordnung.

## NS27 · Lokale Auswertung eines vorgegebenen Ziels

Der nullbasierte Zielindex ist beim Impuls der erwartete Einzelwert, bei einem Pegel der erwartete **Anfang** des 128 Werte langen Abschnitts. Die erste Meldung eines gleitenden Detektors kann verspätet sein. Sie eignet sich nicht unmittelbar als Schätzung des Beginns. Für beide Signaltypen bleiben je 16 Werte vor und nach dem Ziel als Randbereiche frei. Bei n Zeilen liegt der zulässige Impulsindex zwischen 528 und n−17, der zulässige Pegelanfang zwischen 528 und n−144 einschliesslich. Die Prüfung benötigt spätere Werte und ist eine Offline-Auswertung. Über unbekannte Verzögerungen wird kein Maximum gesucht.

Jeder Kanal nutzt separat die ersten 512 Werte als Referenz, bezeichnet mit B. Die Werte werden um den Referenzmittelwert zentriert und durch die Stichproben-Standardabweichung mit Nenner B−1 geteilt. Intern wird zunächst skaliert, um Überläufe zu vermeiden. Erwartet werden ungefähr unabhängige, zeitstabile und näherungsweise normalverteilte Restwerte. Für die standardisierte Referenz z führen folgende Befunde zu „?“ im jeweiligen Kanal.

- Fehlende oder numerisch nicht auflösbare Streuung oder ein Absolutwert über 5,5.
- Für einen Abstand von 1 bis 8 überschreitet der Betrag der Summe der verzögerten Produkte, geteilt durch B−1, die Grenze 3,5/√B.
- Der Betrag einer Teilsumme von z überschreitet 1,8√B oder der einer Teilsumme von z²−(B−1)/B überschreitet 2,1√(2B).
- Bei betragsmässiger Korrelation über 0,75 zwischen zwei zugelassenen Referenzen werden beide Kanäle als unsicher behandelt. Gemeinsame Störungen ausserhalb der Referenz können trotzdem unentdeckt bleiben.

Für die Zielprüfung wird das erwartete Vorzeichen mit den standardisierten Werten multipliziert. Die Prüfgrösse eines Abschnitts ist deren Summe geteilt durch die Wurzel seiner Länge. Sie ist heuristisch. Die Schätzung von Mittelwert und Streuung und eine mögliche Auswahl des Ziels mit demselben Datensatz verhindern die Interpretation als kalibrierte Signifikanz.

| Prüfung | Ja | Nein | Unklar |
|---|---|---|---|
| Einzelimpuls | Prüfgrösse mindestens 5 | Betrag höchstens 2,5 | Zwischenbereich oder Gegenrichtung |
| Pegel | Prüfgrösse mindestens 4,5 und in beiden 64er-Hälften jeweils mindestens 1 | Betrag höchstens 2,5 und in jeder Hälfte unter 3,5 im Betrag | Übrige Fälle |

Die folgenden Ausschlüsse haben Vorrang. Beim Impuls ergibt ein Nachbar mit Betrag ab 4,5 in den Randbereichen ein „?“. Beim Pegel geschieht dies bei einem Einzelwert mit Betrag ab 5,5 im Ziel- oder Randbereich. Auch ein auffälliger Vorlauf mit Prüfgrösse ab 3,5 im Betrag oder ein Nachlauf von höchstens −3,5 sperrt die Wertung. Bei einem möglichen Nein sperrt zudem ein Nachlauf ab +3,5. Eine Fortsetzung eines bestätigten positiven Effekts nach dem Zielfenster ist erlaubt.

**Grenzen.** Ein deutlich gegenläufiges Signal ergibt „?“. Kleine Ausschläge jeder Richtung können in den Bereich eines Nein fallen. Versätze ausserhalb der Randbereiche, zu schwache Übertragung, Mehrfachfehler und gemeinsames Rauschen können eindeutige Fehlzuordnungen erzeugen. Auch kurze Verschiebungen eines langen Pegels müssen nicht auffallen. Wiederholtes Ausprobieren von Zeitpunkten verändert die Fehlerrate. Die Regeln kontrollieren sie nicht.

## NS28 · Ergänzung des symbolischen Modells

[Der bisherige Planer](../ns11-20/PLAN.md) bestimmt die Menge vor dem Abgriff. Eine Rohspur ohne bestätigtes Ereignis führt zwingend zu `hold`. Nachgelagerte Auswerte- und Exportfehler benötigen separate Evidenz und werden bei diesem Status nicht diagnostiziert. Für die fünf verbleibenden Hypothesen gelten diese idealisierten Vorhersagen.

| Hypothese | raw | twin | source | blank | tap |
|---|---:|---:|---:|---:|---:|
| Quelle | 1 | 1 | 1 | 0 | 1 |
| Lokale physische Änderung | 1 | 1 | 0 | 0 | 1 |
| Primärsensor | 1 | 0 | 0 | 0 | 1 |
| Primärleitung | 1 | 0 | 0 | 0 | 0 |
| Gemeinsamer Wandler | 1 | 1 | 0 | 1 | 0 |

Die beiden Zeilen für Sensor und Leitung stimmen auf den ersten vier Positionen vollständig überein. Ihre letzten Positionen sind verschieden. Daher trennt ein verlässlicher Abgriff diese beiden Möglichkeiten unter den Annahmen exakt. Ein unbekanntes Ergebnis schliesst keine Zeile aus. Ein Widerspruch aller Zeilen führt zu `conflict`, mehrere Kandidaten zu `open` und genau einer zu `single`. Ein verbleibender Kandidat belegt allein die Vereinbarkeit mit dem Modell. Bei mehreren Möglichkeiten nennt das Labor einen noch unklaren und trennenden Vergleich in der festen Reihenfolge Zweitsensor, Referenz, Quelle, Abgriff. Es wird kein Kostenoptimum für die erweiterte Tabelle behauptet.

### Prüfungen und Gegenbeispiele

[test_channels.js](test_channels.js) vergleicht alle 243 ternären Eingabemuster mit einer separat formulierten Wahrheitstabelle. Das ergibt 162 Fälle ohne Bestätigung der Primärspur, 31 Widersprüche, 31 einzelne Kandidaten und 19 offene Gruppen. Das sind Anzahlen logischer Fälle, keine Wahrscheinlichkeiten. Die Sensor- und Leitungsfälle bleiben ohne den Abgriff ununterscheidbar.

Zwei ausdrückliche Gegenbeispiele prüfen die Voraussetzungen. Ein zweiter Impuls 17 Werte nach dem Ziel entgeht der 16er-Randprüfung. Ein unempfindlicher Quellenmonitor kann eine echte Quelle fälschlich als lokalen Vorgang erscheinen lassen. Aus diesem Grund kann das Labor eine unzutreffende Bestätigung der Empfindlichkeit nicht kompensieren.

Die Beispiele in [channels.js](channels.js) verwenden 960 Datenwerte pro Kanal, Zielindex 640 und denselben Xorshift32-Startwert `0x4d554c56`. Der Startwert wurde für klare Demonstrationen ausgewählt. Die eingesetzten Impulse haben Betrag 10, Pegeländerungen Betrag 1 über 128 Werte. Im Beispiel mit Verzögerung liegt der Impuls des zweiten Sensors vier Werte später oder sein Pegelbeginn 16 Werte früher. Die 36 Kombinationen aus neun Beispielen, zwei Richtungen und zwei Arten sind Funktionstests. Für sie gibt es keine unabhängige Leistungsaussage.

### Reproduktion

Im Verzeichnis `app/causal-lab/ns21-30` genügt Node.js ohne Zusatzpakete.

```sh
node test_channels.js
node -e "const c=require('./channels.js'); console.log(c.analyze(c.demo('missing'),{index:640,kind:'impulse',direction:1,calibrated:true}))"
```

Die Prüfung nutzt dieselbe API im Browser und in Node. SHA-256 des vor der getrennten NS29-Auswertung fixierten Programms ist `eade360de2526f1b8ea3a7f78223a4d28327e29a1856e8bbaed18d50b85ee407`.
