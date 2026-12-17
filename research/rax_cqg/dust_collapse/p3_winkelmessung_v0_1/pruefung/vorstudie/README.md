# X6 · Unabhängige Prüfung der mechanischen Laufzeit

**17. Dezember 2026 · CST-DUST · Bezug zu [#557](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/557) · P3 offen**

Der archivierte Zustand legt keinen eindeutigen Gang der mechanischen Uhr gegenüber der X6-Feldzeit fest. Der materialmarkierte Weg liefert die zu vergleichenden Ereignisse. Der Speicher liefert die Impulse und die aktive Laufzeit. Es fehlen gleichzeitig abgelesene Winkel über die gesamten Ereignisabstände. Auch die Interpretation der Feldzeit als physikalische Staubeigenzeit bleibt zu prüfen.

**Ergebnis der Rechnung.** Für alle 56 kontinuierlichen Lastbereiche scheitert eine Eichung an 7 → 8 allein aus der Kontaktdauer bei der Vorhersage beider späteren Abstände. Eine gleich lange Pause pro Kontakt behebt den Widerspruch nicht. Mit variablen Pausen sind unter anderem 0,05 und 0,10 X6-Zeiteinheiten pro mechanischer Zeiteinheit mit denselben archivierten Werten vereinbar. Beide lassen in der Prüfung aus #557 zwei Perioden in denselben 276 zeitlich geordneten Bereichen zu.

**Neues Messverfahren.** Am Abschluss von 8 startet der Vergleich der frei laufenden Rotoren 16 und 17, am Abschluss von 9 endet er. Die Rotoren 11 und 20 prüfen den Gang von 9 bis 10. Eine getrennte Kontrolle am Vorratsrad kann einen gemeinsamen Fehler der ersten beiden Impulsanzeigen aufdecken. Die Prüfung der Leser ist synthetisch. Es liegt keine neue physikalische Messung vor.

## Nachrechnen

Vollständig entpacken und im Verzeichnis X6_Zeiteichung mit CPython 3.12 ausführen. Es genügen Standardbibliothek und lokale Dateien.

    python3 -I -B -S verify.py --with-base --jobs 4

Ohne --with-base werden alle neuen Daten neu berechnet und mit den ausgelieferten Dateien byteweise verglichen. Die eingebettete Vorstudie wird dann per SHA-256 geprüft. Mit --with-base laufen auch die Rechnungen bis einschliesslich #549 erneut. --hash-only kontrolliert die äussere Dateiliste. Protokolle ausserhalb des Paketordners speichern. Die Erzeugungsoption --generate ist für die Prüfung unnötig.

## Ablesungen prüfen

    python3 -I -B -S leser.py < daten/OhneWinkel.json
    python3 -I -B -S leser.py < daten/Simulation.json
    python3 -I -B -S leser.py < daten/Gangwechsel.json
    python3 -I -B -S rad.py < daten/RadSimulation.json

Das erste Beispiel kombiniert die Feld- und Impulsdaten der Präparation 26_2042, feste Quelle, drei Nulllasten, mit einer leeren Phase. Der erste Befehl meldet die fehlende Ablesung. Die nächsten zwei lesen ergänzte synthetische Winkel. Der letzte verarbeitet ein separates mechanisches Testprogramm, dessen zugehörige Paarablesung in RadVergleich.json steht.

**Schnittstelle des Phasenlesers.** Die Eingabe ist eine JSON-Liste mit dem Abschnitt 8–9 und optional danach 9–10. Pro Abschnitt sind Laufkennung, Start- und Endkennung, Weg, geordnetes Paar, Feldzeitdifferenz, Differenz der mechanischen Impulse bei Trägheit eins und Änderung der relativen Phase erforderlich. Die letzten drei Werte sind ganze Schritte zu 10⁻⁸ mit höchstens einem Schritt Fehler pro Differenz. Volle Umläufe mitzählen. Eine fehlende Phase erhält JSON null. Der erste Abschnitt allein liefert die Eichung als exakte Bruchgrenzen. Der zweite prüft nur die Verträglichkeit. In den Beispielen bezeichnet Lauf die Präparation, Feldregel und den Lastpräfix bis 9. Bei neuen Messungen eine eindeutige Kennung pro Versuch verwenden.

**Schnittstelle des Radlesers.** Ein einzelnes JSON-Objekt liefert dieselben Zuordnungsdaten, die Feldzeitdifferenz, sieben positive Radimpulse bei den relativen Kontaktwinkeln 0, ½, 1, 1½, 2, 2½ und 3 sowie zwei freie Winkelwege vor und nach dem Kontakt, jeweils in Schritten zu 10⁻⁸. Fehlende Messreihen erhalten JSON null. Die Ausgabe ist ein Intervall in 10⁻²⁴. Die Leser prüfen das Datenformat und die vereinbarten Fehlergrenzen rechnerisch. Für simultane Messung, eine gesicherte mechanische Norm und die Vertrauenswürdigkeit der Kennungen braucht es das Messprotokoll.

## Dateien und Einheiten

| Dateien | Inhalt |
|---|---|
| Nachweis.md | Herleitung, Voraussetzungen, Grenzen, Zahlen und Anschlussversuch |
| Plan.json, Versuchsvorgabe.sha256 | Lokale Vorgabe nach Kenntnis der Vorstudie und einer numerischen Vorprobe |
| Zusatz.json, Zusatz.sha256 | Separat festgelegte Ergänzung nach Fund des gemeinsamen Skalenfehlers. Keine externe Präregistrierung. |
| laufzeit.py, gegen.py, fenster.py | Intervallrechnung, numerische Rasterkontrolle und Auswirkungen auf #557 |
| leser.py, versuch.py | Getrennter Phasenleser und seine Simulationen |
| rad.py, radtest.py | Kontrolle über das Vorratsrad und mechanisch vorgegebene Versuche |
| daten/Kontakte.json | Feldabstände, Dauern, Abschnitte, Faktoren, Residuen, Pausen und Anschluss je Lastwürfel |
| daten/Fenster.json | Hinreichende und notwendige Schwellen je zulässiger Fortsetzung, Entscheidungen und minimale Reserve |
| daten/Sensortest.json, daten/Radtest.json | Prüfstatistik und Fehlergrenzen der simulierten Ablesungen |
| Prueflauf.txt, SHA256SUMS | Interne Reproduktion und Prüfsummen |
| vorstudie/ | 439 unveränderte Dateien aus #557, darunter die früheren Eingaben |

Die Reihenfolge der Kontakte ist 8, 9, 10. Die ersten drei Lasten sind unabhängig in [−10⁻⁶, 10⁻⁶]. 26_2042/Quelle/10-25/4/2 benennt N26, Einstellung 2042, feste Quelle, direkte Vorgänger 10 und 25, Λ = 4H und zwei Perioden. Zahlenintervalle und obere Fehlergrenzen sind in 10⁻²⁴ gespeichert, Zähler und Winkel- bzw. Messschritte wie oben beschrieben. Bei den Fensterschwellen ist die untere Grenze des ersten Paares sicher ausreichend für kleinere Gänge und oberhalb der oberen Grenze des zweiten Paares fehlt sicher die Zeit. Vier wegen der Ordnung gesperrte Fälle sind darin ausgelassen. Die Bezeichnungen H und 4H beziehen sich auf die beiden Feldgewichtungen im neuen Kontakt.
