# Stationäre Gleichheit y4=y5 und ihr genauer Rangbefund

Stand: 9. Dezember 2026. Dieser Theorieaudit liest die versiegelten
Symbol-/Intervallregister und ihre Vergleiche. Er führt keine weitere
Polynomkonstruktion, Faktorisierung, Matrixeinschränkung, Rangrechnung
oder Boxbewertung aus.

## 1. Der neue bewiesene Schluss

**An sämtlichen zu den 32 ursprünglichen Archivfällen gehörenden
stationären Lösungen gilt y4=y5.** Damit verschwindet der bisherige
feste 6×6-Minor auf diesen stationären Mengen. Der Gesamtrang der
vollständigen C-Matrix bleibt OPEN.

| Fälle | Anzahl | K-Intervall streng negativ | E=[0,0] | Stationär δ45=0 | Rang |
| --- | ---: | ---: | ---: | ---: | --- |
| N25 heavy | 8 | 8 | 8 | 8 | OPEN |
| N25 light | 8 | 8 | 8 | 8 | OPEN |
| N26 heavy | 8 | 8 | 8 | 8 | OPEN |
| N26 light | 8 | 8 | 8 | 8 | OPEN |

Diese Aussage folgt aus bereits vorhandenen ursprünglichen Gleichungen.
y4=y5 wurde weder vorausgesetzt noch dem Modell als neuer Constraint
hinzugefügt. Die rechteckigen Zustandsboxen wurden nicht verändert.

## 2. Exakte Identität aus den Originalzeilen

Die Original-G-Zeilen mit den Labels density_w4 und density_w5 liegen
in beiden Ordnungen an den nullbasierten Indizes 0 und 1. Ihre Identität
mit den jeweiligen F-Zeilen, rationalen Koeffizienten und Normierungen
wurde geprüft. Die Labels bezeichnen die Herkunft der Gleichungen;
sie bedeuten nicht, dass die Gewichte w4 und w5 gleichgesetzt werden.

Aus diesen beiden Zeilen D4,D5 wurden genau Sρ=D4+D5 und Hρ=D4−D5
gebildet. Die vollständig geprüfte monische Division liefert in beiden
Ordnungen

    Hρ_N = K_N (y4−y5) + E_N,
    K_N = 16 y0 − 32 y1 + 18 y2 − 2 y3,
    E_N = 0 als Polynom.

Die angegebene K-Formel gibt die vier versiegelten Koeffizienten wieder.
E ist in beiden Symbolregistern die explizite leere Termliste. Seine
Nullheit wurde durch vollständige Produkt- und Substitutionsidentitäten
geprüft; sie wird nicht nur aus einer numerischen Nullausgabe gefolgert.

| Ordnung | D4-Terme | D5-Terme | Sρ-Terme | Hρ-Terme | K-Terme | E-Terme |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N25 | 9 | 9 | 13 | 8 | 4 | 0 |
| N26 | 9 | 9 | 13 | 8 | 4 | 0 |

Die beiden Rückidentitäten D4=(Sρ+Hρ)/2 und D5=(Sρ−Hρ)/2 erhalten die
Originalzeilen genau. Die Hauptrechnung verwendete die vorgegebene
Monomregel, die Gegenrechnung eine getrennte sparse Langdivision. Der
Vergleich umfasst 86 gespeicherte nichtnull Koeffizientenzellen und
findet keine Abweichung. K und E sind pbar-frei; die vollständigen
46/48 Originalvariablenpositionen bleiben in den Exponentenvektoren erhalten.

## 3. Intervallzertifikat und Satz

Pro Implementierung wurden genau 64 K/E-Datensätze auf den unveränderten
32 Originalboxen erzeugt. Auch das Nullpolynom E erhielt je Fall seinen
vorgesehenen [0,0]-Datensatz. Die Spuren enthalten 128 Monomdatensätze,
960 Intervallfeld-Vorkommen beziehungsweise 1920 Endpunktvorkommen.
Der vollständige Vergleich findet keine Abweichung. Diese Spurenzähler
sind keine zusätzlichen wissenschaftlichen Fälle.

In jedem Fall c erfüllt das gespeicherte K-Intervall

    untere(K_c) ≤ obere(K_c) < 0.

Die Ungleichung benutzt die vollständigen rationalen Endpunkte. In den
heavy-Fällen liegt K ungefähr bei −2,33333, in den light-Fällen ungefähr
bei −2,35091. Diese Dezimalzahlen sind reine Orientierung; der Nachweis
benutzt weder Rundung noch eine numerische Nulltoleranz.

**Satz.** Sei Σ_c die ursprüngliche stationäre Lösungsmenge des Falls c
innerhalb seiner archivierten Box B_c. Dann gilt δ45=0 auf Σ_c.

**Beweis.** Für x∈Σ_c gelten D4(x)=D5(x)=0 und folglich Hρ(x)=0.
Die exakt geprüfte Polynomidentität und E≡0 geben
K(x)δ45(x)=0. Das negative Intervall für K auf der gesamten Box zeigt
K(x)≠0. Daher muss δ45(x)=0 gelten. Die Schlussregel verwendet keine
neue Intervallbewertung und keine Division durch einen variablen
Ausdruck. □

Der Schluss gilt für jede stationäre Lösung innerhalb des jeweiligen
Originalfalls, nicht nur für einen gerundeten Mittelpunkt. Er behauptet
keine globale Gleichheit für beliebige Modellzustände ausserhalb des
nachgewiesenen K≠0-Bereichs. Ein stationärer Punkt mit K=0 wäre durch
diese Argumentation allein nicht entschieden.

## 4. Konsequenz für den bisherigen Minor

Die vorgelagerte Faktorzeugenstudie hat für den unveränderten festen
Minor exakt bewiesen

    D_N = γ_N (y12−y9)(y11−y8)(y6−y7)(y4−y5)(y10−y14)W,
    γ25 = −331776,   γ26 = −1048576.

An den jetzigen stationären Lösungen ist der Faktor y4−y5 genau null.
Somit ist D_N dort genau null. Der Befund beruht nicht auf ungenügender
Rechengenauigkeit oder nur auf einer nullhaltigen Einschliessung: Dieser
festgelegte Zeuge kann an diesen Lösungen kein Rangsechs-Zertifikat liefern.

Davon ist die vollständige Matrix C_N=∂G_N/∂q zu unterscheiden. Sie hat
32×6 beziehungsweise 34×6 Einträge. Ein verschwindender ausgewählter
6×6-Minor beweist keinen Rang kleiner als sechs; andere Zeilen können
weiterhin einen nichtnull Minor bilden. Deshalb lautet der neue
Minorstatus ZERO_ON_STATIONARY_SET, der gesamte Rangstatus jedoch OPEN.

Die alte generische Rangsechs-Aussage für C im freien Polynomraum bleibt
damit vereinbar: Ein generisch nichtnull Minor kann auf der stationären
Teilmenge verschwinden. Die tatsächliche Einschränkung der gesamten C-
Matrix auf y4=y5 und ihr Rang sind in diesem Paket noch nicht berechnet.

## 5. Konsequenz für den früheren Rest R

Die vorherige, getrennt geprüfte flow-Identität lautet auf derselben
stationären Menge H=Aδ45+R=0. Mit dem nun bewiesenen δ45=0 folgt dort
unmittelbar R=0. Dazu wird der alte Rest weder faktorisiert noch erneut
auf einer Box ausgewertet.

R bleibt als Polynom in freien Argumenten ein Achtterm-Polynom. Seine
alten expandierten Boxintervalle bleiben unverändert nullhaltig. Das
ist kein Widerspruch: Die stationäre Menge ist nur eine Teilmenge der
vollen kartesischen Box. Ein nichtnull Polynom kann auf dieser
Teilmenge verschwinden.

Eine Gleichheit w4=w5 wurde in diesem Auftrag **nicht geprüft** und wird
nicht als Ergebnis ausgewiesen. Ebenso werden keine physikalische
Austausch-Symmetrie oder eichreduzierte Freiheitsgradzählung behauptet.

## 6. Regularität und physikalische Reichweite

Die Existenz stationärer Lösungen und die Regularität der gemischten
Matrix M=∂G/∂u wurden aus getrennten unveränderten Quellen übernommen
und über alle 32 Originalzustandshashes gebunden. Der vorhandene
Schur-Nachweis der M-Regularität wird durch den Nullminor von C nicht
aufgehoben. M und C sind unterschiedliche Ableitungsmatrizen.

An den vorhandenen regulären stationären Ausgangspunkten bleibt
D_q u=−M⁻¹C und damit Rang(D_q u)=Rang C gültig. Das beantwortet den
numerischen Rang von C noch nicht. Die Relation beschreibt jeweils
eine lokale mathematische Randkarte bei ihren gehaltenen Daten; sie
ist keine retardierte Dynamik und keine gemeinsame physikalische
Anfangspräparation beider Ordnungen.

Die verwendeten y-Koordinaten werden durch die Gleichheit nicht als
physikalische Eigenzeiten identifiziert. P3 bleibt HOLD, die acht
Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls,
Materietransfer und retardierte Dynamik bleiben NOT_DERIVED; gemeinsame
physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung
bleiben NOT_PROVED.

## 7. Nächster Schritt am offenen Rangproblem

Eine reine Quelleninspektion hat die Variablennamen der bereits
gespeicherten C-Zellen gelesen. Weder w4 noch w5 kommt in diesen Zellen
vor. Dies ist in `NACHAUDIT.json` als lesende Supportinspektion dokumentiert;
es ist keine Rechnung einer Gewichtsgleichheit und keine Rangprüfung.

Der nächste begrenzte Auftrag richtet sich deshalb unmittelbar auf die
vollständige vorhandene C-Matrix. Ihre ursprünglichen Ableitungen werden
beibehalten und erst danach symbolisch auf das jetzt bewiesene y4=y5
eingeschränkt. Die Originalboxen bleiben erhalten. Der neue Vertrag
legt die gesamte Matrix, eine deterministische Pivot-/Zeilenfolge, einen
globalen polynomialen Oberrangnachweis und höchstens einen vor allen
Intervallbewertungen festgelegten Minor je Ordnung fest.

Der generische Rang dieser eingeschränkten Matrix und der punktweise
stationäre Rang werden dabei ausdrücklich getrennt. Eine formale
Eliminationsdivision darf nicht als Nichtnullheit des Pivots an einer
stationären Lösung missverstanden werden. Ein Rang kleiner als sechs
benötigt einen globalen Oberrangbeweis, nicht nur einen weiteren Nullminor.

Dieser Anschluss ist **NEXT_CONTRACT_NOT_RUN**. Weder die eingeschränkte
Matrix noch ihr Rang oder ein neuer Zeuge wurde in der jetzigen Studie
berechnet.

## Belege

- `../Symbolregister.json`, `../audit_unabhaengig/Symbolregister.json`
  und `../Symbolvergleich.json`: volle Identitäten und Koeffizienten.
- `../Intervallregister.json`, Gegenregister und
  `../Integrationsregister.json`: alle Originalfälle und Schlussregeln.
- `../audit_quellen/Quellenaudit.json`: unveränderte Quellenketten,
  stationäre Existenz und M-Regularität.
- `NACHAUDIT.json`: reine Nachprüfung gespeicherter Ergebnisse und
  dokumentierte lesende C-Supportinspektion.
- `VORAB_AUDIT.md` und `PREEXEC_CODE_AUDIT.md`: vor der wissenschaftlichen
  Ausführung geprüfte Logik, Codefassungen und die vorab korrigierte
  Quellenpin-Verwechslung.
