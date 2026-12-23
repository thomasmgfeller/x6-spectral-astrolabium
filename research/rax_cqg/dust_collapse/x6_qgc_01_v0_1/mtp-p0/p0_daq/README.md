# X6-QGC · MTP-P0 von der Zeitmarke zur Vierfelderzählung

**SYNTHETIC_ONLY · Keine Gerätezugriffe · Hardware NOT_RUN · P3 HOLD.** Der Test beginnt nach einem angenommenen, fehlerfreien Export unverschobener Klicks. Die Beispiele sind künstlich erzeugte Grenzfälle und enthalten bewusst in allen Stellungen dasselbe Muster. Sie liefern keine Messung der Sichtbarkeit, der Nichtklassizität, der Effizienz oder des Vorzeichens einer realen Phase.

## Offline nachrechnen

Im Verzeichnis mit dieser Anleitung unter CPython 3.12 ausführen. Die Standardbibliothek genügt.

```sh
python3 -IBS pruefung.py
python3 -IBS replay.py
```

[pruefung.py](pruefung.py) bildet die Testdaten mit einzeln geschriebenen Bytefeldern neu und vergleicht sie mit [beispiel](beispiel/). [replay.py](replay.py) liest die Datei mit einem separaten Binärdecoder. Die Sollbilanzen sind unabhängig im Test festgelegt. [Lauf.txt](Lauf.txt) und [Ergebnis.json](Ergebnis.json) enthalten Referenzlauf und Einzelresultate. Die 48 Grenztests umfassen auch grosse Zeiten über der exakten Ganzzahlgrenze von Gleitkommazahlen. 21 gezielt defekte Varianten prüfen Hash, Profil, Kalibrierung, Sequenz, Zeitrichtung, Zähler, Kanäle, Übergang, Flags, Reserve, Mehrfachtreffer und falsches Transportformat.

Optional prüft `python3 -IBS pruefung.py --repo PFAD` mit einer lokalen Linux-Kopie des [Projektstands abf3249](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/abf32491189fb07e89c931d1f894222c098c6ca4) die 19 in [Quellen.json](Quellen.json) erfassten Dateien und ruft das ursprüngliche Laborarchiv-Prüfprogramm, den Frame-Decoder, die Zählerprüfung, die v0.7-Batchreferenz, die Koinzidenzdiagnose und den Formatprüfer der Vorstufe auf. Ergebnis in [Projektlauf.txt](Projektlauf.txt). Die Originalprogramme werden hierfür aus der angegebenen Kopie geladen. Das Paket enthält keine Herstellerdatei und keine Firmware.

## Kleinstmöglicher Versuchsanschluss

Für zwei Pfadausgänge und einen einzeln erfassten Partner reichen logisch drei Detektorkanäle. Der derzeitige Treiber erwartet vier. Für den Test mit Partnerkontrolle schlagen wir vor, in einem eigenen Messprofil SDK 1/2 auf A0/A1 sowie 3/4 auf B+/B− abzubilden. 0/1/2/3 bezeichnen die zugehörigen logischen Kanäle. Voraussetzung ist, dass die Portbezeichnungen und die Phasenorientierung unabhängig kalibriert sind. Beim idealen Singulett liefert die Projektion auf B− in der Diagonalbasis bedingt den Pluszustand in A. Die kohärente Pfadumsetzung muss etwaige verbleibende Polarisationsunterscheidbarkeit ausschliessen. B+ dient einer getrennten Kontrolle. Ein Zusammenwerfen beider Partnerausgänge wäre kein verlässliches Verfahren zur Erzeugung einer definierten gleichgewichteten Mischung unter unbekannten Effizienzen. Für die Mischkontrolle ist eine eigenständige, charakterisierte Präparation erforderlich.

Die aktuelle Gerätesoftware bindet die Namen A+/A−/B+/B− fest. Als Inbetriebnahmeschritt kommt ein separates Einzelsegment je stabil eingestellter Konfiguration in Betracht. Vorher sind Kanalrollen, Präparation, Achsen, Phasen, Messbasis, Zeiten und Einstellungsnachweis im eigenen Profil zu binden. Jedes Segment erhält eigene Grenzen und einen verifizierten Vor- und Nachlauf. Bei echten Aufzeichnungslücken bleiben Übergänge Lücken. Es dürfen keine Klicks ergänzt werden. Die vorhandene 80er-Stellfolge steuert CHSH-Winkel. Sie stellt weder die P0-Phase noch den Y-Analysator ein.

**Technische Trennung der vier Wege**

| Verfügbarer Weg | Befund |
|---|---|
| Native Aufzeichnung im Laborbetrieb v0.1 | Segmentweise Rohdateien im Geräteformat. Übereinstimmende Endzähler beweisen keine korrekte Zuordnung einzelner Ereignisse. R10 verlangt unabhängiges Wiederlesen einschliesslich Typen, Vorzeichen, Marker, Verluste, Kanal und Sequenz. Ein qualifizierter Konverter fehlt. |
| 24-Byte-Plan im Optikplan v0.1, S. 6 | Kleinstes gemeinsames Klicklayout. Das bestehende CHSH-Profil erlaubt nur 0–3 und Übergang 255. Die ersten vier P0-Einstellungen passen numerisch hinein. Eine explizite Profilbindung ist deshalb auch dann notwendig. |
| FPGA v0.7 mit SGNCv007 | Vier Ports, feste Zeitbins und ein 244-Byte-Zählerframe je Snapshot. Relative Ankunftszeiten sind verloren. Ein 1-MBaud-UART bei 8N1 überträgt höchstens 0,1 MB/s. 400 000 Klicks/s im 24-Byte-Format benötigen 9,6 MB/s. |
| Archivierter Digitalkern v0.1 | Ein Herald und zwei Signale, halb offene Fenster [−1 000, +1 000) ps und standardmässig 100 ns nicht verlängernde Sperre nach einem akzeptierten Herald. Schon ein Treffer bei exakt +1 000 ps wird anders behandelt. Es fehlt die zweite Partnerkontrolle. |

## Testprofil und Klassifikation

**Raster des 13er-Tests.** Zeitpunkt und synthetische Kanalversätze werden auf dem 1-ps-Formatraster der uint64-Felder variiert. Dies prüft insbesondere Inklusivgrenzen des Programms. Es ist keine Annahme einer physikalischen 1-ps-Auflösung. Der zusätzliche Test weiter unten prüft das 100-ps-Planraster gesondert.

Das [synthetische Manifest](beispiel/manifest.json) ist mit der Dateiprüfung von `laborbetrieb-v0.1/verify_run.py` verträglich. Es dokumentiert keine vom Server gestartete Aufnahme. Das Archiv verwendet eine feste Testkennung. `COMPLETE` bezeichnet ausschliesslich den Umfang der Testdateien. Das eigenständige Profil [config.json](beispiel/config.json) fixiert die 13 Stellungen. 0–4 sind Plus bei 0°, 45°, 90°, 135°, 180° mit Z-Auslese. 5–9 verwenden die Mischung. 10 ist Plus bei 90° mit Y. Als zusätzliche Gegenkontrollen dienen 11 für Mischung bei 90° mit Y und 12 für Plus bei 270° mit Y. 255 markiert nur Übergänge. Das Testmuster ist weder eine verbindliche Reihenfolge noch ein Stichprobenplan.

Jeder Klick zählt 24 Byte in Little Endian mit Layout `<QQBBHI`. Enthalten sind fortlaufende ID ab 0, Rohzeit in ps, Kanal, Einstellung, Flags und Reserve. Beide letzten Felder sind im Test null. Das Programm prüft die Einstellung zunächst auf der Rohzeitachse. Es zieht dann je Kanal einmal die festen synthetischen Verzögerungen (0, 137, −241, 503) ps ab. Die Hilfsdatei [counter.json](beispiel/counter.json) dient der Bilanzkontrolle. In einer realen Messung müsste sie unabhängig aus dem Erfassungspfad stammen.

1. Die sichere gemeinsame Segmentüberdeckung nach Offsetkorrektur wird konservativ an beiden Grenzen um 503 ps reduziert. Ein Partnerklick benötigt innerhalb dieser Überdeckung 51 ns Vorgeschichte und 2 ns Nachlauf. Sonst zählt er als Randfall.
2. Liegt ein weiterer Partnerklick beliebiger Polarität höchstens 2 000 ps entfernt, wird das betreffende Fenster als überlappend gewertet. Auch ein Randpartner kann ein sonst gültiges Fenster sperren. Die Auswahl hängt von keinem Signalausgang ab.
3. Im geschlossenen Fenster von −1 000 bis +1 000 ps um den Partner zählen beide Signalports. Zwei verschiedene getroffene Ports zählen als Doppel. Wiederholungen desselben Signalports im ausgewerteten Fenster führen in diesem strengen Test zur Zurückweisung des Laufs. Kein Signalklick darf zweimal verwendet werden.
4. Ein Signalklick in den 50 ns unmittelbar vor dem Fenster erzeugt eine Diagnosemarke. Diese Fälle verbleiben in der Bilanz. Die 50 ns sind eine Testwahl, kein gemessener Wert und keine nachträgliche Totzeitkorrektur. Eine unvollständige physische Erholung oder ein bereits verlorener Partnerklick kann mit den sichtbaren Klicks allein nicht ausgeschlossen werden.

| Partner | Gesamt | Rand | Überlappend | Gültig | Leer | Nur A0 | Nur A1 | Doppel | Diagnosemarke |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B− | 91 | 26 | 13 | 52 | 13 | 13 | 13 | 13 | 13 |
| B+ | 26 | 0 | 13 | 13 | 0 | 0 | 13 | 0 | 0 |

Die 220 Klickdatensätze umfassen 12 Übergänge, 117 Partnerklicks und 91 Signalklicks. Davon sind 65 Signalklicks zugeordnet und 26 nicht zugeordnet. Die Diagnosemarken bilden eine Teilmenge der gültigen Fälle. 26 der 117 Partnerklicks liegen in 13 sich überschneidenden Paaren. Ein Datensatz ohne gültige Versuche liefert keine Schätzung. Der Referenzdecoder ist für kleine Datensätze ausgelegt und besitzt keine qualifizierte Streaming-Leistung.

## Gegenbeispiel zum Rückschluss aus Zählerframes

Im unabhängigen Beispiel sind die Zeiten bereits korrigiert. Die feste Breite beträgt 2 000 ps, der Bereich [0, 120 000) ps. Jeweils ein Signal an Port 0 liegt im Bin [60 000, 62 000), ein Partner an Port 3 im folgenden Bin. Alle vier synthetischen Eingaben werden zeitlich vorwärts in denselben [SGNCv007-Frame](SGNCv007.bin) abgebildet.

| Raster | Signal in ps | Partner in ps | Abstand | Klassifikation im relativen Fenster |
|---|---:|---:|---:|---|
| 100 ps, Optikplan | 61 900 | 62 000 | 100 ps | nur A0 |
| 100 ps, Optikplan | 60 000 | 63 900 | 3 900 ps | leer |
| 1 ps, Formattest | 61 999 | 62 000 | 1 ps | nur A0 |
| 1 ps, Formattest | 60 000 | 63 999 | 3 999 ps | leer |

Für den Frame sind 58 Fenster leer, eines hat Maske 1 und eines Maske 8. Alle 24 Zähler, Kopf und Prüfsumme sind identisch. Der Optik-Zeitstempelstrom lässt sich aus dem Frame daher nicht eindeutig wiederherstellen.

**Vollständige Rasterprüfung.** Im Optikplan v0.2 stehen `tdc_step_ps=100` und `full_window_ps=2000`. Die Regression isoliert den Einfluss der Zeitdiskretisierung bei bereits korrigierten Zeiten. Sie wählt die feste Binbreite ebenfalls zu 2 000 ps. Für die benachbarten Bins sind je 20 Zeitwerte möglich. Alle 400 Kombinationen erzeugen ein und denselben 244-Byte-Frame. Bei 55 Kombinationen ist der Abstand höchstens 1 000 ps, bei 345 grösser. Die erste Zahl folgt auch aus 10+9+…+1. Die Zählung legt keine Gleichverteilung der Zeiten nahe. Der Vergleich verwendet keine simulierten Jitterverteilungen und liefert keine geschätzte Messrate.

Der Lauf mit `--repo` prüft diese 400 Fälle zusätzlich mit den unveränderten Originalen `sim/reference.py` der SGNCv007-Referenz inklusive Abschlussmarke, dem Labor-Decoder und `analysis.py` der Detektionsqualifikation. Alle 24 Zähler stimmen überein. Die Paarentscheidung stimmt in allen Fällen mit dem relativen Fenster überein, weil je genau ein Signal und ein Partner gegeben sind. Dies setzt die allgemeinen P0- und CHSH-Regeln nicht gleich. Das Ergebnis ist ein mathematisches Gegenbeispiel zur Rückgewinnung von Einzelzeitmarken bei Planauflösung. Es gab keine RTL-Simulation und keine Messung am FPGA.

## Vor einem realen Lauf

Die Gerätevorlage enthält noch leere Identitäten und Schwellen. Der Treiber prüft Testsignal, Ereignisteiler und Trigger, aber der Referenzvertrag verlangt darüber hinaus den vollständigen Konfigurationsabgleich einschliesslich deaktivierter Filter, Hardwareverzögerungen und zusätzlicher Software-Totzeiten. Vier feste Offsets erfordern eine unabhängige Validierung aller sechs Kanalpaare. Das Labor muss Pegel, Totzeit, Wiedererholung, Jitter, Drift, Effizienz, Verluste, Übersprechen sowie Datendurchsatz und vollständige Rohdatenaufnahme belegen. Die Prüfung des Kalibrierhashes allein genügt nicht. Auch Geräteverfügbarkeit und Laborfreigabe bleiben offen.

Die Prüfpunkte R00–R14 und die CHSH-Tore G0–G6 bleiben hinsichtlich der physischen Durchführung offen. R07 fordert je Paar Betrag des Mittelwerts plus Unsicherheit höchstens 100 ps. R09 fordert 2 400 s elektrische Dauerprüfung mit mindestens 100 kcps je Kanal. Die CHSH-Paarregel, deren Mindestpaarzahl und die statistische Abnahme dürfen nicht auf P0 übertragen werden. Für P0 fehlen ein freigegebener Plan mit zufälliger Blockreihenfolge, unabhängig kalibrierte Fenster und Fehlerbudgets, eine Behandlung der Selektion und eine physische Bestätigung. Die Testdateien begründen keine Hardwarefreigabe.
