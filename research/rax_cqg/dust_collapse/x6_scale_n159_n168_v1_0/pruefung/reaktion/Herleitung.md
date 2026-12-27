# N159 und N160 · Wann wird eine Spitze frei?

[Prüfer](test.py) · [Lauf mit rationalen Intervallen](Lauf.txt) · [Gabel aus N146](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0/pruefung/rand/Herleitung.md) · [Drei Matrizen aus N154](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n149_n158_v1_0/pruefung/auswahl/Lauf.txt)

**Ergebnis.** Bei unveränderten alten Uhren genügt pro Spitze eine Kette mit zwei weiteren Orten, um ihre Reaktion auf null zu bringen. Ein einzelner neuer Ort reicht für diese Aufgabe nie aus. Der Preis der Konstruktion sind neue Randbedingungen und geänderte Lasten an alten Uhren. Die vormals gleichen Lasten der Varianten I, II und III lassen sich danach an A₈ unterscheiden. Die Wahl des Anbaus, des ersten Abstands und der Prüfuhr ist explorativ.

## N159 · Identität und drei Zeitpunkte

Wir betrachten endliche, vergangenheitsabgeschlossene Präfixe. Bei einem beliebigen Ausschnitt und von aussen eingehenden Kopplungen blieben die Gegenbeiträge ausserhalb. Sei n die Zahl strikter Zwischenorte, c(n) der Reihe nach 1, −9, 16, −8, danach null, z = 1062/137 und Dⱼ = Σᵢ c(nᵢⱼ)(tⱼ−tᵢ)² über strikte Vorgänger. Die Wirkung hat Einzelterme

    Lⱼ = 1024(wⱼ−1/8)² − wⱼ(19+zDⱼ)/2.

Jedes freie Gewicht erfüllt stationär wⱼ = (531+zDⱼ)/4096, also Lⱼ* = 16−1024wⱼ². Die vier Stammgewichte bleiben 1/8. Wir verwenden R = ∂S/∂t, also z mal die in [N68](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1a6964dd74473bd2c0246b1a43457fbe69f52517/research/rax_cqg/dust_collapse/x6_scale_n66_n72_v1_0/pruefung/n68/Herleitung.md) normierte Reaktion. Die Ableitung stationärer Gewichte fällt durch ∂Lⱼ/∂wⱼ = 0 weg.

Beim Anfügen eines maximalen e enthält kein altes Intervall den neuen Ort. Eingefrorene alte Zeiten geben daher ΔS = Lₑ und für Vorgänger k

    ΔRₖ = zwₑ c(nₖₑ)(tₑ−tₖ),    Rₑ = −Σₖ ΔRₖ,
    Σₖ tₖ ΔRₖ + tₑ Rₑ = −zwₑDₑ.

Alle übrigen alten Änderungen sind null. Gemeinsame Zeitverschiebung erhält die Wirkung. Die Summenbilanz gilt schon ohne Gleichgewicht.

Sei B die gleichbleibende Menge der alten Randuhren, I die übrigen alten Uhren und J = Σ über I der unmittelbaren Änderungen. Vor dem Anbau seien die I-Uhren stationär. Sofort danach springt die Summe über B um −(J+Rₑ). Erreicht man anschliessend Stationarität auf I und e, ändert sich die Randsumme bei dieser Nachstellung um +(J+Rₑ), insgesamt also um null. Das setzt die Existenz einer Nachstellung voraus. Die einzelnen Randreaktionen können sich ändern.

Kontrolle mit vier alten Randorten a vor b vor zwei unvergleichbaren Orten c und d bei Zeiten 0, 1, 3/2, 3/2. Für eine neue Spitze über beiden bei Zeit u ist Σ c(n)(u−tᵢ) = 10u−19. Bei u = 2 springt die Randsumme um 53z²/4096. Bei u = 19/10 ist die Spitze stationär und die Gesamtänderung der Randsumme verschwindet. Die Einzeländerung an a bleibt von null verschieden.

### Gabel aus 23 alten Orten und 18 unvergleichbaren Spitzen

Auf die festen Zeiten −5/4, 0, 1, 2 folgen F bei 3 und zwei Arme A und B mit Zeiten 4 bis 12. Frei sind F, A₁, B₁. Spitze e bei Zeit 13 hat Eltern Aᵢ und Bⱼ mit i,j zwischen 5 und 9. Setze a = 10−i, b = 10−j. Die vier beitragenden Abstände je Arm sind u bis u+3 mit u = a oder b. Ihr erstes gewichtetes Moment ist

    u−9(u+1)+16(u+2)−8(u+3) = −1.

Der früheste gekoppelte Armrang ist 2. Daher gilt J = 0 an den drei freien Uhren und Rₑ = 2zwₑ > 0 für jede Spitze. Alle drei Matrizen liefern Σ Rₑ = 810z²/4096. Das Ergebnis ist unabhängig von der Einfügungsreihenfolge. Auch bei Verschiebung von e ändern sich die beiden ersten Momente nicht, solange die gekoppelten alten Zeiten fest bleiben. Ein positives Gewicht schliesst dann eine freie Spitze ohne Nachfolger aus.

## N160 · Eine minimale lokale Ergänzung

**Klasse.** Alle bisherigen Zeiten und Ordnungsbeziehungen bleiben erhalten. Die neuen Gewichte sind stationär, strikt zwischen 0 und 1. Die Zeiten sind entlang jeder Relation strikt zunehmend. Ohne weiteren Ort bleibt Rₑ positiv. Ein einziger Anbau ist entweder unvergleichbar mit e oder ein direkter Nachfolger von e und liefert dann einen positiven Beitrag. Zwei unvergleichbare direkte Nachfolger helfen ebenso wenig. Erforderlich ist mindestens ein Zwischenort für einen negativen Beitrag. Dies ist eine minimale Zahl für die Entlastung einer Spitze. Die Gesamtzahl für die gleichzeitige Entlastung bei gemeinsam genutzten Nachfolgern wird nicht minimiert.

**Konstruktion.** Jede Spitze erhält eine eigene Kette e vor f vor g. f hat nur e und g nur f als direkten Vorgänger. Setze t_f = 13+x mit x = 1/64 und t_g = 13+y. Für die normierten Gewichte U,V,W von e,f,g in Einheiten z/4096 ergibt die Intervallzählung

    U = 69/2−2(a+b),
    V = 73/2−a²−b²−2(a+b)x−x²,
    W(y) = 73/2+(y−x)²−9y²+8[(a+y−1)²+(b+y−1)²].

Denn je Arm liefert f die Koeffizienten −9,16,−8 ab dem Elternort, g nur 16,−8. Bei f ist der Armbeitrag zu D gleich −(u+x)²−16 und bei g gleich 8(u+y−1)²−16. Hinzu kommen die Beiträge der neuen Kette.

Für a²+b² ≥ 73/2 ist V bei jedem x > 0 negativ. Diese drei ausgeschlossenen Paare (4,5), (5,4) und (5,5) kommen in keiner der drei Matrizen vor. Für alle übrigen 22 geordneten Paare prüft das Programm bei x = 1/64 exakt

    0 < U,V < 35,    36 < W(x) < W(1/4) < 221,    221z/4096 < 1,
    B(y) = 2U+xV−9yW(y),    B(x) > 0 > B(1/4).

W′(y) = 16y−2x+16(a+b−2) ist für y ≥ x strikt positiv. B fällt dort streng. Die eindeutig bestimmte Nullstelle im offenen Intervall (x,1/4) definiert die letzte Uhr. Der Randpunkt y = x dient nur als Polynomwert. Der Prüfer halbiert 48-mal rational und zertifiziert die entgegengesetzten Vorzeichen an den beiden Enden jedes Intervalls der Breite unter 2⁻⁵⁰. Die exakte Stationarität folgt aus der Nullstellendefinition.

**Weitergabe.** In Einheiten s = z²/4096 sind nach beiden Anbauten

    Rₑ/s = B(y) = 0,
    R_f/s = V(a+b+x)+W(y)(y−x) > 0,
    R_g/s = −W(y)[8(a+b−2)+8y−x] < 0.

Die drei freien alten Uhren bleiben unbelastet. Bei 18 getrennten Ketten sind also alle 18 früheren Spitzen gleichzeitig frei, während die 36 neuen Orte als Randuhren gehalten werden. Der Prüfer erzeugt die 77 Orte aus direkten Vorgängern und zählt alle Intervalle neu. Er schliesst jede einzelne Reaktion im Betrag unter 1000 in Modellgrössen ein. Für alte Vorgänger p ist W(y)(13+y−t_p) positiv und steigend. Die Endpunkte begrenzen deshalb jeden neuen Paarterm, auch bei negativem Koeffizienten nach Vertauschung der Grenzen. Für den neuen Ort g ist die obige Reaktion fallend. Die Summenintervalle aller Terme schliessen den gemeinsamen Nullstellenvektor ein.

### Die Last an A₈ trennt nun alle drei Varianten

Gegenüber dem Zustand mit 41 Orten gilt für die Matrix M der Häufigkeiten, wobei V, W und y zum jeweiligen Elternpaar gehören,

    ΔR_A8 / s = Σ_{i≥8,j} Mᵢⱼ [ c(i−7)(2+x)V + c(i−6)(2+y)W(y) ].

| Variante | Garantiertes offenes Intervall für ΔR an A₈ |
|---|---:|
| I | (131, 132) |
| II | (167, 168) |
| III | (138, 139) |

Der Prüfer schliesst die einzelnen Änderungen vor dieser groben Auswärtsrundung auf Breite unter 10⁻⁹ ein. Die Abstände zwischen den drei möglichen Werten sind grösser als sechs. Bei einem absoluten Fehler bis drei **auf die Differenz** genügen daher die drei erweiterten Intervalle zur Zuordnung.

**Grenze.** Das Rezept verwendet nur die Elternabstände der jeweiligen Spitze, den gesetzten ersten Abstand und die vorgegebene Form des Anbaus. Es gibt keine zeitabhängige Bewegungsgleichung, welche diese Wahl hervorbringt. Eine stationäre Randreaktion ist weder der Nachweis einer physikalischen Kraft noch ein Signal an einen vergangenen Ort. Die Kosten des Haltens und eine kausale Realisierung der Auslese bleiben offen. Eine erneute dynamische Einstellung wurde nicht simuliert.
