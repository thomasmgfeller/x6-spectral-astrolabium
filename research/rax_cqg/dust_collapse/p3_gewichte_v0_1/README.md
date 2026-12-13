# X6 · Etappe 2.11 · Messbarkeit der Gewichte bei 19 und 21

[Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gewichte_v0_1/X6_Gewichte.html) · [Notebook](X6_Gewichte.ipynb) · [Vorgaben](Plan.md) · [Nachweis](Nachweis.md) · [Lokales Protokoll](Notebook_lokal.txt) · [Colab-Protokoll](Vergleich211.json)

**Referenzlauf und Colab-Gegenprobe auf der CPU.** 2’272 Archivzeilen und 32 stetige Zweige lassen sich beim angesetzten Fehler von 3,5·10⁻¹³ pro Messwert mathematisch trennen. Der isolierte Austausch des späteren Endwerts verändert jedoch beide stationären Gewichte in 640 von 640 Vergleichen. Eine Frühablesung aus den untersuchten gemeinsamen Anfangsdaten ist damit nicht begründet. P3 bleibt HOLD. Beide Ausführungen haben dieselben acht Ergebnisdateien geliefert. Das vollständige Archiv, vier Programmdateien, die interne Festlegung und ihre Prüfliste stimmen ebenfalls überein.

## Tatsächlich gemessene Laufzeiten

| Umgebung | Python | Reproduktion 2.10 | Gesamte Rechenfolge |
|---|---|---:|---:|
| Lokale CPU | 3.12.16 | 43,8 s | 63,17 s |
| Colab, kostenlose CPU | 3.13.18 | 100,9 s | 153,84 s |

Je eine Messung ohne Hochladen des Notebooks, Zuteilung der Laufzeit und Download des Vorarchivs. Die Gesamtdauer enthält die Reproduktion von 2.10. Der beobachtete Faktor von 2,44 bezieht sich ausschliesslich auf dieses Laufpaar. Die Reproduktion unter zwei Python-Versionen ist gelungen. Die lokale CPU bleibt für diese Aufgabe die erste Wahl.

Der direkte Download des JSON-Protokolls über die Browseroberfläche war nicht verfügbar. Vergleich211.json wurde aus dem sichtbaren Ergebnis der letzten Notebook-Zelle übertragen. Sämtliche 14 darin enthaltenen SHA-256-Werte und die Archivprüfsumme wurden erneut mit den lokalen Dateien und dem lokalen Protokoll verglichen. Das ist eine Konsistenzprüfung ohne externe Beglaubigung der Laufzeit. Die mitgelieferte Notebook-Datei ist die reproduzierbare Eingabe ohne persönliche Kontodaten. Die Ausführung in Colab speichert die Notebook-Datei gewöhnlich im Drive des verwendeten Kontos. Die Berechnung bindet das Laufwerk nicht ein.

## Veröffentlichung und Daten

[Studienübersicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gewichte_v0_1/) · [Vollständiges Prüfpaket als ZIP](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gewichte_v0_1/X6_Gewichte_Pruefpaket.zip) · [SHA-256 der Quelldateien](SHA256SUMS)

[Ergebnisse](Ergebnis.json) · [Klassen](Klassen.csv) · [Endwertvergleiche](Endwert.csv) · [Kontrolle](Kontrolle.json)

[Eingaben](Eingaben.json) · [Trennindizes](Schnitte.json) · [Absolute Fehler](abs.csv) · [Relative Fehler](rel.csv) · [Vorstudie im Volltest](Ruecklauf210.txt)

GitHub Pages fügt vier Teile zu einer ZIP-Datei zusammen und prüft vor der Auslieferung den SHA-256-Wert `b68e26e5c8f3ece9e541cfb23a9da14393dcdcae3d1f606088c22953e0bdacff`. Der Download enthält die Prüfprogramme und das vollständige Vorarchiv aus Etappe 2.10. Die Anleitung unten bezieht sich auf den entpackten Ordner. Der interaktive Bericht ist bytegenau die geprüfte Fassung.

Bei einem lokalen Checkout lassen sich die Teile auch im Verzeichnis dieser Studie verbinden.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Gewichte_Pruefpaket.zip.001 X6_Gewichte_Pruefpaket.zip.002 X6_Gewichte_Pruefpaket.zip.003 X6_Gewichte_Pruefpaket.zip.004 > X6_Gewichte_Pruefpaket.zip
sha256sum X6_Gewichte_Pruefpaket.zip
~~~

## Lokale Reproduktion

Im entpackten Ordner unter Linux mit Python 3.12 ohne zusätzliche Bibliotheken ausführen. Der Prüfer arbeitet offline. Die Paketkopie muss vollständig sein.

~~~sh
python3 -B verify.py --check
python3 -B verify.py
python3 -B verify.py --full
~~~

Die erste Variante prüft die Dateien. Die zweite wiederholt alle Schritte von 2.11, die dritte zusätzlich den Volltest ab 2.10. Das Archiv wird anhand seines SHA-256-Wertes vor dem Öffnen geprüft. Für den Notebook-Lauf sind dessen Quelltexte als einzelne Zellen enthalten. Sie verwenden ein temporäres Verzeichnis, laden das öffentliche ZIP von GitHub Pages und starten die Reproduktion von 2.10 vor der neuen Auswertung. Nur Standard-CPU ohne kostenpflichtiges Kontingent verwenden. Weder Google Drive noch eine Schreibberechtigung auf GitHub sind erforderlich. Das Notebook kann keine Abrechnung prüfen. Die letzte Zelle gibt das Vergleichsprotokoll auch als Text aus. Eigene Wiederholungen separat vom archivierten Protokoll aufbewahren.

## Dateiformate

- Start.sha256 bindet die interne Festlegung und das vollständige veröffentlichte Paket der Etappe 2.10. Ruecklauf210.txt enthält den lokalen Volltest der Vorstudie.
- daten211.py rekonstruiert Eingaben.json. rows enthält je Zeile Gruppe, Kennung, Gewichtsintervalle bei 19 und 21 und die untere Zeitdifferenz. branches enthält Polynome und Radien in der Reihenfolge von keys. Nenner jeweils 10⁴⁸. H bezeichnet die historischen Gegenpaare, B die zusätzlichen Lösungen aus 2.8, A die Hauptzeilen aus 2.5.
- grenze211.py schreibt Ergebnis.json und Klassen.csv. Endwert.csv dokumentiert die isolierten Änderungen und garantierten Abstände. Schnitte.json enthält pro Zeile und Zweig den additiven Trennindex i, wobei m = i/(16·10²⁵). Die Grenzen in abs.csv sind durch 2·10⁴⁸, diejenigen in rel.csv durch 10²⁴ zu teilen. Jede Zeile meldet einen Zweig und eine Stellung für die obere Schranke. T bedeutet sicher getrennt, G gemeinsame Anzeige möglich, O offen.
- kontrolle211.py berechnet über direkte Polynomauswertung und adaptive Halbierung die Vergleichsbilanzen und prüft die Endwertänderungen mit den ursprünglichen Radien. Kontrolle.json enthält auch eine zusätzliche Eingrenzung der ersten Verwechslung.
- Notebook_lokal.txt protokolliert die lokale Ausführung aller Codezellen. Die beiden Rechenwege teilen Quellen und Eingaben. Ein Lauf in einer weiteren Umgebung kann Implementierungs- und Laufzeitunterschiede zeigen. Die Frage der lokalen Messbarkeit bedarf einer eigenen physikalischen Begründung.

© 2026 Thomas Gfeller · X6 Spectral Astrolabium. Siehe LICENSE und NOTICE.
