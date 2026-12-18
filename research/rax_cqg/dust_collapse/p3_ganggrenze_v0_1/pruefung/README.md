# X6 · Ganggrenze und unterscheidbare Feldzeiten

**CST-DUST · Modellstudie vom 18. Dezember 2026 · P3 offen**

Der Regler hält die Zeiger bis X₄₈ in Bewegung. Bei allen 63 Fällen durchgehend innerhalb von ±2 % bleiben die Winkelanzeigen nur bis X₃₂. Das Radgerät kann nach der Eichung ohne weitere Winkelstösse arbeiten. Die bereinigte Radzeit und die unveränderte Eichspanne bestehen beide bis X₄₈. An Kontakt 10 gewinnt das Radgerät, bei allen 3 024 folgenden Vergleichen die konstante Eichspanne. Die Paarprobe zeigt 72 Paare mit verschiedenen Feldspannen bei identischen quantisierten Anzeigen.

## Lesen und prüfen

X6_Ganggrenze.html ist ein eigenständiger Offlinebericht. Nachweis.md enthält die Herleitung und Voraussetzungen. Das ZIP entpacken und im Ordner X6_Ganggrenze mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py --jobs 4
~~~

Der erste Aufruf prüft Umfang, SHA-256 und die Herkunft des Pakets. Der zweite rechnet zusätzlich die neuen Verläufe, Paarproben und den Bericht nach. Ein bis acht Prozesse sind möglich. Für die isolierte Auswertung ist ein temporäres Verzeichnis erforderlich. Der Prüfer verändert keine Referenzdaten. Der Schalter --generate einzelner Programme dient ausschliesslich dem Erstellen der Referenzdaten.

## Herkunft und Inhalt

- Grundlage ist [#566](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bc224290ff6be5be28066a3b1fde74a306adc11f/research/rax_cqg/dust_collapse/p3_winkelregel_v0_1). Das dortige ZIP hat SHA-256 eae65e197201cbe27f53a135b89ca5332902afe85455842ea62ddbe493e03a2d. Die 159 unveränderten Dateien in basis werden mit dem dortigen SHA256SUMS geprüft. Die äussere Liste umfasst alle Dateien ausser sich selbst. Ältere, innere Verzeichnisse können frühere Teilmengen beschreiben.
- Plan.json enthält den ursprünglichen Versuch. Paarplan.json und Aufloesung.json sind die nachträglichen Erweiterungen. Die Prüfsummen sind keine externen Zeitstempel.
- gangtest.py und langlauf.py prüfen in daten/Fest.json, Regel.json und Rad.json die Verläufe über die Lastintervalle. Jeder Fall enthält eine Liste von Zweigen. Die Folge beginnt bei 10, N beginnt bei 8. null bezeichnet einen ausgelassenen Winkelabgriff. Eine Sperre liegt vor dem untersagten Abgriff. In den beiden Winkelvarianten sind Anzeige und Direkt relative Fehler aus dem Leser und der internen Modellzeit. Bei Rad stehen Gemessen, Korrigiert und Konstant für die drei Schätzfehler. Direkt, Frei und Dauer bezeichnen dort den relativen Fehler der idealen freien Mechanik, die mechanische Referenzdauer und die aus Signalen rekonstruierte Dauer.
- Die drei Dateien Messung_*.json enthalten je Verlauf Messung, getrennte Ziele, Fehler und den SHA-256 der vollständigen Ablesung. Die Feldwerte an 8 und 9 sind zur Eichung zugelassen. gangleser.py erhält keine Ziele ab 10. isoliert.py ersetzt alle Kennungen durch reine Anzeigekennungen und wiederholt die Ablesung ohne Modellquellen. langquadratur.py prüft die Nulllastmechanik auf zwei Gittern.
- paarprobe.py erzeugt daten/Paarprobe.json. In jedem der 189 Einträge bezeichnet Praefix den letzten gemeinsamen sichtbaren Zustand. MinusSignal und PlusSignal sind die letzten Beobachtungen. Die öffentlichen Kennungen ergeben sich aus der kompakten, nach Schlüsseln sortierten JSON-Darstellung ohne id, einschliesslich vorher. Die gemeinsame frühere Folge kommt aus Messung_Rad.json. Raster enthält erst die negative, dann die positive Last, jeweils die sechs Raster von 11 bis 16 Dezimalstellen und je sieben Impulse. Minimax ist die minimal mögliche grösste relative Abweichung für eine gemeinsame Punktschätzung und begrenzt diese zwingend bei exakt gleichen Beobachtungen.
- bilanz48.py prüft die Folgestatistik, die paarweisen Vergleiche und die Auflösungsgrenzen. In daten/Bilanz.json bezeichnet Direkt den internen Zeittest des geregelten Winkelgeräts. Bei der Statistik bis zu einem Kontakt hat die mechanische Sperre Vorrang, gefolgt von sicherer Verletzung und offenem Ergebnis. bericht48.py erzeugt die Offlineansicht aus den Daten, Vorlage.html und Nachweis.md.
- Grenzen in Intervallpaaren und Fehlerbeträge werden in Einheiten von 10⁻²⁴ gespeichert. Relative Fehler mal 100 ergeben Prozent. Das Feld Relative_Freidauer_Obergrenze_1e12 verwendet 10⁻¹². Anzeigewerte und Messziele haben die Einheit 10⁻¹¹, mit Ausnahme der ausdrücklich bezeichneten Rasterwerte. Anzahlen, Indizes und Nenner sind ganzzahlig. Die zwölf zusätzlichen Kennungen beginnen mit W2053 und enthalten κ, H/κ und U₇. Die alten Fälle sind in der Vorstudie dokumentiert.

Alle Läufe sind synthetisch. Neue Inhalte unter Apache-2.0, siehe LICENSE und NOTICE.
