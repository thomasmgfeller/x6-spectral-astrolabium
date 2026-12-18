# X6 · Uhr bei 21 · Gutachten vom 18. Dezember 2026

Die Nachprüfung gilt für die Abschnitte 5 bis 8 und die vier gekoppelten Untersuchungen der [Studienfolge vom 13. Dezember](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1). Es handelt sich um eine interne Gegenrechnung. P3 bleibt auf HOLD.

## Nachrechnen ohne Netzwerk

Archiv vollständig entpacken. Im entpackten Ordner genügt Python 3.12.16 mit Standardbibliothek und aktivierten Prüfungen.

~~~sh
python3 -B verify.py
~~~

Der Prüfer verifiziert die SHA-256-Liste, rekonstruiert die drei Uhrzeiten aus den sieben Eingaben mit rationalen Schranken, prüft beide lokalen Zeitwurzeln bei 21, überprüft die engeren Grenzen und berechnet die Fensterurteile und die 4’608 Reaktionsintervalle aus dem reduzierten Auszug. Die gespeicherten Ergebnisse müssen bytegleich entstehen. Die zertifizierten lokalen Lösungen des Originals werden für die kurze Gegenprüfung vorausgesetzt. Ein Hashvergleich schützt vor Übertragungsfehlern und ist keine Signatur.

- **X6_Uhr21_Gutachten.html** enthält das Gutachten mit einer Auswahl aller 96 Pakete. Der Text und das erste Beispiel sind ohne JavaScript lesbar.
- **Nachweis.md** gibt die Herleitung der neuen oberen Grenze 14 und des Satzes über die erforderliche Enthaltung.
- **Gruppen.csv** enthält je Paket die beiden Anzahlen, die vier tatsächlichen Urteile je Wort bei allen drei Endzeiten, die beiden blinden Regeln und die gerundete Anzeige.
- **Entscheide.csv** zeigt alle Einzelurteile. 1 bedeutet innen, 0 aussen und ? offen. Die neutrale und die mitgeteilte Stellung wurden mit den publizierten Grenzen beurteilt.
- **Auszug.json** ist eine für diese Nachprüfung erzeugte Teilmenge in neuer Struktur. Sie enthält Ordnungen, Pakete, Uhrintervalle, festgehaltene Daten, ausgewählte skalierte Koordinaten, die ursprünglichen Koordinaten an 21, 3 und 7 sowie die früheren Vergleichsurteile. Die freie Koordinate zum Index i ist mit 10⁶⁸ skaliert. Für i < N wird zur Umrechnung der Zeit 5 addiert. Ein Index N + i enthält ein Gewicht. Die Namen der Fälle dienen der Kontrolle der Zuordnung. In die blinde Prognose gehen ausschliesslich die sieben Werte, das gemeinsame Alphabet und die bekannten Modellbedingungen ein.
- **Bilanz.json** dokumentiert die Ergebnisse der Gegenrechnung. **Protokoll.txt** enthält ausgewählte Zeilen des separat durchgeführten vollständigen Originalprüflaufs. Die vier ursprünglichen Archive sind im GitHub-Projekt verfügbar.
- **audit.py**, **pruefen.py**, **verify.py**, **rand.py** und **folgen.py** sind die neuen Prüfwege. Die engere Grenze entstand nach Kenntnis des Rasters. Die fallweise Prognose der Regel benutzt keine Zielwerte.

## Direkter Quellenvergleich

Das [ursprüngliche Prüfarchiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/X6_Retardierte_Uhr_21_Pruefpaket.zip) wird unverändert als Argument übergeben. Seine SHA-256 ist 6e2aaea0969724c0014f1c9be5c8b5a0b61d1ec351ad3c16a4ebe1130788b172. Es wird kein Programm aus diesem Archiv ausgeführt.

~~~sh
python3 -B verify.py --quelle X6_Retardierte_Uhr_21_Pruefpaket.zip
python3 -IBS rand.py X6_Retardierte_Uhr_21_Pruefpaket.zip
~~~

Der erste Befehl erzeugt den reduzierten Auszug im Arbeitsspeicher neu und führt zusätzlich die separate Gegenprobe anhand sämtlicher Felder aus. Der zweite überprüft auch die lokale Gegenwurzel in den früheren und den neuen Rechnungen sowie die exakte Übereinstimmung der Reaktionsintervalle mit der ursprünglichen Tabelle.

Für die Tabelle der Nachfolgestudien können die Archive von [Etappe 2.12](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_quelle_21_v0_1/X6_Etappe_2_12_Pruefpaket.zip) und [Etappe 2.13](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_bilanz_21_v0_1/X6_Etappe_2_13_Pruefpaket.zip) verwendet werden. Die Prüfung zählt und vergleicht Tabellenwerte. Sie löst die Nachfolgemodelle nicht von Grund auf.

~~~sh
python3 -IBS folgen.py X6_Etappe_2_12_Pruefpaket.zip X6_Etappe_2_13_Pruefpaket.zip
~~~

## Vollständiger Originallauf

Im separat ausgecheckten Projekt, Verzeichnis p3_uhr_21_v0_1 unter research/rax_cqg/dust_collapse, führt der dortige Originalprüfer die vier Rechnungen einschliesslich der lokalen Einschliessungen aus. Dieser Schritt ist unabhängig vom gleichnamigen Prüfer des Gutachtens.

~~~sh
python3 -B verify.py --full
~~~

## Herkunft

Grundlage sind die Daten von Thomas Gfeller, X6 Spectral Astrolabium, Stand 274186a166a08598492f066996b5a7ca918307e1. LICENSE und NOTICE stammen aus dem Prüfarchiv. Der Datenauszug ist auf die Gegenrechnung gekürzt und umgeordnet. Bericht, Nachweis, Vergleichstabellen und Prüfprogramme sind zusätzliche Arbeitsergebnisse.
