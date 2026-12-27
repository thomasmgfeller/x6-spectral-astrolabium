# N89–90 · Wann kann die Gabel ihren Uhrwert kennen?

**Ergebnis.** Eine normierte Standardregel kann die untersuchten Gabeln erzeugen. Im unten definierten Versuch liegt die bedingte mittlere Armzahl für jeden Parameter unter 1,0016. Der Mittelwert zwei aus N86 ist daher eine zusätzliche Präparation. Eine Uhr, die schon an der Gabel denselben Wert für alle noch offenen Fortsetzungen festschreibt, verfehlt in mindestens einer davon den stationären Wert um mehr als 0,0045 in den Einheiten von X.

## N89 · Vergleichsgesetz für das Wachstum

Wir übernehmen die klassische transitive Perkolation von [Rideout und Sorkin, Abschnitt 2 und S. 7 der PDF](https://arxiv.org/pdf/gr-qc/9904062#page=7). Die Wirkung [N80–82](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n80_82/Herleitung.md) regelt Felder bei gegebener Ordnung. Sie schreibt weder diese Wahlen noch den Parameter p vor.

Bei n alten Ereignissen wählt ein neues jedes alte unabhängig mit Wahrscheinlichkeit p zwischen null und eins. Die gewählten Ereignisse und ihre Vorgänger bilden die Vergangenheit D des neuen. Es entsteht keine neue Relation zwischen zwei alten Ereignissen. Für jede nach unten abgeschlossene Menge D gilt mit b maximalen Elementen in D und q = 1 − p

    P(D | bisherige Ordnung) = p^b q^(n−|D|).

Alle Maxima müssen gewählt werden, alle n−|D| fremden Ereignisse müssen fehlen. Die übrigen Wahlen sind frei. Normierung folgt durch Zerlegung aller Teilmengen nach D. Das Produkt entlang einer bestimmten natürlichen Nummerierung der Endordnung ist p^L q^I, wobei L die Anzahl der direkten Kanten und I die Zahl unvergleichbarer Paare ist. Jedes solche Paar zählt genau einmal, sobald sein zweites Ereignis entsteht. Bei festem Anfang zählen nur neue Beiträge. Damit stimmen die Pfadgewichte bei Umbenennung und bei Änderung der zulässigen Reihenfolge überein. Für die Wahrscheinlichkeit einer unbeschrifteten Ordnung ist zusätzlich die Zahl verschiedener natürlich nummerierter Ordnungen nötig.

### Konkretes Experiment

Ausgangspunkt ist die feste Kette der vier alten Orte bis einschliesslich ihrer anschliessenden Gabel F, insgesamt fünf Orte wie in [N86–87](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/28f553eccdc8f30f54a402ef339e6c7cf33ef6cf/research/rax_cqg/dust_collapse/x6_scale_n80_n88_v1_0/pruefung/n86_87/Herleitung.md). Die Uhr an F ist noch unbekannt. Nach vier weiteren Ereignissen beenden wir die Beobachtung mit Wahrscheinlichkeit 1/3, nach acht bei Fortführung mit 1/2 und nach zwölf sicher. Die Stoppmünzen sind unabhängig vom Wachstum. So hat jedes der drei Fenster dieselbe Wahrscheinlichkeit. Der Versuch ist explorativ. Das Fenster zählt Geburten und beschreibt keine physikalische Zeit.

Wir wählen nachträglich nur Fälle aus, in denen alle neuen Ereignisse genau m voneinander getrennte Viererketten oberhalb F bilden. Diese Bedingung E umfasst je nach Fenster m = 1, 2, 3. Mit benannten Armen gibt es (4m)!/(4!)^m Reihenfolgen. Jede Vertauschung ganzer Arme ergibt dieselbe natürlich nummerierte Relation. Folglich zählen wir nach Division durch m! genau 1, 35 und 5775 verschiedene Relationen. Die 4m neuen direkten Kanten sind nötig, zwischen jedem Paar verschiedener Arme bleiben 16 Paare unvergleichbar. Mit Cₘ als Anzahl der Relationen gilt

    Wₘ = Cₘ p^(4m) q^(16 binom(m,2)),
    P(E) = (W₁ + W₂ + W₃)/3,
    P(M=m | E) = Wₘ/(W₁ + W₂ + W₃).

Der gemeinsame Faktor 1/3 vermeidet, dass wir überlappende Anfangsstücke verschiedener Länge als getrennte Ergebnisse desselben Laufs zählen. Bei p = 1/2 tritt E in rund 2,08 Prozent der Versuche auf. Die bedingte mittlere Armzahl beträgt rund 1,0000334.

Für **jedes** 0 < p < 1 folgt

    E[M | E] − 1 < W₂/W₁ + 2 W₃/W₁
                 = 35 p⁴ q¹⁶ + 11550 p⁸ q⁴⁸ < 0,0016.

Die beiden Terme erreichen ihre Maxima bei p = 1/5 bzw. 1/7 durch Differentiation. Auch bei abnehmenden positiven Fensterwahrscheinlichkeiten bleibt die obere Schranke erhalten. Andere Wachstumsregeln oder eine starke Bevorzugung später Fenster sind nicht erfasst. Die Zeitvorgaben der Viererketten bleiben externe Randdaten. Die Bedingung E wählt nur die Ordnung aus.

## N90 · Welche Aufzeichnungen überstehen jede Fortsetzung?

Eine an einem gegebenen Anfangsstück exakt zu speichernde Endgrösse muss auf allen noch möglichen vollständigen Geschichten dieses Anfangsstücks denselben Wert haben. Das ist auch hinreichend für eine mathematische Zuordnung zum Anfangsstück. Eine physische Speichervorschrift folgt daraus noch nicht. In der Perkolation bleiben die vergangenen Relationen und jede ausschliesslich aus der eigenen Vergangenheit gebildete, unverändert ausgewertete Aufzeichnung erhalten.

Bei E können die ersten vier neuen Ereignisse genau eine abgeschlossene Kette bilden. Vor der ersten Stoppmünze sind weiterhin alle drei endgültigen Armzahlen möglich. Die anderen Arme lassen sich vollständig später anfügen. Jede dieser Folgen hat positives Gewicht. Schon beim früheren F sind die Fälle ununterscheidbar. Das Argument benötigt nur F als gemeinsamen Anfang, selbst wenn man den späteren Stand der vier Geburten nicht lokal beobachten kann.

Wir prüfen die engere Forderung, an F bereits den Wert 3+u der **fertigen** stationären Lösung zu speichern. Mit festgelegten Armzeiten 4, 5, 6, 7 und letzter Stammzeit 2 gilt X=u. Der Prüfer berechnet aus jedem Vorgängerabstand d und den Koeffizienten c = (1,−9,16,−8) das Gewicht in Einheiten k als 137/2 + Σ c d². Er summiert die Zeitreaktion der Gabel und aller Armorte. Die resultierende kubische Gleichung aus N86 lautet

    0 = 99 − 18u − m(99/2 + 7306u − 3561u² + 402u³).

Sie ist auf −1 < u < 1 streng fallend und wechselt im Fenster ±0,01 das Vorzeichen. Rationale Halbierung ergibt u(1) > 0,006780941 und u(3) < −0,002254089. Daher gilt für jeden gemeinsamen gespeicherten Wert x

    max(|x−u(1)|, |x−u(3)|) ≥ (u(1)−u(3))/2 > 0,0045.

Das ist eine Schranke für den schlimmsten Fall. Eine seltene Fortsetzung kann den mittleren Fehler viel weniger beeinflussen. Zusätzliches, von der Zukunft unabhängiges Zufallsrauschen erlaubt ebenfalls keine exakte Garantie. Eine nachträgliche Berechnung kann den richtigen Endwert liefern, belegt aber keine frühe Registrierung. Die Schranke prüft die Forderung an die fertige Lösung und verlangt keine Stationarität der unvollständigen Arme.

### Positive Kontrolle mit Zusatzinformation

Als Alternative zieht F selbst M mit Wahrscheinlichkeiten 1/4, 1/2, 1/4 für einen, zwei, drei Arme. Die vier künftigen Abstände zum Referenzwert 3 je Arm sind durch das Protokoll vorgegeben. Für jeden Schritt wähle Arm i mit Wahrscheinlichkeit rᵢ/Σrⱼ, wobei rᵢ die Zahl seiner noch ausstehenden Geburten ist. Die Summe ist vor jedem Schritt eins. Das Produkt entlang jeder benannten Reihenfolge beträgt (4!)^m/(4m)!, weil sich die Zähler pro Arm von vier bis eins abbauen. Damit sind die Pfade gleich gewichtet und der frühe Wert u(M) lässt sich unverändert zuordnen. Diese endliche Auswahl verwendet einen gemeinsamen Zähler für die Reihenfolge. Sie postuliert einen gespeicherten Verzweigungsplan und garantierte Endtakte. Lokale Signalübertragung und autonome Erzeugung dieser Takte bleiben offen. Die Regel illustriert die Grenze des Ausschlusses.

## Umfang der Kontrolle

[test.py](test.py) summiert die Rohwahlen bei p = 1/2 und 1/3 für alle natürlich nummerierten Anfangsordnungen bis vier Ereignisse, prüft alle Umbenennungen dort und gruppiert die 357 Endordnungen auf fünf Ereignissen unter allen Permutationen in 63 Klassen. Für die Gabeln zählt es separat alle 1, 70 und 34 650 benannten Abläufe aus, prüft deren Gewichte und entfernt die Armbeschriftung. Die kubische Reaktion wird pro Armzahl an vier rationalen Stellen kontrolliert. Die Wurzeln werden 50-mal halbiert. Alle Prüfrechnungen sind rational, die allgemeinen Beweise im Text sind analytisch. [Laufprotokoll](Lauf.txt)
