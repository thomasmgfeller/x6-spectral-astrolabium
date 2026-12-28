# NS11, NS14 und NS15 · Festgelegte Archivprüfung

## Prüfplan vor dem neuen Lauf

- Ausgangspunkt ist der am 28. Dezember 2026 bereits veröffentlichte Datenbestand in Revision `31ef80264423497979aa280dd9b0cebfc731bfaa`. Metadaten, frühere Diagnosen der Lager und die beiden historischen H1-Spektralspitzen waren zugänglich. Die folgende Auswertung hat keinen extern verblindeten Testbestand.
- Alle 20 Lageraufnahmen aus dem manifestierten Paderborner Pilotbestand und beide archivierten H1-Fenster werden übernommen. Je Aufnahme wird genau ein Block der ersten 16 384 unveränderten Abtastwerte in gespeicherter Reihenfolge verwendet. Ein Block repräsentiert ein Lager bzw. ein H1-Archivfenster. Es gibt keine datenabhängige Auswahl. Zeitangaben für Paderborn sind nominal, die Analyse der Rohfolge verwendet Abtastindizes.
- Die ersten 4 096 Werte je Block dienen nur der Referenz. Auf den folgenden 12 288 Werten werden die Referenzprüfung und der Detektor aus NS1–NS10 sowie die zusätzliche AR-Prüfung aus NS11–NS20 ohne Nachjustieren verglichen. Die Referenzablehnung wird getrennt von einer zugelassenen Reihe ohne Meldung ausgewiesen. Die bisherigen Alarmzahlen ohne Referenzprüfung dienen einer eigenen Stresskontrolle. Keine Lagerklassifikation, keine Aussage zu Sensitivität oder Fehlalarmrate.
- H1 wird zusätzlich unabhängig von der Zulassung durch die beiden Detektoren spektral ausgewertet. Für jedes 256 Werte lange symmetrische Hann-Fenster mit Schritt eins wird die zweifache 235-Hz-Quadraturamplitude geteilt durch die Gewichtssumme berechnet. Bezugszeit ist die geometrische Fenstermitte. Suchbereiche sind halboffen von −125 bis +125 ms relativ zur Katalogzeit und relativ zu sechs vorgegebenen zeitversetzten Kontrollmitten bei −2, −1,5, −1, −0,5, +0,5 und +1 s. Alle Bereiche verwenden 1 024 Mittelpunkte. Die Referenzbeschränkung des Detektors gilt nicht für diese getrennte Spektralprüfung.
- Berichtet werden der Zeitpunkt und Betrag der maximalen Amplitude je Suchbereich und der Quotient Zielmaximum durch grösstes Kontrollmaximum. Als beschreibenden Vergleich prüfen wir strikt grösser als eins. Die sechs Kontrollbereiche liegen im selben Archivfenster, sind keine unabhängigen Experimente und haben keine Garantie für Störungsfreiheit. Keine p-Werte, keine Kausal- oder astrophysikalische Entdeckung.
- Die Signalhashes, Archivmetadaten und H1-Qualitätsmasken werden geprüft. Bei Abweichungen wird der Lauf abgebrochen. Es werden keine unveröffentlichten Messwerte eingebracht und keine Rohdaten in die neue Veröffentlichung kopiert.

## Durchführung und Grenzen

Der obige Abschnitt einschliesslich Titel und abschliessendem Zeilenumbruch wurde vor der Neuberechnung fixiert. SHA-256 lautet `096021882e153eaa7fd446b079dedb07d8cfa184eeaa38aaaff743e89ed65ccd`. Der Hash dient der Versionskontrolle. Die Untersuchung ist eine Sekundäranalyse bekannter Daten ohne externe Präregistrierung.

### Eignung der Referenzen

Die 20 physischen Lager stammen aus derselben Betriebsbedingung `N15_M07_F10`. Die Aufteilung des früheren Piloten bleibt erhalten (7 Entwicklung, 7 Validierung, 6 Auswertung). Eine anfänglich falsche Summenprüfung der Aufteilung im Skript wurde nach Abbruch anhand des Manifests korrigiert. Die Auswahl und Auswertungsregeln blieben unverändert. Alle 20 Aufnahmen werden gemeinsam auf Anwendbarkeit geprüft. Der Auswertungscode in Node erhält ausschliesslich die Blöcke ohne Schadenslabel. Pro Lager gehen die ersten nominal 0,256 Sekunden bei 64 kHz ein. Die gespeicherten Zeitabstände variieren. Es erfolgt keine Interpolation. Pro H1-Einspeisung gehen alle vier Sekunden bei 4 096 Hz ein.

| Bestand | Blöcke | V1 zugelassen | AR(1) zugelassen | Blöcke mit Meldung im V1-Stresstest ohne Prüfung |
|---|---:|---:|---:|---:|
| Paderborn | 20 | 0 | 0 | 20 |
| Hanford H1 | 2 | 0 | 0 | 2 |

Die erste Prüfung erkennt bei allen Referenzen zeitliche Abhängigkeit. Nach AR(1)-Anpassung verbleibt bei allen 20 Lagerreferenzen Restkorrelation. Zusätzlich zeigen 19 Veränderungen von Lage oder Betrag und 15 extreme Abweichungen von der Vorhersage. Bei H1 überschreiten die beiden geschätzten Koeffizienten 0,99961 und 0,99947 die Grenze von 0,90 bereits vor der Restprüfung.

Damit fehlen auswertbare Alarmentscheidungen für beide Verfahren in diesem Bestand. Eine Enthaltung sagt nichts über Lagerzustand oder Abwesenheit eines Testsignals aus. Der zusätzliche V1-Stresstest zeigt, wie viele Blöcke ohne Eignungsprüfung Meldungen erzeugen würden. Es liegen keine geeigneten Ereignislabels für die Bewertung dieser Meldungen vor.

### Gezielter H1-Vergleich

Für den linken Index `j` gilt mit `k = 0…255` und `w[k] = (1 − cos(2πk/255))/2` die Formel

```text
A[j] = 2 |Σ w[k] x[j+k] exp(−2πi·235k/4096)| / Σ w[k]
t[j] = (j + 127,5) / 4096
```

Jede Spalte enthält das grösste A im jeweiligen Suchbereich. Alle Amplituden sind dimensionslose Dehnungen in Einheiten von 10⁻²⁰. Die Spaltenüberschriften geben den Versatz der Suchmitte relativ zum Katalog in Sekunden an.

| GPS | −2 | −1,5 | −1 | −0,5 | Ziel | +0,5 | +1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 932197539.80 | 1,4863 | 1,1942 | 1,3848 | 2,7484 | **3,4809** | 2,6111 | 3,0336 |
| 932316845.40 | 1,3536 | 2,1794 | 1,9095 | 2,8156 | **2,9553** | 2,7736 | 2,4697 |

Die Zielmaxima liegen 4,468 bzw. 2,417 ms vor der Katalogzeit und übersteigen das jeweilige grösste Kontrollmaximum um **14,75 %** bzw. **4,96 %**. Die beiden Zielspitzen waren aus der [früheren Suche über ±250 ms](../../../docs/research/cspp/causal-stability-lab/HANFORD.md) bekannt. Hinzu kommt der Vergleich mit sechs gleich breiten, zeitversetzten Suchbereichen. Das Verhältnis ist eine beschreibende Amplitudenkennzahl. Es hat keine Rauschgewichtung und entspricht keinem kalibrierten Signal-Rausch-Verhältnis.

Die Kennzeichnung `HW_BURST` ist in beiden Archivfenstern für **alle vier Sekunden** gesetzt. Die Kontrollbereiche liegen zeitlich abseits der Katalogzeit, ihre Freiheit von Einspeisungen ist ungeklärt. Überlappende Hann-Fenster zählen als Rechenschritte innerhalb derselben Aufnahme. Aus zwei gezielt ausgewählten Hardwareeinspeisungen folgt keine Schätzung der Detektionsleistung. Der zeitliche Versatz zur Katalogzeit belegt keine kausale Laufzeit.

### Herkunft und Nachnutzung

- **Lager** · [Paderborn University, KAt Bearing DataCenter](https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter). Christian Lessmeier, James Kuria Kimotho, Detmar Zimmer und Walter Sextro (2016), *Condition Monitoring of Bearing Damage in Electromechanical Drive Systems by Using Motor Current Signals of Electric Motors: A Benchmark Data Set for Data-Driven Classification*, European Conference of the Prognostics and Health Management Society. Die [Lizenzhinweise des Piloten](../../../experiments/industrial-pilot/data/LICENSE.txt) nennen [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) und die nichtkommerzielle akademische Nutzung. Das [Manifest](../../../experiments/industrial-pilot/data/manifest.json) belegt Auswahl, Originalarchive und Prüfsummen. Der Pilot übernahm je Lager eine Wiederholung des Kanals `vibration_1` mit 256 000 unveränderten Werten. Hier wird nur der Anfangsblock ausgewertet.
- **H1** · Gravitational Wave Open Science Center (GWOSC), ein Dienst der LIGO Scientific Collaboration, Virgo Collaboration und KAGRA Collaboration. [S6-Hardwareeinspeisungen](https://gwosc.org/s6hwburst/), [Katalog](https://gwosc.org/static/injections/s6/burst/H1_s6burst_simple.txt), [Danksagung](https://gwosc.org/acknowledgement/) und [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Der [lokale Index](../../causal-stability/hanford-data/index.json) führt zu zwei zeitlich ausgeschnittenen JSON-Aufnahmen mit Originaladressen, Prüfsummen und Masken. Diese Auswertung verwendet die unveränderte kalibrierte Dehnung.

Für die Messdaten gelten die jeweiligen Quelllizenzen. Die neuen Dateien enthalten nur Auswertungscode, Prüfsummen, Verweise und Ergebnisse.

### Reproduktion

Im Verzeichnis `app/causal-lab/ns11-20` mit Python ab 3.10 und Node.js ausführen. Geprüft mit Python 3.12 und Node.js 24 ohne Zusatzpakete und ohne Netzwerkzugriff.

```sh
python3 -IBS archive.py
```

Der Lauf prüft [archive.json](archive.json) byteweise. `python3 -IBS archive.py --write` erzeugt die Datei erneut. [archive.py](archive.py) prüft die veröffentlichten lokalen Dateien samt Manifest und Index, die vollständigen Float64-Folgen, die H1-Masken und die an [archive_runner.js](archive_runner.js) übergebenen Blöcke. Die ursprünglichen RAR- und HDF5-Dateien werden dabei nicht erneut abgerufen. Das Ergebnis enthält SHA-256-Werte für Quellen und Algorithmen sowie auf elf signifikante Stellen gerundete Kennzahlen.

In `v1` und `ar` bezeichnet `ok` die Referenzzulassung. Bei Enthaltung bleibt `counts` leer (`null`). `with_events` zählt nur zugelassene Blöcke mit Meldungen. Ein etwaiges `stopAt` wäre der erste nicht mehr gewertete Index. `unchecked` gehört allein zum Stresstest. In `spectrum` ist `index` der nullbasierte Fensteranfang, `offset_s` der Zeitversatz der Fenstermitte zur Katalogzeit und `shift_s` der vorgegebene Versatz der Suchmitte.
