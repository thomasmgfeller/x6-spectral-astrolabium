# X6 · Autonomie 6 · Gutachten und Reproduktion

18. Dezember 2026 · CST-DUST · Variante A mit offenen Ausgängen · P3 bleibt HOLD

## Einstieg

X6_Autonomie_6_Gutachten.html lässt sich ohne Internetzugang öffnen. Der mathematische Haupttext ist Nachweis.md. Nachweis_Zusatz.md enthält die Beweise zur affinen Zusatzreaktion, zu den Schwellen und zur lokalen Stabilität. Kontrollweg.md erklärt die getrennte Nachrechnung der veröffentlichten Trennung.

## Reproduktion

Das äussere Archiv entpacken. Im Verzeichnis X6_Autonomie_6 genügt Python 3.12 mit der Standardbibliothek. Die vollständige Prüfung verwendet zwei parallele Teilprozesse für die Ursprungsprüfung und die Gegenrechnung und braucht keine Netzwerkverbindung.

~~~sh
python3 -IBS verify.py
~~~

Entscheidend sind ein erfolgreicher Prozessabschluss und die letzte PASS-Zeile. Die untergeordneten Programme werden mit aktivierten Prüfbedingungen ausgeführt. Das unveränderte Originalarchiv wird nach Prüfsummenabgleich in ein temporäres Verzeichnis entpackt. Für den vollständigen Lauf bleiben alle Dateien im Hauptordner unverändert. Zusätzliche Protokolle ausserhalb des Prüfverzeichnisses speichern, da SHA256SUMS alle regulären sichtbaren Paketdateien ausser sich selbst umfasst. Für die rein optionale Bedienprüfung des früheren HTML-Berichts gibt es im Originalarchiv eine separate Node-Option. Das neue Gutachten braucht kein JavaScript.

## Was wird kontrolliert?

1. Prüfsummen, Originalnachweis einschliesslich lokaler Existenz an den Ankern, Zeitrechnung und Trennzertifikate. Die getrennte Rechnung in zeiten.py und kontrolle.py liest Daten ohne Import der ursprünglichen Prüfprogramme.
2. Die neuen Zeitquader über das ganze W-Intervall werden mit zeiten_praefix.py erneut eingeschlossen. praefix.py prüft die Koeffizienten rational und reproduziert Schwellen.csv bytegleich. praefix_kontrolle.py berechnet die Ungleichungen getrennt nach. Ein absichtlich unzulässiger Anfangsmultiplikator wird in einer temporären Kopie geprüft und muss scheitern.
3. leser.py setzt die bedingte Zuordnung an beiden H-Ankern und bei synthetischen Softwaretests um. Die Funktion lesen erhält Reihe und Gewichte, für G zusätzlich die Impulse an 17 und 20, optional absolute Fehlergrenzen. Sie erwartet Dezimaltexte mit Dezimalpunkt, ganze oder rationale Zahlen. Bei fehlendem erforderlichem Impuls oder unzureichender Genauigkeit bleibt die Zuordnung offen. Sie prüft keine Existenz. Die synthetischen Eingaben stellen keine Präparationen dar.
4. dirichlet.py und gegenpaar.py prüfen die lokalen Koordinaten und vier Lösungen mit je paarweise identischen Zeiten und Gewichten in der kausalen Vergangenheit von 21. Die Reaktionsintervalle in der Ausgabe sind in Einheiten von 10⁻¹² angegeben.
5. kruemmung.py schliesst eine gemeinsame affine Zusatzreaktion aus. stabil.py prüft die Fortsetzung der beiden verschiedenen Ankertripel auf einer gemeinsamen Parameterumgebung. Die gerundeten Konsolenzahlen dienen der Anzeige. Die Vergleiche verwenden rationale Werte.

## Zertifikate

Praefix.json enthält die Felder g, k und W sowie die ganzzahligen Werte m, y25, y26, t25 und t26 mit Nenner 10¹⁸ für die letzten fünf Felder. Alle numerischen Spalten in Schwellen.csv ausser k haben denselben Nenner. L25 und U26 schliessen den jeweiligen Wert von R einseitig ein. Mitte ist die abgerundete Mitte des Zwischenraums der jeweiligen Zeile. Für die Entscheidung in leser.py gelten stattdessen die zwei einheitlichen Reihenschwellen aus dem Bericht. Gewichtsabstand_min beruht auf der ungerundeten Differenz der beiden rationalen Schranken dividiert durch 1+a. Spalten_min und Steigungen_min sind abgerundete Minima beider Ordnungen.

## Optionale Suche

Für die Prüfung sind keine Optimierungsbibliotheken nötig. Zur erneuten Suche nach Multiplikatoren kann das innere Archiv manuell entpackt werden. Mit NumPy und SciPy erzeugt der folgende Aufruf eine neue Datei ausserhalb des Prüfverzeichnisses. Eine schon vorhandene Ausgabedatei wird nicht überschrieben.

~~~sh
python3 -B suche_praefix.py X6_Anfangsreaktionen ../Kandidat.json
python3 -IBS praefix_kontrolle.py X6_Anfangsreaktionen/Modell.json ../Kandidat.json --zeiten
~~~

Andere Bibliotheksversionen können andere Kandidaten liefern. Die Suche setzt die im Entwicklungsschritt gewählten a und m voraus. Die mathematische Aussage beruht ausschliesslich auf den gesonderten rationalen Nachweisen. Kein Bestandteil liefert eine physikalische Quelle für die Gewichte.

## Herkunft und Grenzen

[Zusammenführung #569](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/569) · Stand dda0600d41e3be7c0f91e504462531322928a253. Das enthaltene X6_Anfangsreaktionen_Pruefpaket.zip hat die SHA-256-Summe 299a6467a866db5e50ebf7407d716b514597c4d175e04512169a9e0728f13515. Die Quellverweise stehen in Nachweis.md. Lizenz und Herkunft siehe LICENSE und NOTICE.

Die Prüfung ist intern. Die Konstanten wurden bei bekannten Modellklassen entwickelt. Keine prospektive neue Präparation, externe Replikation, physikalische Identifikation der Reaktionen oder Freigabe von P3.
