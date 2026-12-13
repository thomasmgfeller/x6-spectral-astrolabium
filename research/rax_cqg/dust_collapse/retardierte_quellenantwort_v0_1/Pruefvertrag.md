# Prüfvertrag: retardierte Quellenantwort auf archivierten Ordnungen

Stand: 8. Dezember 2026. Ausgangscommit: `f21852e86061e8a99d7fb1a7cc7f1483be3824a6` (PR #458).

## Zeitpunkt und Aussagebereich

Dieser Vertrag wird nach Sichtung der archivierten Eingaben und einer algebraischen Voranalyse, vor dem integrierten Hauptlauf, lokal fixiert. Ein SHA-256 dokumentiert den verwendeten Text. Dies ist keine extern beglaubigte Vorregistrierung und kein empirischer Blindtest. Die erwartete Empfänger-Inkompatibilität ist bereits aus den archivierten Zeilen erkennbar und wird als gezielte mathematische Prüfung behandelt.

Gegenstand ist ein **neues, masseloses, retardiertes Skalar-Testgesetz auf festen endlichen Ordnungen**. Es ersetzt im deklarierten Test den früheren symmetrischen Skalaroperator. Es wird NICHT als aus der bisherigen gemeinsamen Staubwirkung abgeleitet bezeichnet. Die 34 alten Staubzustände dienen ausschließlich als archivierte Hintergründe und zur Prüfung positiver Materialmarken; sie werden weder verändert noch zu einer gemeinsamen kausalen Staubentwicklung erklärt. Ihre alten Uhr-/Dichtewerte stimmen zwischen Endtypen nicht notwendigerweise überein. Die direkte Staub-Skalar-Kopplung bleibt null; ein vollständiger gekoppelter Lauf ist damit weiterhin offen.

## Eingaben und Bezeichnungen

`eingaben/modell.json` wird aus dem unveränderten, per Git-Blob und publiziertem SHA-256 geprüften Datensnapshot extrahiert. Die drei Bezeichnungen N23/N25/N26 zählen die Staubereignisse. Hinzu kommen zwei bereits archivierte skalare Hilfsorte `b,c`, sieben vorgeschaltete Präfixereignisse `p0,...,p6` und ein zusätzlicher Empfänger `r`. Die vollständigen neuen Ordnungen haben deshalb 33, 35 bzw. 36 Ereignisse. Staubereignisse heißen `v0,...`; die Namen sind transportierbare Rollen, keine physikalische Auszeichnung aus einer Geburtsnummer.

Alle 32 zulässigen frühen Geburten aus den drei sechselementigen Anfangsidealen werden durch sämtliche Vorgängerideale aufgezählt. Das neue `p6` hat genau dieses Vorgängerideal. Alle sieben Präfixereignisse liegen vor jedem Ereignis der jeweiligen archivierten Skalarordnung und vor `r` (derselbe ordinale Anschluss wie bisher). Beide archivierten Empfängeranschlüsse 11 und 13 werden verwendet. Insgesamt: 32 × 3 × 2 = 192 Feldprobleme. Diese Fälle sind keine unabhängigen empirischen Stichproben.

## Operator, Quelle und Randdaten

Der normalisierte unverschmierte 4D-BD-Testoperator ist

`A_xx = -1`, `A_xy = (1,-9,16,-8)[n(x,y)]` für `y ≺ x` und `n<4`, sonst null.

Dabei zählt `n(x,y)` ausschließlich die offenen Intervallereignisse. Mit physischer Skala wäre `B = 4/(sqrt(6)*ell^2) A`. Die Gleichung im Lauf ist `A phi = j`, also `j = sqrt(6)*ell^2/4 J`. Die Skala bleibt in allen Fällen gleich. Die sieben früheren Parameter des symmetrischen Operators werden nicht ohne neue Herleitung als Massenparameter übernommen.

Auf dem vollständigen Anfangsideal `I={p0,...,p6}` gilt `phi=0`. Diese Werte ersetzen dort die Entwicklungsgleichungen; die frühen Quellen sind null. Alle übrigen Skalarfelder sind frei. Für `F=C\I` gilt `A_FF phi_F = j_F`. Es gibt keine vorgeschriebenen Zukunftsrandwerte außerhalb der ausdrücklich als Kontrollziele formulierten Werte. Auch die alten skalaren Randorte sind im neuen Test Entwicklungsvariablen. Diese Änderung gegenüber einer zweiseitigen stationären Randaufgabe ist ausdrücklich Teil des neuen Modells.

Quellen sind ausschließlich an den 18 archivierten Orten erlaubt: v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,v12,v13,v14,v16,v18,v19,v21, jeweils zusätzlich auf Erreichbarkeit von v1 geprüft. An allen anderen entwickelten Orten, insbesondere `r`, ist `j=0`. Der Empfänger bleibt passiv. Ein Quellenvektor darf pro frühem Präfix gewählt werden, muss jedoch für alle drei Endtypen und beide Empfängeranschlüsse derselbe sein. Er enthält keine spätere Endtypinformation. Ein solcher Vektor ist zunächst eine idealisierte vorab bereitgestellte Präparation; die physische Realisierung der markierten Quellenstellen wird nicht hergeleitet.

## Beizubehaltendes Ziel und Diagnose

Primär werden die bisherigen Feld-Sollwerte unverändert übernommen:

`phi(v6)=phi(v11)=phi(v13)=phi(v22)=phi(b)=phi(c)=phi(r)=1`.

Die Menge entspricht `{6,11,13}` zusammen mit den alten aktiven Orten außerhalb der zugelassenen Quellen und dem Empfänger. Andere Felder werden nicht auf null gesetzt; außerhalb der kausalen Zukunft von v1 müssen sie aufgrund der Quellenstützung automatisch null bleiben. Die früheren Haltekräfte werden nicht als neue Eingänge eingeführt: Unter reiner Zukunftserweiterung ändert ein retardiertes Gesetz die frühere Lösung nicht.

Geprüft werden (a) jeder einzelne Anschluss, (b) beide Anschlüsse je Endtyp und Präfix mit gleichem Befehl, (c) alle sechs Varianten je Präfix mit gleichem Befehl. Machbarkeit wird durch exakte Quellen-/Feldzeugen, Unmöglichkeit durch exakte rationale linke Nullzeugen entschieden. Alle Zeugen werden in den ursprünglichen Gleichungen kontrolliert.

Als vorab deklarierte **Diagnose**, ausdrücklich ohne Freigabe des alten Ziels, wird nur die Bedingung `phi(v11)=1` entfernt; alle anderen Bedingungen bleiben bestehen. Dies prüft, ob der erwartete Konflikt eine minimale Zieländerung statt einer anderen Wachstumsregel verlangt. Eine solche erfolgreiche Diagnose zählt nicht als Erfüllung des Primärvertrags. Der analytisch erwartete Zusammenhang ist `phi(v11)-phi(v13)=25 phi(v6)` für gleiche passive Empfängerwerte in beiden Anschlüssen.

## Prüfgates

1. Rekonstruktion und Herkunft: exakte Übereinstimmung der extrahierten Ordnungen mit dem archivierten Snapshot, Prüfung aller 32 Vorgängerideale und Transitivität.
2. Antwort: Vorwärtseinsetzung für sämtliche freien Einzelquellen; identische direkte Matrixinverse durch eine unabhängig implementierte Fraction/Gauss-Rechnung; Residuen exakt null.
3. Kausalität: alle Antwortkoeffizienten außerhalb von Quelle und kausaler Zukunft verschwinden, einschließlich unvergleichbarer Paare.
4. Stamm: sämtliche Antwortkoeffizienten zwischen gemeinsamen Stammpunkten bleiben unter den beiden Fortsetzungen exakt gleich. Gleiche Anfangsdaten dürfen nicht aus späteren Endtypdaten rekonstruiert werden.
5. Präfix: Nullwerte auf dem angeklebten Frühideal lassen alle alten Antwortoperatoren unabhängig vom frühen Geburtsausgang. Dies ist eine zu prüfende Degenerierung des Experiments, kein Diskriminierungserfolg.
6. Umbenennung: eine deterministische nichttriviale Permutation aller Rollen/Knoten je Feldproblem transportiert Operator und Lösung identisch; die Berechnung benutzt keine numerische Geburtsordnung.
7. Variation: `S_resp=a^T W(A_FF r + A_FI f-j)` liefert bei Variation nach a exakt die definierte Feldgleichung. Das bloß verdoppelte Einfeldfunktional muss im Negativtest eine nichtretardierte Gleichung ergeben. Kein mikroskopischer In-In-Nachweis wird daraus behauptet.
8. Materielle Erreichbarkeit: positive späte Staubereignisse werden aus allen relevanten Archivzuständen identifiziert. Ihre Beziehung zu jedem Empfänger wird explizit geprüft; fehlende Erreichbarkeit ist ein exaktes Hindernis.
9. Stabilitätsdiagnostik: exakte maximale Zeilensumme und maximaler Betrag des inversen normierten Operators; keine Verwechslung mit physischer Instabilität oder einem Kontinuumslimit.
10. Referenz: N19-Einheitsquellen auf denselben elf freien Punkten und denselben festen Kragen müssen das archivierte retardierte Antwortregister reproduzieren. Dieser Referenzvertrag bleibt getrennt von der neuen Anfangsideal-Aufgabe.

## Physikalischer Status

Nicht Gegenstand dieses Laufs: neue Staubgleichungen, Dynamik der Ordnung, quantitative Rückwirkung, physischer Sender/Detektor, Flächen- oder Radiuskalibrierung, P3. Ein Erfolg eines Feld- oder Variationsgates bedeutet keine Freigabe dieser Aufgaben. P3 bleibt HOLD; acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN.

## Primärquellen

- Dowker und Glaser, Causal set d'Alembertians for various dimensions, https://arxiv.org/abs/1305.2588 (minimaler Operator).
- Dable-Heath, Fewster, Rejzner und Woods, Algebraic Classical and Quantum Field Theory on Causal Sets, https://arxiv.org/abs/1908.01973 (Quellenkonventionen und Cauchy-Bereiche).
- Belenchia, Benincasa und Dowker, The Continuum Limit of a 4-dimensional Causal Set Scalar d'Alembertian, https://arxiv.org/abs/1510.04656 (Grenzwert und Voraussetzungen).
- Galley, The classical mechanics of non-conservative systems, https://arxiv.org/abs/1210.2745 (verdoppelte Variation).
- Rideout und Sorkin, Classical sequential growth dynamics for causal sets, https://arxiv.org/abs/gr-qc/9904062 (separater Wachstums-Negativtest).
