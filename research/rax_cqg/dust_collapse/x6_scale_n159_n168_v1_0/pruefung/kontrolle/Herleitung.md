# N168 · Gegenrechnung zu den neuen Randlasten

[Programm](test.py) · [Protokoll](Lauf.txt) · [Matrizen N154](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/pruefung/auswahl/Lauf.txt)

Die interne Kontrolle kannte die Herleitung und die Zielintervalle von N160. Sie verwendet eine eigene Implementierung ohne Import des ersten Prüfers. Sie prüft die 19 tatsächlich belegten Typen in den 54 Spitzen der drei Varianten. Sie untersucht weder alle denkbaren Anbauten noch die physische Erzeugung der Randuhrzeiten.

Die Eingabe sind die Elternränge, die Gabelzeiten aus N146, z = 1062/137 und die drei neuen Zeiten 13, 13 + 1/64 und 13 + 1/64 + q. Für jeden Typ wird der transitive Abschluss auf 26 Orten neu aufgebaut und die Zahl strikter Zwischenorte je Paar ermittelt. Unvergleichbare Seitenzweige kommen in keinem der neuen Intervalle vor. Deshalb addieren sich die Reaktionsänderungen getrennt über alle Spitzen einer Variante.

Die Wirkung wird direkt an den stationären Gewichten ausgewertet. Die vier Stammgewichte bleiben bei 1/8. Jede partielle Zeitableitung entsteht durch Variation nur der betreffenden Koordinate mit h = 1/1024.

    R = [S(−2h) − 8 S(−h) + 8 S(h) − S(2h)] / (12h).

Die Formel ist exakt, weil die reduzierte Wirkung höchstens vierten Grades ist. Die Hilfsauswertungen verwenden die polynomiale Fortsetzung bei fester Ordnung. Die strikte Zeitordnung wird am Lösungspunkt verlangt. Für die ersten freien Uhren F, A₁, B₁ wird zunächst die Reaktion der alten 23 Orte kontrolliert. Anschliessend dienen die drei neuen Beiträge e,f,g als Zuwachs. Für die Änderung an A₈ gegenüber 41 Orten gehen ausschliesslich f und g ein.

Jede Ableitung hat als Funktion von q Grad höchstens drei. Die vier rationalen Stützstellen 1/32, 2/32, 3/32 und 4/32 bestimmen sie durch Lagrange-Interpolation. An F, A₁, B₁ verschwinden alle Koeffizienten. Für e ist das konstante Glied positiv, alle drei übrigen Koeffizienten sind negativ. Ein Vorzeichenwechsel zwischen 0 und 15/64 liefert also genau eine positive Nullstelle. Bei q = 0 wird nur das Polynom ausgewertet. Nach 70 Halbierungen ist die Klammer schmaler als 2⁻⁷². Intervallauswertung im Horner-Schema bestätigt positive Gewichte unter eins, positive Reaktion an f und negative an g. Am unteren Klammerende wird die Reaktion an e nochmals mit der partiellen Fünfpunktableitung des Polynoms verglichen.

Die nach aussen gerundeten Schranken im Protokoll sind in Einheiten von 10⁻¹² angegeben. Der kleinste Abstand der Änderungen an A₈ ist grösser als 7,8205. Ein absoluter Gesamtfehler bis 3,91 auf die Differenz reicht zur eindeutigen Zuordnung unter den drei Modellvarianten. Das ist keine Fehlerschranke für zwei Einzelmessungen mit je 3,91 Fehler.
