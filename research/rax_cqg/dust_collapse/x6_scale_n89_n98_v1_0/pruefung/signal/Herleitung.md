# N91, N93–96 · Zwei Stationen an derselben Gabel

## Was eine eindeutige Vorhersage leisten müsste

Wir halten die komplette N86-Gabel samt allen Randzeiten fest. Über der Gabel sollen zwei baugleiche Stationen Pulse austauschen. Kann man die Folge der Empfangszeiten aus der Gabel berechnen, ohne festzulegen, wie Signale zu den Stationen gelangen? Zur Prüfung konstruieren wir drei Fortsetzungen. Sie erfüllen dieselben hier variierten Feldgleichungen an F und an sämtlichen Gewichten ab F. Die übrigen Zeiten sind vorgeschrieben und haben offene Reaktionen. Die drei Fortsetzungen haben je gleich viele Ereignisse. Eine Vorhersage aus der Gabel allein müsste in allen drei Fällen übereinstimmen.

## N91 · Eine gemeinsame Geschichte mit begrenzter Stationarität

Verwende den [Stamm aus N86](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n86_87/Herleitung.md). Die markierte Zusatzregel zieht bei F die Armzahl m = 1, 2, 3 mit Wahrscheinlichkeiten p/2, 1−p, p/2. Hier ist p die Streuwahrscheinlichkeit, verschieden vom Perkolationsparameter in N89. Die Arme haben garantiert je vier Orte mit Zeiten 4 bis 7. Der Plan in [N89](../wachstum/Herleitung.md) erlaubt die Vorausberechnung von X. Alternativ wertet man X erst am vollständigen Abschluss aus. Kein Einfrieren einer erneut optimierten Uhr auf allen früheren Schnitten wird verlangt.

Beide Startorte A₀ und B₀ haben alle Armenden als Eltern. Der gemeinsame Abschluss ist als solcher markiert. Die Ketten A und B zählen nach demselben Rezept n = 0 bis 14. Die festen Feldzeiten sind tₙ = 7+(n+1)/16, beiderseits gleich. Der Schritt 1/16 ist für dieses endliche Beispiel gewählt. Die Anzeige zählt zunächst die eigenen Kettenschritte. Sie braucht nach dem gemeinsamen Start keine Fernsynchronisation. Eine Zuordnung zu Sekunden oder zur Eigenzeit einer Metrik liegt nicht vor.

Jeder Stationsort hat seinen Vorgänger auf seiner Kette und erhält zusätzlich die unten festgelegten Querbeziehungen. Die Vorschrift kann bei jedem Sendeort ein Ziel am anderen Zähler vormerken. Jeder Pfeil führt zu einem höheren Index. Die Konstruktion hat deshalb eine kausale Reihenfolge. Nach dem ersten Querempfang haben die Stationen weiterhin identische Vergangenheiten bis auf ihre Vertauschung. Die Relation ist die transitive Hülle. Gleichzeitige Orte lassen sich in beiden Reihenfolgen hinzufügen. Allgemeiner verändert kein Tausch unvergleichbarer Geburten die Vorgängermengen oder die Anzeigen. Man kann für einen vorgegebenen endlichen Plan alle linearen Erweiterungen gleich gewichten, indem man die Zahl der Restfolgen nach der Wahl durch die Zahl vor der Wahl teilt. Diese Zählung wäre eine globale Vorschrift zur Nummerierung. Das Messmodell verwendet nur die partielle Ordnung.

### Wirkung am verlängerten Graphen

Im [N80-Ansatz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md) zählt das offene Intervall zwischen F und jedem Stationsort mindestens vier Ereignisse. Somit ist jeder direkte Koeffizient von F zu den Stationen null. Auch die älteren Spalten bleiben unverändert. Die stationäre Gleichung für X ist weiter exakt die Kubik aus N86. Selbst bei unverändertem X können die neuen Gewichte von der Zahl der Arme abhängen. Insbesondere gilt am Start U₀ = w₀/k = 137/2 − 137m/8. Deshalb endet der Positivitätstest bei m = 3.

[test.py](test.py) bildet alle Intervalle aus der Ordnung. Für m = 1,2,3 und drei Verzögerungen prüft er die gesamte Reaktion an F an vier rationalen X-Werten. Diese genügen für das kubische Polynom. Alle Stationsgewichte sind unabhängig von X. Ihre kleinste skalierte Gewichtung ist 137/8. Alle Gewichte ab F erfüllen 0 < w < 1 an der Lösung, für die alten Spalten siehe N86. Die schon vorliegenden Werte am Horizont 10 werden mit denen am Horizont 14 verglichen.

## N93 · Abstände zweier Pulse

Für beide Richtungen setzen wir einen Kontakt vom Ort n zum jeweils anderen Ort mit Index

    f(0) = 3,    f(n) = n+d für n ≥ 1,    d ∈ {2,3,4}.

Kontakte ausserhalb des Horizonts bleiben ausstehend. Die Funktion ist monoton nicht fallend. Jeder Umweg über spätere Sendeorte trifft frühestens bei f(n) ein. Kein zusätzlicher Querwechsel kann einen früheren Empfang erzeugen. So lässt sich f als erster erreichbarer Gegenort aus der Ordnung zurücklesen. Der Test benutzt unterscheidbare Pulse an 0, 2, 4. Bei d = 2 hätten 0 und 1 dasselbe erste Ziel, daher verwenden wir keine Folge ununterscheidbarer Pulse an jedem Ort. Das unverfälschte Lesen und sofortige Spiegeln eines markierten Pulses beim ersten Kontakt sind Annahmen. Es gibt bisher weder einen Feldpropagator für Licht noch eine Modellierung der Signalenergie.

Wir definieren Z als Empfangsintervall geteilt durch Sendeintervall, also ν_send/ν_empf für die mittlere Pulsrate über das Paar. Der relative Frequenzfaktor am Empfänger ist 1/Z. Die Werte sind endliche Differenzen, keine Ableitung einer Wellenphase.

| d | Empfangsindizes | Z für 0 → 2 | Z für 2 → 4 | Echoindizes |
|---:|---|---:|---:|---|
| 2 | 3, 4, 6 | 1/2 | 1 | 5, 6, 8 |
| 3 | 3, 5, 7 | 1 | 1 | 6, 8, 10 |
| 4 | 3, 6, 8 | 3/2 | 1 | 7, 10, 12 |

Das zweite Paar liefert stets dieselbe Rate. Beide Richtungen liefern dasselbe Ergebnis. Ein Sprung in der Laufzeit kann daher vorübergehend eine relative Frequenzänderung vortäuschen, obwohl beide Zähler pro Schritt gleich weit laufen. Die [zweite Ablesung](../ablesung/Herleitung.md) verändert bei d = 3 allein die Uhrregel.

## N94–95 · Echo und Reaktion auf die Streuung

Analog zur [Radarzeitmessung bei Perlick](https://arxiv.org/abs/0708.0170) verwenden wir D(n) = [f(f(n))−n]/2 in lokalen Takten mit Mittelpunkt [f(f(n))+n]/2. Der Code verfolgt beide Wege separat. Ohne physische Signalausbreitung sind dies halbe Laufzeiten. Für zwei Pulse erhalten wir D(0) = (3+d)/2 und D(2) = d.

Als zusätzliche lokale Vorschrift nach vollständig bekanntem Armabschluss setzen wir d = 3+s·1{m ≠ 2} mit s fest aus −1, 0, +1. Dies kann über die Armzahl entschieden werden. Die Abfrage X ≠ 0 wäre hier äquivalent. Damit folgt weder die ausschliessliche Vermittlung über X noch eine Wirkung auf die Geometrie.

    E Z = 1+s p/2,      E(1/Z) = 1−p+2p/(2+s),
    E D(0) = 3+s p/2,  E D(2) = 3+s p.

Der Test zählt alle drei Armzahlen für alle drei Regeln und 101 p-Werte exakt aus. Bei p = 0 fallen die Regeln zusammen. Bei p = 1 hat jede Gabel entweder einen oder drei Arme und denselben d innerhalb einer Regel. Bei identischer Verteilung von X kann die relative Pulsrate somit reproduzierbar steigen, gleich bleiben oder fallen. Die Regel erzeugt diesen Unterschied. Bei festem d hängt der Zählervergleich überhaupt nicht von m ab. Auch eine Ausleseverzögerung in einem festen Kanal kann dieselben Pulsindizes erzeugen. Etwa kann ein Kanal mit zwei Schritten Laufzeit den ersten Puls einen Schritt und alle folgenden d−2 Schritte puffern. Für das Echo wäre das entsprechende Protokoll auch an der Gegenstation nötig.

## N96 · Was die Schnittbilanz noch zulässt

Mit Rᵢ/k als skalierter Zeitreaktion aus den Spalten ab F trägt jedes Paar i vor j den Wert cᵢⱼ(tⱼ−tᵢ)Uⱼ am früheren Ort und sein Negatives am späteren. Über die abgeschlossene Gabel summiert bleiben nur die Beiträge zu den Stationen. Der [Lauf](Lauf.txt) prüft die Summe und den Schnitt. Bei m = 2 ergibt sich für jedes d exakt −704157/512. Die Randreaktionen der letzten Stationsorte sind hingegen verschieden und ungleich null. Die gleiche eingehende Schnittsumme wählt hier keine der drei Ausgaben. Sämtliche Stationszeiten werden gehalten. Die Haltekräfte, Energie der Pulse und die physische Rückwirkung der Messung sind offen. Eine vollständige freie Lösung für zwei Detektoren wird nicht behauptet.
