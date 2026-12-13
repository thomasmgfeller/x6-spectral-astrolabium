# Kapitel I · Relationale Kausalstrukturen · Fassung 1.1

X6 Spectral Astrolabium · NQK und CST-DUST · Thomas Gfeller · 13. Dezember 2026

[Lesefassung](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_1/) · [Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_1/X6_Kapitel_I_Pruefung_v1_1.html) · [Grafik als SVG](X6_Kausalordnung.svg) · [PNG](X6_Kausalordnung.png) · [Vollständiges Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_1/X6_Kapitel_I_Pruefpaket_v1_1.zip)

Die Lesefassung versammelt die geprüften Abschnitte mit der Warnung für § 2, dem überarbeiteten § 4, dem Gegenbeispiel mit sieben Ereignissen und dem Ausblick auf Kapitel II. Der Bericht enthält die Beweise, die Beurteilung der Textfassungen und die Datenanalyse. Die Herleitung der Ordnung aus einer Quantenstruktur und der Übergang zur effektiven Raumzeit bleiben offen.

Bei 66 von 96 Paaren wechselt das Fensterurteil für Ereignis 21 trotz gleicher markierter positiver Ordnung. In allen 96 Paaren unterscheiden sich die Gewichte an 19 und 21. In 32 gesonderten historischen Kontrollen stimmen dagegen die lokalen Zeiten und Gewichte bis einschliesslich 21 überein. Die rechtzeitige Verfügbarkeit zusätzlicher Informationen bleibt offen. Interne Nachrechnung bestanden, externe Replikation ausstehend. **P3 bleibt auf HOLD.**

[Ergebnis](Ergebnis.json) · [96 Paare](Paare_96.csv) · [32 Kontrollen](Kontrolle_32.csv) · [640 Endwertänderungen](Endwert.csv) · [Volltest 2.7](Volltest_27.txt)

![Forschungsmodell mit positivem Träger und diagnostischer Rückmeldung von CST-DUST](X6_Kausalordnung.png)

## Reproduktion

Das [vollständige Paket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_1/X6_Kapitel_I_Pruefpaket_v1_1.zip) enthält alle Eingaben einschliesslich des unveränderten Archivs der Etappe 2.7. SHA-256 der vollständigen ZIP-Datei

`ec6735471b8bb914ec4042a73826ea5e8094906b54d96b9ad78f36e8a3fe5786`

Alternativ lassen sich die vier Binärteile im GitHub-Verzeichnis zusammensetzen. Die mittleren beiden Teile verwenden die bereits publizierten Daten von Etappe 2.7 bytegleich. GitHub Pages fügt die Teile zusammen und prüft den obigen Wert.

```sh
sha256sum --check SHA256SUMS
cat X6_Kapitel_I_Pruefpaket_v1_1.zip.001 X6_Kapitel_I_Pruefpaket_v1_1.zip.002 X6_Kapitel_I_Pruefpaket_v1_1.zip.003 X6_Kapitel_I_Pruefpaket_v1_1.zip.004 > X6_Kapitel_I_Pruefpaket_v1_1.zip
echo 'ec6735471b8bb914ec4042a73826ea5e8094906b54d96b9ad78f36e8a3fe5786  X6_Kapitel_I_Pruefpaket_v1_1.zip' | sha256sum --check
unzip X6_Kapitel_I_Pruefpaket_v1_1.zip
cd X6_Kapitel_I_v1_1
python3 -B verify.py
```

Die Skripte sind für das entpackte Paket bestimmt. [SHA256SUMS](SHA256SUMS) im GitHub-Verzeichnis bezieht sich auf die veröffentlichten Einzeldateien und Archivteile. Die gleichnamige Datei im ZIP bezieht sich auf die Offline-Fassung. Die öffentliche HTML-Fassung nennt die Strukturprüfung vom 12. Dezember bibliografisch und verwendet eine Publikationsfusszeile. Die Abbildung, Programme, Eingangsdaten und Ergebnisse sind unverändert.

## Abbildung 1

Die übernommene Struktur der eingereichten Abbildung wurde als skalierbare technische Zeichnung neu gesetzt. Das gerichtete Modell setzt die Ordnung voraus. Das Vorzeichenkriterium w(x) > 0 bestimmt die Zugehörigkeit zum Träger. Die gestrichelten orangefarbenen Pfeile kennzeichnen offene Herleitungen, die grüne Strichpunktlinie zeigt den methodischen Rückschluss von den Testfällen auf die Modellannahmen.

X6_Kausalordnung.svg ist die bearbeitbare Vektorfassung im A4-Seitenverhältnis. X6_Kausalordnung.png ist das hochauflösende Abbild für die direkte Anzeige mit 2’240 × 3’168 Pixeln. Die HTML-Datei enthält die vollständige Vektorgrafik mit einer Vergrösserungsfunktion. Beide Darstellungen lassen sich auch ohne Netz lesen. Die Dateiversion 1.0 bleibt erhalten. Die Eingangsdaten und Ergebnisdateien der wissenschaftlichen Prüfung sind bytegleich mit 1.0.

verify_map.py kontrolliert die eingebettete Grafik und prüft die angegebenen Fallzahlen gegen die archivierten Ergebnistabellen. Der Original-Volltest von Etappe 2.7 wurde für 1.0 ausgeführt. Für die grafische Ergänzung 1.1 wurde der reguläre Prüflauf mit beiden Lesern wiederholt.

## Nachrechnung

Das Paket entpacken und in diesem Verzeichnis mit Python 3.12 ohne Optimierung starten. Python-Standardbibliothek, keine Netzabfrage. Die drei Aufrufe sind Alternativen.

- `python3 -B verify.py --check` kontrolliert die SHA-256-Liste.
- `python3 -B verify.py` rekonstruiert die Auswertung und vergleicht drei Ergebnisdateien bytegenau. Die beiden Leser prüfen dieselben Archive auf unterschiedlichen Wegen.
- `python3 -B verify.py --full` führt zusätzlich den Original-Volltest von Etappe 2.7 mit den dort aufgerufenen Vorstudien in einem temporären Verzeichnis aus. Der Volltest kann mehrere Minuten dauern und mehrere lokale CPU-Kerne beanspruchen.

Die Auswertung verwendet die publizierten Einschliessungen. Das Protokoll Volltest_27.txt dokumentiert den separat ausgeführten Original-Volltest auf dieser Maschine mit Python 3.12.16. Die zweite Lesung ist eine interne Gegenkontrolle. Eine externe Replikation steht für diesen Bericht aus. Die Hashliste prüft Dateiintegrität. Sie beglaubigt weder Verfasserschaft noch Zeitstempel.

## Inhalt

- X6_Kapitel_I_Pruefung_v1_1.html enthält Begutachtung, Ersatzsatz mit Beweisen, Warnung für § 2, Kapitel-II-Vorschlag und Literatur.
- auswertung.py lädt die Hintergrunddaten mit den geprüften Archivmodulen und setzt die Zusatzfelder aus den rationalen Koordinaten neu zusammen. Es kontrolliert W an beiden Rändern, Anzeigeüberschneidungen, die positive Ordnung, alle markierten Vierer, historische Lokalgleichheit und die Endwertvariation. Exakte Kontrollen betreffen das Siebenerbeispiel, drei Kausalmodelle und die de-Sitter-Reihe.
- querlesen.py liest die verschachtelten ZIP-Dateien direkt, ohne das Programmpaket von X6 zu importieren. Die freien Spalten sind für genau diese Archivversion festgelegt. Es kontrolliert auch alle 1’922 Endlösungen und die Trennabstände für w19 und w21. Die dort ausgegebenen Zeilenindizes beziehen sich auf die Verkettung von Felder.jsonl und Zusatzfelder.jsonl samt Ankern und offenen Zeilen.
- Ergebnis.json speichert exakte Brüche als Zeichenketten. Abstände sind sichere Untergrenzen aus Zentren und Radien. Die Komponente Endwert beruht auf den ursprünglichen, teils weiteren Boxen. Die engeren Zahlen der separaten Studie 2.11 werden nicht beansprucht.
- Paare_96.csv verwendet ab null gezählte i und j in Zusatzfelder.jsonl. Die Vorzeichen + und − (in der CSV als ASCII-Minus) bezeichnen innerhalb bzw. ausserhalb des Fensters. Die drei Spalten affine, fixed und same_rounded beziehen sich auf alle Paare. Für die Zahlen 43, 22 und 3 ist zusätzlich opposite = 1 erforderlich. Die Spalten gap_w enthalten |cᵢ−cⱼ|−rᵢ−rⱼ mit rationalen Zentren und Radien.
- Kontrolle_32.csv listet die historischen Gegenpaare aus 2.5 mit festgehaltenen Ankerwerten in der abgeschlossenen Vergangenheit von 21. Die genannten Gewichtsunterschiede liegen ausserhalb davon. Die historischen Kontrollen gehören nicht zu den 96 Achsenpaaren.
- Endwert.csv ist die unveränderte Tabelle der 640 Änderungen aus 2.11. Der Vergleich nutzt ihre Zuordnung und die Originalfelder aus dem Vorarchiv. Eine Neuberechnung aller stetigen Zweige von 2.11 ist nicht Gegenstand des Pakets.
- X6_Randbindung_Pruefpaket.zip ist das unveränderte X6-Archiv von Thomas Gfeller mit älteren Archiven und deren Lizenznachweisen. LICENSE und NOTICE stammen aus diesem Original. Die neuen Prüfdateien sind Ergänzungen dieser Fassung.

## Unveränderte öffentliche Eingaben

[Etappe 2.7 samt Vorgängern](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/9a4d892403ee1a9ade87b88f5b936883b19cb193/research/rax_cqg/dust_collapse/p3_randbindung_v0_1)

SHA-256 des zusammengefügten Originalarchivs ist `cdbef31fcc283f9f5bfa4238ed2d2c0bbd6072bb6caed9179d422f6b49c19e55`.

[Etappe 2.11, Endwert.csv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d4b6fc033947a8bac8ff74c958160c841d746ede/research/rax_cqg/dust_collapse/p3_gewichte_v0_1/Endwert.csv)

SHA-256 der CSV ist `5989dd9338b3920b09bc617294b402bbae66983ea8b3882094246b02d6e637e3`.

## Reichweite

Die endlichen Vergleiche werden nach Kenntnis der Daten durchgeführt. Die Trennung in einer Tabelle belegt weder die operative Verfügbarkeit eines Gewichts noch eine Vorhersage für neue Historien. Für die quantitativen Vergleiche wird w aus dem vorgeschlagenen Kapitel testweise mit den stationären X6-Gewichten identifiziert. Ihre Eignung als normierter Volumenbeitrag ist offen. P3 bleibt auf HOLD.
