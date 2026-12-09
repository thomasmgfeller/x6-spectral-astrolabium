# Rationale Einschließung der frühen Randkovektoren

## Ergebnis und festgehaltener Bereich

Der im vorherigen [Anschlussvertrag](../quellen/vorstudie/Anschlussvertrag.md) festgelegte endliche Lauf ist ausgeführt. Ausgangspunkt ist Commit `ca2fb584f8d97ff360415f757d4aae9c004339b1`; das unveränderte 69-Dateien-Quellpaket wird anhand seines vollständigen Manifests vor jedem Lauf geprüft.

Die 32 ursprünglichen Vollzertifikate wurden mit ihren gespeicherten Zentren, ursprünglichen Radien und **denselben bereits rational gespeicherten Vorkonditionierern** erneut nachgerechnet. Es wurde kein Vorkonditionierer neu vorgeschlagen und keine Nullstelle neu gesucht. Die neun bereits verengten Fälle reproduzieren genau ihre fünf archivierten Schritte. Die übrigen 23 erhalten genau die fünf im Anschlussvertrag erlaubten Schritte.

| Gegenstand | Ergebnis |
| --- | ---: |
| Uniforme ursprüngliche Vollzertifikate | 32 bestanden |
| Bereits archivierte Bildschnitt-Schritte | 45 exakt reproduziert |
| Neu erlaubte Bildschnitt-Schritte | 115 ausgeführt |
| Gesamte Zahl der Bildschnitt-Schritte | 160, genau fünf pro Fall |
| Vollständige Randkovektorintervalle | 576, genau 18 pro Fall |
| Vergleiche früher Uhrkovektoren | 64, vier pro N25/N26-Paar |
| Nullfreie Differenzen | 64 |
| Getrennte N25/N26-Paare | 16 von 16 |
| Exakte frühe Gewichtsidentitäten | Vier, auf alle 16 Paare angewandt |

Die Differenzrichtung ist durchgehend **N26 minus N25**. Für jedes der 16 Paare ist das Vorzeichen der vier frühen Uhrdifferenzen in der Reihenfolge `y0,y1,y2,y3` exakt

\[
(-,+,-,+).
\]

Der kleinste nachgewiesene Abstand von null tritt für `light`, `m=27`, `p_y3` auf. Eine nach unten gerundete rationale Untergrenze in der vereinbarten dimensionslosen Normierung lautet

\[
\Delta p_{y_3}\ge 0.000000054604921204>0.
\]

Das ist eine Schranke für den mathematischen Randkovektor `p_y=partial_y Q/38`, keine gemessene physikalische Impulsdifferenz. Bei derselben positiven nativen Skala gilt `Delta p_T=Delta p_y/s`; die Trennung bleibt erhalten, ohne `s` numerisch festzulegen.

## 1. Unveränderte Vollzertifikate und Parameterquantor

Die freien Koordinaten sind die alten freien Uhren und positiven Gewichte sowie die inneren neuen Uhr-Gewicht-Paare. Die frühe/späte alte Randbelegung bleibt das vollständige kartesische Produkt der archivierten Parameterintervalle. Die vier Nullgewichte an 15,17,20,22 bleiben feste Stratumdaten. Terminaluhr und Terminalgewicht sind die bereits archivierten Singletonwerte `tau=2` und `W=2^(-m)`.

Seien `z0` das archivierte rationale Zentrum, `rho0` die ursprünglichen positiven Radien, `A` der gespeicherte rationale Vorkonditionierer und `R(z,p)` der vollständige ursprüngliche Residuenvektor. Seine Zeilen sind die freien Gewichtsableitungen und die negativen halben Uhrgradienten der skalierten Wirkung. Die ursprünglichen vollständigen Gleichungen, ihre Variablenreihenfolge und alle gehaltenen Parameterintervalle werden unverändert verwendet.

Für `G_p(z)=z-A R(z,p)` werden auf der ursprünglichen Box `X0` und der ganzen Parameterbox `P` exakt eingeschlossen:

\[
q_i=\sum_j\sup\left|\delta_{ij}-(A J_R(X_0,P))_{ij}\right|
       \frac{\rho_{0,j}}{\rho_{0,i}},
\qquad
b_i=q_i+\frac{\sup|(A R(z_0,P))_i|}{\rho_{0,i}}.
\]

Alle 32 Fälle erfüllen `max(q_i)<1` und `max(b_i)<1`. Die reproduzierten oberen Schranken stimmen mit dem vorherigen Zertifikatsregister und den ursprünglichen ausgegebenen Zertifikaten überein. Der maximale Normwert ist eine radiusgewichtete Unendlichkeitsnorm. Das Quadratmatrixargument aus `||I-AJ||<1` sichert außerdem, dass `A` invertierbar ist. Damit sind Fixpunkte von `G_p` genau Nullstellen von `R`.

Folglich existiert **für jedes feste p in P** genau eine vollständige stationäre Lösung in der ursprünglichen Vollbox. Die folgenden Verengungen bewahren diese bereits bewiesene Lösung für jedes solche p.

## 2. Genau fünf wurzelerhaltende Bildschnitte

Das Zentrum und `A` bleiben über alle fünf Schritte unverändert. Auf der aktuell behaltenen Box `X_k=z0+[-rho_k,rho_k]` werden die exakten rationalen Schranken

\[
e_{k,i}=\sum_j\sup\left|\delta_{ij}-(A J_R(X_k,P))_{ij}\right|\rho_{k,j},
\quad
d_i=\sup|(A R(z_0,P))_i|,
\quad
v_{k,i}=d_i+e_{k,i}
\]

berechnet. Durch Aufrundung auf dem vorgegebenen Gitter entsteht

\[
u_{k,i}=10^{-28}\max(1,\lceil 10^{28}v_{k,i}\rceil),
\qquad
\rho_{k+1,i}=\min(\rho_{k,i},u_{k,i}).
\]

Die Rechnung prüft exakt `v_k <= u_k` sowie `0 < rho_(k+1) <= rho_k`. Ein unveränderter Radius wird beibehalten. Für jede schon in `X_k` liegende Nullstelle liefert die Mittelwertformel die Schranke `|z_star-z0| <= v_k <= u_k`; sie bleibt deshalb in der Schnittbox `X_(k+1)`. Diese Aussage gilt gleichmäßig über die gesamte unveränderte Parameterbox.

Der Nachweis benötigt keine neue Kontraktionsbehauptung für jede kleinere Box. Er verwendet die ursprüngliche uniforme Existenz und die induktive Wurzelerhaltung. Die neun historischen Folgen müssen in jedem einzelnen Radius exakt mit ihren gespeicherten Folgen übereinstimmen. Es gibt keinen sechsten Schritt, keine Unterteilung, keine Boxausweitung, keine neue Zentrumssuche und keine nachträgliche Parameterwahl.

Jeder der 160 Schritte speichert seine Eingangsradii, die nach oben gerundeten Bildschranken und die Ausgangsradii. Die exakten Zwischenoperationen werden beim Replay erneut ausgeführt. Die finalen Koordinatenintervalle sind als rationale Endpunkte vollständig im Register enthalten. Alle strikten Ordnungsabstände, alle positiven Nichtnullgewichte und die festen Nullgewichte bleiben geprüft.

## 3. Alle 18 Randkomponenten aus der vollständigen Wirkung

Mit den ursprünglichen modifizierten Paarkoeffizienten lautet die skalierte Wirkung

\[
Q(y,w)=19\sum_jw_j+\sum_{i\prec j}\kappa_{ij}w_j(y_j-y_i)^2.
\]

Die neue numerische Implementierung bildet ihre Randableitungen direkt aus allen Paaren:

\[
p_{y_i}=\frac{1}{19}\left[
w_i\sum_{h\prec i}\kappa_{hi}(y_i-y_h)
-\sum_{i\prec j}\kappa_{ij}w_j(y_j-y_i)\right],
\]

\[
p_{w_i}=\frac{1}{38}\left[19+\sum_{h\prec i}\kappa_{hi}(y_i-y_h)^2\right].
\]

Die Ableitungen werden vor der Werteauswertung nach voneinander unabhängigen Argumentplätzen genommen. Insbesondere sind `tau` und `y7` unterschiedliche Randplätze, obwohl ihre archivierten Werte beide 2 sind. Die neun gehaltenen Uhrableitungen werden getrennt ausgewiesen. Feste Nullgewichte werden nicht zu neuen Variationsgleichungen umgedeutet.

Die Ausgabereihenfolge ist

```text
y0,y1,y2,y3,w0,w1,w2,w3,
y7,y8,y9,y10,w7,w8,w9,w10,tau,W.
```

Alle 576 Komponenten werden auf den vollständigen finalen Lösungsboxen mit rationaler Intervallarithmetik eingeschlossen. Kein Mittelpunkt ersetzt dabei eine Box. Zusätzlich kontrollieren 576 exakte zentrale Differenzen des vollständigen rationalen Wirkungswertes die implementierten Ableitungen an einem rationalen Testpunkt. Weil die Wirkung in jeder einzelnen Uhr quadratisch und in jedem einzelnen Gewicht linear ist, ist diese zentrale Differenz exakt. Dieser zusätzliche Implementierungstest ist kein Intervall- oder Existenzbeweis.

Die Uhrverschiebungsbilanz wird symbolisch im Theorieaudit begründet. Die numerische Summe der neun gehaltenen Uhrintervalle enthält in jedem Fall null; das wird lediglich als Verträglichkeitskontrolle verwendet und nicht als algebraischer Gleichheitsbeweis ausgegeben.

## 4. Gemeinsame Parameter und exakte Kürzung

Jedes der 16 Vergleichspaare verwendet dieselbe Familie, dasselbe `m`, exakt dieselben alten gehaltenen Parameterintervalle und dieselben Terminalwerte. Für jedes **gemeinsame** Parameter-Tupel existieren die beiden jeweiligen stationären Lösungen. Die Lösungskästen dürfen dabei verschieden sein.

Die vier frühen Gewichtsableitungen besitzen ausschließlich frühe Vorgänger. Ihre Eingangspaare und Koeffizienten sind in beiden Ordnungen identisch und hängen nur von denselben frühen gehaltenen Uhrvariablen ab. Deshalb ist die Gewichtsdifferenz als Polynom exakt null. Sie wird als `EXACT_EQUAL` mit `[0,0]` ausgewiesen, unabhängig von einer numerischen Subtraktion ihrer Einzelintervalle.

Für jede frühe Uhr wird die vollständige Ableitung in einen gemeinsamen, ausschließlich von den gehaltenen alten Randplätzen abhängigen Term und die übrigen Terme zerlegt. Die Koeffizienten aller gemeinsamen gehaltenen Paare werden zwischen den beiden Ordnungen exakt verglichen. Ihre Ausdrücke werden vor der Intervallrechnung algebraisch gekürzt.

Die verbleibenden Terme enthalten die jeweiligen freien inneren Zustände. Das Register hält sie einzeln als `coefficient_over_19 * w_j*(y_j-y_i)` fest. Die Differenz der beiden Restableitungen wird über `X25 x X26 x P` eingeschlossen. Dass gemeinsame Parameter in beiden Resten auftreten, wird durch dieses Produktintervall konservativ behandelt; es wird keine statistische Unabhängigkeit behauptet. Die Schranken gelten insbesondere für die tatsächlichen, vom selben p bestimmten beiden Lösungen.

Alle 64 Differenzintervalle sind nullfrei. Es wird kein Gleichheitsschluss aus überlappenden Intervallen benötigt. `OPEN` und `EXACT_EQUAL` bleiben im Schema als unterschiedliche logische Kategorien erhalten; für die vier frühen Uhrkomponenten tritt hier ausschließlich `UNIFORMLY_SEPARATED` auf.

## 5. Reproduktion und Dateien

Vom Paketstamm aus:

```sh
python3 -B audit_intervalle/intervall_pruefen.py
```

Der gewöhnliche Aufruf ist lesend und vergleicht sämtliche neu berechneten Register bytegenau mit den gespeicherten Dateien. `--source-root` erlaubt einen expliziten Pfad zum unveränderten Vorstudienpaket. Nur `--write` erzeugt Ausgaberegister. Python-Optimierung mit `-O` wird abgelehnt, damit alle exakten Assertions wirksam bleiben.

- [Intervallregister](Intervallregister.json): alle Originalzentren, Vorkonditionierer, fünf Schritte, finalen Boxen, 576 Komponenten und 64 Uhrdifferenzen.
- [Zusammenfassung](SUMMARY.json): maschinenlesbare Bilanz und genaue Beweisgrenzen.
- [Quellenregister](Quellen.json): vollständige Prüfung der 69 unveränderten Quelldateien und Offenlegung des wiederverwendeten Codes.

Die Intervalle dieses Audits werden unabhängig durch eine zweite Implementierung geprüft. Dieses Dokument selbst behauptet deren Ergebnis nicht vor deren Abschluss.

## 6. Wissenschaftliche Grenze

Das Resultat betrifft ausschließlich die 32 ursprünglichen stationären `archived_pairs`-Fälle und die acht diskreten Terminalgewichte `2^(-20),...,2^(-27)`. Zwischenwerte, Grenzübergänge oder kontinuierliche Gewichtsfamilien sind nicht zertifiziert. Die sechs alten Koeffizientenänderungen bleiben Modellannahmen. Die positiven Zertifikate gelten nicht für den reinen geometrischen BD-Kern.

Gleiche gehaltene frühe Koordinaten und gleicher vollständiger gehaltener Randkragen reichen in diesen Fällen nicht aus, um auch die vier frühen mathematischen Uhrkovektoren gleichzusetzen. Die vier frühen Gewichtskovektoren sind dagegen exakt gleich. Daraus folgt weder eine physikalische Impulspräparation noch physikalische Akausalität oder eine retardierte Anfangswerttheorie.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalische Anfangspräparation, physikalischer Randimpuls und retardierte Dynamik NOT_DERIVED.**
