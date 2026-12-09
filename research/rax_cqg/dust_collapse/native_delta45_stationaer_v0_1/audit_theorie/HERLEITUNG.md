# δ45: geprüfte Restidentität und verbleibende stationäre Frage

Stand: 9. Dezember 2026. Dieser Bericht ist der getrennte Theorieaudit
nach der Versiegelung der Erstregister und ihren vollständigen Vergleichen.
Er liest die gespeicherten Koeffizienten und Endpunkte. Er konstruiert
keine weitere Identität und bewertet kein neues Polynom auf einer Box.

## 1. Ergebnis

Die beiden festgelegten stationären Differenzgleichungen wurden exakt
zerlegt und unabhängig gegengerechnet. In allen 32 ursprünglichen Fällen
ist A streng positiv. Der Rest R ist jedoch in beiden Familien ein
nichtverschwindendes Achtterm-Polynom. Jedes der 32 gespeicherten
Restintervalle enthält negative und positive Werte. Damit erfüllt kein
Fall eine der beiden vertraglichen Entscheidungsregeln.

| Familiengruppe | Fälle | A streng positiv | R-Intervall mit negativer und positiver Grenze | δ45 | Rang |
| --- | ---: | ---: | ---: | --- | --- |
| N25 heavy | 8 | 8 | 8 | UNDECIDED | OPEN |
| N25 light | 8 | 8 | 8 | UNDECIDED | OPEN |
| N26 heavy | 8 | 8 | 8 | UNDECIDED | OPEN |
| N26 light | 8 | 8 | 8 | UNDECIDED | OPEN |

Das ist ein vollständig ausgeführter und bestandener Rechenauftrag mit
einem unentschiedenen wissenschaftlichen Rangbefund. Ausführungs-PASS
und Rang-OPEN sind unterschiedliche Aussagen.

## 2. Die tatsächlich gespeicherten Polynome

Die ausgewählten ursprünglichen G-Zeilen heissen flow_y4 und flow_y5.
Ihre nullbasierten Indizes sind N25:12/13 und N26:13/14. Es wurden
S=F4+F5 und H=F4−F5 gebildet und in der festgelegten Variablenposition y4
monisch durch δ45=y4−y5 dividiert:

    H_N = A_N δ45 + R_N.

Die vollständigen Ergebnislisten stehen in `../Symbolregister.json` und
in `../audit_unabhaengig/Symbolregister.json`. In gewöhnlicher
Polynomschreibweise sind die dort gespeicherten Quotienten

    A25 = 9W − w11 + 9w12 − w13 + 8w14 − w23,
    A26 = −16W − w11 + 9w12 − w13 + 8w14 − w23 − w24.

In N25 ist W der ursprüngliche Terminalslot w24, in N26 der Terminalslot
w25. Das in A26 zusätzlich vorkommende w24 ist dort ein anderer, aktiver
Originalslot. Die Termnamen dürfen daher nicht zwischen den Ordnungen
ohne ihre Slotabbildung interpretiert werden.

In beiden Registern ist der folgende expandierte Rest gespeichert:

    R =  w4 y3 − 9 w4 y2 + 16 w4 y1 − 8 w4 y0
       − w5 y3 + 9 w5 y2 − 16 w5 y1 + 8 w5 y0.

Dies ist eine Wiedergabe der bereits versiegelten acht Koeffizienten,
keine neue Faktorisierung. Der Rest ist y4-frei und sogar unabhängig von
y5, ist aber kein Nullpolynom. Eine neue Faktorisierung, eine alternative
Gruppierung und deren Intervallbewertung gehören nicht zu dieser Studie.

Die Originalzeilen bleiben durch die Rückidentitäten
F4=(S+H)/2 und F5=(S−H)/2 genau erhalten. Der unabhängige Prüfer hat
zusätzlich H=Aδ45+R und R=H|y4=y5 vollständig koeffizientenweise geprüft.
Die Restsubstitution ist eine algebraische Definition; sie setzt y4=y5
nicht in eine Zustandsbox ein.

| Ordnung | F4-Terme | F5-Terme | S-Terme | H-Terme | A-Terme | R-Terme |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N25 | 16 | 16 | 26 | 20 | 6 | 8 |
| N26 | 18 | 18 | 29 | 22 | 7 | 8 |

Die Hauptkonstruktion verwendete die festgelegte Monomregel, die
Gegenkonstruktion eine getrennte sparse Langdivision. Der Vergleich der
sechs vollständigen Polynome umfasst 194 gespeicherte nichtnull
Koeffizientenzellen und findet keine Abweichung. Das sind Darstellungs-
zellen, keine zusätzlichen wissenschaftlichen Versuche.

## 3. Was die Intervalle beweisen

Die 32 originalen final_state-Boxen wurden weder verändert noch geteilt.
Pro Implementierung entstanden genau 64 expandierte Polynom-
Intervallbewertungen, je Fall A und danach R. Die gespeicherten Spuren
umfassen 464 Monomdatensätze. Der Vollvergleich umfasst 4336
Intervallfeld-Vorkommen beziehungsweise 8672 Endpunktvorkommen, ohne
Abweichung. Wiederholte Endpunkte innerhalb einer Spur sind in diesen
Zählern enthalten.

Für jeden Fall c gilt aus den rationalen Endpunkten

    0 < untere(A_c) ≤ obere(A_c),
    untere(R_c) < 0 < obere(R_c).

Damit ist A an jedem Punkt der jeweiligen Box positiv. Über R folgt
allein eine gültige Einschliessung. Eine expandierte Einschliessung, die
null enthält, beweist weder einen Nullpunkt von R auf der ganzen Box
noch einen Nullpunkt auf der stationären Lösungsmenge. Sie beweist auch
nicht R≡0. Der Achtterm-Befund widerlegt bereits die letztere
Polynombehauptung.

Der im Faktorzeugen-Vorpaket bewiesene exakte kartesische Wertebereich
betraf das Produkt disjunkter linearer Faktoren des festen Minors.
Diese spezielle Exaktheitsaussage darf nicht ohne zusätzlichen Beweis
auf die jetzige expandierte A/R-Rechnung übertragen werden.

## 4. Weshalb der Rangstatus offen bleibt

Sei Σ_c die ursprüngliche stationäre Lösungsmenge im Archivfall c.
Weil F4=F5=0 gilt, folgt auf Σ_c

    A_N(x) δ45(x) + R_N(x) = 0.

Die positive A-Einschliessung macht die logische Beziehung präzise:

    Für x in Σ_c gilt δ45(x)=0 genau dann, wenn R_N(x)=0.

Diese Äquivalenz erfordert keine neue variable Division oder
Intervallbewertung. Sie folgt unmittelbar aus der Restidentität und
A_N(x)≠0. Der aktuelle Test entscheidet jedoch nicht, welche Werte
R_N tatsächlich auf Σ_c annimmt. Positives A allein erzwingt weder
δ45=0 noch δ45≠0.

Für die erste vertragliche Regel fehlt R(B_c)=[0,0]. Für die zweite
Regel fehlt ein nullfreies Restintervall. Deshalb lautet der Status
in allen 32 Fällen UNDECIDED und der Rangstatus OPEN. Die bisherige
Nullfreiheit der fünf anderen Minorfaktoren ändert daran nichts.

Der bereits generisch bewiesene Rang sechs von C bleibt eine eigene
Aussage über den Polynomraum. Er beweist den Rang nicht an den
stationären Punkten. Umgekehrt würde auch ein späterer Beweis δ45=0
nur diesen festen Minor ausschliessen; er würde keinen gesamten
Rangabfall von C nachweisen.

Die geerbte Regularität von M=∂G/∂u bleibt getrennt davon bestehen.
An den entsprechenden stationären Ausgangspunkten gilt weiterhin
D_q u=−M⁻¹C. Diese Identität ist eine Aussage über die jeweilige lokale
mathematische Karte, keine retardierte Dynamik und keine gemeinsame
physikalische Anfangspräparation für N25 und N26.

## 5. Herkunft, Grenzen und nächster enger Test

Der neue Auftrag hat das Originalmodell und seine gehaltenen Daten
unverändert verwendet. Die übernommene Existenz stationärer Lösungen
und die M-Regularität besitzen eigene Herkunftsnachweise. Die
Arithmetikaudits liefern keinen unabhängigen Neubau dieser früheren
Zertifikate. Die Hauptkonstruktion beobachtete höchstens 26 bzw. 29
explizite Monome in einem Ergebnis-Dictionary. Die Budgetprüfung ist
keine formale Aussage über den gesamten Prozessspeicher.

Der nächste Quellpfad lässt sich ohne neue Rechnung eingrenzen. Im
ursprünglichen G stehen bei beiden Ordnungen an den Indizes 0 und 1
die Labels density_w4 und density_w5. Jede dieser Originalzeilen hat
neun gespeicherte Terme und hängt nur von den frühen Uhren y0,…,y3
sowie y4 beziehungsweise y5 ab. Sie gehören bereits zum stationären
System. Ihr Quellenname bedeutet nicht, dass sie die Gleichheit
w4=w5 vorgeben.

Der neue, separat vorbereitete `../Anschlussvertrag.md` lässt genau
diese beiden Zeilen zu. Er sieht die feste Summe/Differenz und die
monische Division der Differenz durch y4−y5 vor, gefolgt von derselben
beschränkten Intervallprüfung auf den 32 Archivboxen. Dieser Auftrag
ist hier **NEXT_CONTRACT_NOT_RUN**. Seine erwartete Antwort wird weder
vorausgesetzt noch nachträglich zum Ergebnis dieses Pakets gezählt.

P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation
und gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED.

## Belege

- `../Symbolregister.json` und `../Symbolvergleich.json`: volle Symbolik
  und Vergleich der getrennten Konstruktionen.
- `../Intervallregister.json`, `../audit_unabhaengig/Intervallregister.json`
  und `../Integrationsregister.json`: alle 32 Originalfälle und Spuren.
- `NACHAUDIT.json`: reine Nachprüfung der gespeicherten Endpunkte,
  Polynomstruktur und logischen Status; keine neue Polynomrechnung.
- `VORAB_AUDIT.md` und `PREEXEC_CODE_AUDIT.md`: vor der Ausführung
  geprüfte mathematische Regeln und Codefassung.
