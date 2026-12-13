# X6 Spectral Astrolabium · CST-DUST · Etappe 2.5

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeitkanal_v0_1/X6_Zeitkanal.html) · [Mathematischer Nachweis](Nachweis.md) · [Prüfplan](Plan.md) · [Nachanalyse](Zusatzplan.md) · [Nächster Versuch](Anschluss.md)

Am Ereignis 21 reichen Uhren und Gewichte der gesamten lokalen Vergangenheit in der geprüften Randfamilie nicht zur sicheren Fensterentscheidung. 32 neue Paare demonstrieren dies bei festem Endgewicht. Unter der Annahme eines passiven Speichers und einer getrennt abgelesenen Zeitvorgabe erhält der frühe Leser für 1 894 alte Messreihen 1 609 richtige und 285 offene Urteile. Gemeinsames Vertauschen von Vorgabe und Kontrollpulsen führt in allen 64 absichtlich gestörten Paarvarianten zum Fehler. P3 bleibt auf HOLD.

[Studienübersicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeitkanal_v0_1/) · [Reproduktionspaket](X6_Zeitkanal_Pruefpaket.zip) · [SHA-256](SHA256SUMS) · [Volltest](Volltest.txt)

[Auswertung](Auswertung.csv) · [Kontrollen](Kontrollen.csv) · [Ergebnisse](Ergebnis.json) · [Historien](Historien.csv) · [Offene Aufträge](Offen.csv)

[Gegenpaare](Paare.csv) · [Kontraktionsdaten](Paare.json) · [Gegenprobe](Gegenprobe.csv) · [Präparation](Praeparation.json) · [Dritter Puls](Dritter_Puls.csv) · [Zweige](Zweige.csv)

Das ZIP enthält die unveränderte Studie samt Prüfprogrammen, Rohmeldungen, Vorarchiv, Lizenz und Herkunftshinweisen. Seine SHA-256-Prüfsumme ist `4a4d5f8b5d1fe78f7b8c6cc6f3da9316db6b47e21aa0e95cbf310699a75e8f18`. Das Verzeichnis auf GitHub enthält eine Auswahl der Daten und ein eigenes Prüfsummenverzeichnis. Das hier verlinkte Protokoll umfasst die 40 Einträge des endgültigen Archivmanifests einschliesslich des ursprünglichen Laufprotokolls.

## Reproduktion

Das Archiv in einen leeren Ordner entpacken. Im Ordner X6_Zeitkanal mit Python 3.12 ohne Optimierung ausführen. Nur Standardbibliothek, vier lokale Prozesse, kein Netzwerk. Getestete Umgebung Linux mit Python 3.12.16.

```sh
python3 -B verify.py
python3 -B verify.py --full
```

Beide Varianten prüfen SHA-256, die Dateiliste, das unveränderte Vorarchiv, die Übertragungen und Leser einschliesslich der Kontrollfälle. Sie berechnen die 32 gemeinsamen Anker und 64 neuen Varianten erneut, prüfen sie auf zwei Rechenwegen und vergleichen die erzeugten Dateien bytegenau. Die zweite Variante führt zusätzlich die Vollprüfung der Vorgängerstudie im temporären Verzeichnis aus. Die Prüfkette dokumentiert interne Festlegungen und Dateiintegrität. Sie enthält keinen externen Zeitstempel. Die archivierten Messungen und Urteile waren bei Planung bekannt.

## Herkunft

Grundlage ist [Etappe 2.4.5 auf dem Hauptzweig, Commit 0704ff6537](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/0704ff6537f202c65057bfff3b0b85ea008c5448/research/rax_cqg/dust_collapse/p3_enduhren_v0_1). Das unveränderte Archiv X6_Enduhren_Pruefpaket.zip hat SHA-256 `120e6b4ef08b31533d31b42e11318738e5797b529dfa29fdc72a0fb5b74c4e29`. Darin stehen die vollständigen Felder, die vorherigen Rechnungen und die ursprünglichen Lizenzen. LICENSE und NOTICE bleiben erhalten. Die neuen Programme verwenden die archivierten Modellgleichungen und Bausteine. Keines der beiden neuen Übertragungsgeräte ist experimentell nachgewiesen.

## Wegweiser durch die Daten

- Historien.csv enthält alle 2 080 geplanten Hauptzeilen und 396 zusätzliche Schnitte. Der Eingabehash bindet Ordnung, Koeffizienten und gehaltene Randdaten. Der Boxhash bindet zusätzlich die Feldwerte und Radien. Eine Kennung bezeichnet eine Messung. NA steht für fehlende physische Daten. Offen.csv trennt die 186 Aufträge ohne verwendbare Feldbox. Sie wurden in der alten Bogenanalyse lokal erklärt.
- Ursprung.jsonl führt die Rohablesung je Ursprungsereignis zusammen. Die Zähler 19 und 21 entstehen erst an ihrem jeweiligen Ort. Das unter emitted in Transport.jsonl protokollierte Paket an 2 enthält ausschliesslich Zähler 0,1,2. Transport.jsonl enthält ausserdem je Kante Abgang, Fertigstellung, lokale Frist, Radien, Breiten in 1/64 Einheiten und abschliessende Bilanz. P sperrt bei 2. S überträgt über 15. Leere Zustellungen sind im Leser nicht nach Ursache unterscheidbar.
- Eingang21.jsonl und Frueh.jsonl bilden isolierte Eingabe und Ausgabe. Spaetberichte.jsonl und Extern.jsonl enthalten den externen Vergleich aus 2.4.5. Schluessel.json ordnet die Zeilen zu. Die spätere Zusammenführung geschieht ausserhalb des Kausalsets.
- Auswertung.csv enthält die drei zeitlichen Vergleiche und ihre Konjunktion. In der Referenz und im externen Bericht folgen die Bedingungen für unvergleichbare Ereignisse, Nachläufer und das Gesamturteil. Plus bedeutet erfüllt, Minus verletzt und Fragezeichen offen. Die Gruppen main, arc32768 und arc4096 bleiben getrennt. Kontrollen.csv enthält 1 056 absichtliche Störungen. Ergebnis.json enthält Zählungen und genaue Schranken.
- Paare.json umfasst Anker, Spalten- und Zeilenlisten, Zentren, Radien und Kontraktionsschranken. Die vier Werte unter bounds bzw. anchor_bounds sind Inversennorm, linearer Fehler, Verschiebung und Lipschitzschranke. Die Reihenfolge der Variablen ist zuerst y0 bis yT, dann w0 bis wT. Paare.csv zeigt die Fensterreserven. Gegenprobe.csv liefert für jeden Anker und jede Seite die Obergrenze der normierten Selbstabbildung aus dem zweiten Rechenweg. Jede muss strikt unter eins bleiben.
- Praeparation.json, Dritter_Puls.csv und Zweige.csv gehören zur Nachanalyse. Die Spalten width64 geben die fortgeschriebenen Pulsbreiten in 1/64 Einheiten an. Die Kennungen der 288 Paare führen zu den archivierten Messungen mit derselben Randeingabe. Diese Paare sind von den 32 neu konstruierten Paaren zu unterscheiden.
- eingabe.py lädt das Original. kanal.py und leser21.py simulieren die Übertragung und Entscheidung. paartest25.py und gegenprobe25.py erzeugen und prüfen die endlichen Gegenpaare. auswertung25.py und praep.py werten Hauptversuch und Nachanalyse aus. Die Hilfsprogramme lassen sich über verify.py gemeinsam prüfen.

Die Zeitprüfung allein liefert keine P3-Radien. Die Labels heavy und light sind archivierte Modellbezeichnungen. Eine unabhängig gemessene gravitative Masse folgt daraus nicht.
