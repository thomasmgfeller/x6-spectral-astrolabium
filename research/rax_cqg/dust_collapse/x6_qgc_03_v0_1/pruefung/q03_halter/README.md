# X6-QGC-03 · Winkelhalter für Q+, Q− und Wmix

**Montage HOLD · Hardware NOT_RUN.** Der Handhalter 9401-M kommt für die drei fest einzustellenden Positionen K in Betracht. In der gezeichneten horizontalen Hebellage überschreitet er die Einzelreservierung aus QGC-02. Der Hebel ist abnehmbar. Eine Kollision mit anderen Komponenten bleibt offen.

## Eingaben

- [QGC-02, eingefrorene Prüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/343258decaf75b0b01c490deafa396aa85b424ba/research/rax_cqg/dust_collapse/x6_qgc_02_v0_1/pruefung/) · `Stueckliste.json`, `q02_lab/Geometrie.json` und `Oeffnung.txt`. Verwendet wird die ursprüngliche Hüllgeometrie. Der Abstand in x bleibt bei einer Querverschiebung von BD2 gleich.
- [Newlight, WPA03-Q-810 und WPA03-H-810](https://www.newlightphotonics.com/v1/wp-a-zero.html) · Plattendurchmesser 15 mm, Zelle aussen 25,4 mm, freie Öffnung montiert grösser als Plattendurchmesser abzüglich 2 mm.
- [Newport 9401-M](https://www.newport.com/p/9401-M) · Aufnahme 25,4 mm, freie Öffnung 20,6 mm, Anschluss M4. Die Rechnung nutzt die Millimeterwerte aus [Zeichnung 20029401](https://api.p1.mks.com/medias/sys_master/images/images/h06/h72/8933892259870/20029401.pdf). Die zusätzlich verlinkte [Zeichnung 9401b](https://api.p1.mks.com/medias/sys_master/images/images/h6b/h24/8933913231390/9401b-Drawing.pdf) erfordert vor einer Montageentscheidung eine Revisionsklärung.

## Geometrische Gegenprobe

Im reservierten Feld von 35 × 50 mm bleiben bei mittig angesetzter Tiefe von 15,9 mm axial je 9,55 mm. Der Abstand zu den Nachbarfeldern beträgt dann je 12,05 mm. Die Zeichnung zeigt quer 61,2 mm einschliesslich Hebel. Sein Ende liegt 38,1 mm von der Achse entfernt und ragt 13,1 mm über den Feldrand. Auch die separat gerundeten Zollmasse führen zum selben Ausschluss dieser Lage.

Zwischen Q+ und Q− läge die rechnerische Obergrenze für die mittig sitzende Wθ-Einheit bei 2 × (37,5 − 2,5) − 15,9 = 54,1 mm Länge. Das gilt nur bei gleichbleibender Lücke von 2,5 mm und ohne weitere Überstände. Mit den ursprünglichen Nachbarfeldern bleiben 35 mm.

Bei Q± ergibt die Plattentoleranz von ±0,1 mm konservativ über 12,9 mm freie Öffnung. Für zwei Strahlen bei y = 0 und 4 mm um die Achse y = 2 mm beträgt die gemeinsame 3w-Hülle 9,080555 mm. Damit bleiben rechnerisch über 1,9097 mm radial. Das gilt lokal bei senkrechtem Einfall und perfekter Zentrierung. Die getrennte Engstelle BD2 bleibt offen.

Zu prüfen sind Zellendicke, Passung, Haltering, Achshöhe, Sockel, Schwenkraum, Kabel und Winkelstabilität nach Hebelabnahme. Für die vier verstellbaren Positionen R fehlt der Nachweis von Antrieb und Rücklesung. Die angegebene Empfindlichkeit von 0,1° belegt keine Wiederholgenauigkeit. Ein hypothetisches Raster dieser Grösse ergäbe bei vierfacher Winkelübertragung an Wθ bis zu 3,491 mrad Phasenrundung.

## Nachrechnung

Im Ordner mit Python 3.12 und Standardbibliothek `python3 -IBS halter.py` ausführen und mit `Lauf.txt` vergleichen. Die Option `--repo PFAD_ZUM_REPOSITORY` prüft zusätzlich die drei Originaldateien samt SHA-256. Herstellerwerte sind manuell übertragene Zeichnungs- und Katalogdaten.
