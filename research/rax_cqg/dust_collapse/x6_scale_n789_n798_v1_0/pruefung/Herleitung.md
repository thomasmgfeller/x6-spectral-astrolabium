# X6-SCALE N789–N798 · Wie verändert die Auswahl das Ergebnis?

29.12.2026 · CST-DUST-MC-001 §2 · Variante II · Λ = 0 vorgegeben · P3 HOLD

Alle neun Zweigpaare kommen beim vorbereiteten X6-Protokoll mit Wahrscheinlichkeit 1/18 vor. Für das klassische sequentielle Wachstum (CSG) aus der leeren Ordnung sind es unter der beschriebenen Endbedingung rund 12,16 %. Der Unterschied bleibt erhalten, wenn die klassische Auswertung alle natürlichen Nummerierungen berücksichtigt. Ein Modell aus drei unabhängigen zufälligen Paarungen liefert dieselbe vollständige Endverteilung wie X6.

[Plan](Pruefplan.md) · [Sieben Referenzprüfungen](Referenzen.md) · [Fachprüfung](Fachpruefung.md) · [Beschluss](N793.md) · [Reproduktion](README.md)

## N789 · Auswahl aus der fertigen Ordnung

Wir fragen nach einer endlichen Ordnung von 207 Orten. Für das Ereignis E gelten folgende Prüfungen.

1. Es gibt genau neun Orte mit je 64 strikten Vorfahren. Alle neun sind maximal. Entfernt man sie, bleiben genau zwei Komponenten des Vergleichbarkeitsgraphen, jede isomorph zum 99er-Stamm der Referenz.
2. In jeder Komponente sind genau drei Orte mit 31 Vorfahren die gesuchten Zweigenden r. Jeder entfernte Kontakt hat genau zwei unmittelbare Eltern, je ein r pro Seite. Jedes r wird dreimal verwendet. Wiederholungen eines Elternpaars sind erlaubt.
3. Erst nach der Auswahl prüfen wir J. Haben alle neun Kontakte verschiedene Elternmengen, ist jedes mögliche Paar genau einmal vertreten.

Diese Zerlegung folgt aus der Ordnung. Die Komponenten können vertauscht werden. Ein festes Geburtsfenster für die neun Kontakte oder eine erste Dreiergruppe gehört nicht zur Definition. Die Zahl 207 und die geometrische Schablone sind weiterhin äussere Vorgaben. Im unendlichen Wachstum kann eine andere natürliche Nummerierung andere Orte an den Anfang stellen. Die Existenz eines Anfangsideals und die Wahl eines tatsächlich realisierten Präfixes sind zu unterscheiden. Siehe [Brightwell et al., §§2–3](https://arxiv.org/pdf/gr-qc/0210061#page=6) und [Gegenbeispiel](Fachpruefung.md).

## N790 · Gemeinsamer Ergebnisraum ohne vorgegebene erste Paarung

Die Matrix M zählt Kontakte je Zweigpaar. Zeilen und Spalten haben Summe drei. Vier Felder links oben bestimmen den Rest. Es gibt 55 nichtnegative ganzzahlige Matrizen. Unter zwei freien Zweigpermutationen und Seitentausch bleiben fünf Klassen. Alle sind mit beiden Verfahren erreichbar. Der [Gruppenbeweis](Fachpruefung.md) erklärt die Zerlegung in Paarungen, die Eindeutigkeit der Klassen und alle Faktoren. Ein unabhängiger [Test am Kern](Referenzen.md) kontrolliert die Automorphismen der Stämme.

## N791 · Vorbereitetes X6-Protokoll

Die beiden Stämme werden als vorbereitet angenommen. N616–617 erhält frische unabhängige Vorschläge mit festem Parameter 0 ≤ t ≤ 2/7 aus N610, auch nach Ablehnungen. Eine Runde nimmt nur vollständige nichtleere Teilpaarungen der noch offenen Minimalzweige an. Kein Bündel kann die nächste Zählergleichheit überschreiten. Jede offene Lage hat mindestens einen fortschreitenden Einzelvorschlag der Masse 256/19683. Ohne Frist ist die nächste Änderung fast sicher endlich, und spätestens nach drei Änderungen endet die Runde. Die Grenze von 37 Einsätzen spielt hier keine Rolle.

Der Filter liest die Zähler und den aktuellen Vorschlag. Die bisherigen Paare beeinflussen ihn bei Gleichstand nicht. Das Vorschlagsgesetz ist unter unabhängigen Umbenennungen beider Seiten invariant, auch an den Randwerten von t. Die sechs möglichen vollständigen Paarungen haben deshalb gleiche Masse 1/6. Am endlichen Rundenende sind die weiteren Vorschläge unabhängig und frisch. [N780](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/341b635d119176716de68a1f8ae834395d69bd62/research/rax_cqg/dust_collapse/x6_scale_n779_n788_v1_0/pruefung/Kontrolle.md) kontrolliert die Absorptionsgleichungen für alle 512 Vorschläge und 28 offenen Zustände über das ganze Intervall. Die Referenzprüfung wurde wiederholt.

Nach drei Runden gilt E sicher. Zu jeder der sechs möglichen ersten Paarungen gibt es genau zwei mit ihr disjunkte zweite Paarungen und jeweils eine erzwungene dritte für J. Damit P_X6(J | E) = 12/216 = 1/18. Beide Programme prüfen diese Zahl. Wir interpretieren die Stämme nicht als Ergebnis eines von X6 hergeleiteten autonomen Wachstums.

## N792 · Klassisches Wachstum ab leerer Ordnung

### Masse der Endklassen

Nach [Rideout und Sorkin, Gl. (12), §4.4 und §5](https://arxiv.org/pdf/gr-qc/9904062#page=18) hat der konkrete Übergang bei n alten Orten für ein Vorgängerideal mit a Elementen und b Maxima das Gewicht L(a,b)/L(n,0), wobei L(a,b) die Summe von binom(a−b,i−b)cᵢ für i von b bis a ist. Die [Fachprüfung](Fachpruefung.md) zeigt die Normierung, die verwendeten Annahmen, die Behandlung von Nullgewichten und die Grenzen nach [Varadarajan und Rideout, §III](https://arxiv.org/pdf/gr-qc/0504066#page=10). Der Graph der Unvergleichbarkeit schliesst hier eine echte innere Epochengrenze aus.

Die beiden Stammlisten und neunmal (64,2) sind in jeder Klasse dieselben. Auch das Produkt der Nenner ist fest. Das spezifische Pfadgewicht w ist daher über die fünf Klassen konstant. Das ist eine Folge der klassischen Familie über die reine Pfadkovarianz hinaus. Für alle cᵢ = 1 folgt aus 4 282 Relationen und 272 Links w = 2^(−17311). Das ist ein positives Beispiel. Bei allein positivem c₀ ist E unerreichbar und die Bedingung unzulässig.

Für eine konkrete Ordnung C sei e(C) die Zahl ihrer linearen Erweiterungen. Die freie Wirkung der Automorphismen auf den bijektiven natürlichen Nummerierungen ergibt genau e(C)/|Aut(C)| verschiedene beschriftete Relationen. Jede bestimmt eine eindeutige Folge konkreter Vorgängermengen. Mit G der Gruppe der 72 Matrixabbildungen gilt

    |Aut(C)| = 2^26 · |Stab_G(M)| · ∏ Mᵢⱼ!
    W(C) = e(C) / |Aut(C)|
    P(E) = w · Σ_C W(C)
    P_CSG(J | E) = W(J) / Σ_C W(C).

Hier gibt es keinen weiteren Faktor für die Einbettung eines Anfangs. Der Bruch ist bei positivem w normiert. [volumen.json](volumen.json) enthält den exakten J-Bruch sowie e(J), |Aut(J)| und die Summe der W als labelled_total.

### Exakte Zählung durch Integration

[volumen.py](volumen.py) weist jedem konkret unterscheidbaren Ort eine unabhängige gleichverteilte Hilfskoordinate x zwischen null und eins zu. Alle 207! Anordnungen haben gleiches Volumen. Der Bereich, in dem jede Vorgängerkoordinate kleiner ist, besitzt daher Volumen e(C)/207!. Die Integrationsvariablen sind keine physikalischen Uhren. Für ein Zweigende sei z = 1−x die Restlänge. Ein Kontakt über zwei Enden liefert durch Integration den Faktor min(z links, z rechts). Durch die neun Faktoren gehen alle zeitlich zulässigen Verflechtungen ein.

**Basis eines Stamms.** Die ersten 59 Konstruktionsindizes umfassen eine gemeinsame Fünferkette, zwei Neunerarme und zwölf zusätzliche Dreierketten. Die Indizes geben keine zeitliche Auswahl vor. release mischt die Arme auf binom(18,9) Arten. Bei jedem der sechs alten Elternpaare mit kleinerer Restlänge u haben die zwei Dreierketten Volumen u⁶/(3!)². Halte w₀ = 1−max(x_A7,x_B7) fest. Im jeweiligen Armwort werden die grösseren Restlängen von dieser Grenze bis eins und die kleineren von null bis zur Grenze iteriert integriert. Das ergibt die unnormierte Polynomdichte R(w₀). Die [diskrete Kontrolle](Audit.md) bestätigt 50 Momente davon.

**Drei Zweige und der gemeinsame Ort p.** Sortiere auf einer Seite die Restlängen z₀ < z₁ < z₂ und setze vᵢ = w₀−zᵢ. Jeder Zweig hat vor r zwölf Orte. Die zwei Dreierketten können auf 20 Arten gemischt werden. Nach h gibt es sechs Mischungen der zwei Zweierketten. Ohne die Bedingung an p ist die Zweigdichte somit 120 vᵢ¹² / 12!. p muss nach den ersten Orten e beider Dreierketten jedes Zweigs kommen. Sei d der Abstand seiner Koordinate vom gemeinsamen Start 1−w₀. Für d ≥ v ist die Bedingung im betreffenden Zweig erfüllt. Für 0 ≤ d < v wird von v¹² folgender Anteil abgezogen, bevor man mit 120/12! multipliziert.

    Σ für l = 0,…,3 von q_l binom(12,l) d^l (v−d)^(12−l)
    (q₀,q₁,q₂,q₃) = (1,1,2/5,1/10).

Denn bei l bereits gesetzten Orten fehlt mindestens ein e genau dann, wenn diese alle zur selben Dreierkette gehören. Ab vier ist das unmöglich. tail multipliziert die drei korrigierten Polynome und integriert d von null bis w₀. Für einen Term mit Abzügen aus einer nichtleeren Zweigmenge S ist die obere Grenze das kleinste vᵢ in S. Der Term ohne Abzug erhält den Faktor w₀. density setzt vᵢ = w₀−zᵢ ein und integriert mit R(w₀) von z₂ bis eins. Es entsteht eine exakte Dichte für die drei geordneten Endkoordinaten einer konkreten Reihenfolge. Ein separater Test multipliziert die integrierte Dichte mit sechs und 99! und vergleicht die Stammzahl mit einer diskreten Rekursion.

**Zwei Stämme.** chambers berücksichtigt alle 720 Reihenfolgen der sechs Enden. Jede Kontaktpotenz geht an das jeweils kleinere z. Für ein Monom mit Exponenten b₁,…,b₆ einschliesslich der Kontakte ist das Integral über 0 < z₁ < … < z₆ < 1 gleich

    ∏ für j = 1,…,6 von 1 / (j + b₁ + … + bⱼ).

Das folgt durch sukzessive Integration von unten. Zur Beschleunigung heisst die Seite, deren drittes Ende zuerst erscheint, intern L. Bei dessen Position h sind sämtliche neun Kontaktpotenzen bereits enthalten. Die Faktoren von h bis sechs hängen auf L nur noch vom Gesamtgrad ab. counts fasst sie deshalb vor den früheren Faktoren zusammen. Alle sechs Divisionen verwenden das gemeinsame Vielfache der Zahlen 1 bis 207 und werden am Ende exakt zurückskaliert. Die Multiplikation mit 207! ergibt positive ganze Erweiterungszahlen, jede durch die zugehörige Gruppengrösse teilbar.

## N793 · PASS für J

[Schriftlicher Beschluss](N793.md) nach der Prüfung des Zählers und der Normierung, vor den Folgeschritten. Die exakte klassische Wahrscheinlichkeit beträgt rund 0,1216392122. Eine separate [analytische Untergrenze](Kontrolle.md) beweist die entscheidende Ungleichheit ohne Verwendung der exakten 207er-Zählung. Für jedes Verhältnis der beiden Freigaberestlängen erhält sie aus 40 Koeffizienten und einer Abschätzung des p-Faktors P_CSG(J | E) ≥ 0,06406726… > 8/125 > 1/18. Die Kontrolle bestätigt den Abstand von null, nicht jede Ziffer der Hauptrechnung.

## N794 · Verteilungen der fertigen Ordnungen

D zählt ungeordnete Kontaktpaare mit gleichen Eltern, also die Summe von binom(Mᵢⱼ,2). D trennt hier die fünf Klassen. Angaben in Prozent, gerundet. [Exakte Brüche und Erweiterungszahlen](vergleich.json) · [Berechnung](vergleich.py)

| D | M zeilenweise | X6 | CSG mit I | CSG ab 198 | CSG ab leer |
|---:|---|---:|---:|---:|---:|
| 0 | 111 111 111 | 5,5556 | 8,8889 | 12,8571 | 12,1639 |
| 2 | 012 111 210 | 50,0000 | 53,3333 | 57,8571 | 57,4399 |
| 3 | 012 120 201 | 16,6667 | 20,0000 | 19,2857 | 19,6008 |
| 5 | 003 120 210 | 25,0000 | 16,6667 | 9,6429 | 10,3681 |
| 9 | 003 030 300 | 2,7778 | 1,1111 | 0,3571 | 0,4273 |

Die totale Variation ist die halbe Summe der absoluten Differenzen. Zwischen X6 und CSG ab leer beträgt sie rund 0,169824. Das Ereignis D ≥ 5 erreicht sie. Der Mittelwert von D beträgt 3 gegenüber rund 2,293683. J allein unterscheidet sich um rund 6,6084 Prozentpunkte.

## N795 · Beitrag der festgelegten ersten Paarung

Zur Kontrolle bleiben beide Stämme vor allen Kontakten abgeschlossen. Fixiert man zusätzlich die drei Kontakte I, hat jede Ergänzung X = M−I mit nichtnegativen Einträgen Gewicht proportional zu 6!/∏ Xᵢⱼ!. Das ergibt 4/45 für J. Ohne diese Vorgabe zählt 9!/∏ Mᵢⱼ! mit insgesamt (9!/(3!)³)² Wörtern. J erhält 9/70. Der Abstand in totaler Variation zwischen diesen klassischen Kontrollen beträgt 107/1260. Für X6 ergibt jede der sechs ersten Paarungen nach Vergessen der Markierung dieselbe Verteilung. Die feste Anfangspaarung schränkt in den zwei Modellen Verschiedenes ein.

## N796 · Beitrag der zeitlichen Verflechtung

Lässt man nun auch den Schnitt bei 198 weg, sinkt der J-Anteil von 9/70 auf rund 12,1639 %, also um rund 0,6932 Prozentpunkte. Die totale Variation zwischen beiden klassischen Gesetzen ist rund 0,011105. Bei festem M ist die Zahl der linearen Erweiterungen mit abgeschlossenem Stammteil binom(198,99) e(Stamm)² 9!, unabhängig von M. Das Aufheben des Schnitts gewichtet deshalb die Klassen aus der 198er-Kontrolle proportional zu e(C) um. Die [Zusatzkontrolle](Audit.md) bestätigt diese Umgewichtung und beide Schnittgesetze über 720 und 362 880 Anschlussbijektionen.

## N797 · Zufällige vollständige Paarungen

Ein Kontrollmodell addiert dreimal unabhängig je eine von sechs Permutationsmatrizen mit gleicher Wahrscheinlichkeit. Exakte Faltung und anschliessendes Zusammenfassen der Klassen ergeben totale Variation null gegenüber der X6-Zählung. Diese Übereinstimmung folgt bereits aus der Regeneration in N791. Sie ist eine Kontrolle der Interpretation. Für die gesamte geprüfte Endverteilung genügt die Rundenregel. Die Daten isolieren keinen zusätzlichen Beitrag einer Wirkung, von Materiemarken oder der Wartezeiten.

## N798 · Ergebnis und Grenzen

Der Unterschied bei J übersteht die Auswahl allein anhand des endlichen Ergebnisses. Die X6-Erzeugung bleibt vorbereitet, während CSG aus der leeren Ordnung auf das seltene Ereignis E bedingt wird. Eine einzelne Ordnung identifiziert ihre Entstehungsregel nicht. Die Wahl des Beobachtungsumfangs, der physikalische Ursprung der Rundenregel und eine experimentelle Messung bleiben offen. Das Ergebnis gilt nur im angegebenen Modellvergleich. Es löst die offenen Schlüsse D1–D7 des Modellvertrags nicht. Keine neue Phase, keine Variante III. N773 STOP, N774–777 NOT_RUN und P3 HOLD bleiben bestehen.
