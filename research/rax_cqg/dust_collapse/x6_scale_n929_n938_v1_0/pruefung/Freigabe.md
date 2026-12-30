# N934 · Mechanische Rampe für den elastischen Abruf

Nach [Beschluss N933](N933.md) · [Rechnung](freigabe.py) · [Schranken](freigabe.json)

**Teilnachweis.** Am Übergang B nach C kann ein stetiges Nockenprofil den idealen Schaltbefehl ersetzen. Dazu braucht der folgende Entwurf eine exakt zentrierte Nullführung und einen idealen richtungsselektiven Rollkontakt. Die älteren Schalter bleiben im Modell. Die Versuche mit dem ursprünglichen Puls und dieser Rampe sind getrennte Varianten.

## Nocke und Leistung

Der erste Rotor trägt eine beidseitig geführte Kurvennut. Ihre Trägheit sei in der bisherigen Rotorträgheit enthalten. Sie bewegt einen radialen Schlitten der Masse μ = 10⁻¹⁹. Seine Lage X(θ) ist gebunden, daher hat er keine unabhängige freie Anfangsgeschwindigkeit. Die beiden N933-Folger bleiben als Lasten am Rotor, ihre Meldungen werden nicht benutzt.

Der Differenzabgriff treibt eine masselose Scheibe mit Winkelgeschwindigkeit (s a u₂ − b u₃)/D bei D = 10⁻⁴. Ein masseloses Rad am Schlitten überträgt nur die tangentiale Bewegung am Radius X schlupffrei auf das Federende. Die radiale Bewegung ist ideal frei. Man kann dies als Geschwindigkeitsbindung mit f = X/D schreiben

    h′ = f (s a u₂ − b u₃).

Der Kontakt liegt stets an. Bei X = 0 steht das Federende auch bei drehender Scheibe still. Die Tangentialkraft k h wird durch Führung und Lager aufgenommen, ihr Moment an der Scheibe ist −X k h. Auf B und C wirken daraus die Paar-Kräfte aus N933 multipliziert mit f. Die Leistungsbilanz ist

    −f k h (s a u₂ − b u₃) + k h h′ = 0.

In der idealen Bindung tritt keine radiale Kraft aus der Tangentialreaktion auf. Insbesondere wäre die holonome Gleichung h = f(s a q₂ − b q₃) hier falsch. Sie führte zu einer anderen Steuerlast. Der tangential benötigte Kraftbetrag bleibt unter 2,53·10⁻¹⁰. Angenommen wird eine Haftkapazität von mindestens 10⁻⁹ in dieser Richtung, ohne radiale Reibung. Die Lager können den Impuls aufnehmen. Ihre festen Stützen leisten keine Arbeit.

## Profil und Rückwirkung

Auf der steigenden Flanke ist X = A(3z²−2z³), wobei z über die Flankenbreite von 0 auf 1 wächst. Auf der fallenden Flanke gilt das gespiegelte Profil. Dazwischen ist X = A, ausserhalb X = 0. Es gelten A = D ± 10⁻⁶ und je Flanke eine unabhängige Breite zwischen 1,9 und 2,1 Millionsteln rad. Die Mitten liegen bei 0,099340 und 0,099385 rad, jeweils zuzüglich 10⁻⁷ rad. Um die Mitten gelten voneinander unabhängige Geometriefehler von ±1,106·10⁻⁶ und zusätzliche positive Winkelverschiebungen bis 5,001·10⁻⁷ rad. Diese Bereiche überdecken die ursprüngliche Winkelunsicherheit und die aus den Nachläufen möglichen Winkelbeiträge. Beim neuen Entwurf sind es feste Geometrieparameter.

Mit Xθ und Xθθ als Winkelableitungen lautet das am Antrieb zurückwirkende Schlittenmoment

    M = −μ Xθ (Xθθ θ′² + Xθ θ″).

Die Leistung M θ′ ist die negative Änderungsrate der kinetischen Schlittenenergie. Der Term mit θ″ vergrössert die wirksame Trägheit um μ Xθ². Sie bleibt positiv. Die Nocke ist stetig differenzierbar und stückweise glatt, die Flankenenden erzeugen keinen Impuls. Zur Begrenzung der positiven Rückwirkung gehört eine ständig wirksame Bremse mit Momentbetrag zwischen 0,298 und 0,302 Millionsteln zum Entwurf. Unter dem N923-Lastbudget liegen die Beträge der drei Geschwindigkeiten W, Y und c aus der Taylorhülle unter eins. Mit 160(W′−c)(Y′−c) als ursprünglichem Rotormoment gilt daher |θ″| < 641. Aus den Ableitungsgrenzen 1,5 A/B und 6 A/B² für Flankenbreite B folgt |M| < 1,34·10⁻⁷. Die Bremse überwiegt. Alle Zusatzmomente zusammen liegen strikt zwischen −1,169·10⁻⁵ und null, innerhalb der bisherigen Hülle. Die Abschätzung gilt durch Fortsetzung über die Flanken hinweg. Die Bremswärme bleibt unter 3,021·10⁻⁸ und die Schlittenenergie unter 3,18·10⁻¹⁴.

## Abruf und Grenzen

Da der gesamte innere Generator mit demselben f ≥ 0 multipliziert wird, gilt die [elastische Lösung](Elastik.md) mit der integrierten Dauer ∫ f dt. Wegen der symmetrischen Flanken beträgt die Fläche ∫ f dθ genau A/D mal Abstand der beiden Flankenmitten. Für die Zeitintegration genügt die Division der Flächengrenzen durch die entgegengesetzten Winkeltempo-Grenzen. Die effektive Dauer liegt bei 4,18608 bis 4,84802 Millionsteln. Die wirkliche Speicherzeit endet bereits am Beginn der ersten Flanke. Für sie zählt deshalb der ungünstigste halbe Breitenabzug zusätzlich zu beiden alten Nachläufen. Entsprechend endet die Übergabe frühestens am Ende der zweiten Flanke, danach wird noch der volle Nachlauf zugelassen.

* Speicherzeit mindestens 0,0001323605. Ende samt Nachlauf vor 0,009998919.
* Bei verbundenem Zweig aktiv gerichtet 0,0095799 bis 0,010229, bei Null im Betrag unter 0,000329. C bleibt im Betrag der Relativlage unter 2,882·10⁻⁶.
* Die Norm- und Driftgrenzen an B gelten unverändert. Die Einzelkraft liegt auch bei grösstem A unter 2,562·10⁻⁷. Die Eingangshüllen umfassen alle Fälle aus N933. Eine Kreuzung kehrt den B-Beitrag um. Beim Unterbruch bleibt C frei.

**Grenze der Nullführung.** Bereits bei X = 10⁻⁶ statt null im Ruheabschnitt und h₀ = 10⁻⁶ wirkt an C vor der Freigabe eine Kraft im Betrag von mindestens 1,212·10⁻¹⁰. Das widerlegt die anfängliche Isolation bei einer solchen unabhängig verschobenen Führung. Die genaue Zentrierung ist also eine echte Zusatzannahme. Endliche Kontaktfläche, rotierende Massenträgheit, Rollverluste und Fertigung einer exakten Nullrast sind offen. Die Rechnung beschreibt einen bedingten passiven Mechanismus, kein vollständiges Gerät.
