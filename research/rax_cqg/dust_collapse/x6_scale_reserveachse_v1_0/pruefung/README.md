# X6-SCALE · Ungenaue Reserveachse

21. Dezember 2026 · Mechanische Modellprüfung 1.0 · Adresse 18 · **P3 HOLD**

Bei Reservefehlern von je höchstens 1/16’384 sind im zyklischen Modell aus [#593](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/593) zwei Freigaben sicher. Bei der dritten ist eine Verletzung möglich. Die ergänzende Hamilton-Kopplung garantiert unter den im Bericht benannten Voraussetzungen mindestens 512 vollständige Freigaben. Ein Stand- und Gangfehler kann übrig bleiben. Die Erweiterung hat eine stellenweise singuläre Impulshesse. Sie ist kein Nachweis für einen realen Aufbau mit regulärer positiver Kinetik.

## Offline prüfen

Im entpackten Ordner mit CPython 3.12 und einem beschreibbaren temporären Verzeichnis starten. Alle Rechenschritte verwenden die Standardbibliothek und laufen lokal.

~~~sh
python3 -IBS verify.py
~~~

Der Standardlauf prüft SHA256SUMS, das unveränderte Archiv #593 sowie die darin enthaltenen Standardläufe. Er berechnet die acht Belegdateien neu und vergleicht die Bytes. Je nach Gerät dauert das mehrere Minuten. Mit `--kurz` entfällt die Ausführung der früheren Rechenläufe. Ihre festgelegten Eingaben und alle neuen Berechnungen bleiben Teil der Prüfung. Die Assertions erfordern einen Python-Modus ohne Optimierung. Die letzten gerundeten Stellen können zwischen Plattformen abweichen.

Die SHA-256-Prüfsumme des Originalarchivs aus #593 lautet `9def96a7d77d5a0cbbb308f9367fafd721427f86b8e7b697c9b4e41c8ff0629e`. Der zugehörige Commit ist [1e1c3132](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/1e1c313232beaaa0ddf25f9e0a11da75d32280a3). Lizenz und Herkunft sind in LICENSE und NOTICE dokumentiert.

## Nachweise und Daten

| Programm | Beleg in daten/ | Inhalt |
|---|---|---|
| garantie.py | Garantie.json | Fünf scharfe Grenzen mit anfangs exaktem Archiv und jeweils eigener Gegenprobe. Affine Fehlerformen und Taylorintervalle mit nichtlinearen Resten. |
| drift.py | Drift.json | Nichtlineare Driftbeweise für drei Klassen beliebig kleiner, konstanter Fehler des bisherigen Modells. |
| ausgleich.py | Ausgleich.json | Korrelation von Archiv- und Hauptanlauf, konservativ gewählte 512 Schritte sowie spätes Gegenbeispiel. M bezeichnet die Archivrampe und Y die folgende Schaltrampe. Für die Freigabe zählt die korrelierte Schranke F_aus. Y.Austrittsfehler ist die gröbere Einzelschätzung. |
| scherung.py | Scherung.json | Rationale Prüfungen an 486 Zuständen, kanonische Zweiform, Energieterm und Kräfte. |
| lastfolge.py | Lastfolge.csv, Lastfolge.json | 53 erfolgreiche Einsätze in sieben Folgen mit 184 glatten Lastpulsen. Zeitstempel und Ausgänge ermöglichen eine separate Rückrechnung. |
| zeitreihe.py | Zeitreihe.csv, Zeitreihe.json | Zwölf unbelastete Vergleichsreihen am langsamen späten R+-Rand. Jede Reihe endet beim ersten verfehlten Fenster oder am festgelegten Endtermin. |

`ergebnisse.py` bündelt die Berechnungen. Der Bericht liegt als Markdown, LaTeX, PDF und eigenständige HTML-Datei mit interaktivem Verlauf in Abschnitt 3 vor. Die HTML-Ansicht lädt keine externen Daten.

## Leseschlüssel

Beide CSV-Dateien nutzen Dezimalpunkte und das Semikolon als Feldtrenner. Die Zeilen mit Voll=0 in Zeitreihe.csv enthalten die extrapolierte Entscheidung am freien Austritt. Die Spalten für die nachfolgende Rückstellung bleiben leer. J_vor ist die Rechengrösse aus Abschnitt 8 vor der Ladung. Der Gangfehler nach dem Tausch steht in der Spalte r. Die Fehler der Reserve selbst sind x und y bei T=1/2. Die Phasenangaben phi und chi sind freie Achsenabschnitte, Standfehler_T3 ist der tatsächliche Fehler beim gemeinsamen Termin T=3.

In Lastfolge.csv reichen die zwölf Werte von T bis Pa jedes Trägers, die zehn letzten Gerätedaten von WY bis PH sowie die bekannten Flugtypen, Lasten und Kopplungen zur Rückrechnung. Die früheren Eingangsspalten werden nur zum anschliessenden Vergleich verwendet. Die Arbeit ist vorzeichenbehaftet und kumuliert. Links und Rechts bezeichnen die in Abschnitt 12 verglichenen Gesamtsummen. Beim Aufbau der neuen Kopplung wird in den Lastfolgen die exakte Endabbildung eingesetzt. Die kontinuierliche Dynamik wird separat geprüft.

Die Aussagen betreffen den angegebenen zulässigen Eingangsbereich. Der erste verfehlte Kontakt bei 1’625 ist eine numerische Beobachtung für einen einzelnen Verlauf. Das bewiesene Intervall von 1’392 bis 1’932 gilt für diesen Versuch. Herstellung, Wiederaufbereitung und reale Messrückwirkung gehören nicht zum Modell. Eine externe Replikation steht aus.
