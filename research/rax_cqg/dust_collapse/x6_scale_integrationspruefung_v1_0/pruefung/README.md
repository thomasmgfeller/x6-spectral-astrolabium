# X6-SCALE · Gegenprüfung der Integrationsvorschläge

Stand 21. Dezember 2026. Interne Modellprüfung. P3 bleibt auf HOLD.

Grundlage ist [Projektstand 82aba6315f1e](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/82aba6315f1efe80142fc8fdce946612312449a5). Die beiden Programme verwenden Python 3.11 oder neuer und nur die Standardbibliothek. Sie schreiben ihre Ergebnisse auf die Standardausgabe. Quelltexte und Daten des Git-Projekts bleiben im Repository.

## Eigene Gegenproben

Mit lokalem Projektverzeichnis im angegebenen Stand

~~~sh
python3 -IBS verify.py /pfad/zum/x6-spectral-astrolabium
~~~

Alternativ lädt der folgende Aufruf ausschliesslich vier öffentliche JSON-Dateien aus dem festgelegten Commit von GitHub. Die Daten werden im Speicher geprüft. Diese Online-Option setzt Erreichbarkeit des Rohdatenservers voraus. Die Prüfung hier lief über die lokal bereitgestellten, per SHA-256 verifizierten Eingaben.

~~~sh
python3 -IBS verify.py --online
~~~

Erwartet wird die Ausgabe in Ergebnisse.json. Brüche sind als Zeichenketten gespeichert. Die Anfangsschranke benutzt einen durch numerische Suche gefundenen, anschliessend mit exakten Brüchen geprüften Vektor Y. Geprüft werden die affine Abschätzung auf den veröffentlichten Zeitboxen, die Vorzeichen an den Schnitten, die Ordnung, die 22 gerundeten Zentren, die 231 Bandvergleiche je W-Bereich, die Leserformel und das reelle Zweiwegbeispiel. Die Zeitboxen und Bandungleichungen sind hier Eingaben. Die Herleitung und die Existenzkontrollen werden gesondert geprüft.

## Wiederholung der veröffentlichten Teilrechnungen

Der zweite Aufruf benötigt ein lokales, vertrauenswürdiges Projektverzeichnis. Er führt die in Dateistand.json mit Prüfsummen bezeichneten Projektroutinen aus. Die Routine prüft vorab die Hashwerte der 18 benötigten Dateien.

~~~sh
python3 -IBS kontrolllauf.py /pfad/zum/x6-spectral-astrolabium
~~~

Kontrolllauf.txt enthält die beobachtete Ausgabe. Die Kontrolle von Autonomie 6 rechnet die Zeitintervalle und die Reaktionsschranken nach. Die beiden Programme von Autonomie 7 prüfen lokale Existenz und die Bandungleichungen. Für S2 werden die publizierten Funktionen direkt mit den einzeln geprüften Eingaben aufgerufen und das serialisierte Ergebnis mit der veröffentlichten Ergebnisse.json verglichen. Die verschachtelten Archivdateien und der gesamte ältere Projektverlauf werden dabei nicht geprüft.

## Reichweite

Alle Aussagen betreffen die im Gutachten bezeichneten Ordnungen, Präparationen und Randbedingungen. Die Programme liefern keine physikalische Kalibrierung. Die Teile zur Variation, zum komplexen Phasenbeispiel und zur Interpretation sind analytische Argumente im Gutachten. Ein bestandener Rechenlauf ersetzt weder die Prüfung dieser Argumente noch eine unabhängige externe Replikation.

Die Datei SHA256SUMS deckt alle übrigen Dateien des Pakets ab.
