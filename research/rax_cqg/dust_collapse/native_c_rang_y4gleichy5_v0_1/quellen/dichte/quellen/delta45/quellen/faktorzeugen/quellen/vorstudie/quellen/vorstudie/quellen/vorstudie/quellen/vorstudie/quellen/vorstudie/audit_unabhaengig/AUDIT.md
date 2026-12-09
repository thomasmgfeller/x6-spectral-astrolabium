# Unabhängige interne Gegenprüfung der frühen Randkovektoren

**Status: PASS.** Geprüft wird der endliche Anschlussvertrag des unter
PR #464 veröffentlichten Pakets, Ausgangscommit
`ca2fb584f8d97ff360415f757d4aae9c004339b1`.

## Umfang und Unabhängigkeit

`unabhaengig_pruefen.py` importiert weder die neue Theorie- oder
Intervallimplementierung noch eine ältere wissenschaftliche Python-Datei.
Das Programm liest ausschließlich die gepinnten ursprünglichen JSON-Daten:
die vollständigen Ordnungen und Paarkoeffizienten, die ursprünglichen
Zentren, die rationalen Vorkonditionierer, die Variablenreihenfolgen und die
bereits publizierten Zertifikatsdaten. Seine Intervalloperationen auf
rationalen Endpunkten, die ursprünglichen Residuen, ihre vollständigen
Jacobi-Matrizen und sämtliche Randableitungen sind separat implementiert.

Die Theorie wird zusätzlich ohne Computeralgebrasystem geprüft: Ein eigener
endlicher Polynomalgebra-Code baut die volle Wirkung aus den Paarkoeffizienten
auf, differenziert sie formal und vergleicht die rationalen Monomkoeffizienten
mit dem Theorieregister. Die vier festen Nullgewichte bleiben dabei feste
Stratumwerte. Die Terminalargumente `tau,W` besitzen eigene Namen; `tau` wird
nicht mit dem gehaltenen Argument `y7` identifiziert.

Geteilt werden die ursprünglichen Eingabedaten und die Python-Standardbibliothek
`fractions.Fraction`. Dies ist eine unabhängige interne Implementierung, keine
externe personelle Replikation und keine Prüfung durch einen Beweisassistenten.

## Originalzertifikate und fünf sichere Bildschnitte

Sei `R(z,p)` das vollständige ursprüngliche Residuensystem, `c` sein archiviertes
Zentrum und `A` der archivierte rationale Vorkonditionierer. Die ursprüngliche
Box `B(c,r0)` und die gehaltene Parameterbox `P` bleiben fest. Das Programm
berechnet `R(c,P)` und die vollständige Intervallmatrix `J(B(c,r0),P)` neu.

Für `G_p(z)=z-A R(z,p)` werden die radiusgewichteten Schranken geprüft:

```text
q_i = sum_j sup |(I-AJ)_ij| r_j/r_i < 1,
b_i = q_i + sup |(A R(c,P))_i|/r_i < 1.
```

Alle 32 ursprünglichen Zertifikate bestehen. Ihre nach außen gerundeten
veröffentlichten Zeilen- und Gesamtschranken stimmen exakt mit dem neuen
Prüfer überein. Damit existiert für jedes feste `p` in `P` die jeweilige
eindeutige vollständige Nullstelle in der ursprünglichen Box. Der
Vorkonditionierer wird weder neu bestimmt noch aus Gleitkommazahlen erzeugt.

Für eine nachweislich wurzelerhaltende aktuelle Box `B(c,r)` liefert die
Mittelwertdarstellung der Fixpunktgleichung für jede ihrer Nullstellen:

```text
|z*_i-c_i| <= M_i
M_i = sup |(A R(c,P))_i| + sum_j sup |(I-AJ(B(c,r),P))_ij| r_j.
```

Die nach außen gerundete Bildgrenze und die nächste Box sind exakt

```text
Mhat_i = max(10^(-28), ceil(10^28 M_i) / 10^28),
rnew_i = min(r_i, Mhat_i).
```

Beide zum Schnitt verwendeten Boxen enthalten jede betrachtete Nullstelle;
deshalb erhält der Schnitt sie uniform für alle gehaltenen Parameter. Eine
Komponente darf unverändert bleiben. Das positive Mindestgitter verhindert
eine unzulässige Nullradiusdarstellung, ohne die Einschließung zu verkleinern.
Die Zentren und Parameterboxen bleiben unverändert.

Der Prüfer führt **genau fünf** Schritte pro Fall aus. Bei den neun zuvor
verengten Fällen werden die bereits publizierten fünf Schritte und Endboxen
exakt reproduziert; sie erhalten keinen sechsten Schritt. Bei den übrigen
23 Fällen werden die fünf erlaubten Schritte erstmals ausgeführt. Alle
160 Eingangs-, Bild- und Ausgangsradiuslisten stimmen exakt mit der separaten
Intervallimplementierung überein. Ordnung, Positivität der nicht zum
Nullstratum gehörenden Gewichte und das feste Nullstratum werden weiterhin
auf den ganzen Endboxen geprüft.

## Randableitungen und gemeinsame Parameter

Aus der vollen Wirkung

```text
Q = 19 sum_j w_j + sum_(i<j in the causal order) k_ij w_j (y_j-y_i)^2
```

werden alle gehaltenen partiellen Ableitungen separat ausgewertet. Mit der
vertraglichen Definition `p_b=-d_b S_on` und `Q=-38 S(s*y,w)` gelten
`p_y=(partial_y Q)/38`, `p_w=(partial_w Q)/38` sowie `p_T=p_y/s` bei derselben
positiven Skala `s` in beiden Geschichten. Der Hüllensatz setzt die volle
freie Stationarität voraus. Die separat geprüften freien Uhrgleichungen an
den vier Nullgewichtsorten werden dabei nicht entfernt.

Die 18 Komponenten stehen in der festen Reihenfolge

```text
y0,y1,y2,y3,w0,w1,w2,w3,y7,y8,y9,y10,w7,w8,w9,w10,tau,W.
```

Die Kovektoren werden auf ganzen Lösungsboxen eingeschlossen. Es werden keine
Boxen durch Mittelpunkte ersetzt. Die eigene Polynomalgebra bestätigt alle
36 allgemeinen Komponentenformeln für N25 und N26, beide vollständigen
Uhrverschiebungsidentitäten und die vier allgemeinen frühen
Gewichtsgleichheiten.

Die vier frühen Uhrdifferenzen sind stets `N26 minus N25`. Identische
Monome, die nur gemeinsame gehaltene Parameter enthalten, werden vor der
Intervallauswertung exakt gestrichen. Ihre Identität wird als Polynom geprüft.
Für die verbleibenden Beiträge genügen getrennte äußere Einschließungen der
beiden Geschichten; sie sind konservativ für den gemeinsamen Parameterraum.
Die vier Differenzpolynome stimmen exakt mit der separat hergeleiteten
Theorie überein. Alle nichtfreien Argumentplätze bleiben unverändert;
insgesamt werden **704** solcher Koordinatenidentitäten kontrolliert.

## Ergebnis der Gegenprüfung

| Prüfung | Ergebnis |
| --- | ---: |
| Ursprüngliche uniforme Vollzertifikate | 32 bestanden |
| Exakte Bildschnitt-Schritte | 160 bestanden |
| Exakt reproduzierte bereits verengte Fälle | 9 |
| Fälle mit fünf neu ausgeführten erlaubten Schritten | 23 |
| Exakt übereinstimmende Randkomponentenintervalle | 576 |
| Verglichene N25/N26-Paare | 16 |
| Exakt übereinstimmende frühe Uhrdifferenzen | 64 |
| Uniform getrennte frühe Uhrdifferenzen | 64 |
| Nicht entschiedene frühe Uhrdifferenzen | 0 |
| Formal übereinstimmende allgemeine Randpolynome | 36 |
| Vollständige formale Uhrverschiebungsidentitäten | 2 |
| Allgemeine frühe Gewichtsgleichheiten | 4 |
| Allgemeine gekürzte Uhrdifferenzpolynome | 4 |

In jedem der 16 benannten Paare ist die Vorzeichenfolge der frühen
Uhrdifferenzen `(-,+,-,+)`. Der kleinste zertifizierte absolute Abstand tritt
bei `light`, `m=27`, `y3` auf und ist größer als die rationale untere Grenze
`5.46049 * 10^(-8)` in der Normierung `p_y`. Für `p_T` ist derselbe Abstand
durch die gemeinsame positive Skala `s` zu teilen. Es wird keine numerische
physikalische Skala festgelegt. Die vollständigen rationalen Endpunkte sind
im [unabhängigen Register](Unabhaengiges_Register.json) gespeichert.

Fünf gezielte negative Kontrollen werden zurückgewiesen: der fehlende Faktor
`1/38`, ein umgekehrtes Kovektorvorzeichen, das Weglassen der Terminaluhr aus
der vollständigen Verschiebungsbilanz, die Abänderung einer vorgeschriebenen
Radiuskomponente um eine Gittereinheit und eine veränderte gemeinsame
gehaltene Parametergrenze. Sie kontrollieren konkrete Fehlerfälle bei
Normierung, Vollständigkeit, festem Rechenbudget und Paarzuordnung.

## Aussagegrenzen und Reproduktion

Die Ergebnisse betreffen ausschließlich die 32 benannten Archivfälle des
modifizierten Paarkerns und die acht diskreten Terminalgewichte. Sie gelten
uniform über die jeweiligen gehaltenen Parameterboxen. Sie schließen in
diesen Paaren gleiche frühe mathematische Uhrkovektoren aus; zugleich bleiben
die vier frühen Gewichtskovektoren bei gleichen frühen Uhren exakt gleich.
Es folgen weder ein allgemeiner Nichtexistenzsatz noch physikalische
Akausalität, eine retardierte Anfangswerttheorie oder eine physikalische
Auswahl des modifizierten Kerns.

Der Standardaufruf ist vollständig lesend:

```sh
python3 -B audit_unabhaengig/unabhaengig_pruefen.py --check
```

Er reproduziert das unabhängige Register, vergleicht sämtliche Ergebnisse mit
den anderen beiden Rollen und prüft die gespeicherte Zusammenfassung. Die
Option `--only-cross-check` überspringt ausdrücklich die erneute unabhängige
Intervallrechnung und dient nur dem Vergleich bereits erzeugter Register.
Sie wird nicht als vollständiger Replay ausgegeben. Nur `--write` erzeugt
Dateien.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls und Materietransfer bleiben NOT_DERIVED.**
