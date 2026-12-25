# N20 · Wo bleibt die Probe vom Rand?

**Die geometrische Fortsetzung ist in sämtlichen paarbaren Fällen eindeutig. Bei Gleichteilung auf alle Kinder verliert jeder dieser Ränder einen Teil seiner Proben.** Eine eindeutige Zuordnung allein sichert also keine materielle Identität.

## Sechs Schnitte, fünf geborene Trägerschichten

Aus [N15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fe8e857eb11959234d36003211a178ef446d8d51/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/pruefung/n15/Herleitung.md) übernehmen wir die Geburtsregel und aus [N17](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fe8e857eb11959234d36003211a178ef446d8d51/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/pruefung/n17/Herleitung.md) zwei Randdefinitionen. Ein Kreis mit m−d Orten hat einen angehängten Weg der Länge d. Für m aus 12, 24, 48, 96 und d von 0 bis m−4 gibt es 168 Fälle. Eine Kante in Schicht t gehört zum Rand Bₜ, wenn genau ein Ende innen liegt. Innen bedeutet für k = 0 Grad ungleich zwei, für k = 1 Grad grösser zwei. Die beiden ersten Schichten bilden zusammen die Saat. In jeder Folgeschicht verbinden wir genau die Kinder mit einem gemeinsamen direkten Elternort.

Jede Kante e hat ein einziges Kind x(e). Als Fortsetzungen kommen alle Kanten f aus Bₜ₊₁ mit x(e) in f infrage. Wir zählen durch vollständige Permutation die Bijektionen, die nur solche Fortsetzungen nutzen. Bei verschiedenen Anzahlen gibt es keine. Die Zahl der gesamten Verfolgungen ist das Produkt der Einzelzahlen, denn jede Paarung verbraucht genau den ganzen nächsten Rand. Die einzige leere Bijektion auf den vier Kreisen erzeugt keine Spur.

| Innen | Defekte ohne vollständige Paarung | Mit genau einer | Davon lokal eindeutig | Zahl der Spuren |
|---|---:|---:|---:|---:|
| Grad ≠ 2 | 35 | 129 | 129 | 516 |
| Grad > 2 | 32 | 132 | 132 | 396 |

In allen erfolgreichen Fällen hat jede alte Randkante genau eine Option, die Bilder sind verschieden und decken den nächsten Rand ab. Diese Regel benötigt bloss den bis dahin entstandenen Ausschnitt. Ob sie über die nächste Geburt hinaus gelingt, ist eine andere Frage. Bei m = 12, d = 6 gelingen anfangs vier Schritte, dann scheitern beide Definitionen. Die Zählung sagt auch nichts über beliebige Fortsetzungen jenseits der geprüften Höhe fünf.

Die beiden Definitionen können dieselben Träger auswählen. Aus jeder Kantenfolge der Höhen 0 bis 5 gewinnen wir die tatsächlich geborenen Kinder der ersten fünf Kanten. Das sind fünf Träger mit vier direkten Übergängen. Das Kind der letzten Kante läge ausserhalb des Datensatzes.

## Transport einer markierten Probe

Auf jedem Träger liegt eine eigene positive Probe. Testweise teilt er sie gleichmässig auf alle direkten Kinder auf. Für x = x(e) in Schicht t+1 beträgt der Anteil, der im nächsten Schritt auf Randträgern bleibt,

    q(x) = Anzahl der Kanten aus Bₜ₊₁ an x / Grad(x).

Denn jede anliegende Kante erzeugt genau ein direktes Kind. Die verlorenen Anteile liegen auf anderen Kindern der Gesamtschicht. Die Rechnung erfasst Herkunft und Verbleib einzelner Proben, auch wenn gleichzeitig fremde Proben von aussen in den Rand gelangen. Über die tatsächlich geborenen Träger gilt für beide Definitionen in **0 von 164** Defektfällen bei durchgehend vorhandenem Trägerrand die Bedingung q = 1 für alle Träger und Schritte. Dieser Test lässt auch Verzweigung innerhalb des Randes zu.

| Nur eindeutige Folgen | Übergänge mit q = 1 | Mit q = 1/3 | Insgesamt |
|---|---:|---:|---:|
| Grad ≠ 2 | 516 | 1 548 | 2 064 |
| Grad > 2 | 0 | 1 584 | 1 584 |

Beim zweiten Rand bleiben nach vier Schritten genau (1/3)⁴ = 1/81 jeder Anfangsprobe ohne Unterbruch auf der zugeordneten Spur. Spätere Rückkehr ausserhalb geführter Anteile ist damit nicht ausgeschlossen. Generell genügt bereits ein Kind ausserhalb des Randes, um den lückenlosen Verbleib einer positiven Probe bei **jeder** strikt positiven Aufteilung auf alle Kinder zu widerlegen. Der Zahlenwert 1/81 setzt die Gleichteilung voraus.

Zum Vergleich kann man in den eindeutigen Fällen die gesamte Probe dem zugeordneten Kind und allen anderen null geben. Entlang der geprüften Bijektionen ist das ein erhaltender, umbenennungskovarianter Transport. Er fordert eine selektive Weiterleitung. Die Ordnung gestattet beide Regeln und erzwingt daher für sich allein diese materielle Deutung nicht. Aus dem Versuch folgt kein Ausschluss anderer Materiemodelle.

## Kontrolle

[Plan](Plan.md) · [Programm](test.py) · [Daten und Laufprotokoll](Lauf.txt)

Das Programm vergleicht für alle 336 Randfolgen Schnittgrösse, Anschlussverluste und Existenz mit dem unabhängigen Paarungsverfahren aus N17. Es prüft die Relationen bei injektiver Umbenennung und aus 1 680 Schichtpräfixen. Die Rechnung verwendet nur Mengen, ganze Zahlen und rationale Brüche. Jede Zeile im Protokoll gibt m, d, k, die sechs Randzahlen, fünf Paarungszahlen, fünf Kennzeichen für lokale Eindeutigkeit und vier Bereiche der Einzelanteile q an. Ein Strich steht für eine leere Trägerschicht.

Aufruf im Studienpaket mit Python 3.12 und der Standardbibliothek über `python3 -IBS n20/test.py`. PASS bezeichnet die interne Prüfung einschliesslich der Gegenbeispiele. P3 bleibt auf HOLD.
