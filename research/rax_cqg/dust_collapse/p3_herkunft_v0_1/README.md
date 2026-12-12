# X6 · CST-DUST · Etappe 2.10

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_herkunft_v0_1/X6_Herkunft.html) · [Mathematischer Nachweis](Nachweis.md) · [Festlegung](Plan.md) · [Prüfprotokoll](Volltest.txt) · [Anschluss](Anschluss.md)

Der erweiterte Leser entscheidet bei G = 2³⁷ unter den Modellannahmen 927 von 928 gerundeten Anfragen richtig. Alle 32 historischen Gegenpaaranzeigen dieser Rate bleiben offen. Gemeinsame Eichung und Zugehörigkeit zur Modellklasse sind ungesichert. P3 bleibt HOLD.

## Veröffentlichung und Daten

[Studienübersicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_herkunft_v0_1/) · [Vollständiges Prüfpaket als ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_herkunft_v0_1/X6_Herkunft_Pruefpaket.zip) · [SHA-256 der Quelldateien](SHA256SUMS)

[Ergebnisse](Ergebnis.json) · [Bilanz](Bilanz.csv) · [3’840 Anfragen](Anfragen.csv) · [Gegenprobe](Gegenprobe.json) · [Gegenpaar](Gegenpaar.json)

[Übertragungswege](Wege.json) · [Herkunft](Herkunft.json) · [Abstände](Trennung.csv) · [Erkundung der Gewichte](Erkundung.csv)

[Zusätzliche Zeitbereiche](Zusatz.json) · [Nachschärfung](Schaerfung.csv) · [Empfangsmengen](Mengen.json) · [Lesertest](Lesertest.json) · [Toleranz](Toleranz.json) · [Grenzen](Grenzen.json)

GitHub Pages fügt vier Teile zu einer ZIP-Datei zusammen und prüft vor der Auslieferung den SHA-256-Wert `6ec4043cd2c4b242ec74a63caffc6f4767ecc254cc1915956fb4d879b0f9fc53`. Der Download enthält die Prüfprogramme und das vollständige Vorarchiv aus Etappe 2.9. Die Anleitung unten bezieht sich auf den entpackten Ordner. Der interaktive Bericht ist bytegenau die geprüfte Fassung.

Bei einem lokalen Checkout lassen sich die Teile auch im Verzeichnis dieser Studie verbinden.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Herkunft_Pruefpaket.zip.001 X6_Herkunft_Pruefpaket.zip.002 X6_Herkunft_Pruefpaket.zip.003 X6_Herkunft_Pruefpaket.zip.004 > X6_Herkunft_Pruefpaket.zip
sha256sum X6_Herkunft_Pruefpaket.zip
~~~

## Nachrechnen

Das ZIP vollständig entpacken. Im Verzeichnis X6_Herkunft unter Linux mit Python 3.12.16 und der Standardbibliothek ausführen. Die Prüfung benötigt weder Netz noch GPU.

~~~sh
python3 -B verify.py --check
python3 -B verify.py
python3 -B verify.py --full
~~~

Die erste Variante prüft die Dateiliste und die SHA-256-Werte. Die zweite erzeugt alle Ergebnisdaten aus dem geprüften Vorarchiv erneut und vergleicht sie byteweise. Die dritte wiederholt zusätzlich die Prüfungen der Vorgängerkette. Die beiden Textdateien mit Prüfsummen dienen dem Inhaltsvergleich. Die interne Festlegung ist nicht extern zeitgestempelt.

## Einzelne Auslese

~~~sh
echo '[37,715096179272,664843535022]' | python3 -I -B auslesen.py
~~~

Eine Zeile enthält Exponent p, ganzzahlige Anzeige bei 21 und ganzzahlige Anzeige bei 19. Zulässig sind p = 27, 33, 34, 37. Das Beispiel ist mit beiden Urteilen vereinbar. Ein Plus bedeutet innen, ein Minus aussen. Die bedingte Ausgabe setzt die Abdeckung durch den gesamten geprüften Katalog und die gemeinsame Eichung voraus. Die operative Ausgabe bleibt offen.

## Dateien und Einheiten

- Start.sha256 bindet Plan.md und das originale [Prüfpaket 2.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7b37118bfbd1762ab8b4169906a9056cbf17e369/research/rax_cqg/dust_collapse/p3_entscheidung_v0_1). basis210.py öffnet die geprüften Quellen in einem temporären Ordner. Das Vorarchiv enthält die früheren Prüfprogramme und Belege.
- herkunft210.py prüft die festen Daten, unmittelbaren positiven Wege und Koordinatenbereiche. Wege.json und Herkunft.json enthalten die Einzelbefunde. Trennung.csv dokumentiert den vorab festgelegten Vergleich. Erkundung.csv prüft nachträglich ausschliesslich die Gewichte bei 19 und 21.
- enger210.py und mengen210.py erzeugen Schaerfung.csv, Zusatz.json und Mengen.json. Die Zusatzzeilen haben die Folge W, untere und obere Zeit bei 21, untere und obere Zeit bei 19. Die Zeitgrenzen sind ganze Zähler mit Nenner 10⁴⁸. Die Stufen 0 bis 3 in Mengen.json stehen für 2.9, danach zusätzlich die historischen Paare, die weiteren Zustände aus 2.8 und die Hauptzeilen aus 2.5. Innerer und äusserer Einschluss stimmen überein.
- toleranz210.py liefert Gegenpaar.json, Toleranz.json und Grenzen.json. rate ist die absolute Abweichung in Takten pro Modellzeiteinheit. marks bezeichnet die beiden Marken mit je zwei Takten Fehler. ambiguous ist aufsteigend nach ε = 1/2, 1, 3/2, 2 sortiert. In Grenzen.json ist e2 = 2ε. left, right und width sind Einschliessungen für den Steller m und seine Bereichsbreite. Brüche sind als Zeichenketten gespeichert.
- gegen210.py prüft die endlichen Zusatzmengen über den Schnitt aller Ratenintervalle und explizite Ganzzahlmengen. Gegenprobe.json hält die Kontrollen pro Rate fest. leser210.py erweitert den Leser aus dem Vorarchiv. test210.py prüft die isolierte Schnittstelle. Anfragen.csv und Lesertest.json enthalten die regulären Eingaben und je Rate 32 historische Negativkontrollen. Die Gruppen alt, mitte und neu stammen aus 2.9. frisch bezeichnet die 256 zusätzlichen Anfragen pro Rate.
- bilanz210.py erstellt Bilanz.csv und Ergebnis.json. Gezählt werden Eingaben, keine empirischen Wahrscheinlichkeiten. Die Tests nutzen gemeinsame Archivdaten. Eine unabhängige physikalische Replikation steht aus.

© 2026 Thomas Gfeller · X6 Spectral Astrolabium. Siehe LICENSE und NOTICE.
