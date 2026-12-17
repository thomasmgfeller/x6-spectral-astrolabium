# X6 · CST-DUST · Zeitmessung an Ereignis 3

Interne Modellprüfung vom 17. Dezember 2026. Die frei reagierende Umgebung umfasst alle 41 bzw. 43 freien Variablen des bisherigen stationären Modells. Anfangsdaten, feste Randvorgaben und die Parameter derselben Geschichte bleiben erhalten. Alle Daten sind synthetisch. P3 bleibt offen.

## Ergebnis

- Das Gleichgewicht von w₄ schliesst den bisherigen Zeithub 1/16 aus. Eine kleine Last an 4 liefert zusammen mit der Referenzlast an 3 die Steigung der geometrischen Beziehung zwischen t₃ und t₄. Die starre Eichformel für w₄ entfällt.
- Im bekannten Suchgebiet genügt eine absolute Ablesung an 3 zusammen mit acht Kraftanzeigen in der feinsten geprüften Auflösung für 39 von 39 bisherigen Geschichten. Das Ergebnis betrifft die Reihenfolge von w₈ und w₉ bei W = 2051.
- Zwölf zusätzliche Grenzfälle bleiben offen. Zwei der sechs neuen Paare haben sogar dieselbe feinste Meldung trotz entgegengesetzter Vorzeichen. Ihre Zeitangaben bei W = 2042 und W = 2054 sowie beide Kräfte an 22 sind exakt gleich. Die vier zusätzlichen Zeitablesungen unter Last stimmen gerundet bis einschliesslich 34 Nachkommastellen überein.
- Die Verträglichkeit mit einer realen Uhr, die Abdeckung des ganzen Parameterraums und eine zeitabhängige Kollapsdynamik bleiben ungeprüft.

## Nachrechnen

Die Datei X6_Zeitmessung_E3.html lässt sich ohne Netz öffnen. Nachweis.md enthält die Herleitung. Für die Neuberechnung das ZIP vollständig entpacken und im Verzeichnis X6_Zeitmessung_E3 ausführen. Verwendet wurde CPython 3.12.16 mit Standardbibliothek. Die Anzahl paralleler Prozesse kann zwischen 1 und 8 gewählt werden. Es werden keine Dienste angesprochen.

    python3 -I -B -S verify.py --jobs 4

Der Befehl kontrolliert das Dateiverzeichnis und SHA-256, prüft den unveränderten Vorgänger, rechnet die neuen Einschliessungen und Gegenpaare nach und vergleicht die Ergebnisdateien byteweise. Numerische Vorschläge werden mit rationalen Schranken geprüft. Für die vollständige Neuberechnung auch des Vorgängers und seiner Vorstudie steht ein längerer Lauf zur Verfügung.

    python3 -I -B -S verify.py --with-base --jobs 4

Nur die Vollständigkeit und die Prüfsummen des entpackten Pakets prüft

    python3 -I -B -S verify.py --hash-only

Die Prüfsummen schützen vor Übertragungsfehlern. Sie sind keine externe Signatur. Keine Python-Optimierung mit ausgeschalteten Assertions verwenden. Zusätzliche Dateien ausserhalb von __pycache__ im Prüfverzeichnis sind bei der Kontrolle unzulässig. Laufprotokolle bei einer Wiederholung ausserhalb dieses Ordners speichern.

## Daten und Herkunft

- t3hold enthält die allgemeine Zeitschranke für N25 und N26 samt Koeffizientenprüfung.
- t3pair enthält die Existenzbeweise für T, U und V mit je vier Geschichten und den Abgleich mit den 66 Suchbereichen. Die Dateien t3.json, tight.json, edge.json und review.json dokumentieren die Resultate.
- t3/antwort.json umfasst 51 Geschichten, 102 ganze Lastpfade und 204 Endpunkte. t3/vergleich.json enthält zehn Paarvergleiche. Der Wert null im JSON-Feld first_distinct_places bedeutet, dass innerhalb des geprüften Bereichs kein Unterschied auftrat.
- t3/messungen.json enthält die Meldungen der passiven Untersuchung. Reihenfolge je W ist 15, 17, 20, 22, zuerst 2042 und dann 2054. Wenn verwendet, steht t₃ bei 2042 am Schluss. t3/intervalle.json enthält die äusseren Zielintervalle in Einheiten von 10⁻³⁴ und die nachgelagerte Referenzprüfung. Die Dateikennungen sind keine Messdaten.
- basis ist der unveränderte Inhalt des [Prüfpakets aus #542](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d96dc821995a442dbad3f5573c4d8eab9029a998/research/rax_cqg/dust_collapse/p3_messgrenzen_v0_1/X6_Messgrenzen_Pruefpaket.zip). SHA-256 der heruntergeladenen ZIP-Datei ist 65db5ea4bc752418476855fc85df7ff67ac210be7fc9b0c3bd53b0e2ad2327ac. Die Bezeichnungen von Eingriffen sowie Messungen im Vorgänger beziehen sich auf dessen eigene Studie.
- Lizenz und Herkunftshinweise stehen in LICENSE und NOTICE. Die interne Reproduktion ersetzt keine unabhängige Prüfung.
