# Kritische Prüfung vor N893 · 30. Dezember 2026

Geprüft wurden die [Festlegung](Pruefplan.md), die [Mechanik](Algebra.md), die [Hauptrechnung](paar.py), die [Gegenrechnung](probe.py) und die beiden [historischen Zeugen](Rekonstruktion.md). Die fachliche Durchsicht und Kontrollläufe ergänzen die zwei Rechenwege. Sie sind keine dritte unabhängige Simulation.

## Symmetrie ist keine Stütze

Der Faktor −8 am Eingang ergibt sich durch negative Ableitung des Potentials m_W²/4 nach z. Der spiegelverkehrte Arm hat die umgekehrte Orientierung. Daraus folgt die Kraftdifferenz am freien Mittelkörper. Die zugehörigen Leistungsbeiträge der Arme ergeben zusammen −(R₊−R₋)d′. Die kinetische Energie der Mitte hat die entgegengesetzte Ableitung. Die Nennruhe der Mitte folgt aus der Vertauschungssymmetrie. Sie verschwindet als garantierte Eigenschaft, wenn die Symmetrie gebrochen wird. Die Einzelkräfte am Eingang sind bereits beim Nennstart ungleich null.

Der Vergleichsweg ist eine mechanische Kopie des geschlossenen Ausgangsteils. Der ursprüngliche Unterbau und seine 198 Halter bleiben auf der Signalseite. Der Vergleichsweg ist kein zweiter, unabhängig aus der X6-Ordnung hergeleiteter Graph. Die idealen Abgriffe bewirken keine Zusatzlast. Lastgleichheit hinter gleichem Z ist innerhalb dieser Annahmen sinnvoll. Die Gleichheit bei vorgegebenem Z folgt durch Eindeutigkeit und setzt gleiche lokale Starts voraus.

## Zwei voneinander unabhängige Gründe gegen Freigabe

1. Bei konstantem Z und exakter Präparation beiderseits ist die Differenz null. Anzeigefehler von +10⁻⁷ und −10⁻⁷ erreichen die Neutralgrenze. Schon die beiden Speicherfehler −10⁻⁸ und +10⁻⁸ liefern zusammen mit diesen Anzeigefehlern +2,2·10⁻⁷. Abtastversatz und Rechenfehler können dabei beide null sein. Das ist ein erreichbares Gegenbeispiel zur Hauptregel.
2. Der N885-Startfehler ausschliesslich im Signalarm bei konstantem Z ist im zugelassenen Fehlerquader enthalten. Am Vergleichskörper herrscht dann exakte Symmetrie. Am linken Fensterrand liefert die Hauptrechnung für die Änderung an Y relativ zum Plusarm einen Wert zwischen −4,00 und −3,99 in Einheiten von 10⁻⁷. Die unabhängige Integralrechnung schliesst denselben Wert innerhalb [−4,02 / −3,97] dieser Einheiten ein. Beide Intervalle liegen vollständig ausserhalb der Neutralzone. Diese Widerlegung gilt auch für den direkten Differenzsensor bei sämtlichen Auslesefehlern null.

Die zweite Störung kann durch gleichartige Präparation **aller drei** Ausgangsgruppen bei konstantem Z exakt verschwinden. Die Gleichheit der drei Startfehler wäre eine zusätzliche Einschränkung der verlangten Fehlerklasse.

## Abgrenzung gegenüber den positiven Kontrollen

Beide Verfahren lassen die Kontraste bei den freien Eingaben trotz unabhängiger Anfangsfehler vom Nullpunkt getrennt. Die Untergrenzen für die Geschwindigkeiten übersteigen die beiden Impulsfehler zusammen. Ein solcher Abstand belegt die Trennung der freien Antworten. Er beweist nicht, dass alle gestörten Nullversuche innerhalb der Neutralzone bleiben.

Bei den Vorgaben +50 und +100 habe ich die Differenz der beiden Signalkoeffizienten und die Differenz der zwei zulässigen Vergleichsbahnen jeweils im selben Zeitschritt ausgewertet. Der so bestimmte Mindestabstand bei unabhängiger Vorbereitung liegt an W über 1,08·10⁻⁶. An Y sichert diese Rechnung vor dem Lesefehler nur mehr als 1,70·10⁻⁸. Daraus allein folgt für Y weder robuste Unterscheidbarkeit dieser beiden positiven Vorgaben noch eine tatsächliche Kollision ihrer Messbereiche. Der gesonderte [explorative Zeuge](Zeugen.md) schliesst diese Beweislücke für den Y-Leser. Ich habe die Rechnung reproduziert. Die zulässige Anzeige 3,42·10⁻⁶ ist in beiden Fällen erreichbar, auch beim direkten Sensor mit passendem Rechenfehler.

Die ergänzenden [Folgerungen](folge.py) wurden ebenfalls reproduziert. Sie verwenden Randwerte innerhalb der unveränderten Fehlerklasse. Beim Gegenbeispiel zum Betragszuwachs wird die Referenz über die exakt symmetrischen Kopien auf eine Bewegung bei konstantem Z reduziert. Wegen D_W < 0 < D_Y ist die Summe D_W + D_Y der Zuwachs. Ihr oberes Ende bleibt negativ. Der gesonderte Vergleich von Null am Fensterende und Ja am Fensteranfang betrifft einen Leser ohne Zeitangabe. Er verwechselt keine zwei Abgriffe zur selben Zeit. Beide Zusatzbefunde sind von den vorab benannten Nulltests zu trennen.

**Empfehlung für N893 ist STOP** für die vorgeschriebene Fehlerklasse und den untersuchten Aufbau. Das gilt bereits aufgrund der beiden Nullgegenbeispiele. Es folgt kein allgemeiner Ausschluss interner Differenzmessungen.
