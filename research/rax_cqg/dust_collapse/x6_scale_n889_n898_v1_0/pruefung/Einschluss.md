# N892 · Drei gekoppelte Baugruppen und zwei lokale Differenzen

[Festlegung](Pruefplan.md) · [Mechanik](Algebra.md) · [Taylorrechnung](paar.py) · [Daten](paar.json) · [Gegenrechnung](Probe.md)

## Was tatsächlich gerechnet wurde

Unverändert übernommen und erneut ausgeführt sind die vier Module motor, kontrolle, fehler und dritte mit ihren Daten aus [#692](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/ede11a0331ef4ed4cf12a2391cbaf8dbcd655aae/research/rax_cqg/dust_collapse/x6_scale_n879_n888_v1_0/pruefung). dritte dient ausschliesslich der früheren Kontrolle N886. Die neue Recheneinheit ist die freie Vergleichsmechanik. Ihre Kräfte sind intern. Der ideale Abgriff übt keine Kraft auf die gelesenen Uhren aus.

Die Tabellen entstehen einerseits durch direkte Aufzählung nichtnegativer 3×3-Matrizen mit Zeilen- und Spaltensumme drei, andererseits durch Summen dreier Permutationsmatrizen. Die Zerlegung folgt durch wiederholte Anwendung des Heiratssatzes auf den regulären bipartiten Multigraphen. Von 55 × 84 Kontaktwahlen kollidieren 4324 mit den beiden vorgeschriebenen C-Enden. Kopien zählen einzeln. Die 72 Umbenennungen transportieren die C-Enden und erhalten Zugehörigkeit und Vielfachheit für 332 640 Wahlen.

Die drei ausgewählten X sehen dieselben beiden Zweigtypen. Bei Z und den ersten Schiebern zählen die Häufigkeiten der sechs Enden. Die Zahl zusätzlicher Zwischenorte eines Stammvorgängers hängt nur von diesen Häufigkeiten ab, da jeder Kontakt je Seite genau einen Zweig trifft. Damit ergeben sich 16 Häufigkeitslisten und nach Sortierung drei dynamische Profile. Die zwei zusätzlichen C-Enden zählen dabei als Nullhäufigkeiten. Die Klassen 0, 1 und 2 gemeinsame Eltern mit 232, 48 und 16 Fällen dienen zum Ergebnisvergleich. Der Mechanismus hat keinen Zugriff auf die Klasse. Der Graph wird mit den Bewegungshüllen auf allen 296 Eingaben geprüft. Eine unabhängige Rechnung baut ihn je Häufigkeitsliste neu auf.

Der Graph ist gegenüber N883 unverändert. Die 118 abgeschirmten Orte, die 36 Zielorte und die zwei weiteren geschützten Orte erhalten keine neuen Beiträge. Die exakten Zielgleichungen setzen die frühere Stammpräparation voraus. Die Schieber tragen die Eingangsspalten. Die Ausgänge bestimmen die Nachfolger. Auch ihre Diagnosegewichte werden geprüft. Die festen 198 Stammorte liefern die negativen inneren Reaktionen, nur bei vorgegebenem Z kommt dessen Haltekraft hinzu. Beide Lastarten bleiben einzeln unter 22 325. Die früheren Nennboxen umfassen die gestörten Lagen, wie fehler.py prüft. Die sechs ungewählten Kontakte dürfen unabhängig um T schwingen. Ihr Radius bleibt unter 2·10⁻⁶.

## Einschluss im Kontinuum der Hilfszeit

Der Kern rechnet auf dem Raster 10⁻⁵² mit Rundung nach aussen. Auf jedem der 16 Schritte der Länge h = 1/1600 wird um die Eingangsbox ein Streifen mit Radien aus pair bzw. solve gelegt. In jeder Zeile ist h mal das Supremum des Betrags der rechten Seite auf der erweiterten Box kleiner als der Radius. Dies schliesst einen ersten Austritt aus. Das polynomiale Feld hat eindeutige lokale Lösungen, die sich so bis 0,010 fortsetzen lassen.

Die Koeffizienten vom Grad n+1 entstehen jeweils aus dem Grad n der rechten Seite durch Division durch n+1. Produkte verwenden Faltungen. Grad 1 bis 7 werden auf der Eingangsbox bestimmt. Grad 8 auf der erweiterten Box schliesst wegen der Autonomie alle Zwischenstellen des Taylorrestes ein. Horner-Auswertung über den Schritt bzw. am Endpunkt liefert Röhre und neue Eingangsbox. Die Darstellung einer Dreiergruppe durch ein Intervall verlangt bei Störungen keine Gleichheit. Die Summe von drei unabhängig eingeschlossenen Produkten liegt im Dreifachen desselben Produktintervalls. Das gilt auch für jede Faltung und jeden einzelnen eigenen Kraftterm.

Für die Auslese integriert der Rechner die Änderung ab der tatsächlichen Anfangslage. Er subtrahiert die beiden Reihen einschliesslich der Restintervalle vor der Zeitauswertung. Dasselbe Verfahren gilt für D_W+D_Y und D′_W+D′_Y, die bei entgegengesetzten Zeichen den orientierten Zuwachs angeben. Die letzten acht abgeschlossenen Schritte decken das gesamte Fenster. Auch der Abstand der Vorgaben 100 und 50 wird vor der Hüllenbildung je Schritt gebildet, mit zwei unabhängig gestörten Vergleichseinheiten.

## Resultate

nominal bezeichnet die Nennpräparation, shared die identische N885-Störung in allen drei Gruppen bei ungestörter Mitte und box den unabhängigen Fehlerbereich. A folgt für identische Starts exakt aus der Eindeutigkeit in [Algebra.md](Algebra.md). Im Nullversuch des Nennstarts und des untersuchten Gleichtakts verschwinden die physikalischen Differenzen exakt. Die Tabelle zeigt abgerundete Betragsuntergrenzen für box in Millionsteln vor der Messung.

| Versuch | W | Y | Zeichen von Y |
|---|---:|---:|:---:|
| β = −50 | 1,254 | 1,148 | − |
| β = 50 | 1,254 | 1,148 | + |
| β = 100 | 2,680 | 3,427 | + |
| C, 232 Nein | 2,057 | 2,424 | − |
| C, 48 Ja | 1,108 | 0,907 | + |
| C, 16 Ja | 2,627 | 3,334 | + |

Die Geschwindigkeitskontraste haben die entsprechenden Vorzeichen mit Betrag über 0,000978 und 0,001573. Die Z-Trennung bleibt über 0,0005. Der maximale Fehler der beiden Anzeigen zusammen mit den Startspeichern und der Rechnung ist 2,3·10⁻⁷ vor dem Zeitversatz. Für den Versatz gilt der Mittelwertsatz mit der eingeschlossenen Vergleichsgeschwindigkeit. Insgesamt genügt als obere Schranke 0,235 Millionstel bei W und 0,258 bei Y. Bei direkter Differenzmessung sinken beide Werte um 0,1 Millionstel. Die maximale Beschleunigung der gelesenen Vergleichsuhren liegt unter 24. Bei der Impulskontrolle bleiben daher selbst mit Versatz und zwei Messfehlern weniger als 2,73·10⁻⁵ Fehler. Die Vorzeichen der Nichtnullfälle bleiben sicher.

Für die Nullanzeige ist die Lage anders. Bereits mit simultaner Messung am tatsächlichen Nullwert sind +10⁻⁷ und −10⁻⁷ für die beiden Anzeigen und entgegengesetzte Speicherfehler von je 10⁻⁸ zulässig. Zusammen ergeben sie bis zu 0,22 Millionstel ohne Rechenfehler. Entscheidend ist der **mechanische** Zeuge one_side. Bei konstantem Z und der N885-Störung im Signalarm allein liegt D_Y bei 0,005 in [−0,399684516 / −0,399684506] Millionsteln. Das verletzt die Neutralität sogar bei idealer Messung. Beide Rechnungen schliessen diesen Wert unabhängig ein.

Am W-Ausgang beträgt der Abstand zwischen +100 und +50 auch unter unabhängigen Störungen über 1,082 Millionstel. Am Y-Ausgang sind physikalisch über 0,017 Millionstel garantiert. Die [ergänzende Gegenprobe](Zeugen.md) zeigt, weshalb das mit Messfehlern nicht genügt. Der nominale und der festgelegte gleich gestörte Versuch erfüllen den zeitgleichen mechanischen Zuwachs bei allen Nichtnullsignalen. Die gesamte unabhängige Box sichert ihn nur für die Geschwindigkeit. Eine überlappende Hülle ist kein Gegenbeweis.

## Ergänzende Folgerungen nach Sichtung der Daten

[folge.py](folge.py) untersucht zwei Punkte innerhalb derselben vorab festgelegten Fehlerbox. Diese explorativen Folgerungen ändern weder Kandidat noch Entscheidungskriterien.

1. Bei einem gemeinsamen Elternort erhält der Signalarm die Startgeschwindigkeiten (w′,c,y′) = (η,−η,−η), beide Vergleichsgruppen die umgekehrten Werte. η = 10⁻⁵, alles andere nominell. Bei 0,005 ist D_W rund −1,18647 und D_Y rund +1,15776 Millionstel. Die Antwort stimmt, aber der Betrag sinkt um mehr als 0,02870 Millionstel.
2. Bei konstantem Z starte der Signalarm mit (w′,c) = (−η,η), beide Vergleichsgruppen umgekehrt. Bei 0,010 liegt D_Y über 3,2391 Millionsteln. Werden diese Startfehler gemeinsam stetig von null bis zum angegebenen Wert skaliert, nimmt D_Y nach stetiger Abhängigkeit und Zwischenwertsatz auch den Wert des nominellen Ja-Falls mit einem Elternort bei 0,005 an (rund 2,05773 Millionstel). Das schliesst selbst bei fehlerfreier Messung eine universelle Unterscheidung von Null und Ja durch **einen einzelnen zeitlosen D_Y-Wert** aus. Messpaare, Zeitreihen und andere Mechanismen sind davon nicht erfasst.

## Datenformat

groups enthält in Profilreihenfolge die drei Vorgaben, die Nullkontrolle und C. Je sechs Intervalle stehen für D_W, D_Y, beide Geschwindigkeitsdifferenzen und die beiden Summen. gap vergleicht +100 mit +50. tube enthält d,d′ und je Arm u,w,s,r,y, die fünf Geschwindigkeiten, c,Ω,Q. Anschliessend folgen je Arm R, beide Wandlerkräfte, die fünf Gesamtkräfte, Gegenkraft, Drehmoment, Wärmefluss, drei skalierte Gewichte und fünf Ordnungsabstände. end enthält den Endzustand. Die Werte der Zusatzmechanik sind lokale mechanische Grössen. Sie erweitern die Ordnung um keine Graphorte.
