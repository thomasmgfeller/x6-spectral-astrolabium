# X6 Spectral Astrolabium · Etappe 2.8

[Bericht mit interaktiver Fallauswahl](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_vergleich_v0_1/X6_Vergleich.html) · [Nachweis](Nachweis.md) · [Plan](Plan.md) · [Nachanalyse](Zusatzplan.md) · [Protokoll](Volltest.txt) · [Anschluss](Anschluss.md)

Die Anzeige von 19 trennt bei gemeinsamer Eichung 21 der 43 bisher mehrdeutigen Gegenpaare. Mit beiden Zusätzen bleiben 22. Ein eindeutiger Treffer im bisherigen Katalog führt bei einer neuen Einstellung zu einem falschen Urteil. Die Nachanalyse trennt die Aussage für einen endlichen Katalog von der Aussage für einen stetig veränderlichen Steller. Die 70 offenen Fortsetzungen bei κ = 2²¹ werden über ihre maximalen Parameterwerte klassifiziert. P3 bleibt HOLD.

## Dateien der Studie

[Studienübersicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_vergleich_v0_1/) · [Vollständiges Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_vergleich_v0_1/X6_Vergleich_Pruefpaket.zip) · [SHA-256 der Quelldateien](SHA256SUMS)

[Ergebnisse](Ergebnis.json) · [Paarvergleich](Paare.csv) · [Einzelentscheidungen](Lesertest.csv) · [Polygonprüfung](Polygon.json) · [Stellungen](Raster.json)

[Ordnungen](Ordnung.json) · [Eichung](Eichung.csv) · [Gewichte](Schichten.csv) · [Umkehrpunkte](Faltpunkte.csv) · [Gegenrechnung](Gegenrechnung.csv)

[Auflösungen](Aufloesung.csv) · [Stetige Familie](Kontinuierlich.json)

Die Website liefert das Prüfpaket als eine ZIP-Datei mit SHA-256 `ad24ff51c00b0fbf8611ad83edeae28fbf37b6323eeea06b8b8260891908f367`. Darin sind die Programme, die vollständigen Daten, die Nachweise und das Originalarchiv der Etappe 2.7 enthalten. Hier im Repository liegen ausgewählte Nachweise und die beiden Teile der ZIP-Datei. Die Prüfsummenliste SHA256SUMS erfasst die Dateien in diesem Ordner einschliesslich der Einzelteile.

GitHub Pages fügt [Teil 1](X6_Vergleich_Pruefpaket.zip.001) und [Teil 2](X6_Vergleich_Pruefpaket.zip.002) beim Erstellen der Website zusammen und prüft die vollständige Datei vor der Auslieferung. Die beiden Teile lassen sich auch lokal verbinden.

~~~sh
cat X6_Vergleich_Pruefpaket.zip.001 X6_Vergleich_Pruefpaket.zip.002 > X6_Vergleich_Pruefpaket.zip
sha256sum X6_Vergleich_Pruefpaket.zip
~~~

Die folgende Anleitung und die Dateibeschreibungen beziehen sich auf das entpackte Prüfpaket.

## Ausführen

Das ZIP in ein leeres Verzeichnis entpacken und im Ordner X6_Vergleich eine der drei Varianten mit Python 3.12 ohne Optimierung starten.

~~~sh
python3 -B verify.py --check
python3 -B verify.py
python3 -B verify.py --full
~~~

Die erste Variante prüft Dateiliste, SHA-256 und beide Festlegungen. Die zweite wiederholt alle Berechnungen von 2.8 einschliesslich der Nachanalyse und prüft das Originalarchiv. Die dritte startet zusätzlich den Volltest von 2.7 mit dessen Vorgängerprüfungen. Die Prüfungen verwenden lokal mehrere Prozesse. Getestet unter Linux und Python 3.12.16 mit Standardbibliothek. Kein Netz erforderlich. Der HTML-Bericht kann auch ohne JavaScript gelesen werden. Die Bedienelemente setzen JavaScript voraus.

## Datensätze

- Start.sha256 umfasst Plan, Steller, Raster und Vorarchiv. Zusatz.sha256 verknüpft Hauptresultate mit der späteren Auflösungsfrage. Die Prüfsummen dokumentieren den Inhalt ohne unabhängige Zeitbeglaubigung.
- Zwischenfelder.jsonl enthält 192 Endlösungen. Die freien Koordinaten haben Nenner 10⁶⁸ und Radius 10⁻⁴⁹. Die Reihenfolge ist diejenige des Vorarchivs, gefolgt von y₃ und y₇. Die Verbindungsnachweise im Feld branch werden wiederholt. Raster.json definiert die Steller mit Index d = 19 bis 24 in Dateireihenfolge. d = 0 bis 12 und d = 13 bis 18 stammen aus den beiden Rastern von 2.7. Die historischen Kontrollen haben in Anzeigen.jsonl eigene Indizes −2 und −1.
- Anzeigen.jsonl enthält die Ereignisse in der Reihenfolge 21, 19, 22. times sind gerundete ganzzahlige Zähler für H = 10²⁴ mit nachgewiesenem Fehler unter einer Einheit. display sind die gewöhnlich gerundeten Zähler bei G = 2²⁷. Grosse Zahlen für die Prüfung als Ganzzahlen einlesen. In Paare.csv bezeichnet d den ersten Eintrag, d+1 den zweiten. Eine 1 in einer Empfangsspalte zeigt eine nichtleere Schnittmenge. Erst opposite = 1 macht diese Überlappung zu einem Entscheidungshindernis.
- Zeugen.jsonl nennt je Vergleich mögliche gemeinsame Anzeigen oder null bei getrennter Empfangsmenge. Kollisionen.jsonl enthält je Katalog und Modus die kollidierenden Paare mit einem konkreten Zeugen. Polygon.json kontrolliert diese Daten und enthält für den Fehlentscheid ein zulässiges Paar aus Nullpunkt und Abweichung der Rate von G.
- Ergebnis.json und Lesertest.csv trennen Einzelpaare, Katalogvergleiche und konkrete Anfragen. old bezeichnet die alte Gegenprobe, new die Zwischenstellungen, mixed ihre Vereinigung und full die Vereinigung mit den Hauptlösungen. historical umfasst die älteren Kontrollen und pooled zusätzlich zu full alle Kontrollen. Die historische Gruppe in der Paarliste heisst historic. Die Testkennung old_new steht für den alten Katalog mit neuen Anfragen.
- Ordnung.json, Eichung.csv und Schichten.csv führen die beiden positiven Ordnungen, die vollständige Tabelle der Zeitquotienten und die Gewichtsgrenzen. Die Spaltenbezeichnungen mit floor und ceil geben die Richtung der Rundung an. Der Defekt folgt aus den Längen nach Abschnitt 2 des Nachweises.
- Kurven.jsonl enthält pro offenem Hauptziel das Vektorpolynom und die Radien mit Nenner 10⁴⁸. Die Reihenfolge ist X des Vorarchivs, dann 3, 7, s und die Konstante 1. Die freie Komponente y₁₉ ist linear. Die Matrix wird erneut erzeugt und ihr Hash geprüft. Faltpunkte.csv enthält nach aussen gerundete Intervalle in Einheiten von 10⁻⁹. Gegenrechnung.csv enthält die zweite Schrankenrechnung.
- Aufloesung.csv, Restpaare.jsonl und Kontinuierlich.json gehören zur Nachanalyse. Pro nichtleerer Kombination aus Rate und Empfangsart ist ein Beispiel in Restpaare.jsonl gespeichert. Im stetigen Test tritt an die Stelle von s die unabhängige Variable ξ = m/4. Die Höhenschranken der Zweige und die Stellerschwelle bezeichnen verschiedene Probleme.
- Volltest.txt protokolliert die vollständige Wiederholung des Rechenkerns einschliesslich der Vorstudien. Bericht, Protokoll und Begleittexte wurden danach ergänzt. SHA256SUMS umfasst sämtliche gelieferten Dateien ausser sich selbst. Die Prüfsummen sichern die interne Konsistenz, eine unabhängige Wiederholung durch Dritte steht aus.

## Herkunft

[Etappe 2.7 auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/9a4d892403ee1a9ade87b88f5b936883b19cb193/research/rax_cqg/dust_collapse/p3_randbindung_v0_1) wird als unverändertes Originalarchiv mit SHA-256 cdbef31fcc283f9f5bfa4238ed2d2c0bbd6072bb6caed9179d422f6b49c19e55 mitgeliefert. Lizenzen und Herkunftshinweise der Vorstudien bleiben erhalten. Die Ordnungskontrolle verwendet die Korrektur der vorausgegangenen Prüfung der relationalen Kausalstrukturen. Das Archiv lässt sich unabhängig von deren separatem Bericht ausführen.
