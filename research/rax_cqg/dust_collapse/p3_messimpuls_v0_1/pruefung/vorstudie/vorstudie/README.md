# X6 · Wie die Endkraft den Uhrvergleich verändert

**CST-DUST · 18. Dezember 2026 · Reine Eingangsregel · P3 offen**

Anschluss an [#560](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/560) auf [main, 761ff3c](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/761ff3c288bb59a28382bc601b2f97d88480d043). Der Ordner vorstudie enthält die 525 Dateien des Vorgängers unverändert. SHA-256 des ursprünglichen ZIP-Archivs ist 54afdf0e1b8215b9111bcd9f5295f1c88655a072de009bf07bf51106dfefd825.

Mit I = 1,45 · 10⁻⁶ bleibt die an 9 geeichte mechanische Uhr bei den neuen stationären Vorbereitungen N25 und N26 für W = 2048 und im lokalen Hauptfall A innerhalb von 2 %. Wird nur die Endkraft an 10 entfernt, liegt der Fehler jeweils oberhalb von 3,31 %. Schon für A und B kann keine gemeinsame Zusatzträgheit den grösseren Fehler auf 3,15 % oder weniger senken. Das ist eine Grenze der konkreten Modelluhr. Die Versorgung des Endes und die Wahl des Anfangszustands bleiben physikalisch zu begründen.

## Lesen und nachrechnen

X6_Eingangsregel.html ist der eigenständige Offline-Bericht. Nachweis.md erläutert die Beweisführung. Alle Befehle werden im entpackten Verzeichnis ausgeführt. CPython 3.12 mit Standardbibliothek und ein beschreibbarer temporärer Ordner genügen. Vier parallele Prozesse sind nur für die lange Vorstudie vorgesehen und können reduziert werden.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Der mittlere Aufruf prüft das Manifest einschliesslich aller Vorstufen, erzeugt die stationären Anfangszustände erneut, prüft beide neuen Versuchsreihen, die Schranken und den Bericht. Der letzte Aufruf führt zusätzlich die im Vorgänger eingerichtete Rechenkette aus. Keine Netzverbindung erforderlich. Prueflauf.txt enthält das Protokoll des aktuellen Rechenkerns. Die Schalter --generate an Einzelprogrammen schreiben Referenzdaten und werden von verify.py nie aufgerufen.

## Daten und Einheiten

- Plan.json und Vorgabe.sha256 dokumentieren die interne Festlegung vor dem Hauptlauf. Vorrechnungen und spätere Optimierung sind ausgewiesen. Kein externes Zeitstempelverfahren.
- referenzen.py erzeugt daten/Stationaer.json mit der alten Gleichgewichtsmethode. schnitt.py berechnet daten/Schnitt.json aus den vorgegebenen frühen Verbindungen. Diese beiden Dateien verwenden ganze Einheiten von 10⁻⁷² für Intervallgrenzen. Ordnungszahlen und Anzahlen sind unskaliert.
- eng.py begrenzt die drei Wurzeln pro Feldschritt. versuche.py prüft die geerbten Feld-, Feder- und Messgleichungen. daten/Verlaeufe.json enthält je Fall den gesamten Lastwürfel sowie die Mitte und acht Ecken. daten/Anzeigen.json enthält die Messdaten mit getrenntem Ziel. daten/Praefixvergleich.json enthält die Prüfsummen der Zustände bis 9. Die Kennung *** steht für den Intervalllauf.
- In diesen und den übrigen neuen Ergebnisdateien sind Intervallgrenzen in Einheiten von 10⁻²⁴ nach aussen gerundet. Ganzzahlige Anzeigen und Zielwerte in Anzeigen.json stehen wie im Vorgänger für Einheiten von 10⁻¹¹. Die Schlüssel + und − an den drei Stellen der Lastfolge stehen für ±10⁻⁶ in zeitlicher Reihenfolge. Im Datenformat wird das ASCII-Minus verwendet.
- schranke.py prüft die nachträglichen Ausschlüsse und erreichbaren Obergrenzen in daten/Schranken.json. randtest.py liefert die Zusatzkontrolle in daten/Randwechsel.json. leerprobe.py vergleicht zwei getrennte Läufe mit und ohne frühere Messdateien. bericht.py erzeugt aus Vorlage.html, Nachweis.md und den Messdaten den Bericht.

Alle neuen Inhalte und die ausgewiesenen Anpassungen stehen unter Apache-2.0. Die Herkunft der Vorstufen ist im mitgelieferten NOTICE dokumentiert.
