# X6-SCALE S3 · Minimale notwendige Zusatzstruktur

19. Dezember 2026 · Version 1.0 · CST-DUST · Variante A · P3 HOLD

[Interaktive Studie](X6_SCALE_S3_Minimalstruktur.html) · [Forschungsbericht](X6_SCALE_S3_Minimalstruktur.pdf) · [Alle Teilmengen](Masken.csv) · [Konfliktzeugen](Zeugen.json)

## Was wurde entschieden?

Die gemeinsame Zuordnung auf den beiden Ordnungen N25 und N26 ist genau für die folgenden Kombinationen möglich. Die Zahlen der Orte sind Archivbezeichnungen. Eine zulässige Regel sieht diese Bezeichnungen nicht.

| Sollausgabe | Notwendig und hinreichend innerhalb der fünf Positionen | Anzahl |
| --- | --- | ---: |
| Eigene S2-Rolle aller Ereignisse | Markierungen an 1 und 3 sind beide enthalten | 8 von 32 |
| Art jeder direkten Verbindung am Ziel, ohne Orientierung des Paars | Die Markierung an 3 ist enthalten | 16 von 32 |
| Feste orientierte A7-Linkwerte | Keine Teilmenge genügt | 0 von 32 |

Die fünf vorhandenen Markierungen sind typisiert. Für die beiden kleinsten Lösungen genügt in der expliziten Konstruktion sogar eine gleichartige Kennzeichnung der ausgewählten Orte. Die Regeln unterscheiden die Bedeutung anhand der Vorgänger. Es geht um die Zahl markierter Orte aus dieser Auswahl. Die Auswertung minimiert weder die Menge physikalischer Information in beliebigen Kodierungen noch die Anzahl aller Eingaben der A7-Feldgleichungen.

## Nachrechnung

Das Archiv vollständig entpacken und im Ordner X6_SCALE_S3 ausführen. Der geprüfte Lauf verwendet Python 3.12.16 und die Standardbibliothek. Kein Netzzugriff, keine Zusatzpakete, kein GPU-Bedarf.

~~~sh
python3 -IBS verify.py
~~~

Der Lauf prüft die SHA-256-Dateiliste, die ausgewählten Originalquellen und die Referenzdaten, erzeugt die Resultate im Arbeitsspeicher neu und vergleicht die fünf Ergebnisdateien bytegenau. Zum direkten Vergleich der getrennten Auswertungen sind zusätzlich diese Befehle möglich.

~~~sh
python3 -IBS analyse.py
python3 -IBS gegenrechnung.py
~~~

Die Python-Option -O deaktiviert Assertions und wird abgewiesen. Der Nachweis ist eine endliche, projektinterne mathematische Prüfung. Eine externe Replikation oder ein formaler Lean-Beweis wurde nicht durchgeführt.

## Informationsgrenze

Für jede Teilmenge betrachten wir beide Ordnungen zusammen. Zur Verfügung stehen am Ziel j seine eigene eventuell vorhandene Marke, seine gesamte inklusive Vergangenheit und die dort erhaltenen Marken. Bei einer Linkentscheidung ist der geprüfte Eingang i innerhalb dieser Vergangenheit ausgezeichnet. Es gibt keinen Zugriff auf spätere Ereignisse, die Gesamtgrösse, externe Namen, Uhren, Impulse, Gewichte oder die stationäre Lösung. Bei den direkten Regeln genügen die Eltern und ihre rekursiv aus der Ordnung berechneten Eigenschaften. Die Hilfsnamen sind deterministische Prädikate ohne frei wählbare Werte.

Die Sollrollen stammen aus der lokal verfügbaren Rollenregel von S2. Ort 21 bleibt als Ereignis frei. Der besondere Link von der Sonde 22 zu 21 gehört zu den Linkausgaben. Die globale Retrospektive von S2 dient nur zur Festlegung des archivierten Vergleichszweigs. Die beiden Quellen 17 und 20 erhalten in der strukturellen Linkaufgabe dieselbe Rolle Paar am Leser 18. Im A7-Vergleich hat der Eingang 17 den kleinen Abzug, 20 den Standardwert. Der umbenannte Zweig führt zum gleichen Ausschluss. Die Strukturaufgabe legt keine Gewichtsaufteilung fest.

## Daten und Prüfung

- quellen/Modell.json ist das Original aus der Vorgängerstudie. Die Datei enthält zusätzliche Daten. S3 verwendet ausschliesslich die Listen E der strikten Relationen. Sie stimmen mit den im S1-Prüfpaket archivierten Daten überein. Die verschachtelten Vorgängerarchive werden durch ihre Prüfsummen dokumentiert und sind für die lokale Ausführung entbehrlich.
- quellen/lokal.py und quellen/versuch.py sind die unveränderten Referenzprogramme aus S2. Die zugehörige Datei quellen/S2_SHA256SUMS bezieht sich auf das damalige vollständige Archiv. Die neue Prüfung kontrolliert daraus die zwei übernommenen Programme. Quellen.json dokumentiert Herkunft und Prüfsummen.
- Daten.json enthält nur die Hasse-Links. Die Hauptrechnung gewinnt sie aus der strikten Ordnung. Die Gegenrechnung baut aus den Links die transitive Hülle neu auf.
- analyse.py erzeugt vollständige kanonische Relationsmatrizen. Die Merkmale der Zellen sind isomorphieinvariant. Alle Permutationen innerhalb der Zellen werden berücksichtigt. Nach dem Klassenvergleich wird für jede Gleichsetzung die Zuordnung der Orte direkt geprüft. Die zweite Implementierung in gegenrechnung.py sucht Bijektionen mittels Rückwärtssuche ohne den kanonischen Code der ersten Rechnung.
- Masken.csv enthält 32 Zeilen. Der Index ist die Summe der Werte 1, 2, 4, 8 und 16 für die sichtbaren Marken an 0, 1, 2, 3 und 7 in dieser Reihenfolge. Ein Wert 1 in einer OK-Spalte bezeichnet die Lösbarkeit. Die betroffenen Fälle zählen alle Vorkommen in widersprüchlichen Klassen, keine Zahl notwendig falscher Entscheidungen.
- Klassen.csv ordnet sämtliche Ereignisse und Links einer Klasse zu. Die Klassennummer ist lokal zur Maske und Aufgabe. Insgesamt 32 × (51 + 85 + 85) = 7’072 Datenzeilen. Die 85 Links werden für zwei verschiedene Fragen verwendet.
- Zeugen.json enthält zu jeder konfliktbehafteten Klasse alle betroffenen Objekte und Sollwerte sowie zwei widersprechende Elemente und eine zur Kontrolle geeignete Bijektion. Die Schreibweisen [N,j] und [N,i,j] bezeichnen einen Ortsfall beziehungsweise einen Linkfall. Die Abbildung besteht aus Paaren von Orten des ersten und zweiten Falls.
- Ergebnisse.json enthält die Teilmengen mit Erfolg, ihre inklusionsminimalen Auswahlen und Kontrollzahlen. Die Bezeichnungen Q7 und Q21 im zweiten Programm entsprechen Sonde_minus und Sonde_plus. Die Einträge S2_unveraendert beschreiben den Löschtest ohne Änderung des S2-Auswertungsprogramms. Dieser Kontrollversuch braucht alle fünf Markierungen.
- Für jede der zwei konstruktiven Regeln werden 470 und 506 vorgängerabgeschlossene Teilmengen einschliesslich der leeren und der vollständigen Menge geprüft. Die beiden Regeln werden zusätzlich je 32-mal pro Ordnung umbenannt. Zufallsstartwerte 3125 und 3126 dienen allein den Umbenennungen. Der Minimalitätsbeweis verwendet keinen Zufall.
- Die enthaltene HTML-Datei arbeitet offline. Ihre Schalter lesen die Ergebnistabelle. Die PDF-Fassung umfasst den Beweis und die Kontrollen in fünf Seiten.

## Geltungsgrenze

Beide Ordnungen enthalten dieselbe Gerätegeometrie. Die 976 Teilmengen sind keine unabhängigen Messungen. Die Prüfung bestätigt eine lokale Informationsgrenze auf dem archivierten Material. Die Rollen an 1 und 3 bleiben als Platzierung vorgegeben, die Kopplungsstärken bleiben physikalisch ungeklärt. Weder eine neue Dynamik noch eine Freigabe von P3 folgt daraus. Das Projekt umfasst keine Änderung am Modell oder neue physikalische Freiheitsgrade.

[Quelle und Version](Quellen.json) · [Lizenz](LICENSE) · [Herkunft](NOTICE) · [Integritätsverzeichnis](SHA256SUMS)
