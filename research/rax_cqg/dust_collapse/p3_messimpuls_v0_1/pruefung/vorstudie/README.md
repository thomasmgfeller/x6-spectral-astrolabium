# X6 · Randzustand und Reichweite der Modelluhr

**CST-DUST · 18. Dezember 2026 · Interne Modellprüfung · P3 offen**

Die bei Ereignis 9 geeichte Uhr bleibt im freien Modell ohne Zusatzträgheit bis X₆ in allen 15 Präparationen innerhalb von 2 %. Bei X₇ scheitert Fall Z knapp. Bei X₈ würde der Messimpuls beide Zeigerpaare umkehren. Der Zweischrittspeicher mit 4H schafft bei der bisherigen Zusatzträgheit alle Fälle an 10 und keinen an X₁.

## Inhalt und Reproduktion

X6_Randzustand.html ist ein eigenständiger Bericht mit Fallauswahl. Nachweis.md enthält die mathematischen Argumente und Grenzen. Alle Daten und Programme sind im Archiv enthalten. Im entpackten Verzeichnis mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Der erste Aufruf prüft das vollständige Verzeichnis gegen SHA256SUMS. Der zweite rechnet alle neuen Versuche und Beweise nach, prüft die Kopie ohne frühere Messdateien und vergleicht die erzeugte HTML-Datei bytegenau. Der dritte rechnet zusätzlich die historische Kette nach. Für serielle Ausführung ist --jobs 1 möglich. Ein temporärer Ordner muss beschreibbar sein. Keine Netzverbindung erforderlich. Prueflauf.txt protokolliert den neuen Rechenkern. Der Schalter --generate der einzelnen Programme würde Referenzdateien überschreiben. verify.py verwendet ihn nie.

## Zuordnung der Daten

- Plan.json mit Vorgabe.sha256, Anschluss.json, Fortsetzung.json, Kontrolle.json und Dauer.json mit ihren Prüfsummen dokumentieren die Abfolge einschliesslich der nachträglichen Hypothesen.
- abschluss.py und gedachtnis.py erzeugen die Feldzustände. rechnung.py prüft die Reihen Start, Quelle, Anker und Transfer mit zugehörigen JSON-Dateien in daten. Der Abschnitt Bereich gilt für den ganzen Lastwürfel. 000 steht für Nulllast, die Zeichen + und - für die Endpunkte je Kontakt in zeitlicher Reihenfolge.
- bilanzen.py und passiv.py liefern Zeilen.json und Rueckstellung.json. fort.py und vierter.py ergänzen das Feld und die Mechanik an X₁. Nachfolger.json ordnet jedem Fall sechs Gerätekonfigurationen zu. Die beiden letzten Schlüsselbestandteile sind der Faktor n in D = nH sowie I für die Zusatzträgheit aus #560 oder 0 für deren Wegfall. Bei den neun zusätzlichen Fällen stehen davor κ und H/κ.
- reichweite.py und horizont.py prüfen die freien Ketten. Traegheit.json und Zeigergrenze.json dokumentieren die Schranken. Reichweite.json enthält für X₈ den Zustand vor dem Messimpuls und die hypothetischen Geschwindigkeiten danach. Es wird kein unzulässiger Impuls ausgeführt.
- Die Dateien mit der Endung _Anzeigen.json trennen die Messsignale vom späteren Vergleichsziel. Ganzzahlige Anzeigen und Zielwerte verwenden Einheiten von 10⁻¹¹. Intervallpaare in allen neuen Ergebnisdateien stehen für untere und obere Grenzen in Einheiten von 10⁻²⁴. Relative Fehler sind Bruchteile. Zur Angabe in Prozent mit 100 multiplizieren. Zähler und Bezeichner sind unskaliert.
- zweitweg.py und numerik.py liefern die numerischen Gegenrechnungen. ohnequelle.py vergleicht zwei getrennte Prozesse. bericht.py erstellt den Offline-Bericht aus Vorlage.html, Nachweis.md und den Daten.

## Herkunft

Die 551 Dateien in vorstudie entsprechen der [Vorstudie #561](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/561) auf [main, 74cd0c5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/74cd0c5c9f00d3789c541768681dab9ea82218be). SHA-256 des ursprünglichen Archivs X6_Eingangsregel_Pruefpaket.zip ist 48b66c6a76881923e43d2033c6de0ac0ab69a2d643198226e3c3ce00ce36a80b. Die neuen Inhalte stehen unter Apache-2.0. Siehe LICENSE und NOTICE.
