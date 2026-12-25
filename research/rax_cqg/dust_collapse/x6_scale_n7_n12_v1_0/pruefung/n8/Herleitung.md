# N8 · Eine Randspur bestimmt noch keine Fläche

**Am Rand fehlen Informationen über Entfernungen quer zur radialen Richtung.** Eine zusätzliche Laufzeit entlang der Oberfläche reicht in einer einfachen Kontrollklasse aus. Die Genauigkeit hängt davon ab, wie gut man kurze Zeiten messen kann.

## 1. Datenlücke auf der historischen Kontrolle

Auf den 16- und 32-Zellen-Netzen des [N6-Generators](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/pruefung/n6/praeparieren.py) gewähren wir sogar den vorab bekannten Rand. Beim Vergleich von Eichung und Transfer bleiben die Kanten, die positiven Zellen als Träger ohne Beträge, die Zeitstempel und die Randspur innerhalb jeder Auflösung gleich. Es fehlt eine Unterscheidung. Die gespeicherten geometrischen Radiusanzeigen werden ausschliesslich zur Kontrolle benutzt.

Seien x und y die einander nächstgelegenen Grenzen der disjunkten Kontrollintervalle für A/π = 4R² am letzten Takt, x > y. Für eine gemeinsame Vorhersage mit höchstens relativem Fehler e müsste (1−e)x ≤ (1+e)y gelten. Damit ist e ≥ (x−y)/(x+y). Bereits nach Rundung dieser Schranke nach unten verbleiben auf beiden Stufen **mindestens 15 076 Millionstel** oder 1,5076 %. Dies umfasst keine Leser, die etwa zusätzlich die Höhe einer Ladung oder transversale Entfernungen kennen. Die Schranke allein schliesst 5 % Fehler nicht aus.

## 2. Eine geometrische Gegenprobe

Wir nehmen zwei synthetische sphärische Gebiete mit radialer Koordinate r zwischen 0 und 1, Zeit t zwischen 0 und 1,1 und einer mitbewegten Grenzspur bei festem r. Auf jeder Kugel ist B der Grosskreisumfang. In Einheiten mit Lichtgeschwindigkeit eins lautet das Linienelement

    ds² = −dt² + dr² + [B(t)/(2π)]² dΩ².
    B(t) = 12/(1+a t),   a = 0 oder 1/10.

Hier ist dΩ² das Linienelement der Einheitskugel. Das Gebiet ist ein Produkt mit einer Kugel an jeder radialen Stelle. Es hat kein modelliertes Zentrum. Diese Metriken sind unabhängige Testgeometrien, keine postulierten Lösungen der Einstein-Staub- oder X6-Gleichungen.

Die Zeit einer ortsfesten Uhr ist t. Für Punkte auf demselben Winkelstrahl ist Δt ≥ |Δr| notwendig, weil jede Winkelbewegung die Lichtlaufzeit nur verlängern kann. Diese Bedingung genügt auch, da man den Winkel festhalten kann. Der Beweis gilt bei beliebiger radialer Auflösung. Das Programm vergleicht beide Relationen bei neun Zeitschichten und 16 bzw. 32 gleichmässigen radialen Teilungen mit 6 372 bzw. 23 748 strikten Paaren je Geometrie.

Bei t = 0 sind beide Umfänge gleich. Bei t = 1 ist ihr Verhältnis 11/10. Dieselbe Ungleichung wie oben erzwingt dann für einen nur radialen Leser einen maximalen relativen Fehler von mindestens 1/21 beim Radius und **21/221 ≈ 9,50 % bei der Fläche**. Selbst eine bekannte Anfangseichung schliesst diese Lücke nicht. Das Argument betrifft Daten auf nur einem Winkelstrahl. Vollständige vierdimensionale Ordnungsdaten würden auch Winkelrichtungen abtasten.

## 3. Zusätzliche Messung entlang der Kugel

Zwei mitgeführte, synchronisierte Stationen besetzen einen von m gleichen Grosskreisabschnitten. Ein ideales, an die Oberfläche gebundenes Signal bewegt sich lokal mit Geschwindigkeit eins. Es nimmt keine Abkürzung durch das Innere. Ein solcher Führungsmechanismus, die Rundheit, das Winkelraster, eine absolute Zeiteinheit und die Schranke |B′| ≤ v = 6/5 sind Zusatzannahmen. Laufzeitverzögerungen, die Materialwirkung des Instruments und seine Herstellung sind hier nicht gelöst.

Für einen Start bei t und eine Laufzeit d gilt

    Integral von t bis t+d über ds/B(s) = 1/m.

Damit ist m d das harmonische Mittel des Umfangs im Laufzeitfenster. Es liegt zwischen dessen Minimum und Maximum. Für die gemessene Zeit l ≤ d ≤ h folgt ohne Kenntnis des Bewegungsverlaufs

    m l − v h ≤ B(t) ≤ m h + v h.
    R = B/(2π),    A = B²/π.

Die untere Schranke ist in sämtlichen Tests positiv. Der Leser erhält nur m, l, h und die Geschwindigkeitsgrenze. Die Zeit bestimmt bei c = 1 eine Länge. Bei doppeltem Zeitmass verdoppeln sich die Längen und vervierfachen sich die Flächen. Der Test prüft diese Skalierung für jedes Intervall.

Die simulierte Uhr grenzt d durch benachbarte Takte ein. Nur auf der Generatorseite wird die Ankunft mit m[(1+a t)d + a d²/2] ≥ 12 geprüft. Alle Rechnungen für die Schranken sind rational. Für π verwendet der Prüfer die Machin-Identität π = 16 arctan(1/5) − 4 arctan(1/239) und die alternierenden Reihen mit 20 und 21 Gliedern. Die Empfangsinformation ist erst **nach** der nominalen Messzeit verfügbar.

## 4. Auflösung

Alle 48 Kombinationen aus zwei Verläufen, drei Startzeiten, vier Winkelteilungen und zwei Zeittakten schliessen die wahre Fläche sowie den wahren Radius ein. Die Tabelle zeigt die grösste relative Intervallbreite (Obergrenze minus Untergrenze, geteilt durch Untergrenze) über beide Verläufe und alle drei Zeiten, auf ganze Millionstel nach oben gerundet.

| Abschnitte m | Zeitquantum 2⁻³⁰ | Zeitquantum 2⁻¹⁸ |
|---:|---:|---:|
| 256 | 18 928 | 19 111 |
| 1 024 | 4 699 | 5 420 |
| 4 096 | 1 174 | 4 045 |
| 16 384 | 296 | 11 825 |

Die Intervalle überlappen beim gemeinsamen Start und sind bei t = 1/8 und 1 in sämtlichen Varianten getrennt. Mit engerem Winkelraster sinkt die Zeit für die Bewegung während der Messung. Zugleich wächst der Beitrag m(h−l) der Quantisierung. Beim gröberen Zeittakt verliert deshalb die feinste Winkelteilung gegenüber der vorletzten an Präzision. Die Werte beschreiben deterministische Einschliessungen, keine unabhängigen Stichproben.

**Stand.** Das Messverfahren liefert einen bedingten Flächenleser für die synthetischen Gebiete. Die Winkelstationen sind nicht Teil der N6-Spuren. Die Messung wird daher für N9 und N12 nicht als vorhandene X6-Fläche eingesetzt. Die Verfeinerung des Winkelrasters ersetzt keine der vier Zähldichtestufen des P3-Vertrags.

[Prüfplan](Plan.md) · [Rechnung](test.py) · [Ausgabe](Lauf.txt) · [Frühere Flächenkontrolle mit Aussenstationen und Sehnen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/p3_schritt_3_flaeche_der_stauboberflaeche_v0_1)
