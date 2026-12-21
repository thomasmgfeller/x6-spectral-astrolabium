# X6-SCALE · Reservefehler im Auslauf

21. Dezember 2026 · Mechanische Modellprüfung 1.0 · Adresse 18 · **P3 HOLD**

Eine Drehung überträgt die beiden Fehler der Reserve auf eine zusätzliche Auslaufachse. Sie ist reversibel und hat überall positive reguläre Kinetik. Eine exakt geparkte Achse bei genauer Archivuhr erlaubt die exakte Rückstellung nach jedem Tausch. Für einen fehlerhaften Parkzustand genügt eine kleine Summe aller Fehler zur vollen Freigabe. Eine andere Anordnung importiert einen Zeitbezug pro Träger und erlaubt eine feste, unabhängige Fehlertoleranz für beliebig lange Folgen. Die früher untersuchte Impulskorrektur mit singulärer Hesse gehört zu keiner der beiden neuen Varianten.

## Offline nachrechnen

Den gesamten Ordner entpacken und mit CPython 3.12 ohne Optimierung in diesem Ordner starten. Der Rechner benötigt ein beschreibbares temporäres Verzeichnis und nur die Standardbibliothek.

~~~sh
python3 -IBS verify.py
~~~

Das Programm prüft zuerst SHA256SUMS und das Originalarchiv der [Vorstudie #594](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/9aff9ddf14d14073c4cfd28908c43af8fc6de255). Danach folgen die Standardläufe der eingebetteten Vorstudien sowie die Neuberechnung und der Bytevergleich der zehn aktuellen Datendateien. Das dauert mehrere Minuten. Mit der Option --kurz werden die früheren Standardläufe ausgelassen. Die Integritätskontrollen der benutzten Archive und die neuen Rechnungen bleiben aktiv. Letzte gerundete Stellen können zwischen Plattformen abweichen. Optionale Programme in den älteren Archiven gehören nicht zum Standardlauf.

Die SHA-256-Prüfsumme von basis/X6_SCALE_Reserveachse_Pruefpaket.zip ist a77cfcbf80cefb684321106fdccb6e82f96830a102fa7113f8273614b241308e. Es gelten LICENSE und NOTICE.

## Nachweise

| Programm | Dateien in daten/ | Gegenstand |
|---|---|---|
| drehkontakt.py | Drehkontakt.json | A mit Archivuhr. Variation, Energie, symplektische Form, Minoren der Geschwindigkeits-Hesse und Kraftgrenzen. |
| laufkontakt.py | Laufkontakt.json | B mit Flugort als dynamischer Auslöser. Gleiche Prüfungen für Masse eins am Flug und Masse vier auf beiden Achsen. |
| budget.py | Budget.json | Nach aussen gerundete Intervallgrenzen, summierbare Parkfehler, laufende Referenz, Rang und korrelierte Eingänge. |
| gegenprobe.py | Gegenprobe.json | Signierte Übertragung der fünf scharfen Grenzen und drei Driftklassen aus #594. Der effektive Fehler ist das Negative des Parkfehlers. |
| ketten.py | Ketten.json und Ketten.csv | Fünf Folgen A mit 32 Einsätzen, Lasten, Paarvergleich und Rückrechnung. |
| laufketten.py | Laufketten.json und Laufketten.csv | Zwei Folgen B mit 16 Einsätzen und allen 16 Eckkombinationen der zwei Paare. |
| verlauf.py | Verlauf.json und Verlauf.csv | Neun Reihen für den langsamen und späten R+-Fall bei W0 ohne äussere Last. Numerische Kontrolle mit zwei Auflösungen. |

ergebnisse.py bündelt die Prüfungen. Die Berichte liegen als Markdown, LaTeX, PDF und eigenständige HTML-Datei mit einem interaktiven Vergleich in Abschnitt 3 vor. Der HTML-Bericht lädt keine externen Daten. Alle Ergebnisse sind interne Modellprüfungen.

## Leseschlüssel

Die CSV-Dateien haben Dezimalpunkte und Semikolon als Feldtrenner. In Ketten.csv und Laufketten.csv umfassen die 14 Messwerte ab T den geeichten Zeitpunkt, den Flugimpuls, das Paar b, sechs Werte der alten Spur, das Paar a und das Paar C. Die Spalten c und Pc bzw. C und PC am Ende des Messblocks bezeichnen den neuen Kanal C und seinen Impuls. Das Flugtempo am Eingang steht separat. Zur Umkehr genügen die Messzeilen, die letzten zehn Gerätewerte in A bzw. acht in B sowie die bekannten Typen, Lasten und Kopplungen. Die entsprechenden Eingangsspalten dienen zur Gegenprobe. Links und Rechts sind die Energiesummen bis zum Vergleichstermin nach dem aktuellen Kontakt, jeweils ohne den unveränderten Sockel. Arbeit ist die vorzeichenbehaftete kumulierte Portarbeit.

In Verlauf.csv bedeutet Voll=0 eine verfehlte Freigabe der freien Fortsetzung. Der Endzustand wird dann nicht fortgeschrieben. In B bleiben die Archivfelder leer. Zusatz_Lage und Zusatz_Gang stehen in A für l und m bei T=1/2, in B für χ und r der freien Referenz mit Achsenabschnitt bei T=0. Die Schalterwerte chi und Gang sind die nach dem Tausch extrapolierten Fehler am Zeitnullpunkt. Stand_T3 beschreibt den wirklichen Standfehler bei T=3. Die Namen der Reihen sind dateispezifisch. «Wechsel» in der unbelasteten Vergleichsreihe variiert die Parkfehler. Die gleichnamige Lastreihe in A variiert die Reserve bei perfekter Parkachse.

Die Prüfung weist weder die Herstellung der vorbereiteten Achsen noch die Rücknahme, Löschung oder einen geschlossenen Kreislauf nach. Eine externe Replikation steht aus.
