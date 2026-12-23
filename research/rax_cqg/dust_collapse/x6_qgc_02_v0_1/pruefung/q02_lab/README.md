# X6-QGC-02 · Bauraum und Anschluss des externen Moduls

**Entwurf für MTP-P0 · 23. Dezember 2026 · Hardware NOT_RUN · Montage HOLD**

Der vorgeschlagene Einzelfaserweg braucht in der untersuchten Anordnung **680 × 126,5 mm** für die optischen Stationen einschliesslich einer Wegdiagnose und eines Platzes für den Pilotabgriff. Ein eigener seitlicher Pilotkoppler erhöht die Höhe des Grundrisses auf 195 mm. Gehäuse, Kabel, Verstellwege, Sensoren, Elektronik und Strahlabschlüsse brauchen zusätzlichen Raum. Die Zahlen beschreiben ein Platzmodell. Der Bestand und die Umrisse der realen Geräte sind offen.

## Anschluss und Rückkehr zu CHSH

- **Eingang.** Der Projektplan führt FC_A+ nach Westen zum Bezug (145,556 / 410 / 75) mm. Die nominelle Einmodenfaser ist 2 m lang, FC/PC an beiden Enden, Status OPEN. Eine Ausrichtung des externen Moduls mit seiner lokalen +x-Achse nach Westen ergäbe zur nominell 8 mm vor der Eingangslinse liegenden Faserfläche 172,556 mm geraden Weg zuzüglich Tischabstand. Die übrig bleibende Länge muss unter Einhaltung von Biegeradius, Zugentlastung und Steckerzugang geführt werden. Die Polarisation nach der Faser ist zu charakterisieren. POL präpariert H mit separat zu bilanzierender Transmission. Die übrigen Grundoptiken einschliesslich beider Filterpakete bleiben an Ort und Stelle.
- **Messung.** Der nominale Einpaarfall mit allen vier ursprünglichen Platten bei 0° verwendet B− als Zeitpartner. B+ bleibt als getrennte Kontrolle für einen ideal leeren Signaleingang erhalten. Den frei werdenden A−-Ausgang definiert abschliessen. O0 und O1 führen über zwei zusätzliche Leitungen zu DET-0 und DET-1. DET-2/3 bleiben B+/B−. Vier Kanäle gestatten keine gleichzeitige direkte A−-Überwachung. Ein Pilot braucht einen unabhängigen Messweg. Eingangs- und Ausgangskoppler des Zusatzmoduls sind neu auszulegen. Die vier geplanten Fünfachsaufnahmen der Quelle sind bereits belegt.
- **Rückkehr.** Seriennummern, Steckplan, Portvorzeichen, Winkelnullen und Konfiguration vor dem Wechsel festhalten. Nach dem Ausbau die ursprünglichen Verbindungen A+ und A− zu DET-0/1 wiederherstellen. Durchsatz, Zuordnung, alle sechs relativen Zeitlagen, Rohdaten und Referenzlauf gemäss eigenem CHSH-Protokoll erneut prüfen. Für die Rückkehr dürfen keine Offsets aus dem Modulprofil ungeprüft übernommen werden.

## Grundriss und Varianten

Lokale Achsen in Millimetern, Eingang nach +x, z = 75. H wird durch beide gleich gerichteten Strahlversetzer um nominell +4 in y versetzt, V läuft geradeaus. Die Mittelpunkte der Reservierungen stehen in [Geometrie.json](Geometrie.json) als [x, y, Breite, Tiefe]. Die ersten beiden Zahlen beziehen sich auf das Platzmodell und geben keine Bohrpunkte vor.

| Stationen in Strahlrichtung | x | y am Bezug |
|---|---|---|
| Eingangslinse, POL, Präparations-Halbwellplatte | 35 / 90 / 127,5 | 0 |
| Erster Strahlversetzer, Wegblende | 177,5 / 227,5 | 2 |
| Q(+45°), W(θ), Q(−45°) | 265 / 302,5 / 340 | 2 |
| Zweiter Strahlversetzer, Pilotabgriff, W(+22,5°) | 390 / 440 / 477,5 | 4 |
| Q und W zur Analyse, PBS | 515 / 552,5 / 590 | 4 |
| O0 geradeaus bzw. O1 in +y | 645 / 590 | 4 / 66,5 |

Als Platzhalter dienen die Grundrisse des Projekts H01 quer 35 × 50, H04 60 × 40 und H05 70 × 40. H04 liefert lediglich die Grössenannahme für die Strahlversetzer. H05 repräsentiert jeweils einen Kopplerplatz. Ein passender Träger oder Drehhalter ist dadurch nicht nachgewiesen. Die minimale Lücke von 2,5 mm stammt aus dem früheren Platzszenario. Alle 120 Paare des Hauptentwurfs wurden in der Ebene verglichen. Mit 50 × 50 mm grossen Köpfen an den kleinen Stationen überlappen sich bei unveränderten Mittelpunkten Nachbarn um bis zu 12,5 mm. Die folgende Tabelle enthält keine optischen Phasenlängen. Ihre Spannen sind auf die jeweiligen Ausbreitungsachsen projizierte Strecken zwischen den Linsenbezügen.

| Teilprüfung | Rechteck in mm | IN bis O0 / O1 in mm |
|---|---:|---:|
| Ohne Diagnose- und Pilotplatz | 605 × 126,5 | 535 / 542,5 |
| Genau einer dieser Plätze | 642,5 × 126,5 | 572,5 / 580 |
| Beide Plätze | 680 × 126,5 | 610 / 617,5 |
| Zusätzlich Pilotkoppler nach −y | 680 × 195 | 610 / 617,5 |
| Beide Plätze, vier Platten zwischen den Versetzern | 717,5 × 126,5 | 647,5 / 655 |
| Beide Plätze, alle kleinen Felder auf 50 × 50 vergrössert | 845 × 126,5 | 775 / 775 |
| Mach-Zehnder-Vergleich mit eigener Analyse | 495 × 385 | 687,5 / 687,5 |

**Warum extern?** Die 31 Flächen der ursprünglichen Zeichnung bleiben belegt. Vier Faserbezüge zählen zu ihren jeweiligen Kopplerbaugruppen. Für ein freies achsparalleles Rechteck von 605 bis 680 mm Breite bleiben auf der 800 × 600 mm grossen Fläche höchstens **77 mm Höhe**. Der Prüfer schiebt das freie Rechteck bis zu Tisch- oder Hinderniskanten und vergleicht alle daraus entstehenden Lagen. Die um 90° gedrehte Variante überschreitet die Tischhöhe im Grundriss. Dieser Befund betrifft zusammenhängende rechteckige Module auf derselben Ebene. Er schliesst anders angeordnete Einzelteile nicht aus.

**Mach-Zehnder.** Als Vergleich dienen ein Quadrat mit 157,5 mm Seitenlänge für Eingangs- und Testphase und ein weiteres mit 105 mm für die Basiswahl. Die 50-mm-Felder nehmen im Modell drei Teilerplätze, vier Faltungen und sechs Phasen- bzw. Ausgleichsplätze auf. Die beiden Ausgänge des ersten Quadrats bilden die Eingänge des zweiten. Für Z ist der letzte Mischer zu umgehen oder durch eine geprüfte Identität zu ersetzen. Porttausch durch Faltungen, Reflexionsphasen, Polarisationsanpassung und die Wegstabilität beider Stufen bleiben offen. Alle acht im Plan verglichenen Achswege sind gleich lang. Der Entwurf kommt mit einer kürzeren Längsseite aus, benötigt jedoch mehr Rechteckfläche. Der Vergleich enthält keine zusätzlichen Blenden- und Pilotstationen und beweist kein Flächenoptimum.

## Gemeinsame Retarder und unabhängige Wegprobe

Die Präparationsplatte bei ±22,5° erzeugt aus H die beiden Vorzeichen des Plus- bzw. Minuszustands. Nach dem ersten Versetzer liegt H bei y = 4 und V bei y = 0. In Ausbreitungsrichtung durchlaufen **beide** Strahlen die drei Platten Q(+45°), W(θ), Q(−45°). Mit der Konvention $Q(0)=\mathrm{diag}(1,i)$ und $W(0)=\mathrm{diag}(1,-1)$ ergibt die Folge auf den Basisamplituden

$$
(a,b)\longmapsto(e^{2i\theta} b,-e^{-2i\theta}a),\qquad
\phi=4\theta+\pi\pmod{2\pi}.
$$

Das entspricht dem relativen Phasenschritt mit H/V-Tausch. Die längere Folge Q(+45°), W(θ), Q(+45°), W(+45°) unterscheidet sich um den globalen Faktor $-i$. Der zweite Versetzer bringt die beiden Nutzfelder an y = 4 zusammen. Jeder Weg sieht ideal einmal ordentliche und einmal ausserordentliche Ausbreitung. Das setzt passend geschnittene und ausgerichtete Kristalle voraus. Dispersion, Keilfehler und unterschiedliche lokale Retardanz an den beiden Strahlorten müssen gemessen werden. Der Mischer W(+22,5°) liefert den festen Ausgangsrahmen $ZH D(\phi)$ bis auf globale Phase. Für eine Phasenmessung vor diesem Mischer braucht auch der Pilot eine unabhängige Polarisationsanalyse. Allein die Gesamtleistung ist phasenblind.

**Gegenproben.** Dreht man die Versetzungsrichtung des zweiten Kristalls um, landen die Nutzfelder mit Tausch bei y = ±4. Ohne Tausch und mit gleichgerichteten Kristallen entstehen die Orte 0 und 8. Diese Randorte sind auch bei unvollständigem Tausch als mögliche Streulichtquelle zu berücksichtigen. Entfernt man beide Versetzer vollständig, bleibt die ideale Polarisationsmatrix erhalten. Daher sind die gemessenen Ausgangskurven alleine kein Beleg für getrennte Wege.

Der zusätzliche Diagnoseplatz vor Q(+45°) sieht vier getrennte Kontrollen vor. Beide Wege offen liefern im Idealmodell die Sollkurve, beide gesperrt ergeben null Signal. Nur H bzw. nur V offen liefern bei Z für jeden Ausgang je ¼ der ursprünglichen Leistung im verlustfreien balancierten Modell. Die Werte gelten vor einer Renormierung auf registrierte Treffer. Ein ungeteilter Eingangsstrahl könnte an einer mittigen Schneide halbiert werden. Darum müssen zusätzlich die beiden Zentren und Polarisationen räumlich aufgelöst und das Abschatten an beiden Orten separat nachgewiesen werden. Beugung, Hintergründe und geänderte Faserkopplung sind durch unabhängige Referenzen zu erfassen.

## Lichte Öffnung und Reproduktion

Für ein kreisförmiges ideales Gaussprofil in Luft mit 810 nm, 8 mm Brennweite und angenommenen 5 µm Modenfelddurchmesser ergibt $w_0=f\lambda/(\pi\,\mathrm{MFD}/2)$ den Radius 0,8251 mm. Auf 617,5 mm liefert $w(z)=w_0\sqrt{1+(z/z_R)^2}$ mit $z_R=\pi w_0^2/\lambda$ bis zu 0,8473 mm. Das ist eine Grössenprobe mit Taille an der Eingangslinse. Die Probe ersetzt die Ausbreitungsrechnung durch reale Kristalle und die Rückkopplung in die Fasern nicht.

- Die gewählte Reserve von 3w beidseits erfordert für zwei Strahlen **9,084 mm lichte Breite** um y = 2. Bei tatsächlich freien 15 mm blieben 2,958 mm je Rand. Der nominelle Plattendurchmesser belegt diese freie Öffnung nicht. Die drei Ausgangsorte zusammen würden bei y = 4 als Öffnungsmitte 13,084 mm und bei y = 2 bereits 17,084 mm beanspruchen. Die Randorte dürfen auch kontrolliert abgefangen werden.
- Am Diagnoseplatz nach 192,5 mm beträgt w rechnerisch 0,82725 mm. Für eine ideale unendlich lange Schneide bei y = 2 fällt je Strahl der Flächenanteil $\mathrm{erfc}(4/(\sqrt2 w))/2$ von etwa $6,65\cdot10^{-7}$ auf die andere Seite. Dieser Anteil ist kein gemessenes Übersprechen nach Propagation. Separate 35 × 50 mm grosse Halter im Abstand von 4 mm würden kollidieren. Eine gemeinsame verschiebbare Maske mit mehreren Öffnungen oder austauschbaren Kanten ist zu entwickeln.

Im Ordner dieses Anhangs `python3 -IBS bauraum.py` für den Referenzvergleich oder `python3 -IBS bauraum.py --json` zur Neuberechnung ausführen. `--repo /pfad/zum/arbeitsbaum` vergleicht zusätzlich sieben Originaldateien und die daraus entnommenen Werte. Alle Projektpfade und SHA-256 stehen in [Vorgaben.json](Vorgaben.json) für [Stand b30d5e5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b30d5e5109c87fe5e23d2bcc7ca832f6fcc5546f). Der Prüfer nutzt nur die Standardbibliothek. Er prüft die Plattenfolge und die vier idealen Maskenzustände auf 361 Phasen einschliesslich der Randpunkte.

Als externe Plausibilitätsvergleiche dienen die [4-mm-Klasse eines Strahlversetzers](https://klccgo.com/beam-displacer/) und die nominalen 15-mm-Platten für [λ/2](https://www.attolasers.com/products/sku/WPA03-H-810) und [λ/4](https://www.attolasers.com/products/sku/WPA03-Q-810) bei 810 nm. Die Katalogwerte begründen weder einen bestimmten 4-mm-Versatz über das reale Spektrum noch eine Montagefreigabe. Die Identifikation mit den tatsächlichen Teilen bleibt offen.

