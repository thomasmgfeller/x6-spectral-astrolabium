# X6 Spectral Astrolabium · CST-DUST · Etappe 2.6

[Interaktiver Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zwei_wege_v0_1/X6_Zwei_Wege.html) · [Nachweis](Nachweis.md) · [Prüfplan](Plan.md) · [Nachanalyse](Zusatzplan.md) · [Volltest](Volltest.txt) · [Anschluss](Anschluss.md)

Zwei intern getrennte Wege schützen unter den Annahmen der Studie den Vergleich mit einer vor Ereignis 2 feststehenden Vorgabe. Bei einem Widerspruch ist keine sichere Korrektur möglich. Die 32 neuen Gegenpaare liefern 64 gerichtete Fälle, in denen ein gemeinsamer Fehler vor der Verzweigung den ungestörten Gegenfall reproduziert. P3 bleibt auf HOLD.

[Studienübersicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zwei_wege_v0_1/) · [Reproduktionspaket](X6_Zwei_Wege_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

[Messreihen](Auswertung.csv) · [Historien](Historien.csv) · [Ergebnisse](Ergebnis.json) · [Paarvergleich](Paarvergleich.csv) · [Kontrollen](Kontrollen.csv)

[Wege und Knotenschnitte](Graphen.json) · [Fristen](Fristen.csv) · [Störfälle](Stationen.csv) · [Späte Wahl](Spaetwahl.csv)

[Ergänzende Auswertung](Nachanalyse.json) · [Bitvergleich](Bitvergleich.csv) · [Mischfälle](Mischfaelle.csv) · [Geänderte Urteile](Wechsel.csv)

Der frühe Vergleich ergab bei 1 894 abhängigen Hauptmessungen 1 606 richtige und 288 offene Urteile. Die Regel setzt zwei passive Speicher und eine vor Ereignis 2 bekannte Vorgabe voraus. Die Fehlerschranke für Uhr 7 beträgt 2⁻¹³. Die 32 Gegenpaare mit gleichen lokalen Feldern werden separat ausgewertet.

Das unveränderte ZIP enthält alle Programme, Rohmeldungen, Prüfketten, Lizenzen und das Vorarchiv. Seine SHA-256-Prüfsumme lautet `00e83aba41a7c3ffc1b29a12a6b1602440833032e6c4034020ab1f35c84f9c93`. Das Verzeichnis auf GitHub enthält eine Auswahl der Daten und ein eigenes Prüfsummenverzeichnis.

## Reproduktion

Das ZIP in einen leeren Ordner entpacken und im Ordner X6_Zwei_Wege mit Python 3.12 ohne Optimierung ausführen. Die beiden Aufrufe sind Alternativen.

```sh
python3 -B verify.py
python3 -B verify.py --full
```

Nur Python-Standardbibliothek, kein Netzwerk. Der Volltest verwendet in den Vorstudien bis zu vier lokale Rechenprozesse. Getestet mit Linux und Python 3.12.16. Beide Aufrufe prüfen das Archiv der Vorstudie, die vollständige Dateiliste, die Versuchsrechnungen und die bytegenaue Neuerzeugung der Daten von 2.6. Der zweite Aufruf wiederholt zusätzlich den vollständigen Test von 2.5 mit den Vorgängerstudien. Die gemessenen Tabellen des vorliegenden Versuchs beruhen auf den zertifizierten Modellzuständen. Die Nachrechnung ist keine externe Replikation.

## Dateien und Leseregeln

- Start.sha256 bindet den Plan und das Vorarchiv. Lauf.sha256 bindet die Eingabe- und Lesestufe. Zusatz.sha256 bindet die Hauptauswertung und den Zusatzplan. SHA256SUMS gilt für alle übrigen Dateien im entpackten Ordner. Die Prüfsummen belegen Integrität, keine externe Zeitbeglaubigung.
- grundlage.py lädt das Originalarchiv. Graphen.json enthält Hasse-Kanten, Wege und kleinste Schnitte. Vorgaben.json umfasst 2 080 ursprüngliche Aufträge und 64 neue Varianten. Historien.csv bindet 1 894 auswertbare Zeilen und die 64 neuen Varianten an Eingabe, Feldbox und Empfang. Die 186 offenen Aufträge stehen in Offen.csv des Vorarchivs.
- transport.py erzeugt Wege.jsonl. Je Zeile stehen Kennung, Kantenlisten P und Q und Endzustände. Jede Kante enthält Start, Ziel, beide Breiten in 1/64 Einheiten, untere Zeitlücke, untere Reserve und obere Haltezeit. Die letzten drei Werte sind in Milliardsteln einer Modellzeiteinheit nach aussen gerundet. Fristen.csv enthält die Extrema.
- Empfang.jsonl enthält zwei Pakete [z0,z1,A64,D64] und z21. Der isolierte Prozess leser.py bekommt ausschliesslich diese Zeilen. Antworten.jsonl zeigt das Urteil unter dem Einzelfehlervertrag, den Vergleichsstatus, das Urteil bei vertrauenswürdiger Eichung ohne präzise Sollwerte und die vorsorgliche Enthaltung bei ungesichertem Ursprung. Die Modi sind alternative Verträge. Zuordnung.json liefert die Reihenfolge nur für die Auswertung.
- vergleich.py vergleicht die Meldungen nachträglich. In Auswertung.csv steht W für das Zeitfenster an 21, before19 für die Bedingung an 19, E für die frühe Konjunktion und V für das vollständige Urteil. Die Spalten two, coarse, untrusted, robust und external entsprechen gesichertem Sollwort, grobem Bereich, unsicherer Quelle, Rechnung mit allen zugelassenen Zählerfehlern und spätem Vollvergleich. Plus bedeutet erfüllt, Minus verletzt und Fragezeichen offen. margin ist die konservative Entscheidungsreserve. Endberichte.jsonl enthält die beiden unabhängig skalierten Modellberichte und das externe Urteil.
- Paarvergleich.csv und Kontrollen.csv trennen same_input (288 alte Paare, Teil der Hauptmessungen) und same_local (32 getrennte Gegenpaare). other sind die übrigen 1 318 Hauptzeilen. late_safe und both_if_no_word geben dieselbe grobe Regel für zwei Szenarien wieder. Stationen.csv erfasst die 25 Störklassen. Ergebnis.json zählt die Hauptbefunde.
- zusatz.py prüft Schwellen mit ganzzahligen Kreuzprodukten, die Ein-Bit-Variante und widersprüchliche Meldungen. Nachanalyse.json, Bitvergleich.csv, Mischfaelle.csv und Wechsel.csv enthalten die Ergebnisse. spaetwahl.py prüft die 64 späten Vertauschungen in Spaetwahl.csv und die Fristen an jedem inneren Ausgang.
- Volltest.txt stimmt bytegenau mit dem erneuten Volltest des vollständigen Pakets einschliesslich Begleittext und Bericht überein.

## Herkunft

Unveränderte [Etappe 2.5 im Hauptzweig](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/70dd457493dd98f0e75e59c7c4b13ee3663543f3/research/rax_cqg/dust_collapse/p3_zeitkanal_v0_1) mit ZIP SHA-256 `4a4d5f8b5d1fe78f7b8c6cc6f3da9316db6b47e21aa0e95cbf310699a75e8f18`. Die Originaldateien und ihre Lizenzen bleiben im eingebetteten Archiv erhalten. Die neue Studie ergänzt den Transport, die lokale Auslesung, den Vergleich und die Prüfungen. Die Dokumentation der Fehlerschranken und der Geltungsgrenzen gehört zum Befund.
