# Ergebnisaudit: stationäre Gewichtsgleichheit

**Status: PASS_STORED_RESULT_AUDIT. In allen 32 unveränderten stationären
Archivfällen gilt w4=w5. Der genaue stationäre C-Rang bleibt OPEN.**
Stand: 10. Dezember 2026, Europe/Zurich.

Dieser Audit liest die vorhandenen vollständigen Symbol- und
Intervallregister, ihre Vergleichsregister, vier Phasensiegel und sechs
tatsächlich beobachtete Erstprozesse. Er berechnet keine neue
Flussdifferenz, Division, Faktorisierung, Matrixeinschränkung, Rangzahl
oder wissenschaftliche Intervallbewertung. Vorhandene rationale
Intervallendpunkte werden ausschliesslich auf ihre gespeicherten
Schlussbedingungen geprüft.

## 1. Exakter Befund aus dem festgelegten Versuch

In beiden Ordnungen liefert die gespeicherte Produktidentität

    T_N = B_N (w4−w5) + E_N,
    B_N = y3 − 9 y2 + 16 y1 − 8 y0,
    E_N = 0 als Polynom.

Diese Formel gibt unmittelbar die vier vorhandenen B-Koeffizienten
wieder. Der Nullrest ist in beiden vollständigen Symbolregistern als
leere Termliste vorhanden und durch Produkt- und Restsubstitutions-
identitäten bestätigt. Er wurde nicht allein aus einem numerischen
Nullwert geschlossen.

| Gegenstand | N25 | N26 |
| --- | ---: | ---: |
| Originale Variablen | 46 | 48 |
| Terme in F4/F5 | 16/16 | 18/18 |
| Terme in H | 20 | 22 |
| Terme in T | 8 | 8 |
| Terme in B | 4 | 4 |
| Terme in E | 0 | 0 |
| Gemeinsame gespeicherte Koeffizientenzellen | 70 | 76 |
| Explizites Polynom-Dictionary: beobachtetes Maximum | 21 | 23 |

Die beiden allein zugelassenen zusätzlichen Vergleichsfragen
B_N=K_N und B_N=−K_N sind in beiden Ordnungen **false**. Daher wird
keines der alten K-Intervalle als Identitätsersatz verwendet. Das
Gewichtszertifikat beruht auf den neu vorgeschriebenen B-Bewertungen.
Es wurde kein weiterer symbolischer Vergleich zwischen B und K
ausgeführt und keine zusätzliche Beziehung zu K behauptet.

## 2. Warum die Gewichtsgleichheit folgt

Sei S_c die ursprüngliche stationäre Lösungsmenge im unveränderten
Archivfall c. Die geerbten Zertifikate sichern stationäre Existenz
und y4=y5 an genau denselben Originalzuständen. Daher gilt auf S_c
die ausgewählte ursprüngliche Flussdifferenz H_N=0 und nach der
bereits erlaubten Einschränkung auch T_N=0.

Die neuen B-Einschliessungen sind in **jedem der 32 Fälle strikt
positiv**. Die E-Einschliessungen sind jeweils genau [0,0], passend
zum vollständig gespeicherten Nullpolynom. Für jedes x in S_c gilt
somit

    0 = T_N(x) = B_N(x) (w4(x)−w5(x)),    B_N(x)>0.

Daraus folgt w4(x)=w5(x). Die Schlussregel benötigt keine neue
punktweise Division, keine Boxkontraktion und keinen neuen
numerischen Lösungspunkt. Sie gilt für alle stationären Lösungen
in der jeweiligen gebundenen Box, nicht für alle Punkte der Box
oder sämtliche Lösungen ausserhalb der zertifizierten Fälle.

| Archivfamilie | Fälle | B strikt positiv | E exakt null | w4=w5 stationär |
| --- | ---: | ---: | ---: | ---: |
| N25 heavy | 8 | 8 | 8 | 8 |
| N25 light | 8 | 8 | 8 | 8 |
| N26 heavy | 8 | 8 | 8 | 8 |
| N26 light | 8 | 8 | 8 | 8 |

Das Integrationsregister weist damit 32 Gleichheitszertifikate,
keinen Nichtnullfall, keinen unentschiedenen Gewichtsfall und keinen
NOT_CERTIFIED-Fall aus. Das gemeinsame frühe und späte Datenpaket,
die Terminalslots und alle ursprünglichen Boxhashes bleiben erhalten.

## 3. Was die neue Gleichheit für C bedeutet

Die neue Relation ergänzt die bereits bewiesene Uhrgleichheit. An
den untersuchten stationären Mengen stimmen nun sowohl y4/y5 als
auch w4/w5 überein. Daraus folgt keine Identifikation oder Löschung
der beiden Ereignisse, keine physikalische Eichsymmetrie und keine
Abzählung physikalischer Freiheitsgrade.

Der vor der neuen Rechnung durchgeführte reine Supportaudit bestätigt:
**Weder w4 noch w5 kommt in irgendeiner der 396 ursprünglichen C-Zellen
vor.** Die Aussage stimmt mit dem geerbten Supportaudit überein.
Eine alleinige weitere Substitution w4=w5 ändert daher keine dieser
Polynomzellen. Auch nach y4=y5 kann keine Gewichtsabhängigkeit neu
entstehen.

Ein nochmaliger formal identischer Ranglauf unter w4=w5 würde somit
keine neue algebraische Einschränkung von C testen. Die zusätzliche
Gewichtsgleichheit löst das offene stationäre Rangproblem nicht. Zwei
Relationen zwischen Zustandskoordinaten bedeuten insbesondere nicht,
dass vom Rang einer sechs Spalten umfassenden Ableitungsmatrix einfach
zwei abzuziehen wären.

Die C-Rangfelder bleiben in allen 32 Fällen OPEN; es gibt keinen
neuen C-Ranglauf. Unter der getrennt geerbten M-Regularität bleibt
D_q u=−M⁻¹C gültig. Die neue Gewichtsidentität widerruft diese
Regularität nicht und bestimmt den Rang von D_q u nicht zusätzlich.

## 4. Vollständigkeit der gespeicherten Prüfungen

Die gesamten gemeinsamen Familien-Payloads beider Symbolregister
stimmen exakt überein, einschliesslich aller Originalzeilen, H/T,
δ_w/B/E/K, Labels, Variablenfolgen und Identitätsbefunde. Insgesamt
sind 146 gespeicherte Koeffizientenzellen und 20 Identitätsprüfungen
gebunden. Die zusätzlichen Gegenprüfspuren enthalten ihrerseits
ausschliesslich übereinstimmende linke/rechte Koeffizienten und
explizite Differenzen null.

Die vollständigen gemeinsamen Intervall-Payloads stimmen ebenfalls
exakt überein. Je Implementierung liegen 64 B/E-Bewertungen vor,
einschliesslich der 32 leeren E-Datensätze. Der Vergleich umfasst
128 Monomdatensätze, 128 Potenzschritte, 960 Intervallfeld-Vorkommen
und 1920 rationale Endpunkt-Vorkommen. Es gibt keine Abweichung.
Diese Zahlen sind Spuren- und Vergleichszähler, keine zusätzlichen
wissenschaftlichen Archivfälle.

## 5. Quellen, Siegel und echte Erstprozesse

Die Planversiegelung bindet 536 Dateien, SHA-256
`a05ab32c811f310fac0b977a96d0d63db380a9342d9143c0175a98f5fc818c3a`.
Alle vier vorhandenen Phasensiegel wurden gegen sämtliche gebundenen
Dateibytes überprüft. Die Kerncodes stimmen weiterhin mit dem
Vorabaudit überein. Plan, beide Symbol-Erstläufe, erste Symbolbindung,
Vollvergleich, Intervallfreigabe, beide Intervall-Erstläufe und
Intervallbindung stehen in der erforderlichen zeitlichen Reihenfolge.

| Tatsächlich beobachteter Erstprozess | Sekunden | Status |
| --- | ---: | --- |
| Hauptsymbolik | 0,439166 | PASS |
| Unabhängige Symbolik | 0,579251 | PASS |
| Vollständiger Symbolvergleich | 0,269741 | PASS |
| Haupt-Intervallphase | 0,491007 | PASS |
| Unabhängige Intervallphase | 0,605473 | PASS |
| Vollvergleich und Schlussregeln | 0,264692 | PASS |

Alle Prozesse besitzen Exitcode null, keinen Timeout, leeres Stderr,
den passenden exklusiven Startbeleg und den Hash ihres tatsächlichen
Ausgaberegisters. Die gespeicherten Vorher-/Nachher-Schnappschüsse,
Quellmitgliedschaften und Codemitgliedschaften sind jeweils identisch.
Die Sekunden sind beobachtete Erstprozesszeiten; sie werden nicht
als spätere Finalreplay-Zeiten ausgegeben.

**Die beiden abschliessenden Replays der endgültigen Paketfassung
sind zu diesem Auditzeitpunkt noch ausstehend.** Ihre tatsächliche
Durchführung wird separat beobachtet. Dieser Audit behauptet weder
deren Abschluss noch eine externe Replikation.

## 6. Fachlich sinnvoller Anschluss und physikalische Grenzen

Die zuvor festgelegten beiden 48-Term-Zeugen der eingeschränkten
C-Matrix bleiben bei ihren 32 bestehenden expandierten
Intervallbewertungen nullhaltig. Eine feste Faktorisierung genau
dieser vorhandenen Zeugen mit unabhängig geprüfter Rückexpansion
und unveränderten Boxen ist deshalb eine geeignete nächste Frage.
Sie kann die Ursache der offenen Zeugenbewertung genauer lokalisieren,
ohne einen anderen Minor auszuwählen oder eine neue C-Matrix zu
konstruieren. Eine erfolgreiche Nullfreiheit wird dabei nicht
versprochen. Die Faktorzerlegung wird in dieser Gewichtsstudie
nicht ausgeführt.

P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik
bleiben NOT_DERIVED. Gemeinsame vollständige physikalische
Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung bleiben
NOT_PROVED. Die Ergebnisse betreffen die vorhandenen endlichen
stationären Archivmodelle; sie sind keine Lösung des physikalischen
Staubkollapses oder Nachweis einer Singularitätsauflösung.
