# X6-SCALE N419–458 · Wer wählt den ersten Kontakt?

28. Dezember 2026 · Variante II mit gesetztem Λ = 0 · interne Modellrechnung

[Prüfanleitung](README.md) · [Rohdaten](Rohdaten.json) · [Vollrechnung](test.cjs) · [Intervallkontrolle](verify.py)

## N419 · Welche Vergangenheit bleibt gleich?

Wir übernehmen aus N410 die beiden Sechserstämme vor den vier P-Orten. Der unveränderte Kern baut je 99 Orte inklusive der 59 Vergleichsorte, der 18 Zieluhren und der vier maximalen Anschlüsse p,r₁,r₂,r₃ auf. Beide Kopien sind disjunkt. Alle bisherigen Zeiten bleiben im ersten Versuch fest. Die zwölf Enden g der Vergleichstripel sind ebenfalls maximal. Aus den 16 maximalen Orten pro Stamm lassen wir nur die vier Anschlüsse aus N410 als direkte Eltern zu. Der Prüfer bestimmt die maximalen Orte aus der Relation. Die Beschränkung ist eine zusätzliche Randvorgabe. Sie löst die in N25–30 offene Wahl der Ordnung nicht. Eine Vollzählung aller 2³²−1 nichtleeren Teilmengen der gesamten Maxima entfällt, da wir hier nur die Anschlussregel der Vorserie prüfen. Frühere Antiketten oder Veränderungen der inneren Stammstruktur sind damit nicht untersucht.

## N420 · Was ist eine Geburt?

Wir hängen einen neuen maximalen Ort X an eine nichtleere Teilmenge der acht Enden. Seine Vergangenheit ist deren untere Hülle. Die Bitmaske nennt von niederwertig nach hoch je p,r₁,r₂,r₃ zuerst von A und dann B. Keine Geburt ist eine eigene Kontrolle mit ΔS = 0. Ein neuer Ort ohne Eltern wäre ein dritter getrennter Stamm und gehört nicht dazu. Die 255 Masken zerfallen in 15 nur an A, 15 nur an B und 225 gemischte Fälle.

## N421 · Welche Uhr darf später heissen?

Zwei Lesarten werden getrennt. Bei lokaler Zeitordnung muss t nur grösser als jede direkte Elternzeit sein. Bei einer gemeinsamen Zeitfront verlangen wir zusätzlich t > p ≈ 4,6956479012, das bisherige Maximum. Die drei r liegen jeweils bei 1,8. Im lokalen Versuch kann ein neuer maximaler Ort eine kleinere Uhr als ein unvergleichbarer alter Ort tragen. Das wäre bei einer global fortlaufenden Geburtsuhr unzulässig. Keine der beiden Lesarten wird aus der Physik postulatsfrei abgeleitet.

## N422 · Was kann ein Stamm wissen?

Unter der Lokalitätsannahme von N379 liest ein Stamm nur seine Vergangenheit und bereits übertragene Daten. Variiert ein entfernter Stamm ohne solchen Zugang, bleibt die lokale Eingabe unverändert. Eine Regel, die an einem Stamm eine bestimmte fremde Adresse nennt, kann deren Existenz nicht aus diesen Daten prüfen. Die Enumeration benutzt einen externen Überblick. Ein Gesetz für die Geburt gemeinsamer Nachfolger könnte direkt auf der gesamten Ordnung wirken. Diese zusätzliche Möglichkeit ist durch das Argument nicht ausgeschlossen.

## N423 · Wie viele Vorfahren zählen?

Für jeden Vorfahren i zählt das Programm alle Orte im offenen Intervall zwischen i und X, auch auf parallelen Wegen. Bei 0 bis 3 Zwischenorten gelten die Koeffizienten 1, −9, 16, −8, ab vier der Wert null. Bei einem vollständigen Stammanschluss tragen p, drei r, drei q, sechs ℓ und sechs k bei. Der gemeinsame Nachfolger verändert damit 38 alte Reaktionen. Die Zieluhren bleiben bei diesen vollständigen Anschlüssen abgeschirmt. N169–178 betraf andere, unmittelbar fortgesetzte Spitzen.

## N424 · Wann geht die Abschirmung verloren?

Ein gewähltes r bringt einen Zweig mit den Zeiten r = 1,8, q = 1,7, ℓ ≈ 1,654678 und v ≈ 1,130254 an den k-Orten ein. Der Beitrag ist

    B(t) = (t−r)² − 9(t−q)² + 32(t−ℓ)² − 16(t−v)².

Ist p gewählt, aber ein r desselben Stamms fehlt, bleiben zwei e-Zielorte bei Zeit null über p mit je einem Zwischenort erreichbar. Pro fehlendem r entsteht −18t². Bei mitgewähltem r liegen auf dem zweiten Weg mindestens vier Zwischenorte. Ohne p fehlt der kurze Weg ganz. Diese Unterscheidung erfasst auch unvollständige Elternlisten.

## N425 · Wie lässt sich jede Maske separat prüfen?

Seien u die Zahl gewählter p, n die Zahl gewählter r und h die Summe der jeweils fehlenden r an Stämmen mit gewähltem p. Das Zusammenfassen aus N424 liefert für die neue Spalte

    m(t) = 137/2 + u(t−p)² + n B(t) − 18h t²
    c = u + 8n − 18h
    b = up + n(r−9q+32ℓ−16v)
    m′(t) = 2(ct−b).

Hier bezeichnen c und b nur die Koeffizienten der Zeitgleichung. Die unabhängige Rechnung verwendet diese Formel und die Intervalle des Kerns. Die erste Implementierung baut die komplette Vorgängerrelation auf.

## N426 · Welche Masken bestehen bei t = 4,80?

Jeder Stamm erlaubt bei dieser Zeit genau neun Teilwahlen einschliesslich Auslassen. Es sind alle acht Teilmengen der r ohne p sowie der vollständige Anschluss. Teilanschlüsse mit p und fehlendem r machen die Masse selbst mit dem anderen Stamm negativ. Direkt ausgezählt ergeben sich 9²−1 = 80 positive Fälle unterhalb der oberen Gewichtsgrenze, davon 64 gemischt. Alle 80 bestehen auch die gesetzte Lastgrenze. Das ist ein Test bei festgehaltener Uhr.

## N427 · Gibt es eine freie stationäre Uhr hinter der gesamten Front?

Für positive Masse erfordert die freie Uhr ct−b = 0. In allen 255 Fällen ist c ungleich null. Nur 48 Wurzeln liegen nach p. Bei ihnen ist die Masse jeweils kleiner als −228. Die übrigen liegen vor p. Damit scheitert die zusätzliche Forderung t > p in dieser Familie ausnahmslos. Die 48 verworfenen Wurzeln sind andere Masken als die 48 gemischten Lösungen aus N428.

## N428 · Was ändert die lokale Zeitordnung?

Ohne p und mit n gewählten r ist die Wurzel immer t★ = (r−9q+32ℓ−16v)/8 ≈ 2,670704591. Damit ist m ≈ 68,5 − 12,6561841 n. Ein bis fünf r bestehen, sechs scheitern. Für Masken mit p gilt N427. Es bleiben 2⁶−2 = 62 beschriftete Elternmengen, davon 62−2·7 = 48 über beide Stämme. Sämtliche 62 erfüllen die Lastprüfung und erhalten die 36 Zielgleichungen. Jede ändert ältere Reaktionen. Bei Maske 34 steigt R am ersten r jedes Stamms von −1 560,270757 auf −1 522,667087. Würde diese Uhr ohne äussere Last mitvariiert, wäre ihre Gleichung damit verletzt. Das sind weder 48 physikalisch verschiedene Geometrien noch Wahrscheinlichkeiten.

## N429 · Welche Wirkung wird verglichen?

Wie in N411 setzen wir L = 280576/531. Die neue Spalte ist frei im Gewicht und benötigt 0 < m < L. Aus der ungekürzten Spaltenwirkung

    1024(w−1/8)² − w [19 + (1062/137)(m−137/2)] / 2

folgt w = m/L. Da eine maximale Ergänzung alte Intervalle nicht ändert, ist ΔS = 16−1024(m/L)². Die direkte Rechnung setzt das Gewicht in die ungekürzte Wirkung ein und prüft die reduzierte Form. Der Fall ohne Geburt fügt keine Spalte hinzu.

## N430 · Welche Reaktionen ändern sich?

Für jede beteiligte alte Uhr gilt ΔRᵢ = m cᵢ(t−tᵢ), mit cᵢ aus N423. Die neue Reaktion ist R_X = −ΣΔRᵢ. Diese Normierung entspricht dem Kern. Alle Einzeländerungen, bisherigen und neuen Werte sind in changes enthalten. Nicht aufgeführte alte Orte ändern sich innerhalb der geprüften Genauigkeit nicht. Die Identität ΣΔRᵢ + R_X = 0 besagt nicht, dass die einzelne alte Uhr im Gleichgewicht bleibt.

## N431 · Was ergeben die vier Hauptfälle?

Bei t = 4,80 und jeweils vollständigen Anschlüssen liefert die Rechnung folgende gerundete Werte. Die Gesamtspitze liegt in allen vier Fällen bei 22 324,013.

| Fall | Gewicht X | ΔS | R_X | geänderte alte Orte |
|---|---:|---:|---:|---:|
| Kein X | — | 0 | — | 0 |
| A | 0,263736 | −55,226033 | −7 136,060 | 19 |
| B | 0,263736 | −55,226033 | −7 136,060 | 19 |
| A und B | 0,397833 | −146,069853 | −21 528,819 | 38 |

Alle drei Geburten benötigen ein Festhalten der neuen Uhr. Ein kleinerer Wert der Wirkung begründet noch keinen Übergang.

## N432 · Wo liegt die freie Zeitstationarität?

Die Ableitung der reduzierten Wirkung ist −4096m(ct−b)/L². Für einen vollständigen Stamm ist c = 25 und b ≈ 68,792558. Für zwei verdoppeln sich beide. Die Wurzel bei etwa 2,752 liegt vor dem gewählten p. Für t > p und m > 0 sinkt die Wirkung streng. Der offene Gewichtsbereich allein liefert hier kein inneres Minimum.

## N433 · Wie stabil sind die lokalen Lösungen?

An einer zulässigen Wurzel aus N428 ist die zweite Zeitableitung −4096mc/L² < 0. Die Gewichtsrichtung hat positive Krümmung 2048, die gemischte Ableitung verschwindet dort. Die Lösung ist also ein Sattel in (t,w) bei festen alten Zeiten. Für n = 2 erhält man m ≈ 43,187632 und ΔS ≈ +9,159202. Dies widerlegt eine generelle Identifikation von Stationarität mit einem Minimum. Eine Aussage über die zeitliche Stabilität einer Bewegung würde ein Evolutionsgesetz erfordern.

## N434 · Ist die Rangfolge bei fester Zeit robust?

Bei 4,799, 4,800 und 4,801 verglichen wir die 80 bei 4,80 zugelassenen Kandidaten erneut. Alle blieben zulässig. Der vollständige gemeinsame Anschluss hatte jeweils den kleinsten Wert. Der Abstand zum zweiten Wert bei 4,80 beträgt nur rund 0,01679. Dies ist ein diskreter Test bei gemeinsamer Zeitänderung, keine Garantie gegen unabhängige Veränderungen der Vorgeschichte.

## N435 · Wann wird die Reaktion zu gross?

Für a = 1 oder 2 vollständig angeschlossene Stämme wächst |R_X| = a m(25t−68,792558…) streng für t > p. Der getrennte ganzzahlige Intervallvergleich in cross schliesst den Schnitt mit 25 000 bei einem Stamm zwischen 6,037346690 und 6,037346710 ein, bei zwei zwischen 4,904788920 und 4,904788940. Bei 5,48 und 5,50 bleiben beide Gewichte im Intervall, der gemeinsame Ort überschreitet die Grenze mit 50 830,38 bzw. 51 955,56. Die Schranke betrifft R_X dieses Aufbaus.

## N436 · Belohnt die Wirkung zusätzliche Kopien?

Unvergleichbare X mit denselben Eltern treten nicht in die Vergangenheit der anderen Kopien ein. Bei fixiertem t = 4,80 addieren sich ihre negativen Wirkungsbeiträge. Ohne Last-, Anzahl- oder Ressourcenbegrenzung ist der Wert damit nach unten unbeschränkt. Dies konkretisiert N219–228. Die alte ℓ-Reaktion je beteiligter Kopie wächst dagegen von −1 287,423 um 7 013,108 bei einseitigem und 10 578,942 bei gemeinsamem Anschluss. Schon die dritte gemeinsame Kopie überschreitet die Lastgrenze. Das entspricht der direkten Kopplung aus N259–298.

## N437 · Wie viele Geburten wählt ein zusätzliches Minimum?

Für i Einzelkopien an A, k an B und j gemeinsame Kopien begrenzt jede ℓ-Uhr die Zahl der Kopien. Vier Einzelkopien an einer Seite oder drei gemeinsame sind bereits zu viel. Alle weiteren Summanden an ℓ sind positiv. Der Kasten i,k = 0…4, j = 0…3 deckt daher die zulässigen Fälle einschliesslich Gegenproben ab. 26 von 100 bestehen. Das Minimum liegt bei (2,2,1) mit ΔS ≈ −366,973984 und Spitze 23 317,734. Bei genau einer Geburt wäre es (0,0,1). Dies gilt nur für die drei vollständigen Typen bei 4,80. Die zusätzliche Optimierungsregel erzeugt hier einen anderen Ausgang als die Beschränkung auf ein Ereignis.

## N438 · Welche Kosten und Randbedingungen fehlen?

Die Schicht (2,2,1) erfordert 24 neue Links. Unter der Zusatzannahme einer ganzen nicht wiederverwendbaren Einheit je Link müssen die beiden Stämme je zwölf bereitstellen. Jeder der acht Elternorte sendet dreimal. Die feste Uhr erfordert eine äussere Reaktion, deren physische Arbeit ohne Träger und Bewegung unbekannt ist. Eine Konstante pro neuem Ort verschiebt den Vergleich verschiedener Ereigniszahlen, ohne die inneren Ableitungen zu ändern. Das wäre ein geändertes Modell. Weder eine Energie in Joule noch ein Geburtsmass folgt aus den Differenzen.

## N439 · Welche Einzelwahl wird geprüft?

K identische, voneinander getrennte Stämme haben je einen gleichartigen Anschluss. Gesucht ist genau ein ungeordnetes Paar für einen gemeinsamen Nachfolger. Bei K = 2 gibt es nur ein Paar. Ab drei Stämmen konkurrieren mehrere Paarungen. Wie in N304 und N385 muss die Wahl bei Umbenennung mitwandern. Das neue Ziel ist die Wahl eines Paars.

## N440 · Kann eine symmetrische Wirkung ein Paar auszeichnen?

Die Vertauschungen der Stämme erhalten die unmarkierte Eingabe und führen jedes Paar in jedes andere über. Bei gleichen mitgeführten Randdaten haben die Erweiterungen daher dieselbe umbenennungsinvariante Wirkung. Eine deterministische kovariante Einzelwahl müsste als Menge unter allen Vertauschungen fest bleiben. Das ist für ein einziges Paar bei K ≥ 3 unmöglich. Auf unbeschrifteten Isomorphieklassen bleibt ein gemeinsamer Erweiterungstyp möglich.

## N441 · Welche Priorität verbirgt die Speicheradresse?

Die Regel „nimm die ersten zwei“ verletzt die Kovarianz für K!−2(K−2)! Umbenennungen. Nur Vertauschungen innerhalb und ausserhalb des Paars erhalten es. Der Test zählt für K = 3 bis 6 genau 4, 20, 108 und 672 Verstösse. Auch ein extern gesetzter Ankunftsrang braucht eine eigene Begründung.

## N442 · Wann genügt zusätzliche Information?

Wir erlauben feste Farbwerte 0, 1, 2, die mit den Stämmen mitwandern. Alle Stämme derselben Farbe bleiben austauschbar. Ein invariantes Paar muss ganze Farbklassen umfassen. Bei s Einzelklassen und d Zweierklassen gibt es genau d+s(s−1)/2 feste Paare. Eines genügt für die Existenz einer kovarianten Wahl auf der Isomorphieklasse. Mehrere feste Paare brauchen ein Entscheidungskriterium.

## N443 · Hilft ein zentraler Stamm?

Der Test extra markiert null, einen oder zwei Stämme gleich und lässt die übrigen unmarkiert. Ein einzelner markierter Stamm zeichnet bei K = 3 das Paar der beiden anderen aus. Ab K = 4 genügt er nicht mehr. Zwei markierte Stämme lassen bei K = 4 auch das komplementäre Paar fest. Wer die markierte Zweiergruppe bevorzugt, hat die Auswahl bereits in die Präparation gelegt.

## N444 · Stimmt die Formel für jede Belegung?

Für alle 1 080 ternären Wörter bei K = 3 bis 6 überprüft symmetry jede der K! Umbenennungen auf Farberhaltung und anschliessend jedes Paar auf Invarianz unter der verbleibenden Gruppe. Die Zählung stimmt wortweise mit N442 überein. Bei K = 4 haben 27 Wörter kein festes Paar und 54 genau zwei. Kein Wort zeichnet genau ein Paar allein durch Invarianz aus. Das sind Zählungen ohne physikalisches Mass.

## N445 · Genügt ein Vergleich vor Ort?

Bei K = 4 haben die ersten beiden Stämme in 0011 und 0001 jeweils die Farbe 0 und dieselbe private Vorgeschichte. Gemeinsam sind sie nur im ersten Fall ein invariantes Paar. Auch beide Eingaben zusammen verraten die Grösse ihrer Farbklasse nicht. N442 verwendet globales Wissen. Ein gemeinsamer Rundruf mit identischer Auswertung erhält die Symmetrie.

## N446 · Brechen die Gleichungen die Symmetrie von selbst?

Eine eindeutige kovariante Entwicklung aus vollständig symmetrischen Daten erhält jede Ausgangssymmetrie. Asymmetrische Lösungszweige können bei fehlender Eindeutigkeit vorkommen. Die Wahl eines Zweigs verlangt dann eine eigene Regel. Für simultane Paargeburten sind bei voller Symmetrie die leere Menge und alle Paare die einzigen invarianten Teilmengen. Ein gemeinsamer Nachfolger sämtlicher Stämme ist eine andere Erweiterung. Die mechanische Zulässigkeit folgt daraus nicht.

## N447 · Welche Aussage erlaubt eine Zufallswahl?

Unter der Zusatzannahme, dass genau ein Paar gezogen wird, erzwingt Symmetrie bedingt die Gleichverteilung 2/[K(K−1)] je Paar. Die Wahrscheinlichkeit einer Paargeburt überhaupt bleibt frei. Eine Realisierung verlangt koordinierte Auswahl. Unabhängige gleichartige Paarversuche mit Chance q liefern bei m Paaren nur m q (1−q)^(m−1) Chance auf genau einen Treffer, für m > 1 stets kleiner als eins.

## N448 · Entscheidet eine Quantensumme?

Die symmetrischen Erweiterungen haben bei gleichen Randdaten dieselbe Wirkungsphase. Ob beschriftete Kopien getrennt zählen und ob Beiträge interferieren, hängt von Historienmass, Zustand und Auslese ab. Ohne diese Daten brechen wir die Zuordnung einer Wahrscheinlichkeit ab. Der Ausschluss aus N440 betrifft nur die deterministische Einzelwahl auf einer symmetrischen konkreten Eingabe.

## N449 · Was gilt als Signal?

Bei der Präparation setzen wir genau die erste r-Uhr des Senders auf 1,8+ε, mit ε = 0 oder ±0,001. Die Wahl ist unabhängig von den Empfängereingaben. Wir berechnen die betroffenen Gewichte erneut. Geprüft wird die Differenz des als auslesbar angenommenen Gewichts eines späteren Lesers. Die Variation erfolgt vor Bildung von X. Die Herkunft des Zugangs bleibt offen.

## N450 · Reicht X allein?

X liegt bei 4,80 mit allen acht Anschlüssen als Eltern. Ein Leser Y bei 4,81 mit einzigem Elternort X hat Masse −448,24058. Für p,r,q,ℓ je Vorfahr gelten jetzt die Koeffizienten −9,−9,16,−8. Wir verwerfen diese Spalte. Dies widerlegt nur diesen Aufbau.

## N451 · Was kostet ein zulässiger Leser?

Zusätzlich entsteht D mit den vier Anschlüssen des Empfängers bei 4,80. X und D sind unvergleichbar. Y erhält beide als Eltern. Damit wechseln auf der Empfängerseite die vier Koeffizienten zu 16,16,−8,0. Bei ε = 0 folgen m_Y ≈ 13,09348 und w_Y ≈ 0,024780. Die Zuordnung zum Empfänger beruht auf D. Die Auslese und alle 14 neuen Links sind vorgegeben. Der Ort gehört zur gemeinsamen Zukunft.

## N452 · Was ändert A bei B?

A→X→Y ist der einzige Weg vom veränderten r zu Y. Mit t = t_Y folgt aus dem einen Zwischenort exakt Δm_Y = 9ε[2(t−1,8)−ε], Δw_Y = Δm_Y/L. Bei 4,81 und +0,001 wächst die Masse um 0,054171. Der Unterschied stammt aus dem direkten Beitrag des indirekten Vorfahren zur Leserspalte. Es fehlt eine eigenständige Übertragungsdynamik.

## N453 · Funktioniert die Gegenrichtung?

Im gespiegelten Versuch legt D die Leserseite A fest. Beide Richtungen liefern denselben Kontrast, auch beim negativen Vorzeichen mit Δm_Y = −0,054189. Zwei getrennte Ordnungen ergeben keinen simultanen Betrieb in beiden Richtungen.

## N454 · Was zeigen die Kontrollen?

Im Modus 0 hängen X und D allein am Empfänger. m_Y bleibt bei 4,81 für alle drei Eingaben bei 271,46382. Im gemeinsamen Modus 2 verschwindet die Differenz bei unveränderter Eingabe. Verglichen wird innerhalb jeder Ordnung, da ihre Grundwerte abweichen. Die entkoppelte Kontrolle hat vier Links weniger.

## N455 · Was trägt die Reaktion?

Bei 4,81 und ε = 0 sind R_X ≈ −21 528,69, R_D ≈ −7 135,93 und R_Y ≈ 167,40. Die Gesamtspitze liegt bei 22 324,013. Die Vollrechnung erfasst 201 Orte einschliesslich der alten Reaktionen. Je Richtung, Kopplung, Verzögerung und Eingabe entsteht ein eigener Aufbau. Die festgehaltenen Zeiten liefern keine freie stationäre Lösung. Die Schwankung von r selbst verlangt eine Präparation.

## N456 · Was ändert die Verzögerung?

Bei t = 5,10 beträgt der Kontrast für +0,001 bereits 0,059391. Die entkoppelte Kontrolle verletzt dort mit |R_Y| ≈ 26 551,11 die gesetzte Grenze 25 000. Der Vergleich unter gleicher Lastvorgabe bleibt auf 4,81 beschränkt. Das Zeitintervall ist unkalibriert.

## N457 · Wo geht Information verloren?

Die Uhr von X bleibt fest. Gleiche Verschiebungen an verschiedenen symmetrischen r des Senders erzeugen denselben Kontrast. Die Lesermasse allein verrät die Identität des Zweigs nicht. Als Funktionsprobe erhält das X6 Causal Lab 512 synthetische Kontraste mit der periodischen Zusatzfolge 0,001·(i mod 8−3,5) und 128 Referenzwerten. Bei ε = 0 kein Alarm. ε = 0,001 einmalig bei Index 192 löst dort einen lauten Alarm aus. ε = 0,00005 ab 256 löst bei 273 einen leisen Alarm aus. Die Kombination zeigt beides. Indexzählung ab null. Es gibt keine Messreihe oder Aussage zur Fehlalarmwahrscheinlichkeit. Die mathematischen Entscheidungen benutzen den Detektor nicht.

## N458 · Was bleibt offen?

Der Leser ist bedingt empfindlich. Er benötigt zusätzliche Eltern, den Ort D, festgelegte Zeiten und eine lokale Gewichtsauslese. Der Signaltest benutzt eine andere, spätere und zeitlich fixierte Geburt als die stationären r-Fälle. Es gibt keinen Nachweis, dass derselbe autonome Prozess beide Anforderungen erfüllt. Die Herleitung eines dynamischen ersten Kontakts wird hier abgebrochen. Ein nächster Test sollte die Leser selbst an eine r-Lösung anbinden und Stationarität nach Erweiterung erneut prüfen, einschliesslich der früheren Uhren.
