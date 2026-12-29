# X6-SCALE N539–N578 · Wie oft lässt sich ein Kontakt wiederholen?

29. Dezember 2026 · Variante II · Λ = 0 gesetzt. Alle Zeiten und Reaktionen sind Modellgrössen. [Ausgangspunkt und Definitionen N499–N538](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c85c10b086ba53cbdea9c85a68e423a7b9215cc5/research/rax_cqg/dust_collapse/x6_scale_n499_n538_v1_0/pruefung/Herleitung.md).

## N539 · Welche Uhr soll frei werden?

Wir übernehmen die 45 stationären Paare X,Y bei r = 2,5 und ungestörter Eingabe aus N514. [p.py](p.py) schliesst die Zeiten erneut über die Gleichungen N511–514 ein und kontrolliert alle 200 Orte jeder Ordnung mit dem Intervallkern. Beide p haben dieselbe Zeit P ≈ 4,695648 und je sechs e-Eltern zur Zeit null. Ihre Reaktion ist −6P(137/2 + 6P²) ≈ −5 657,166. Testziel ist R_p = 0 am bisherigen Zustand nach Anbau. Eine festgehaltene Randuhr darf eine Reaktion tragen. Für die Freigabe einer Uhr verlangen wir ihre eigene Nullgleichung.

## N540 · Reicht eine Kette?

Ein erster Ort z nur hinter p hat zum Zeitpunkt P+d mit d > 0 die Masse

    m_z = 137/2 + d² − 54(P+d)² < 0.

Jeder e-Ort zählt mit einem Zwischenort. Ältere Vorfahren sind abgeschirmt. Das verletzt 0 < m_z < L schon vor jeder Frage nach der stationären Zeit. Spätere Anbauten ändern diese Spalte bei festen Zeiten nicht. Der Ausschluss gilt auch bei beliebig vielen parallelen Einzelkindern dieser Art.

## N541 · Eine Prüfung für alle späteren Zeiten

Wir erlauben eine beliebige endliche Schicht paarweise unvergleichbarer neuer Orte. Deren Eltern werden als direkte Vorgänger ohne redundante Kanten angegeben. Für ein Kind mit mindestens einem p sei kᵢ die Zahl aller Orte strikt zwischen i und dem Kind. Mit C = (1, −9, 16, −8), danach null, ergeben sich über alle Vorfahren

    c = 137/2 + Σ C[kᵢ](P−tᵢ)²,   b = Σ C[kᵢ](P−tᵢ),   a = Σ C[kᵢ],
    m_z = c + 2bd + ad²,             R_z = −m_z(b+ad).

Damit genügt eine Intervallprüfung der Koeffizienten für sämtliche d > 0. Die Formel für R_z gilt am neuen Endort ohne Nachfolger.

## N542 · Eltern nur unter den Maxima

Die ersten 59 Reaktionen je Stamm sollen unverändert bleiben. Unter deren Orten liegen je zwölf maximale g0. Jedes direkte Kind mit innerem Gewicht erhöht die Reaktion seines maximalen Elternorts i um m_z(t_z−tᵢ) > 0. Weitere Kinder können das nicht kompensieren. Damit scheiden alle 24 g0 aus. Übrig sind beide p, Y und bei drei zusätzlichen Y-Eltern noch ein unbenutztes r. Wir erlauben hier ausdrücklich Änderungen an Y.

## N543 · Ergebnis für die bisher maximalen Eltern

Drei nichtleere Teilmengen der beiden p ergeben mit den frei wählbaren übrigen Maxima 36·3·4 + 9·3·2 = 486 Fälle über die 45 Ordnungen. Überall gilt c < −79, b < −39 und a ≤ −9. Folglich ist kein einziges dieser Kinder bei irgendeiner geordneten Zeit zulässig. Die Bezeichnung Fall umfasst hier die beschriftete Präparation und die Elternmenge eines Kindes. Sie enthält keine Wahrscheinlichkeit.

## N544 · Was bringt ein erneuter Zugriff auf alte Zweige?

Wir erlauben jetzt jede direkte Elternmenge aus den beiden p, allen sechs r, X und Y. Die Eltern eines Kindes müssen untereinander unvergleichbar sein. Ohne X,Y sind 64 Teilmengen der r möglich. Mit X sind die beiden X-Eltern ausgeschlossen und 16 Teilmengen bleiben. Mit Y stehen je nach Präparation zwei oder eine Möglichkeiten für die r zur Verfügung. Einschliesslich der p-Wahl sind das 3·(36·82 + 9·81) = 11 043 Fälle mit p. Die 486 Fälle aus N543 sind darin enthalten.

## N545 · Ein Ziel kann keine Gegenänderung erhalten

Bei einem e-Ziel unter p ist entweder allein p zwischen e und dem Kind, oder ein Weg über r sorgt für mindestens vier Zwischenorte. Auch bei f,g der Zieltripel reicht der Weg über r zur Abschirmung. Ohne p sind alle erreichten Zielorte so abgeschirmt. In 9 702 Fällen mit p bleibt mindestens ein e aktiv. Jeder Beitrag dort ist −9m_z(t_z−t_e) < 0 für zulässige Gewichte. Keine Mischung von Kindern aus diesem Elternraum kann das Ziel wiederherstellen. Das Programm zählt dafür alle Zwischenorte, auch auf parallelen Wegen, und prüft separat die Elternmengen ohne p.

## N546 · Wo die freie Enduhr scheitert

Die restlichen 1 341 Fälle zerfallen nach den folgenden Intervalltests. Die Zahl der direkten r-Eltern zählt neben X oder Y nur die unmittelbar mit dem Kind verbundenen r.

| Eltern neben mindestens einem p | Fälle | Hindernis für d > 0 |
|---|---:|---|
| Y, eventuell freies r | 171 | c, b, a negativ |
| X und zwei r | 90 | a = 0 und b < 0 |
| X und mehr als zwei r | 315 | a > 0 und b > 0 |
| ausschliesslich r | 765 | a > 0 und b > 0 |

Bei positiver Masse kann in den letzten drei Zeilen b+ad nie verschwinden. Die beiden Vorzeichen kommen tatsächlich vor. Ein Summenausgleich unter mehreren Endorten ersetzt keine Einzelgleichung.

## N547 · Kontrolle mit einer gehaltenen neuen Uhr

Im letzten Viererfall der Zählung verbinden wir das erste p und die drei r seines Stamms mit einem neuen Ort bei P+0,1. Die direkte Rechnung auf 201 Orten liefert m_z ≈ 127,79894439, R_p ≈ −5 644,38611509 und R_z ≈ −6 261,97439876. Alle 36 Ziele, die ersten 59 Reaktionen je Stamm und X,Y bleiben unverändert. Die Lastgrenze 25 000 hält. Die kleine Entlastung am p geht mit einer neuen Randlast einher, deren Betrag sogar die ursprüngliche p-Last übersteigt. Auch andere Orte tragen Änderungen.

## N548 · Abbruchgrenze für die nächste Schicht

Im Elternraum N544 bei unveränderter Ausgangspräparation, inneren Gewichten, Zielerhalt und frei stationären neuen Uhren ist jede Antikette mit einem p-Kind ausgeschlossen. Ohne ein solches Kind bleibt die ursprüngliche p-Reaktion bestehen. Die Suche über die Breite der Schicht entfällt damit. Eine gleichzeitige Änderung früherer Zeiten, andere Eltern, mehrere intern geordnete Schichten in einem Schritt oder eine zusätzliche Wechselwirkung verändern die Voraussetzungen. Über sie entscheidet dieser Ausschluss nicht.

## N549 · Welche Last soll der Träger übernehmen?

Im Kontrollaufbau von N522–525 mit den sechs vorbereiteten r-Zeiten bei 2,5 unterscheiden wir zwei Aufgaben. Der Vektor **b** enthält die 198 Änderungen gegenüber denselben Stämmen ohne X und Y, ergänzt um R_X und R_Y. Der Vektor **R** enthält alle 200 Reaktionen nach dem Anbau, einschliesslich der bereits vorhandenen p-Lasten. Beide Vektoren summieren sich wegen der paarweisen Beiträge zu null. Wer nur b kompensiert, braucht weiterhin die bisherige Stützung. Für diese Prüfung bleiben die Modellzeiten die von N523. Die Werte für einen anderen Anbau, etwa eine Fortsetzung von p, wären neu zu bestimmen.

## N550 · Wie viel muss zwischen den Stämmen übertragen werden?

Die beiden ersten r führen zu X. Die übrigen vier führen direkt zu Y. Nur am ausgewählten Eingang des Senders ändern wir r um ε. Bezeichne die Summe von b im Sender mit D und im anderen Stamm mit E. Die Elternbeiträge aller alten Orte einer Seite zu X sind m_X mal die halbe Ableitung ihrer Massenterme nach x. Gleiches gilt für die alten Beiträge zu Y nach y. Beim Vergleich der beiden Seiten heben sich bei denselben x und y alle symmetrischen Terme auf. Aus den Störtermen −2ε(x−r)+ε² und 18ε(y−r)−9ε² in N512 folgt exakt

    D − E = ε(9m_Y − m_X),      D + E = −R_X − R_Y.

Die erste Gleichung gilt auch bei gehaltenen neuen Zeiten. Sie verlangt die angeschlossene, symmetrisch aufgebaute Ordnung.

## N551 · Grenze getrennter Stützen

Nach dem erneuten Lösen gilt D = −E = ε(9m_Y−m_X)/2. Bei der unveränderten Eingabe ist D null. Bei ε = +0,001 liegt D zwischen 0,0147830038 und 0,0147830040, bei −0,001 zwischen −0,0146751970 und −0,0146751968. Beide Sender liefern dieselben Schranken. Da die alten Stämme vor dem Anbau je für sich eine Reaktionssumme null haben, gilt der Befund auch für ihre vollen Summen.

Ist die potentielle Energie eines Trägers auf einer Seite unter gemeinsamer Verschiebung aller seiner Anschluss- und Hilfskoordinaten invariant, summieren sich ihre Ableitungen zu null. Im statischen Gleichgewicht der Hilfskoordinaten müssen daher die Anschlusskräfte dieser Seite allein zu null summieren. Zwei solche getrennten Träger reichen bei den Störungen nicht. Ein gemeinsamer Träger, ein weiterer Anschluss oder eine Impulsänderung im Träger verändert diese Bedingung.

## N552 · Welche Dynamik wird zusätzlich angesetzt?

Als mechanischen Test behandeln wir die Zeiten t als Koordinaten mit einer eigenen Entwicklungsvariablen λ. Wir setzen die generalisierte X6-Kraft gleich **+R**. Dazu dient das Potential V = −(L²/4096) S der gewichtseliminierten Wirkung mit den gegebenen festen Anfangsgewichten. Für b allein verwenden wir dieselbe Vorschrift für die Wirkungsdifferenz. Das Vorzeichen, λ, positive Trägheiten M_i, μ und die Trägerenergie U sind neue Annahmen. Für eine freie Hilfskoordinate u setzen wir

    T = (Σ M_i (dt_i/dλ)² + μ (du/dλ)²)/2,
    M_i t_i'' = −∂ᵢV − ∂ᵢU,       μ u'' = −∂ᵤU.

Bei konstanter Ordnung und festen Parametern folgt d(T+V+U)/dλ = 0 durch Multiplikation mit den Geschwindigkeiten und Summation. Das gilt im glatten inneren Modellbereich. Eine Änderung der Ordnung ist in diesen Gleichungen nicht enthalten.

## N553 · Ein gemeinsamer Träger für einen Zustand

Sei f entweder b oder R. An eine freie Koordinate u koppeln wir 200 Federn mit vorzeichenbehafteten Ruheversätzen a_i und Steifigkeit κ > 0. Wir wählen

    U = κ/2 Σ (t_i−u−a_i)²,       a_i = t_i*−u*−f_i*/κ.

Am vorbereiteten Zustand mit Stern ist ∂ᵢU = f_i* und ∂ᵤU = −Σ f_i* = 0. Mit verschwindenden Anfangsgeschwindigkeiten ist das ein statisches Gleichgewicht. Der Träger kann sogar die Last an p übernehmen. Allerdings werden die Gegenkräfte im Voraus in den Ruheversätzen gespeichert. Die gemeinsame Koordinate setzt Zugang zu beiden Stämmen voraus. Weder räumliche Lokalität noch Stabilität folgt aus der Konstruktion.

## N554 · Wie teuer ist die Vorspannung?

Der Speicherinhalt beträgt Σ f_i²/(2κ). Für κ = 1 und gekoppelte Nullstörung ergeben sich aus den Druckwerten von N523 folgende Einschliessungen in den Einheiten des Hilfsmodells.

| Aufgabe | Gespeicherter Betrag |
|---|---:|
| Zusatzlast b | 1 696 223,7061 bis 1 696 223,7064 |
| Volle Last R | 3 199 713 041,28 bis 3 199 713 041,30 |

Beim reversiblen Vorspannen aus dem entspannten Zustand bei gehaltenen Koordinaten ist dieser Betrag als Arbeit zuzuführen. Bei veränderlichen a_i tritt die Leistung −Σ κ(t_i−u−a_i) a_i' in der Bilanz auf. Eine spätere Neueinstellung oder ein Zuschalten der Federn ist damit als eigener Eingriff zu bilanzieren. Die Rechnung enthält weder die Erzeugung von X und Y noch die Herstellung der sechs r-Zeiten. Es handelt sich um keine universelle Kostenschranke, denn κ ist frei und eine Umrechnung in Joule fehlt.

## N555 · Kann derselbe konvexe Träger mehrere Zustände halten?

Nehmen wir ein festes, differenzierbares, gemeinsam konvexes Potential U(t,u) auf einem konvexen Bereich an. Hier darf u beliebig viele freie Hilfskoordinaten umfassen. An zwei statischen Lösungen 0 und 1 gilt ∇U = (f,0). Addiert man die beiden Tangentenungleichungen der Konvexität, folgt notwendig

    (t¹−t⁰) · (f¹−f⁰) ≥ 0.

Die Hilfskoordinaten dürfen sich dabei vollständig neu einstellen. Der Test setzt weder eine bestimmte Federanordnung noch die Eindeutigkeit der Hilfslösung voraus.

## N556 · Gegenprobe mit dem vollständigen Reaktionsvektor

Gegenüber der Nullstörung bewegt sich unter den alten Zeiten nur das ausgewählte r. Bei neu gelösten X und Y sind deren Reaktionen in beiden Zuständen null. Damit bleibt für f = R allein ε(R_r¹−R_r⁰). Für den Eingang des ersten Stamms bei +0,001 fällt R_r von −3457,89213259 auf −3461,36566495. Das Produkt liegt um −0,00347353236. Beide Vorzeichen der Eingabe und beide Sender liefern jeweils weniger als −0,0034. Somit kann kein einziger unveränderter konvexer Träger unter der Kraftannahme aus N552 alle diese vollständigen Zustände statisch halten. Dass ein Träger pro Zustand konstruiert werden kann, bleibt damit vereinbar.

## N557 · Was zeigt der Wechsel des Senders?

Bei gehaltenen X und Y sind deren Verschiebungen null. Dann scheitert derselbe Test sowohl für R als auch für b. Bei neu gelösten X und Y ist das Produkt für b hingegen positiv, etwa +0,00000314887 bei +0,001. Der Vergleich mit der Nullstörung allein entscheidet die Zusatzaufgabe daher noch nicht.

Wir prüfen deshalb zusätzlich zwei neu gelöste Fälle gegeneinander. Beim Übergang von Sender B mit −0,001 zu Sender A mit +0,001 steigen die r-Zeiten an den Orten 83 und 182 jeweils um 0,001. Wieder sind b_X und b_Y in beiden Fällen null. Die Summe der beiden r-Beiträge zum Skalarprodukt für b ist **−0,00004734824** mit Fehler höchstens 4·10⁻¹¹. Damit scheitert selbst für die reine Zusatzlast ein einzelner konvexer Träger für alle diese neu gelösten Zustände. Der positive und der negative Vergleich für b schliessen gemeinsam auch eine Umkehr des Vorzeichens als Rettung dieser Aufgabe aus.

Ausserdem ist bei gehaltenen X und Y die zentrierte zweite Differenz der r-Last für beide Aufgaben ungleich null. Eine feste lineare Federantwort mit festen Versätzen würde entlang dieser geraden Eingabefolge eine affine Antwort liefern und scheitert dort unabhängig vom Kraftvorzeichen.

## N558 · Nachrechnung und Entscheidung

[last.py](last.py) liest die 24 Kontrollen aus [bilanz.json](bilanz.json) von N523. Es verwendet rationale Intervalle mit konservativem Fehler 10⁻⁸ je Druckwert, prüft die Summen und die Differenzgleichung und vergleicht die Sekanten beider Sender. Für die Speicherwerte wird der Fehler durch Σ(|f_i|η + η²/2) mit η = 10⁻⁸ eingeschlossen. Die zusätzliche Projektion der gerundeten Last auf Summe null kontrolliert die Federbilanz. Das exakte Verschwinden der Summe folgt schon aus N525. In [last.json](last.json) stehen jeweils die beiden Intervallgrenzen als Brüche.

Die Übernahme einer einzelnen statischen Präparation gelingt mit gesetzten Zusatzdaten. Bei einem unveränderten konvexen Träger scheitern die volle Last und die Zusatzlast jeweils am Vorzeichentest. Der Ausschluss für die volle Last hängt von der Kraftkonvention ab. Andere stationäre Zeiten, nichtkonvexe Träger, laufende Impulsübertragung und eine autonome Bildung der Versätze bleiben offen. Es gibt hier keine physikalische Energie- oder Zeitkalibrierung.

## N559 · Was zählt als Geburt?

Wir kehren für einen gesonderten Test zum symmetrischen Aufbau aus N529–538 zurück. Beide Stämme haben je drei r-Orte mit Zeit 1,8. Die alten Uhren bleiben fest. Es gibt keinen Leser. Ein Paar aus je einem r beider Seiten schlägt einen eigenen neuen Ort X vor. Ein Vorschlag G ist eine Teilmenge der neun Paare. Alle neuen Orte sind unvergleichbar. K = |G| zählt Orte, 2K zählt Links vor der Entscheidung. Nur ein **nichtleerer** Vorschlag ohne mehrfach benutzte Eltern wird als Ganzes angenommen. Leere und abgelehnte Vorschläge erzeugen null Orte. Die Kapazität ist eine Zusatzannahme.

## N560 · Wirkung und Symmetrie

Nach N530 trägt jeder neue Ort bei x★ dieselbe Wirkung s = 16 − 1024(m/L)² mit 43 < m < 44 < L/8 bei. Damit gilt ΔS = Ks und s > 0. Die leere Schicht ist das eindeutige Minimum. Unter den 72 Vertauschungen der drei Zweige links und rechts einschliesslich Stammtausch zerfallen die 512 Vorschläge in 26 Bahnen. Für K von 0 bis 9 ergibt die Aufzählung 1, 1, 2, 4, 5, 5, 4, 2, 1, 1 Bahnen. Symmetrie verlangt nur innerhalb einer Bahn gleiche Wahrscheinlichkeit. Ein Gewicht allein nach ΔS auf beschrifteten Vorschlägen macht dagegen alle Vorschläge gleicher Grösse gleich wahrscheinlich, sofern diese Grösse positives Gesamtgewicht hat.

## N561 · Ein prüfbarer Referenzansatz

Setze zusätzlich das Gewicht exp(−βΔS) = zᴷ auf jeden beschrifteten Vorschlag, z > 0. Die Normierung (1+z)⁹ ergibt unabhängige Paare mit Wahrscheinlichkeit z/(1+z). Für durchschnittlich sechs vorgeschlagene Links muss z = 1/2 gelten. Die mittlere Linkzahl ist hier vorgegeben. Weder dieses Budget noch das exponentielle Gewicht oder das Zählmass folgen aus der stationären Wirkung. Anders als in N529 schwankt die Zahl der Links.

## N562 · Was bleibt nach der Auswahl?

Für K = 1, 2, 3 gibt es jeweils C(3,K)² K! erfolgreiche Vorschläge, also 9, 18 und 6. Grössere scheitern. Das Erfolgsgewicht ist 9z + 18z² + 6z³. Normierung wie in N561 liefert bei z = 1/2

* P(leer) = 512/19683,
* P(angenommen) = 1664/6561,
* mittlere Zahl erzeugter Orte = 896/2187 je Versuch.

Wer nur zulässige Paarungen einschliesslich der leeren anbietet, normiert stattdessen mit 1 + 9z + 18z² + 6z³. Bei gleichem z erreicht dieses andere Verfahren 39/43 nichtleere Schichten und hat ein anderes Vorschlagsbudget.

## N563 · Was lassen wir bei der Gegenprobe unverändert?

Wir fordern Symmetrie wie in N560 und vor der Entscheidung dieselben Daten wie bei N561. Dazu gehören die Verteilung des ganzen Einsatzvektors jeder Seite getrennt und alle gemeinsamen Zweierverteilungen der neun Paarindikatoren. Jeder Einsatzvektor zählt die Benutzungen der drei r seiner Seite. Seine Summe bestimmt K. Daher stimmen auch die Verteilungen von Wirkung und Kosten sowie die Leerwahrscheinlichkeit überein. Nach N534 gilt dies sogar für den gesamten Reaktionszuwachs jedes Stammes getrennt. Wir prüfen, ob diese Beobachtungen die **zusätzliche** Hypothese unabhängiger Auswahl bestätigen können.

## N564 · Der verbleibende Spielraum

Bei K = 1 gelingt jeder Vorschlag. Bei K = 2 scheitert ein Vorschlag genau dann, wenn auf einer Seite ein Ort doppelt benutzt wird. Das kann bei zwei verschiedenen Paaren nie auf beiden Seiten zugleich geschehen. Die beiden lokalen Verteilungen bestimmen daher diesen Beitrag vollständig. Bei K ≥ 4 gibt es keinen Erfolg. Nur K = 3 bleibt für die Erfolgsfrage offen.

Bedingt auf K = 3 bezeichnen M, V, P und S die Bahnen 111/111, 111/210, 210/210 und 111/300 aus N531. Die Ziffern sind absteigend sortierte Einsatzvektoren, die Seiten ungeordnet. In der Referenz haben die Bahnen die Wahrscheinlichkeiten (6,36,36,6)/84. Im Unterschied zu N532 sind hier auch Sterne S erlaubt.

## N565 · Scharfe Schranken bei drei Paaren

Eine bestimmte Seite zeigt bedingt auf K = 3 das Profil 300 mit Wahrscheinlichkeit 1/28 und 111 mit Wahrscheinlichkeit 5/14. Wegen des Stammtauschs ist damit die Masse von S gleich 1/14. Für die Bahnmassen gilt M + (V+S)/2 = 5/14. Mit t als Wahrscheinlichkeit von M folgt

    (M,V,P,S) = (t, 4/7 − 2t, 5/14 + t, 1/14),    0 ≤ t ≤ 2/7.

Alle diese Gesetze sind erreichbar. Man wählt gleichverteilt innerhalb der jeweiligen Bahn und lässt alle K ausser drei unverändert. Symmetrie erhält die Verteilung der unsortierten Einsatzvektoren. Die erwartete Zahl gemeinsam ausgewählter Kombinationen zweier Paare mit geteiltem Elternort ergibt sich aus der Summe von d(d−1)/2 über alle sechs Einsatzhäufigkeiten d. Für die Kombinationen ohne gemeinsamen Elternort bleibt der Rest von K(K−1)/2. Innerhalb jeder Klasse wirkt die Gruppe transitiv. Somit bleiben auch alle Zweierverteilungen gleich, mit gemeinsamer Einschlusswahrscheinlichkeit 1/9 vor der Bedingung auf K. Nur t = 1/14 entspricht bei K = 3 der Gleichgewichtung aller beschrifteten Vorschläge.

## N566 · Wie gross ist der Unterschied?

P(K = 3) = 1792/6561. Die Erfolgswahrscheinlichkeit je Versuch ist 512/2187 + t·1792/6561. Die mittlere Zahl erzeugter Orte ist 256/729 + 3t·1792/6561.

| Wahl | Erfolg | Erzeugte Orte im Mittel |
|---|---:|---:|
| t = 0 | 1536/6561 | 768/2187 |
| Referenz t = 1/14 | 1664/6561 | 896/2187 |
| t = 2/7 | 2048/6561 | 1280/2187 |

Die Endpunkte sind scharf unter N563. [wahl.py](wahl.py) zählt die 512 Mengen, vergleicht alle 36 Paarkombinationen, sämtliche Einsatzvektoren, Bahnsymmetrien und Erfolge mit exakten Brüchen. Die abweichenden Gesetze setzen zusätzliche Korrelationen voraus. Sie widerlegen die Identifizierbarkeit aus diesen Beobachtungen. Sie widersprechen keiner Rechnung, die Unabhängigkeit bereits voraussetzt.

## N567 · Welche Beobachtung fehlt?

Bei K = 3 ist der Indikator von M die Summe der sechs Produkte je dreier Paarindikatoren entlang der sechs vollständigen Paarungen. Kein Vorschlag dieser Grösse enthält zwei verschiedene vollständige Paarungen. Der bedingte Mittelwert dieser einen gemeinsamen Grösse bestimmt t und damit beide Spalten aus N566. Unabhängige Wiederholungen bei identischer Vorbereitung liefern für jeden isoliert beobachteten Stamm vor der Entscheidung dieselbe Verteilung ganzer lokaler Folgen unter allen drei Gesetzen. Eine gemeinsame Beobachtung oder die Auswertung nach der Entscheidung kann sie trennen.

## N568 · Bleibt die lokale Last unsichtbar?

Bei Annahme erhöht jede Nutzung eines r dessen Reaktion um m(x★−r) > 0. Symmetrie verteilt die mittlere Zahl erzeugter Orte gleichmässig auf die drei r jeder Seite. Selbst am unteren Endpunkt entstehen deshalb pro r im Mittel mindestens (256/2187)·m(x★−r) an zusätzlicher Reaktion je Versuch, sofern abgelehnte Vorschläge spurlos entfallen. Der Mittelwert verschwindet auch bei unabhängigen Wiederholungen nicht. Für einen erneuten Versuch am Ausgangszustand müsste man die erste Änderung rückgängig machen oder einen neuen identischen Aufbau bereitstellen. Diese Rechnung liefert weder den Träger der Zusatzlast noch eine Regel für die Fortsetzung im veränderten Zustand oder eine Rate pro physikalischer Zeit.

## N569 · Was heisst hier Wiederholung?

Wir verlangen für den strengen Test eine Festlegung der Anschlüsse aus dem bisherigen Zustand, unveränderte alte Zeiten, zulässige Gewichte, freie neue Uhren und vollständige Übernahme der Einzelreaktionen ohne erneute Präparation. Eine dynamische Alternative müsste den Übergang und die Leistung beim Umschalten angeben. Zusätzlich untersuchen wir als schwächere Kontrolle, wie viele Paare bei fortdauernder äusserer Stützung Platz haben. Wir kehren für beide Fragen zu r = 2,5 zurück.

## N570 · Warum eine einzelne Schicht Spuren hinterlässt

Sei A die Menge der alten Vorfahren aller neuen Orte einer endlichen Antikette, also die Vereinigung ihrer Vergangenheiten bei einer reinen Erweiterung nach oben. Ist A nicht leer, wähle ein maximales i in A. Zwischen i und jedem seiner neuen Nachfolger liegt kein alter Ort, sonst wäre dieser in A grösser als i. Kein neuer Ort kann dazwischenliegen. Bei festen alten Zeiten und Gewichten sowie strikter Ordnung gilt daher

    ΔR_i = Σ_{z neu, i≺z} m_z (t_z−t_i) > 0.

Der Satz benötigt keine Auswahlregel. Er verbietet bei positiven Massen das unveränderte Fortbestehen sämtlicher alter Reaktionen. Er verbietet keine Entlastung einer bereits negativen Reaktion. Intern geordnete Pakete wie X vor Y fallen nicht unter diesen Beweis.

## N571 · Kann Y selbst einen neuen Kontakt tragen?

N543 schliesst p unter den maximalen Eltern aus, N542 die geschützten Maxima. Für ein Kind von Y bleiben Y allein oder bei j = 3 zusätzlich das freie r. Wie in N541 entwickeln wir um die jeweilige Y-Zeit. Für d > 0 lautet die halbe Massenableitung b+ad. Aus der direkten Zählung in [folge.py](folge.py) folgen

| j | weiteres r | b gerundet | a |
|---:|---|---:|---:|
| 3 | nein | −35,093523 | −19 |
| 3 | ja | −28,097414 | −11 |
| 4 | nein | −32,620446 | −28 |

Die Stämme sind innerhalb der hier wirksamen Zweige symmetrisch. Die Intervalle ergeben b < −28. Bei innerem Gewicht ist die Reaktion des neuen Orts positiv. Ein solches freies Kind fehlt selbst bei gehaltenem Y. Ein Anschluss allein an ein übriges r würde Y umgehen und p unverändert lassen.

## N572 · Wiederverwendung früherer Anschlüsse

Wir erlauben versuchsweise die 45 bekannten Pakete aus N514 beliebig oft, mit identischen Zeiten pro Typ, ohne Kapazitätsregel aus N559. Jedes Paket enthält ein X mit je einem r aus jedem Stamm und ein nachfolgendes Y mit j = 3 oder 4 zusätzlichen r. Verschiedene Pakete sind unvergleichbar. Die Nummer der Hinzufügung bezeichnet eine Zählfolge, keine Zeit. Die alten Stützen dürfen jetzt veränderliche Kräfte aufbringen. Die Grenze 25 000 für jeden Reaktionsbetrag bleibt. Verschiedene Pakete haben keine gegenseitigen Vorfahren. Die 198 alten Reaktionen erhalten daher genau die Summe der Einzeländerungen. Jede neue Uhr behält ihre stationäre Lösung.

## N573 · Welcher Ort begrenzt die Zahl?

Wir wählen pro r-Zweig einen der beiden gleich belasteten ℓ-Orte. Jeder der sechs startet im offenen Intervall (−2065, −2064). Die Beiträge zu seiner Reaktion sind positiv bei Benutzung. Eine Auslassung gibt null. Die Summenspalte zählt alle sechs Vertreter pro Paket.

| j | über X | direkt an Y | Summe |
|---:|---:|---:|---:|
| 3 | 458,192476 | 584,634416 | 2670,288199 |
| 4 | 642,405092 | 190,819987 | 2048,090130 |

Die gerundeten Werte illustrieren die im Code mit Intervallen geprüften strikten unteren Schranken. Das Budget der sechs Vertreter ist kleiner als 6·27065 = 162390.

## N574 · Warum 80 Paare und gemischte 79 ausscheiden

Jedes Paket kostet an diesen sechs Orten zusammen mehr als 2048. Schon 80·2048 = 163840 überschreitet das Budget. Bei 79 Paketen mit wenigstens einem Dreierfall sind es mehr als 78·2048 + 2670 = 162414. Auch diese Möglichkeit entfällt. Diese Abschätzung erlaubt beliebige, sogar vom bisherigen Verlauf abhängige Auswahl.

## N575 · Die ganzzahlige Lücke

Bei 79 reinen Viererfällen geht in jedem Stamm genau 79 Mal ein Zweig über X. Mindestens einer der drei Zweige wird dafür mindestens 27 Mal verwendet. Da in jeder anderen Runde derselbe Zweig direkt an Y liegt und der X-Beitrag grösser ist, erhält er mehr als 27·642 + 52·190 = 27214. Das übersteigt 27065. Damit scheitert auch der letzte Fall, den die Summengrenze noch offen liess.

## N576 · Eine Konstruktion mit 78 Paaren

Wir wählen j = 4 und in beiden Stämmen dieselbe zyklische Folge der drei X-Zweige, 26 vollständige Umläufe. Die übrigen vier r gehen jeweils an Y. Der Intervallkern prüft nach jedem Paket die gesamte Ordnung, Gewichte, geschützte Orte, alle neuen Reaktionen, Ziele und Lastgrenze. Bei 354 Orten beträgt der grösste Betrag 24 560,706044. Das nächste Paket führt zu 25 203,111136 an ℓ. Die 78 sind somit scharf in N572. Ein Startzweig, die relative Paarung und eine Reihenfolge sind von aussen vorgegeben.

## N577 · Kontrolle mit fester Belegung

Bei stets demselben X-Paar und j = 4 beträgt das Maximum nach 42 Paketen 24 916,548215. Beim 43. Paket sind es 25 558,953307. Der Unterschied entsteht bei denselben neuen Uhren und derselben Wirkung pro Paket. Die Grenze hängt von der Verteilung auf die Zweige ab. Beide Versuche lassen p in beiden Stämmen unverändert belastet. Die Zahlen in [folge.json](folge.json) umfassen jeweils auch den ersten unzulässigen Schritt.

## N578 · Was ist entschieden?

Die selbsttragende Fortsetzung scheitert hier bereits am ersten strengen Schritt. N548 schliesst die erforderliche Entlastung von p im geprüften Elternraum aus. N570 und N571 begrenzen die einzelne Folgeschicht. Der statische Träger aus N553 benötigt Präparationsdaten, und N566 liefert keine eindeutige Auswahl aus den verglichenen Beobachtungen. Diese Befunde betreffen verschiedene, ausdrücklich getrennte Tests. Selbst mit Stützung und vorgegebenem Zugriff auf frühere Zweige endet die Wiederverwendung aus N572 spätestens bei 78 Paaren. Ein dynamisch umgebauter Stamm, andere intern geordnete Anbauten und mitentwickelte Träger sind damit nicht entschieden. Die Suche nach einer autonomen Dauerfolge innerhalb der ausgeschlossenen Klasse endet.
