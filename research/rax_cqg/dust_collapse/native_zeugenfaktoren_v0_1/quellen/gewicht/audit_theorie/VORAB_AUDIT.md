# Vorabaudit: verbleibende Flussdifferenz und Gewichte

**Status: PASS_CONTRACT_LOGIC. Neue wissenschaftliche Ausführung zu diesem
Auditzeitpunkt NOT_RUN.** Stand: 10. Dezember 2026, Europe/Zurich.

Geprüft wird der unveränderte veröffentlichte Anschlussvertrag
`quellen/c_rang/Anschlussvertrag.md`, SHA-256
`6dce3b5ad00608d735e934bad04f9936c376be6ae83d83295bd8db600f74ff1e`.
Die zwölf dort gebundenen Dateihashes stimmen. Die Original-G-Labels
`flow_y4`, `flow_y5` stehen in N25 an Position 12/13, in N26 an Position
13/14 (jeweils nullbasiert). Die ursprünglichen beiden Zeilen enthalten
je 16 beziehungsweise 18 gespeicherte Terme. Ihre neuen Differenzen,
Substitutionen oder Quotienten wurden für diesen Audit nicht gebildet.

Der Audit liest ausserdem vorhandene Herleitungen und die Supportnamen
der bereits gespeicherten ursprünglichen C-Matrix. Er führt keine neue
wissenschaftliche Polynomarithmetik, Faktorisierung, Intervallbewertung,
Matrixeinschränkung oder Rangrechnung aus. Die automatische lesende
Quellenprüfung steht in `vertrag_lesen.py`; ihr Resultat ist
`VORAB_AUDIT.json`. Die spätere Implementierung bedarf zusätzlich des
getrennten Codeaudits und der gemeinsamen Planversiegelung.

## 1. Stationäre Menge und zulässige Substitution

Für einen der unveränderten Archivfälle c sei X_c seine ursprüngliche
vollständige rechteckige Box und S_c die durch die ursprünglichen
Gleichungen definierte stationäre Lösungsmenge in X_c. Die geerbte
Existenz bezieht sich auf genau diese Daten. Die Vorgängerstudie hat auf
derselben Menge y4=y5 bewiesen. Die Verbindung muss über die unveränderten
Originalzustandshashes, Slotabbildungen, gehaltenen Daten und
Zertifikatsbindungen erhalten bleiben.

Da die ausgewählten Zeilen zum ursprünglichen G gehören, gilt für jedes
x in S_c die Gleichung H_N(x)=G_flow_y4(x)−G_flow_y5(x)=0. Der
Polynomhomomorphismus φ, der y4 auf y5 und alle anderen Variablen auf
sich selbst abbildet, erfüllt an jedem Punkt mit y4=y5 die Identität
φ(H_N)(x)=H_N(x). Somit gilt T_N(x)=0 auf S_c.

Das ist eine Verwendung einer bereits bewiesenen Relation an einer
stationären Menge. Es ist keine Gleichsetzung der beiden Intervallslots
in X_c. Die Box bleibt unverändert. Die formale Substitution erfolgt
durch Addition des y4-Exponenten zum y5-Exponenten, Nullsetzen des
y4-Exponenten und exakte Zusammenfassung kollidierender Koeffizienten.
Die vollständige alphabetische Variablenfolge mit 46/48 Namen bleibt
erhalten; fehlende pbar-Variablen werden nicht nachträglich ergänzt.

## 2. Eindeutige Division ohne variable Nenner

Der Polynomring wird als R[w4] betrachtet, wobei R den rationalen
Polynomring in allen übrigen Originalvariablen, einschliesslich w5,
bezeichnet. Die monische Division durch w4−w5 liefert eindeutig

    T_N = B_N (w4−w5) + E_N,    E_N unabhängig von w4.

Sie ist bereits über R wohldefiniert und verlangt keine Inversion eines
variablen Polynoms. Für jeden Monombeitrag mit w4-Exponent e gilt die
allgemeine algebraische Identität

    w4^e − w5^e = (w4−w5) Σ_(k=0)^(e−1) w4^(e−1−k) w5^k.

Für e=0 ist die Summe leer. Multipliziert mit dem jeweiligen unveränderten
Restmonom ergibt dies genau die vertragliche Beitragsregel. Der eindeutige
Rest erfüllt E_N=T_N|_(w4=w5). Alle Koeffizienten bleiben rational.

Die Prüfung muss beide Originalzeilen, H_N, T_N, δ_w, B_N und E_N
vollständig speichern und vergleichen. Die Produktidentität allein
ersetzt weder die Prüfung der Originalzeilendaten noch die Prüfung des
Exponententransports. Die Unabhängigkeit von y4 in T/B/E und von w4 in E
ist zusätzlich anhand aller gespeicherten Terme zu prüfen. Ein fehlendes
Register ist kein Nachweis eines Nullpolynoms.

Die beiden vorab bestimmten Vergleiche mit dem alten K_N und −K_N sind
zulässig, sofern die alten Haupt- und Gegenquellen vollständig
übereinstimmen und gebunden bleiben. Ein Treffer ist ein Ergebnis. Er
darf nicht als Eingangsvoraussetzung zur Konstruktion von B oder E
verwendet werden. Ein Nichttreffer erlaubt keine weitere Faktorsuche.

## 3. Vollständige Intervallspuren und ihre Reichweite

Auf derselben S_c gilt B_N(x)δ_w(x)+E_N(x)=0. Die neuen Intervalle
schliessen die Polynombilder auf X_c ein; sie müssen nicht deren exakte
Wertebereiche sein. Bewertet werden ausschliesslich B und E, in genau
64 Datensätzen je Implementierung. Ein Nullpolynom erhält seinen eigenen
Datensatz mit [0,0] und leerer Termliste.

Die expandierte Monomsumme und die feste Variablenreihenfolge sind
zwingend. Eine Potenzbewertung muss insbesondere gerade Exponenten über
nullhaltigen Intervallen korrekt behandeln. Rationale Potenz-, Produkt-,
Term- und Summenendpunkte sind vollständig zu vergleichen. Ein blosser
Vergleich der 32 Schlussstatus oder der Gesamthashes wäre kein solcher
Vollvergleich.

Es gibt keine neue Bewertung von H, T, δ_w, K, Matrixzellen oder Minoren.
Der vorhandene K-Nachweis darf bei bewiesener Gleichheit B=±K logisch
referenziert werden; er ersetzt nicht die vorgeschriebenen B-Bewertungen.
Die Rechnung verändert keine Box, bildet keine Teilbox und verwendet
keinen Mittelpunktwert als Zertifikat.

## 4. Schlussregeln mit Widerspruchsvorrang

Voraussetzung jeder wissenschaftlichen Folgerung sind bestätigte Quellen,
Identitäten, Siegel, Budgets und dieselbe geerbte stationäre Existenz.
M-Regularität ist für die elementare Gewichtsschlussregel nicht nötig;
sie bleibt eine gesonderte Voraussetzung späterer Aussagen über D_q u.

1. Ist E_N identisch null oder seine Einschliessung genau [0,0], und
   ist das B-Intervall nullfrei, gilt B_N(x)≠0 und E_N(x)=0 für jedes
   x in S_c. Aus der Gleichung folgt δ_w(x)=0. Damit ist w4=w5 auf
   dieser stationären Menge bewiesen.
2. Ist das E-Intervall nullfrei, kann δ_w an keinem x in S_c null
   sein: Andernfalls würde die stationäre Gleichung E_N(x)=0 verlangen.
   Diese Ungleichheitsaussage erfordert keine punktweise Division durch B.
3. Sind B und E beide Nullpolynome, liefert T=0 keine Information über
   δ_w. Ebenso bleiben andere nicht entscheidende nullhaltige
   Einschliessungen UNDECIDED.
4. Ist B identisch null oder sein Intervall genau [0,0], während E
   nullfrei ist, widerspricht die Gleichung der übernommenen Existenz.
   Das Ergebnis muss NOT_CERTIFIED sein, bevor die zweite Regel
   angewandt werden kann. Die Prüfung darf insbesondere nicht nur die
   symbolische Nullheit von B berücksichtigen.

Auch eine explizite Nullpolynomidentität und eine zugleich nullfreie
Einschliessung desselben Polynoms wären widersprüchlich. Die
Implementierung muss solche offenkundig unmöglichen Kombinationen
abweisen. Eine leere Lösungsmenge darf nicht verdeckt benutzt werden,
um Gleichheiten formal zu trivialisieren. Die genannten Kontrollen sind
keine vollständige Fehlerfreiheitsgarantie für die gesamte geerbte
Zertifikatskette; sie konkretisieren die vorgeschalteten Widerspruchsgates.

Ein bloss nullhaltiges Intervall beweist weder eine Nullstelle noch
das Verschwinden des Polynoms auf der stationären Menge. Umgekehrt
bezieht sich eine bewiesene Gewichtsgleichheit auf S_c und nicht auf
jeden Punkt der vollen Box X_c oder alle Modelllösungen ausserhalb der
gebundenen Fälle.

## 5. Quelle zum nächsten Rangschritt: Gewichte fehlen in C

Der ältere Theorieaudit der Dichtestudie dokumentiert bereits, dass
w4 und w5 in keiner ursprünglichen C-Zelle vorkommen. Dieser Befund
wurde nun allein durch Lesen sämtlicher gespeicherter Variablennamen
erneut bestätigt. Quelle ist
`quellen/c_rang/quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Abhaengigkeitsregister.json`,
SHA-256 `6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938`.
Die Formen sind 32×6 und 34×6; die Spalten bleiben
`(w7,w8,w9,w10,tau,W)`. Die vollständigen gelesenen Supports und ihr
Abgleich mit dem geerbten Audit stehen im JSON.

Daraus folgt ohne neue Matrixrechnung: Eine alleinige formale
Substitution w4=w5 lässt die bereits gespeicherte C-Matrix unverändert.
Dasselbe gilt nach der anderen Substitution y4=y5, denn diese kann
keine neuen Gewichtsvariablen erzeugen. Ein späterer identischer
Ranglauf würde daher keine zusätzliche algebraische Einschränkung
prüfen. Dieser Hinweis ersetzt weder das jetzige Gewichtsexperiment
noch eine spätere Untersuchung weiterer Stationaritätsrelationen.

Sollte der jetzige Versuch eine Gewichtsgleichheit beweisen, liefert
er eine zusätzliche Information über die stationären Zustände. Er
liefert dadurch allein keinen neuen C-Rangnachweis. Ein sinnvoller
weiterer Vertrag muss auf eine tatsächlich im Rangproblem wirksame
noch offene Relation oder auf den bereits gebundenen Zeugen zielen.
Welche konkrete neue Rechnung beauftragt wird, ist erst nach dem
jetzigen Ergebnis festzulegen und hier nicht ausgeführt.

## 6. Ausführung und Statusgrenzen

Plan, sämtliche Quellen, Codes, Serialisierung und Umgebung sind vor
der ersten neuen Flussdifferenz gemeinsam zu versiegeln. Beide
Implementierungen versuchen N25 vor N26; ein Fehlschlag wird bewahrt
und darf den einmal vorgesehenen Versuch der anderen Familie nicht
unterschlagen. Die Intervallphase setzt beide vollständigen
symbolischen PASS voraus.

Die Grenze von 240 Sekunden je Familie beginnt vor der ersten neuen
Polynomkonstruktion. Die Grenze von 200000 Monomen gilt nach jedem
Beitrag für jedes explizite Polynom-Dictionary, auch in Divisionen
und Identitätszwischenstufen. Das ist keine globale Speichergrenze.
Unveränderliche Start-, Abschluss- und Phasensiegel müssen Erstläufe
von lesenden Replays unterscheiden. Zwei abschliessende tatsächlich
beobachtete Replays sind getrennt zu belegen, einschliesslich des
finalen ZIP und der unveränderten Quellenbytes.

Der genaue stationäre C-Rang bleibt in dieser Studie OPEN. P3 bleibt
HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik sind NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung sind NOT_PROVED. Interne exakte Gegenrechnungen
und SHA-256-Siegel sind keine externe Replikation oder formale
Beweisassistentenprüfung.

**Kein mathematischer Vertragswiderspruch gefunden.** Dieses Urteil
bestätigt die Tragfähigkeit des festgelegten Versuchs. Es nimmt keinen
B/E-Befund und keine Gewichtsgleichheit vorweg.
