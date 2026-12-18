# X6 · Wann zeigt die Uhr einen Gewichtsunterschied?

CST-DUST · Modellstudie vom 17. Dezember 2026 · Anschluss an [#543](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/543)

Die Datei X6_Gewicht_und_Uhr.html enthält den Bericht mit einstellbarer Zeitauflösung und den vier Nachweisen. Alle Berechnungen beruhen auf synthetischen stationären Gleichgewichten in N25 und N26. P3 bleibt auf HOLD.

## Drei voneinander zu trennende Fragen

1. **Veränderung in derselben Geschichte.** Auf 51 durchgehend geprüften Zweigen von W = 2050 bis 2052 ändern sich D = w₉ − w₈ und der Taktunterschied A = t₉ − 2t₈ + t₇ gemeinsam. Pro Einheit Änderung von D verändert sich A um 44,62 bis 46,36 Einheiten. Eine Messgrenze folgt aus dem Fehlerbudget.
2. **Vorzeichen bei unbekannter Präparation.** Die Gleichstände hängen von der Präparation ab. Zwei konstruierte Gegenpaare haben pro Ordnung bei gleichem Material und gleichen gerundeten frühen Meldungen exakt denselben Wert von A und entgegengesetzte Vorzeichen von D.
3. **Auslese im Zielzustand.** Mit 14 Zeitmarken und bekanntem κ oder mit allen freien Zeiten und bekannter Ordnung lässt sich D im Modell rekonstruieren. Die beiden Verfahren lesen Zeitdaten bei W = 2051. Sie liefern keine autonome Frühprognose.

Die beobachtbare Grösse ist ein Unterschied zweier Modellzeitabstände. Eine Abbildung auf Radius, Masse, einen Horizont oder eine beobachtete Eigenzeit fehlt weiterhin. Die Rechnungen erlauben keinen universellen physikalischen Grenzwert.

## Reproduktion

Das Archiv vollständig entpacken. Aus dem entpackten Verzeichnis X6_Gewicht_und_Uhr mit Python 3.12 und Standardbibliothek ausführen. Getestet wurde CPython 3.12.16. Es werden keine externen Dienste benötigt.

    python3 -I -B -S verify.py --jobs 4

Der Standardlauf prüft die Prüfsummen, kontrolliert den unveränderten Vorgänger und berechnet sämtliche neuen Ergebnisse erneut. Die Zahl der Prozesse kann von 1 bis 8 gewählt werden. Wahlweise lässt sich #543 einschliesslich seiner 102 Lastpfade und Intervallauswertung neu berechnen.

    python3 -I -B -S verify.py --with-base --jobs 4

Nur die Integrität des Pakets prüft

    python3 -I -B -S verify.py --hash-only

Das SHA-256-Verzeichnis enthält alle mitgelieferten Dateien ausser sich selbst. Laufprotokolle und Zusatzdaten ausserhalb des Paketordners speichern. Die Nachweise beruhen auf rationaler Arithmetik und ausgeschriebenen mathematischen Argumenten. Eine externe Begutachtung steht aus.

## Eingabebeispiele ohne Zielgewichte

Die beiden Dateien im Ordner beispiele betreffen dieselbe neue Geschichte C25+. Sie enthalten ausschliesslich die für das jeweilige Verfahren vorgesehenen Messdaten und Fehlerschranken. Die Intervalle sind in Einheiten von 10⁻³⁵ ausgegeben.

    python3 -I -B -S lokal/kette.py --lesen < beispiele/lokal.json
    python3 -I -B -S rekonstruktion/leser.py --lesen < beispiele/voll.json

Beide Intervalle liegen im positiven Bereich und enthalten den Referenzwert von rund 1,77618 · 10⁻¹⁸.

## Quellen und Dateien

- last/Nachweis.md und last/antwort.json enthalten die Lastpfade, die Ableitungen, die Nullstellen und den Abgleich der früheren zehn Paare. In den Daten bedeutet zero mit Wert null, dass kein Gleichstand auf dem untersuchten Pfad liegt.
- gegenprobe/Nachweis.md und gegenprobe/contrast.json dokumentieren die vier zusätzlichen Geschichten bei identischem Taktunterschied.
- lokal/Nachweis.md und lokal/kette.json beschreiben das Dreieckssystem und die Wirkung der angenommenen Steifigkeitsauflösung.
- rekonstruktion/Nachweis.md und rekonstruktion/leser.json dokumentieren die lineare Auslese ohne Materialparameter.
- vergleich.py und vergleich.json prüfen die Fehlergrenzen bei beliebigen Störungen für die lokale Auslese, die zweite Auslese an den vier Zusatzfällen und die Schwellen für die 20 Gleichstände. Das Feld error_1e_minus35 begrenzt den Abstand der äusseren Intervallgrenzen vom wahren D über die 55 Beispiele in Vielfachen von 10⁻³⁵.
- vorstudie enthält alle 102 Dateien des [veröffentlichten Archivs](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/03032a49071ed15586ae3a033036239519a2d5cb/research/rax_cqg/dust_collapse/p3_zeitmessung_ereignis_3_v0_1/X6_Zeitmessung_E3_Pruefpaket.zip) aus #543 bytegleich. SHA-256 des ursprünglichen ZIP-Archivs ist f41afe67abf30c08b0271e33ad892fed1f58abf64fab5e98324d2f6563ebda22. Die dort beschriebenen Versuche verwenden andere W-Werte als die neue Lastvariation.
- LICENSE und NOTICE enthalten Lizenz und Herkunft.
