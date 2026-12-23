# X6-QGC-04 · M1 mit gemeinsamer Zwischenfokussierung

**Entwurfsrechnung · Hardware NOT_RUN · Montage HOLD · CST-DUST P3 HOLD.** Die zweite positive Lösung des Linsenabgleichs könnte die schwierige Dreistrahlöffnung von BD2 mit dem bisherigen Nennversatz von 4 mm vereinbar machen. Sie erfordert einen eigenen Abgleich des Pilotarms. Das Rechenmodell enthält dünne Linsen und Luft. Die gemessenen Strahlmatrizen durch die Kristalle, die freie Innenöffnung und das reale Montagevolumen fehlen.

## 1 · Mechanische Variante

[Layout.csv](Layout.csv) beschreibt 17 reservierte Rechtecke. Die optische Höhe beträgt 75 mm. Die lokalen Koordinaten in mm sind Feldzentren, keine Bohrpunkte. Die Achsen und alle hier nicht geänderten Stationen einschliesslich der Wegblende bei x = 227,5 mm und des Pilotabgriffs bei x = 440 mm folgen X6-QGC-02. H wandert je Versetzer nach +y. Die Nutzorte laufen von y = 0 und 4 zur gemeinsamen Mitte bei 4. Auch die beiden möglichen Seitenorte 0 und 8 zählen im Austrittsbudget.

| Station | x | y | Länge × Breite | Grund der Änderung |
|---|---:|---:|---:|---|
| Q+ | 258,75 | 2 | 22,5 × 90 | Freiraum für Festhalter und Hebel |
| Wθ | 290 | 2 | 35 × 50 | gemeinsamer Phasenschritt |
| Q− | 321,25 | 2 | 22,5 × 90 | Taille hinter dem letzten Festhalter |
| Wmix | 477,5 | 4 | 30 × 90 | Abstand zum Pilotkoppler REF |
| O0 | 652,5 | 4 | 70 × 40 | beide ausgefalteten Luftstrecken auf 617,5 mm |

Alle 136 Feldpaare lassen in mindestens einer Grundrissrichtung 2,5 mm Abstand. Der Trägerbedarf beträgt 687,5 × 195 mm vor Rand-, Kabel- und Zugangsreserven. Wmix mit 35 × 90 mm käme im Grundriss bis unmittelbar an REF. 30 × 90 mm lässt dort 2,5 mm. Der Raum x = 332,5 bis 360 mm ist frei für beide engen Taillen. Im alten Layout lag die berechnete Taille im Feld von Q−.

Die [Herstellerseite 9401-M](https://www.newport.com/p/9401-M) beschreibt einen abnehmbaren Hebel und M4. [Zeichnung 20029401](https://api.p1.mks.com/medias/sys_master/images/images/h06/h72/8933892259870/20029401.pdf) zeigt 15,9 mm axial und 38,1 mm von der Achse zur Hebelspitze. Die ebenfalls verlinkte [9401b](https://api.p1.mks.com/medias/sys_master/images/images/h6b/h24/8933913231390/9401b-Drawing.pdf) zeigt ein anderes Massbild. Die 90 mm sind als Prüflehre für einen maximalen radialen Schwenkraum von 45 mm gewählt. Bei 75 mm Achshöhe bleiben damit nominell 30 mm nach unten, nach oben ist bis 120 mm freizuhalten. Zellensitz, Streben, Fuss, Hebel, Handzugang und Hüllraum über alle Stellungen samt Toleranzen müssen gemeinsam in die Reservierung passen. Andernfalls ist das Layout zu ändern. Die vier verstellbaren Halter benötigen eigene Zeichnungen und Rücklesetests. Ein gefülltes Rechteck im Plan ist keine fertigungstaugliche Halterung.

## 2 · Zwei symmetrische Lösungen

Im kreisförmigen Grundmodenmodell sei λ = 0,000810 mm, Faserradius r = 0,0025 mm, z = πr²/λ, Brennweite f = 8 mm und Faserabstand zu jeder Hauptebene f + d. Für die komplexe Strahlgrösse q unmittelbar nach der ersten Linse gilt

    q = 1 / [1/(f+d+iz) − 1/f] = −f − f²/(d+iz).
    w² = −λ / [π Im(1/q)].

Die Symmetriebedingung Re q = −L/2 sichert nach L Luftweg, zweiter Linse und Abstand f+d wieder q_out = iz. Mit b = L/2 − f folgt

    b d² − f² d + b z² = 0,
    d± = [f² ± √(f⁴−4b²z²)]/(2b).

Für positive b und positive Diskriminante existieren zwei getrennte positive Lösungen. X6-QGC-02 betrachtete die kleinere Korrektur. Wir vergleichen beide am selben L = 617,5 mm. Der Prüfer setzt jede Lösung zusätzlich durch beide Linsen fort und berechnet die Rückwärtsanpassung. Im Luftmodell liegt die Taille jeweils bei x = 343,75 mm. Für die Krümmung verwenden wir 1/R = Re(1/q), positiv nach der Taille.

| Grösse | Breiter Zweig | M1 · enger Zweig |
|---|---:|---:|
| d in µm | 2,7981 | 210,0032 |
| Rayleighlänge Z in mm | 2605,474 | 34,7156 |
| Taillenradius in mm | 0,819617 | 0,094608 |
| Halbdivergenz in mrad | 0,3146 | 2,7252 |
| 3w-Breite über BD1, zwei Orte in mm | 8,9316 | 7,2588 |
| 3w-Breite über BD2, drei Orte in mm | 12,9198 | 9,36994 |
| Modale Leistung bei 30 mm verkürztem Weg | 99,9967 % | 84,2676 % |

Die frühere globale Breite 13,080555 mm setzte den maximalen Radius des unkorrigierten Strahls für jede Stelle ein. Hier wird das Maximum über die gesamte Länge jedes einzelnen rechteckigen Feldes benutzt. Das Quadrat des Radius ist eine konvexe quadratische Funktion des Wegs. Darum genügt im Luftmodell ein Vergleich der beiden Enden. Bei BD2 ist x = 420 mm kritisch. Ein nominell 10 mm breites Fenster um y = 4 mm lässt im engen Zweig 0,31503 mm je Seite. Eine [Katalogangabe von 10 × 10 mm für PDC1040](https://www.attolasers.com/products/sku/PDC1040) und die [Familienangaben](https://www.newlightphotonics.com/SPDC-Components/Polarzing-Beam-Displacers-SPDC) garantieren keine freie Durchgangsöffnung entlang der inneren Strahlen. Die 3w-Konvention begrenzt bei einem idealen Gaussprofil den ausserhalb einer Kreisscheibe liegenden Leistungsanteil auf exp(−18). Beugung, Streulicht und tatsächliche Transmission erfordern separate Prüfungen.

## 3 · Sensitivität und Pilotanschluss

Für das nominale M1-Feld am Abgriff sind w = 0,27884494 mm und R = +108,77127 mm berechnet. Rückprojiziert müssen Signalauslese und Referenz dieselbe lokale Mode analysieren, soweit dieses Modell als gemeinsamer Bezug dient. Für eine reine Abweichung ΔL vom ausgefalteten Sollweg ergibt sich mit q_out direkt vor der Faser

    η = 4 z Im(q_out) / |q_out + iz|² = 1/[1+(ΔL/(2Z))²].

Diese Leistung enthält nur Modenfehlanpassung. Für 99 % bleiben im engen Zweig rund 6,978 mm Längenabweichung, wenn alle anderen Parameter ideal sind. Die frühere O0-Lage hätte ΔL = −7,5 mm und nur 98,8466 %. Bei 467,5 mm bis zur REF-Linse blieben bei identischer Kopplung lediglich 17,6448 %. Für u + iZ an dieser Linse lassen sich ein separater Abstand s und eine eigene Brennweite f_REF formal berechnen.

    s = √[z(u²+Z²)/Z − z²],
    1/f_REF = u/(u²+Z²) + s/(s²+z²).

In Luft ergeben sich s = 4,293986 mm und f_REF = 4,186059 mm. Das ist ein Ziel für den Vergleich mit realen Kopplern. Eine modale Leistungsübereinstimmung garantiert keine gleiche relative Phase. Polarisationswirkung, verschiedene Einkopplungen, Gouy-Phasen, Ortsdrift, Aperturen und der komplexe Übertrag des Abgriffs sind zu messen.

Bereits eine hypothetische gemeinsame Verkürzung der reduzierten Ausbreitung um 30 mm, etwa für zwei isotrope Strecken von je 45 mm bei Index 1,5 anstelle von Luft, macht die nominelle Kopplung unzureichend. Im skalar symmetrischen Beispiel wird die Anpassung bei d = 221,317 µm wiederhergestellt. Dieser Vergleich benutzt reduzierte Strecken t/n in den Strahlkoordinaten (y,nθ), keine optische Phasenlänge nt. Tatsächliche anisotrope Versetzer erfordern die gemessenen orts-, polarisations- und frequenzabhängigen Strahlmatrizen mit Versatz, Winkel, gegebenenfalls Astigmatismus und Kopplung der Hauptachsen. Der zentrale Strahl muss in beiden Anordnungen der ordentlichen und ausserordentlichen Ausbreitung wieder dieselbe Mode erreichen. M1 verlangt insbesondere eine separate Kontrolle des grösseren Winkelspektrums und der Verzögerung an den kleineren Beleuchtungsflächen.

## 4 · Überprüfbare Freiraumbedingung

Als zusätzliche hypothetische Hüllprüfung setzen wir λ ≤ 814 nm, beide effektiven Taillenradien im Intervall 0,09 bis 0,10 mm und den gemeinsamen Worst-Case-Fehler von Strahlort, Fassung und Versatz je nominalem Strahlzentrum auf höchstens 0,10 mm radial. Die äquivalente Ausbreitungsdistanz zur jeweiligen Taille darf über das ganze BD2-Feld höchstens 86,25 mm betragen, bei BD1 höchstens 206,25 mm. Eine wirksame Verschiebung von 10 mm gegenüber der nominalen Luftstrecke ist darin bereits enthalten. Das obere Bandende ist ein Rechenbeispiel. Filterbreiten begrenzen die Spektralflanken nicht hart.

Für den jeweiligen Maximalabstand u ist w² = w₀² + (λu/πw₀)² konvex in w₀². Für die obere Grenze genügt das grössere der beiden Randresultate. Für die dreifache Radiusreserve ist ein nachweislich freier Durchmesser von mindestens 7,803376 mm für BD1 und 9,784693 mm für BD2 hinreichend, sofern die gesamte angenommene Strahlhülle entlang der realen Wege bestätigt ist. Am Pilotabgriff unterscheiden wir die Bezugsfläche und die volle Bautiefe. Die Breiten gelten jeweils in Projektion senkrecht zum ankommenden Strahl. Bei einem geneigten Abgriff muss der tatsächlich nutzbare Querschnitt projiziert werden.

| Ort | Maximaler effektiver Abstand | Drei Orte | Nur Mitte |
|---|---:|---:|---:|
| Abgriffsfläche bei x = 440 mm | 106,25 mm | 10,113115 mm | 2,113115 mm |
| Gesamtes Feld x = 422,5 bis 457,5 mm | 123,75 mm | 10,404763 mm | 2,404763 mm |

Nur bei zuvor getrennt nachgewiesenen und bilanzierten Seitenabschlüssen darf der verbleibende Weg für einen Ort ausgelegt werden. Befindet sich die Sperre im Abgriffsfeld, gilt bis zur Sperre die Dreierhülle. Zwischen BD2 und Abgriff verbleiben axial nur 2,5 mm reservierte Lücke. Eine separate Sperrenbaugruppe ist dort nicht nachgewiesen. Erforderlich sind ein integrierter, vermessener Abschluss oder eine neue Längenplanung samt erneuter Modenrechnung. Die Verkürzung auf die Ein-Ort-Hülle allein durch Beschneiden an der Fassung ist unzulässig.

An der Eingangslinse verschieben allein ±6 µm Abstandsfehler die Lufttaille auf x = 335,607 bis 352,353 mm. Die Extremwerte folgen aus der Monotonie für d > z. Die Ausgabe weist keine kombinierte Justiertoleranz aus.

Vor einer Montagefreigabe sind die revidierten Zeichnungsstände, Lichtdurchlässe, tatsächlichen Strahlprofile vor und hinter den Kristallen, die räumlichen Maskentests, der komplexe Pilot-Signal-Abgleich und der Rückweg zur getrennten CHSH-Referenz zu belegen. Fehlt eine dieser Voraussetzungen, bleibt die betreffende Abnahme offen.

## 5 · Reproduktion

Im Ordner dieses Anhangs unter Python 3.12 mit Standardbibliothek `python3 -IBS mechanik.py` ausführen und mit [Lauf.txt](Lauf.txt) vergleichen. Die Option `--csv` erzeugt die Tabelle. `--repo PFAD` kontrolliert sieben Eingaben aus [X6-QGC-02 und X6-QGC-03](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bbb4f2bc46828e608df1803b5787520801c6fe03/research/rax_cqg/dust_collapse) über SHA-256. Die Herstellerzeichnungen und Katalogangaben sind manuell ausgewertet. Alle Resultate sind projektinterne Modellrechnungen.
