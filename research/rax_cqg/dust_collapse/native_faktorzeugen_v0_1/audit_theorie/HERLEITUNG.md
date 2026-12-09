# Feste Rangzeugen: exakte Faktorisierung, Einschliessung und Ranglogik

Stand: 9. Dezember 2026, Europe/Zurich. Getrennter interner Theorieaudit.

Die nachfolgende Herleitung betrifft ausschliesslich dieselben zwei
Originalminoren des stationären `archived_pairs`-Modells. Sie ändert weder die
Wirkung noch die Zeilenwahl, Zustandsboxen oder physikalischen Voraussetzungen.
Die tatsächlichen stationären Befunde und der maschinenlesbare Ergebnisaudit
sind in Abschnitt 9 anhand der getrennt versiegelten Register festgehalten.
Alle 32 stationären Rangbefunde bleiben `OPEN`. Für die vollständigen
Rechteckboxen lässt sich zusätzlich der exakte Wertebereich desselben
Originalminors beweisen; dieser Schluss ist von einer Aussage über die
stationäre Lösungsmenge zu unterscheiden.

## 1. Festgelegte Objekte und Quellen

Quellenstand ist [PR #469](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/469),
Merge `199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf`.
Der [aufgenommene Anschlussvertrag](../quellen/vorstudie/Anschlussvertrag.md)
legt genau zwei kanonische Faktorisierungen und anschliessend 32 Bewertungen
derselben Zeugen auf denselben vollständigen `final_state`-Boxen fest.
Alle 252 Dateien der Vorstudie bleiben unverändert.

Untersucht wird weiterhin

\[
 G_N(u;a,q)=0,\quad M_N=G_{N,u},\quad C_N=G_{N,q},\qquad
 q=(w_7,w_8,w_9,w_{10},\tau,W),\quad N\in\{25,26\}.
\]

Die partiellen Ableitungen werden vor stationärer Einsetzung gebildet. Die
Matrix C besitzt bei N25 32, bei N26 34 Zeilen und jeweils sechs Spalten.
Die festen Minorzeilen bleiben in ihrer ursprünglichen Reihenfolge:

| Ordnung | Zeilenfolge | Spaltenfolge |
| --- | --- | --- |
| N25 | 14, 15, 16, 18, 12, 13 | w7, w8, w9, w10, tau, W |
| N26 | 15, 16, 17, 19, 13, 14 | w7, w8, w9, w10, tau, W |

Der alte vollständige Zeuge hat je Ordnung 32 Terme und Gesamtgrad sechs.
Der Variablenring für beide Faktorisierungen lautet in festgelegter
Namenslexik

\[
 R=\mathbb Q[W,y_{10},y_{11},y_{12},y_{14},y_4,y_5,y_6,y_7,y_8,y_9].
\]

Die ausgeschriebenen Variablennamen werden lexikographisch sortiert; das ist
keine natürliche Sortierung ihrer numerischen Indizes. Leitmonome und neue
Termlisten verwenden vollständige Exponentenvektoren in genau dieser
Reihenfolge. Die ursprünglichen Termlisten und ihre Hashes bleiben erhalten.

## 2. Normierungssatz

Sei g ein nichtkonstanter rationaler Rohfaktor. L>0 sei das kgV seiner
gekürzten positiven Koeffizientennenner. A=Lg ist ganzzahlig; H>0 sei der
ggT der absoluten Koeffizienten von A. Bezeichne s∈{−1,1} das Vorzeichen
des Leitkoeffizienten bezüglich der festgelegten lexikographischen Ordnung.
Dann ist

\[
 f=\frac{sA}{H}\in\mathbb Z[x_1,\ldots,x_{11}],\qquad
 g=\frac{sH}{L}f
\]

primitiv mit positivem Leitkoeffizienten. Für eine Rohzerlegung
`D=a·product_j g_j^m_j` folgt deshalb exakt

\[
 D=\gamma\prod_j f_j^{m_j},\qquad
 \gamma=a\prod_j\left(\frac{s_jH_j}{L_j}\right)^{m_j}.
\]

Dies folgt durch unmittelbares Einsetzen jeder einzelnen Identität; kein
Vorzeichen oder Normalisierungsskalar darf entfallen. Gleiche normalisierte
Faktoren werden vereinigt, indem ihre positiven ganzzahligen Vielfachheiten
addiert werden. Die Faktorfolge ist durch den vorher fixierten numerischen
Sortierschlüssel ihrer vollständigen Koeffizientenlisten eindeutig.

## 3. Die tatsächlich erhaltenen symbolischen Identitäten

Das [Hauptregister](../Faktorisierungsregister.json) und der getrennte
[Fraction-Produktbeleg](../audit_unabhaengig/Produktregister.json) enthalten
dieselben sechs primitiven linearen Faktoren, jeweils mit Vielfachheit eins.
In kanonischer Faktorfolge sind dies

\[
\begin{aligned}
 f_1&=y_{12}-y_9, & f_2&=y_{11}-y_8, & f_3&=y_6-y_7,\\
 f_4&=y_4-y_5, & f_5&=y_{10}-y_{14}, & f_6&=W.
\end{aligned}
\]

Setze F=f₁f₂f₃f₄f₅f₆. Die vollständigen Identitäten lauten

\[
\boxed{D_{25}=-331776\,F},\qquad
\boxed{D_{26}=-1048576\,F}.
\]

Die getrennte Implementierung hat beide Produkte mit eigener rationaler
Polynommultiplikation vollständig expandiert und alle 64 Koeffizientenzellen
gegen die ursprünglichen Zeugen verglichen. Sie hat keine Faktoren neu
gewählt und keine eigene Faktorisierung ausgeführt. Die Multiplikation
erreichte höchstens 32 Monome in einem expliziten Ergebniszwischenstand.

**Irreduzibilität ohne weiteren Algorithmus.** Jeder der sechs Faktoren ist
nichtkonstant und hat Gesamtgrad eins. Für nichtverschwindende Polynome über
einem Körper ist der Gesamtgrad additiv. Eine nichttriviale Zerlegung eines
solchen Faktors in zwei nichtkonstante Polynome hätte daher Gesamtgrad
mindestens zwei, ein Widerspruch. Alle sechs Faktoren sind somit direkt über
Q irreduzibel. Die primitive Ganzzahlnormierung und der positive Leitkoeffizient
fixieren ihre Einheitenfreiheit. Dieser Schluss benötigt keinen erneuten
Aufruf von `factor_list`.

**Rein formale Proportionalität.** Unter Identifikation der elf formalen
Argumentnamen gilt

\[
 D_{26}=\frac{256}{81}D_{25}.
\]

Ihre algebraischen Nullmengen im gemeinsamen formalen Argumentraum sind
folglich dieselbe Vereinigung der sechs linearen Nullmengen f_k=0. Der
punktweise Nullschluss benutzt, dass die reellen Zahlen ein Integritätsbereich
sind und beide Vorfaktoren ungleich null sind. Er sagt noch nicht, welche
dieser Nullmengen eine bestimmte stationäre Lösung trifft. Die tatsächlichen
N25- und N26-Boxen und die Dimensionen ihrer stationären Karten bleiben
verschieden. Insbesondere überträgt diese Identität kein lokales Zertifikat
von einer Archivbox auf eine andere und beweist keine gemeinsame Bildmenge.

## 4. Satz über die festgelegte rationale Einschliessung

Sei B das unveränderte kartesische Produkt der archivierten rationalen
Zustandsintervalle. Für abgeschlossene Intervalle I=[a,b], J=[c,d] verwenden
beide Implementierungen

\[
 I+J=[a+c,b+d],\quad
 IJ=[\min(ac,ad,bc,bd),\max(ac,ad,bc,bd)].
\]

Die Potenz I⁰ ist [1,1]. Für ungerades e>0 ist Iᵉ=[aᵉ,bᵉ]. Für gerades e>0
ist die obere Grenze max(aᵉ,bᵉ); die untere Grenze ist null, wenn 0∈I, sonst
min(aᵉ,bᵉ). Das sind exakte Bildhüllen der jeweiligen Potenzabbildung.

Jeder Faktor wird je wissenschaftlichem Fall genau einmal als expandierte
kanonische Monomsumme ausgewertet: rationaler punktförmiger Koeffizient,
Variablenpotenzen in fester Folge, aufsteigende lexikographische Monomsumme.
Die Einschliessung jeder einzelnen Operation liefert induktiv

\[
 f_k(x)\in\mathcal I_{f_k}(B)\quad\text{für alle }x\in B.
\]

Die zuvor exakt geprüfte Polynomidentität ergibt somit

\[
 D_N(x)\in[\gamma_N,\gamma_N]
          \prod_{k=1}^6\mathcal I_{f_k}(B)^{m_k}
          =:\mathcal I_{D_N}(B).
\]

Die Produktfolge und die Vielfachheitspotenzen stehen bereits im Siegel vor
der ersten Bewertung fest. Gemeinsame Variablenabhängigkeiten dürfen durch
Intervallarithmetik konservativ überabgeschätzt, aber nicht durch unbewiesene
Mittelpunkte oder zusätzliche Beziehungen entfernt werden. Es erfolgen
keine Schnitte mit alten Intervallen, keine nachträgliche Gruppierung,
keine Teilboxbildung und keine neue stationäre Nullstellensuche.

Eine Faktordarstellung garantiert allgemein keine engere Einschliessung als
die expandierte Darstellung. Verbesserungen sind Ergebnis des vorab
fixierten Versuchs. Die alten expandierten Intervalle bleiben separat;
ausführliche Aussagen darüber werden ausschliesslich aus den tatsächlichen
Registern abgeleitet.

## 5. Drei verschiedene wissenschaftliche Schlüsse

### 5.1 Nullfreies Endintervall

Enthält das neue Endintervall null nicht, ist derselbe Originalminor auf der
gesamten Box ungleich null. An jeder darin eingeschlossenen zertifizierten
stationären Lösung gilt dann Rang(C)=6, weil sechs Spalten zugleich die
obere Schranke sechs liefern.

Bei invertierbarem M folgt aus der totalen Ableitung von G(u;a,q)=0 bei
festem a

\[
 M D_q u+C=0,\qquad D_q u=-M^{-1}C.
\]

Die Kerne von C und D_q u im sechsdimensionalen q-Raum sind identisch,
also auch ihre Ränge. Die bereits zertifizierte M-Regularität wird
übernommen; sie wird durch den Faktorversuch nicht neu hergeleitet.

### 5.2 Genau [0,0]

Ist die einschliessende Menge genau [0,0], verschwindet **dieser feste Minor
auf der ganzen Box**. Sein Zeugenstatus lautet
`FIXED_WITNESS_IDENTICALLY_ZERO_ON_BOX`. Der Rangstatus bleibt `OPEN`.
Ein anderer 6×6-Minor kann weiterhin ungleich null sein. Der Schluss
Rang(C)≤5 wäre ohne Prüfung sämtlicher geeigneter höheren Minoren unzulässig.

Dieser Befund hebt auch nicht die zuvor bewiesene Regularität der anderen
Matrix M auf. Eine Singularität der gemischten stationären Karte, eine
physikalische Singularität oder eine Zahl physikalischer Freiheitsgrade
folgen daraus nicht. Innerhalb des aktuellen Versuchs darf deshalb nicht zu
einem anderen Minor gewechselt werden.

### 5.3 Sonstiges nullhaltiges Endintervall

Ein nichttriviales nullhaltiges Intervall mit **allein nachgewiesener
Einschlusseigenschaft** bleibt `OPEN`. Die Einschliessung allein beweist
weder eine Nullstelle des Zeugen noch einen Rangabfall. Seine Breite kann
Überabschätzung und tatsächliche Variation enthalten. Eine bestimmte Ursache
der Unentschiedenheit wird nur behauptet, wenn ein eigener exakter Beleg sie
trägt. Für die tatsächlich erhaltenen sechs Faktoren liefert Abschnitt 9
einen solchen zusätzlichen Beleg: Das Produktintervall ist der exakte
Wertebereich auf der ganzen Rechteckbox. Damit ist dort eine Zeugen-Nullstelle
bewiesen, aber weiterhin keine stationäre Zeugen-Nullstelle und kein
Gesamtrangabfall.

## 6. Zeitliche Festlegung, Softwaremonitor und Beweisgrenzen

Der [Ausführungsplan](../Pruefplan.md), die Haupt-/Gegencodes, Quellen und
Laufumgebung wurden vor den beiden wissenschaftlichen Faktoraufrufen
versiegelt. Der Ressourcenmonitor wurde vorher ausschliesslich an explizit
synthetischen Beispielen untersucht; dabei wurde kein wissenschaftlicher
Zeuge oder eine Archivbox faktorisiert beziehungsweise ausgewertet.

Die endgültig vorab gewählte operative Überwachung prüft aktuelle
`sympy.polys`-Python-Argumente/-Locals und Rückgaben an Funktionsgrenzen,
zusätzlich aktive Elternframes am äussersten `Poly.factor_list`-Rücksprung
sowie explizite `observe`-Aufrufe des Hauptcodes. Line-Tracing ist deaktiviert.
Aliasse werden je Auftreten gezählt; Metadaten können die Monomzahl
überzählen. Nicht unterstützte Polynomrepräsentationen, zusätzliche Threads
und zyklische Container werden abgelehnt. Reine skalare ZZ/QQ-Frames ohne
mutable Polynomcontainer werden gesondert als solche gezählt.

Der Status `PASS_OBSERVED_CONTAINERS` betrifft genau diese operative Messung.
Der Monitor ist **kein formaler Globalmaximalbeweis** für temporäre Spitzen
innerhalb von Funktionen, auf dem Python-Operandstack oder in C. Das Feld
`formal_global_peak_proof=false` bleibt ausdrücklich sichtbar. Diese
Softwareüberwachungsgrenze verändert weder die unabhängige exakte
Produktidentität noch den Einschliessungsbeweis der rationalen Endintervalle.

Die tatsächlich ausgeführten zwei wissenschaftlichen Faktoraufrufe bestanden
unter dem vorher fixierten 240-Sekunden-Limit je Ordnung. Der Hauptprozess
dauerte nach externem Laufbeleg insgesamt 4,26369 Sekunden; je Ordnung lag
der maximale konservative Monitorwert bei 224 Blättern. Dieser Wert darf
nicht als exakte Anzahl gleichzeitig vorhandener Monome ausgegeben werden.
Die unabhängige Fraction-Multiplikation prüft dagegen ihren eigenen
expliziten Ergebnis-Dictionary-Zwischenstand nach jedem einzelnen Monompaar
und protokolliert einen Peak von 32 Einträgen.

Der getrennte Theorieprüfer führt weder eine zusätzliche Faktorisierung
noch eine neue Polynom-auf-Box-Bewertung aus. Er prüft bereits gespeicherte
Koeffizientengleichheiten, primitive Normierung, direkte Grad-eins-Begründung,
Quellhashes, Ressourcenstatus und die korrekte logische Klassifikation der
aufgezeichneten Endintervalle. Sein Code und seine Ergebniseingaben erhalten
ein eigenes Siegel vor der ersten Ausführung dieses Ergebnisaudits.

## 7. Physikalische Reichweite

Ein Rangnachweis beträfe die mathematische Abhängigkeit der gewählten
stationären u-Koordinaten von q bei festem frühem Paket a. Er wäre keine
Zählung physikalischer oder eichreduzierter Freiheitsgrade. Ebenso liefert
eine stationäre Abhängigkeit von späten Vorgaben keinen retardierten
Materietransfer und keine neue physikalische Anfangswertregel.

Neue Randgleichungen Q_q=0, neue Quellen, andere Minoren oder verfeinerte
Boxen gehören nicht zu diesem Auftrag. Eine gemeinsame vollständige
physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung
bleiben `NOT_PROVED`. Physikalischer Randimpuls, Materietransfer und
retardierte Dynamik bleiben `NOT_DERIVED`.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**

## 8. Implementationsquellen

- Offizielle [SymPy-1.14.0-Polynomreferenz](https://docs.sympy.org/latest/modules/polys/reference.html), `Poly.factor_list`.
- Offizielle [SymPy-1.14.0-Polynominterna](https://docs.sympy.org/latest/modules/polys/internals.html), rationale/ganzzahlige Faktoralgorithmen und Polynomrepräsentationen.
- Vollständige lokale Quellen-, Code- und Ergebnishashes in den jeweiligen
  Vorab- und Erstversiegelungen dieses Pakets.

Die allgemeinen Normierungs-, Irreduzibilitäts- und Einschliessungsbeweise
sind oben ausgeführt. Eine Software-Erfolgsmeldung ersetzt diese logischen
Schlüsse nicht. Die Gegenrechnung bleibt eine interne unabhängige
Implementierung auf gemeinsamen eingefrorenen Quellen; externe Replikation
oder Beweisassistenz wird nicht behauptet.

## 9. Tatsächlicher Befund und exakter Wertebereich auf der ganzen Box

### 9.1 Datenbeleg und Umfang des nachträglichen Theorieaudits

Der vor seiner ersten Ausführung gesondert versiegelte
[Theorieprüfer](theorie_pruefen.py) hat das
[Theorieregister](Theorieregister.json) erzeugt. Er vergleicht gespeicherte
Haupt- und Gegenrechnungen und liest deren rationale Endpunkte; er führt
keine weitere Faktorisierung, keine neue Polynom-auf-Box-Bewertung und keine
neue Zeugenwahl aus. Das Prüfsiegel ist in
[THEORIE_PRUEFSIEGEL.json](THEORIE_PRUEFSIEGEL.json) dokumentiert.

Das [primäre Faktorintervallregister](../Faktor_Intervallregister.json), die
[unabhängige Intervallrechnung](../audit_unabhaengig/Faktor_Intervallregister.json)
und der [reine Nachaudit der gespeicherten Daten](../audit_unabhaengig/Nachauditregister.json)
ergeben übereinstimmend:

| Festgestellter Befund | Anzahl |
| --- | ---: |
| Unveränderte wissenschaftliche Fälle | 32 |
| Nichttriviale nullhaltige Produktintervalle | 32 |
| Nullfreie Produktintervalle | 0 |
| Produktintervalle genau [0,0] | 0 |
| Fälle mit f4=y4−y5 als einzigem nullhaltigem Faktor | 32 |
| Nullfreie Intervalle der jeweils fünf anderen Faktoren | 160 |
| Neue Produktintervalle als echte Teilmenge des alten expandierten Intervalls | 32 |
| Stationäre Zeugen- oder Rangbefunde `OPEN` | 32 |

Die Quotienten aus neuer und alter Intervallbreite liegen zwischen
ungefähr 0,0839539691940557739 im Fall `N25_light_20` und
0,328825044983103771 im Fall `N25_heavy_20`. Die exakten rationalen Quotienten
stehen in den beiden Nachauditregistern. Diese Quotienten werden nur aus
bereits gespeicherten Endpunkten berechnet. Sie sind keine neue Bewertung
der Zeugen und kein Schnitt der alten und neuen Intervalle.

### 9.2 Satz: Das neue Produktintervall ist genau D_N(B)

Die aus den tatsächlich versiegelten Faktoren gelesenen Koordinatensupports
sind

| Faktor | Koordinatensupport |
| --- | --- |
| f1 | y12, y9 |
| f2 | y11, y8 |
| f3 | y6, y7 |
| f4 | y4, y5 |
| f5 | y10, y14 |
| f6 | W |

Sie sind paarweise disjunkt. Die Quellabbildung ordnet diese elf Namen in
jedem Fall elf verschiedenen Originalplätzen des `final_state` zu. Dabei
ist W der letzte Gewichtsslot, also w[24] bei N25 und w[25] bei N26. Gehaltene
Koordinaten und punktförmige Intervalle bleiben mit ihren ursprünglichen
Werten Teil desselben kartesischen Produkts. Die zusätzlichen Koordinaten
von B treten im Zeugen nicht auf und schränken dessen Wertebereich nicht
weiter ein.

**Beweis.** Für zwei reelle abgeschlossene Intervalle I=[a,b], J=[c,d] ist
das Bild von (u,v)↦u−v auf I×J genau [a−d,b−c]. Jeder Zwischenwert ist
erreichbar, etwa wegen Stetigkeit auf dem zusammenhängenden Rechteck;
die beiden Endpunkte werden an dessen Ecken angenommen. Die gespeicherte
expandierte Intervallbewertung jedes Differenzfaktors verwendet jede seiner
beiden Koordinaten genau einmal und liefert daher genau diesen Bereich.
Für f6=W ist die Aussage unmittelbar.

Weil die Supports disjunkt sind und B ein kartesisches Produkt ist, lassen
sich die sechs Faktorwerte unabhängig voneinander wählen. Für jeden
Vektor t mit t_k∈f_k(B) existiert somit ein gemeinsames x∈B, für das
f_k(x)=t_k für alle k gilt. Das gemeinsame Faktorbild ist folglich exakt
das Produkt der sechs einzelnen Faktorintervalle.

Die reelle Produktmenge zweier Intervalle ist genau das Intervall zwischen
Minimum und Maximum der vier Endpunktprodukte: Die Extremwerte werden
angenommen, und das stetige Bild des zusammenhängenden Rechtecks enthält
alle Werte dazwischen. Induktiv gilt dies für sechs unabhängig wählbare
Faktorwerte. Alle vorliegenden Vielfachheiten sind eins; der anschliessende
feststehende Skalar γ_N≠0 wird ebenfalls exakt berücksichtigt. Deshalb gilt

\[
\boxed{D_N(B)
 =\{D_N(x):x\in B\}
 =[\gamma_N,\gamma_N]\prod_{k=1}^{6}f_k(B)
 =\mathcal I_{D_N}(B).}
\]

Dies ist eine analytische Folgerung aus der nach dem Versuch feststehenden
Faktorstruktur, ihrer unveränderten Slotabbildung und der expliziten
Rechteckdomäne. Sie ist kein zusätzlicher vorregistrierter numerischer Test.
Der Satz beansprucht keine Exaktheit allgemeiner faktorweiser
Intervallauswertungen mit gemeinsam benutzten Koordinaten.

### 9.3 Konsequenz für Darstellung und stationäre Lösungsmenge

In allen 32 Fällen gehört null zum bewiesenen exakten Bild D_N(B).
Also existiert in jeder vollständigen Rechteckbox mindestens ein Punkt x
mit D_N(x)=0. Hierfür wurde keine neue stationäre Wurzel gesucht oder
numerisch erzeugt. Der direkte geometrische Grund ist ebenfalls sichtbar:
Das exakte Intervall von y4−y5 enthält null, sodass die beiden
Koordinatenintervalle einen gemeinsamen Wert zulassen. Alle anderen
Koordinaten können innerhalb derselben Box gewählt werden.

Eine weitere algebraisch identische Darstellung dieses selben Minors auf
dieser selben vollständigen Box kann deshalb keine gültige nullfreie
Ganzboxeinschliessung liefern. Eine gültige Einschliessung muss den gesamten
tatsächlichen Wertebereich und damit null enthalten; sie kann auch nicht
enger als den bereits exakten Wertebereich sein. Dieser Satz verbietet
keinen späteren Nachweis auf einer kleineren, durch bestehende Gleichungen
charakterisierten Lösungsmenge und trifft keine Aussage über andere Minoren.

Die Nullstelle in B muss insbesondere nicht die stationären Gleichungen
erfüllen. Für die Teilmenge Σ der zu diesem Archivfall gehörenden
stationären Lösungen gilt nur Σ⊆B. Aus 0∈D_N(B) folgt weder
0∈D_N(Σ) noch D_N|Σ=0. Genau deshalb bleiben der stationäre Zeugenstatus
und der Gesamtrang in allen 32 Fällen `OPEN`.

### 9.4 Einzige verbleibende Nullbedingung dieses Zeugen

Die bereits vorhandenen Intervalle beweisen auf jeder ganzen Box, dass
f1, f2, f3, f5 und f6 ungleich null sind. Zusammen mit γ_N≠0 liefert die
vollständige Produktidentität daher punktweise

\[
\boxed{D_N(x)=0\quad\Longleftrightarrow\quad y_4(x)-y_5(x)=0,
\qquad x\in B.}
\]

Hierfür wird kein neues Teilproduktintervall berechnet und kein Faktor
aus dem ursprünglichen Zeugen gestrichen. Es handelt sich um einen
logischen Schluss aus der Identität und den fünf bereits bewiesenen
Nichtnullbedingungen. Derselbe Schluss gilt auf jeder stationären Teilmenge
von B.

Ein sinnvoller begrenzter Anschluss fragt somit zuerst, was die
unveränderten stationären Gleichungen über δ45=y4−y5 erzwingen. Der
[neue Anschlussvertrag](../Anschlussvertrag.md) legt dafür feste
Zeilenkombinationen und eine eindeutige exakte Restidentität fest; seine
Rechnungen bleiben `NEXT_CONTRACT_NOT_RUN`. Selbst ein späterer Beweis
δ45=0 auf der stationären Lösungsmenge würde nur diesen festen Minor
zum Verschwinden bringen. Der Nachweis eines Gesamtrangabfalls würde
weiterhin zusätzliche, in diesem Auftrag nicht autorisierte Belege
benötigen.
