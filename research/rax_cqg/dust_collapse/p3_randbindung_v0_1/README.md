# X6 Spectral Astrolabium · CST-DUST · Etappe 2.7

[Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randbindung_v0_1/X6_Randbindung.html) · [Mathematischer Nachweis](Nachweis.md) · [Plan](Plan.md) · [Gegenprobe](Zusatzplan.md) · [Volltest](Volltest.txt) · [Nächster Versuch](Anschluss.md)

Bei der zusätzlichen Modellkopplung κ = 2²¹ sind 538 zulässige Endlösungen mit eingehaltenen Randgrenzen nachgewiesen. Für 70 weitere Ziele ist nur ein Anfangsstück der Fortsetzung gesichert. Drei Paare haben trotz entgegengesetzter Fensterurteile genau dieselbe gerundete Anzeige bei 21. Wenn beide Wege eine gemeinsame falsche Einstellung melden können, reicht der betrachtete Empfang für ein sicheres Urteil nicht aus. P3 bleibt auf HOLD.

[Studienübersicht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randbindung_v0_1/) · [Vollständiges Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_randbindung_v0_1/X6_Randbindung_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

[Hauptlauf](Pruefung.csv) · [Einstellungen](Einstellungen.json) · [Auswertung](Auswertung.json) · [Lösungswege](Zweige.csv) · [Vertauschte Meldungen](Vertauscht.csv) · [Zählerbereiche](Ueberlappung.csv)

[Zusatzstellungen](Achse.json) · [Gegenprobe](Gegenprobe.json) · [96 Paare](Achsenpaare.csv) · [Einzelwerte](Achsenpruefung.csv) · [Identische Eingaben bei 21](Zeuge.json)

Das unveränderte ZIP enthält die Programme, vollständigen Felddaten, Prüfketten, Lizenzen und das Vorarchiv. Seine SHA-256-Prüfsumme lautet `cdbef31fcc283f9f5bfa4238ed2d2c0bbd6072bb6caed9179d422f6b49c19e55`. Das GitHub-Verzeichnis enthält eine Auswahl der Nachweise und ein eigenes Prüfsummenverzeichnis. Die nachfolgende Anleitung und der Wegweiser beziehen sich auf das entpackte ZIP.

GitHub Pages setzt die beiden Teile beim Erstellen der Website zusammen und prüft die SHA-256-Summe vor der Auslieferung. Der Link zum vollständigen Prüfpaket lädt eine einzige ZIP-Datei. Im Repository liegen [Teil 1](X6_Randbindung_Pruefpaket.zip.001) und [Teil 2](X6_Randbindung_Pruefpaket.zip.002). Die Datei SHA256SUMS in diesem Ordner prüft die Einzelteile. Für eine lokale Kopie aus dem Repository lassen sie sich in dieser Reihenfolge verbinden.

```sh
cat X6_Randbindung_Pruefpaket.zip.001 X6_Randbindung_Pruefpaket.zip.002 > X6_Randbindung_Pruefpaket.zip
sha256sum X6_Randbindung_Pruefpaket.zip
```

## Reproduktion

Das ZIP in einen leeren Ordner entpacken. Im Ordner X6_Randbindung mit Python 3.12 ohne Optimierung ausführen. Die Befehle sind Alternativen.

- "python3 -B verify.py --check" prüft die Dateiliste und SHA-256.
- "python3 -B verify.py" wiederholt die Rechnungen dieser Etappe und kontrolliert das Ausgangsarchiv.
- "python3 -B verify.py --full" startet zusätzlich den vollständigen Test von Etappe 2.6 mit den Vorstudien. Die Wiederholungen können zusammen bis zu acht lokale Rechenprozesse verwenden.

Getestet unter Linux mit Python 3.12.16. Ausschliesslich Python-Standardbibliothek. Keine Datenabfrage und kein Netz erforderlich. Der Bericht kann separat und offline geöffnet werden. Auch ohne aktiviertes JavaScript sind Resultate, Gegenbeispiel und Nachweis lesbar.

## Wegweiser

- Start.sha256 bindet den Hauptplan, den getrennten Steller, seine 13 Einstellungen und das Originalarchiv. Lauf.sha256 bindet die Ergebnisse der ersten Auswertung. Zusatz.sha256 bindet diesen Lauf, den ergänzenden Plan und die sechs Achsenstellungen. Keine externe Zeitbeglaubigung.
- Felder.jsonl und Zusatzfelder.jsonl enthalten die Kontrollen und Lösungsvorschläge. Die Referenz einer Zeile ist ihr bei 0 beginnender Index innerhalb der jeweiligen Datei. Bei den Zusatzversuchen beginnt die Zeilennummer erneut bei 0. d = −1 kennzeichnet die Archivanker, d = 0 bis 12 den Hauptlauf und d = 13 bis 18 die Gegenprobe. p ist der Exponent in κ = 2ᵖ oder fix für den starren Vergleich.
- coords sind die Zähler der freien Koordinaten zum Nenner 10⁶⁸ in der Reihenfolge X des Vorarchivs, bei endlicher Kopplung gefolgt von y₃ und y₇. basis27.expand rekonstruiert den ganzen Zustand. Der Radius ist 10⁻⁴⁹ in freien und null in festen Koordinaten. Die Hashwerte der Einschlussdaten werden durch vollständige Wiederholung geprüft. lip_ceil und shift_ceil sind aufwärts gerundete Schranken in Einheiten 10⁻⁴⁰ und 10⁻⁶⁰. margin_floor enthält abwärts gerundete Reserven in Einheiten 10⁻³⁰. NEWTON kennzeichnet einen offenen Direktversuch.
- Pruefung.csv und Achsenpruefung.csv trennen den Randvertrag, Fristen, Referenzen W/E/V, lokale und spätere Urteile. Dezimalzahlen sind gerundete Anzeigen. Geprüft wird vor dem Runden. Vertauscht.csv enthält die zwölf Ersatzwörter jedes auswertbaren Hauptfalls. Ueberlappung.csv vergleicht verschiedene Einstellungen des Hauptversuchs. Endberichte.jsonl und Achsenberichte.jsonl enthalten die externen Vergleichsdaten.
- Auswertung.json und Gegenprobe.json fassen die Resultate zusammen. Achsenpaare.csv vergleicht jeweils zwei Vorzeichen. z und zfix sind mögliche gemeinsame Anzeigen. Bei gleicher gewöhnlicher Rundung hat diese in Kollisionen.jsonl Vorrang vor zfix, sonst zfix vor z. Die Einträge von Kollisionen.jsonl nennen Hintergrund, erste Einstellung des Paares, gesendete Einstellung, Empfangsdaten, Urteil und W beider Zustände. Zeuge.json prüft den Hintergrund N25_heavy_27 mit beiden Zuständen und beiden Nachrichten für jede Stufe.
- Zweige.csv enthält den erreichten Parameterwert, die Anzahl zertifizierter Teilstücke und einen SHA-256-Wert über die in zweig27.py regenerierten Nachweise. Das Verfahren schliesst keine weiteren Zweige aus.
- Volltest.txt protokolliert den vollständigen Test des Rechenkerns vor Ergänzung der Begleittexte und des Berichts. SHA256SUMS umfasst sämtliche gelieferten Dateien ausser sich selbst. Der Test der Prüfsummen belegt interne Konsistenz. Er ersetzt keine unabhängige Replikation.

## Herkunft

[Etappe 2.6 im Hauptzweig](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/5d7aedd5ba5ef3c7d1ca9bdc5b43e3592c5f3003/research/rax_cqg/dust_collapse/p3_zwei_wege_v0_1) ist mit SHA-256 00e83aba41a7c3ffc1b29a12a6b1602440833032e6c4034020ab1f35c84f9c93 unverändert enthalten. Die Lizenzen und Nachweise der älteren Archive bleiben erhalten. Etappe 2.7 ergänzt die freie Randvariation, die abgeleiteten Feldgleichungen, die Fortsetzung und die Messvergleiche.
