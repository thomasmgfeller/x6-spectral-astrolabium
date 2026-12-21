# X6-SCALE · Zeigerstand und Tempo gemeinsam korrigieren

Interne Modellprüfung v1.0 vom 21. Dezember 2026. Die [Vorarbeit #589](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c4d4d24744f246cabcb0305ccb94aaa0fcd6ef74/research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0) setzte ein bekanntes Zeigertempo voraus. Hier werden die Lage und der Impuls des ankommenden Zeigers unabhängig variiert. Die ursprüngliche Fluggeschwindigkeit ist bekannt. Die Phase bezeichnet die Lageverschiebung beim freien Weiterlauf bis zum Zeitbezug u = 0. P3 bleibt auf HOLD.

## Ergebnis

- **F** nutzt den pünktlichen Anflug als Referenz. Für |δ| ≤ 1/64 und 127/128 ≤ v ≤ 129/128 gibt es eine rein räumliche Korrektur mit vier auslaufenden Lage-Impuls-Paaren. Lesezeit und Fluggeschwindigkeit tragen die früheren Zeigerwerte.
- **Z** korrigiert davor eine unabhängige Anflugabweichung |ε| ≤ 1/16. Das Gerät nutzt seinen laufenden Schalter. Die zusätzliche Schieberachse startet in Ruhe bei Lage null und bewahrt ε. Zusammen reichen fünf Paare.
- **R** hält die Fluggeschwindigkeit bei eins. Eine ruhende, mit zwei Energieeinheiten vorgeladene Achse startet auf der Sollbahn und übernimmt anschliessend den alten Zeigerzustand. Im Modell sind auch Stillstand und Rückwärtslauf möglich. Bei beliebigen endlichen Eingaben gibt es keine einheitliche technische Weg- und Kraftgrenze.
- Ein zu langsamer Zeiger lässt sich bei unverändertem Flugtempo ohne weitere Energiequelle und mit anfangs energielosem Speicher nicht auf Solltempo bringen. Die zwei Einheiten in R sind bei zugelassenem Stillstand und nichtnegativer Endenergie des Zusatzsystems minimal.

Die Energiebilanz erfasst Schalter, räumliche Wechselwirkungen, Vorrat, Flug, Ausgangsachsen und die Arbeit der Störung. Ein realer Leser, die Herstellung, das Wiederaufladen und ein geschlossener Rücklauf sind offen. Es gibt bisher keinen Stabilitätsbeweis für ungenau vorbereitete Hilfsachsen.

## Bericht und interaktiver Versuch

Der Forschungsbericht liegt als PDF, als eigenständige HTML-Datei, als Markdown und als LaTeX-Quelle vor. Der Versuch im HTML-Bericht benötigt JavaScript und zeigt die berechneten Energien an den Endpunkten. Er verwendet dieselben Raster wie die Lesetabelle. Die feste Verlaufsgrafik stammt aus der numerischen Vorzone für F−. Links zu GitHub dienen der Zuordnung der Vorarbeiten.

## Offline reproduzieren

Im entpackten Ordner mit Python 3.12 und Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der Standardlauf kontrolliert SHA256SUMS und die verketteten Originalarchive, rechnet die Standardläufe der Vorgänger nach und vergleicht alle acht neuen Ergebnisdateien byteweise. Die Option `--kurz` lässt die Rechenläufe der Vorgänger aus und prüft weiter deren benötigte Archivdateien. Keine Python-Optimierung verwenden. Unter Linux erlaubt `sha256sum -c SHA256SUMS` einen separaten Dateivergleich.

Die Prüfsumme des unveränderten Pakets in `basis/X6_SCALE_Synchronisierung_Pruefpaket.zip` ist `31c45cbd6ea6fffa6a6de64cb5f9ffaeb5c7456484e87a315e52253d3b2153f0`. Die verwendeten Rechenfunktionen sind offline in diesem Archiv und seinen Vorgängern enthalten. Die neuen Module arbeiten in einem temporären Verzeichnis mit geprüften Auszügen aus #589, #588 und #587.

| Datei in `daten/` | Prüfung | Programm |
|---|---|---|
| Raum.json | F in den Messachsen, Gegenstufen und kanonische Einsformen | raum.py |
| Anflug.json | Z, Schalterreaktion, Geschwindigkeitsquadrate und Schieber | anflug.py |
| Reserve.json | R, Potentialgrenzen, ruhender Start, Drehung und Rücklesen | reserve.py |
| Grenzen.json | Zulässige Intervalle, Ränge, 17 eingeschlossene Flugzeitintegrale und numerische Fehler | grenzen.py, auslesen.py |
| Leser.csv | 5’491 Eingaben und dekodierte Ausgangsmessungen | auslesen.py |
| Verlauf.csv | Fünf Bahnen mit je 129 Stellen in der räumlichen Vorzone | auslesen.py |
| Kontakt.json | Fehlergrenzen für den Hauptkontakt | kontakt.py |
| Kontakt.csv | Sieben Lastfälle für sieben Eingaben einschliesslich der bremsenden Vierstossfolge | kontakt.py |

Die CSV-Dateien verwenden Semikolon als Trennzeichen und Dezimalpunkte. Die darin gezeigten Zahlen sind gerundet. Die numerischen Toleranzen beziehen sich auf ungerundete Werte. Die Rangformeln und der Beweis für ganze Eingabebereiche stehen im Bericht. Die rationale Einzelprüfung, die numerische Integration und die analytische Begründung haben unterschiedliche Aufgaben. Der Hauptkontakt wird separat ab den analytischen Eingangsdaten bei u = 0 gerechnet.

Die Originalprogramme und ihre Anpassungen sind in NOTICE erläutert. Lizenz gemäss LICENSE. Eine externe Replikation und ein Laborversuch stehen aus.
