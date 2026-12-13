# Frühe Randkovektoren: unabhängige vollständige Herleitung

## 1. Gegenstand und Quellen

Diese Herleitung führt den algebraischen Teil des eingefrorenen
[Anschlussvertrags](../quellen/vorstudie/Anschlussvertrag.md) aus. Verwendet
werden ausschließlich die beiden vollständigen mathematischen Wirkungen für
N25 und N26 mit `archived_pairs`. Die tatsächlichen strikten Ordnungen,
rationalen Paarkoeffizienten und Variablenmasken werden unmittelbar aus dem
[gepinnten Rohsnapshot](../quellen/vorstudie/quellen/Stationaritaetsdaten.json.gz)
gelesen. Seine SHA-256 lautet
`d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`.
Die vollständige Herkunft steht in [Quellen.json](Quellen.json).

Das Programm [theorie_pruefen.py](theorie_pruefen.py) importiert weder die
Intervallimplementierung dieses Laufs noch frühere wissenschaftliche
Prüfimplementierungen. Es konstruiert die vollständigen Wirkungen erneut aus
den Rohkoeffizienten und vergleicht symbolische Ableitungen mit unmittelbar
über eingehende und ausgehende Paare gebildeten Formeln. Alle 36 einzelnen
Randkomponenten einschließlich der späteren und terminalen Komponenten sind
im [Theorieregister](Theorieregister.json) als ausgeschriebene Polynome und
als rationale Monomlisten enthalten.

Die sechs alten Abweichungen vom geometrischen BD-Kern werden im Register
vollständig nachgerechnet und beibehalten. Sie sind keine abgeleitete
physikalische Wahl. Die früher ausgeschlossenen `pure_BD`-Archivboxen werden
nicht durch die Zertifikate des modifizierten Kerns ersetzt.

## 2. Wirkung und unabhängige Argumentplätze

Sei `t=N−1` das terminale Ereignis und `B_N={23,...,N−2}` die Menge der neuen
inneren Ereignisse. Für N25 enthält sie ein, für N26 zwei unvergleichbare
Ereignisse. Die vollständige skalierte Wirkung ist

\[
Q_N(y,w)=19\sum_{j=0}^{N-1}w_j+
\sum_{i\prec j}\kappa_{ij}w_j(y_j-y_i)^2.
\]

Die vollständige Paarliste wird verwendet. Ein Paar wird nicht entfernt,
weil beide Endpunkte gehalten sind oder weil es keine freie Gleichung ändert.
Solche Terme können gerade zu den hier untersuchten Randreaktionen beitragen.
Erst anschließend wird der feste Stratumwert
`w15=w17=w20=w22=0` eingesetzt.

Die alten freien Uhrstellen sind

```text
4,5,6,11,12,13,14,15,16,17,18,19,20,21,22.
```

Die alten freien Gewichtstellen sind

```text
4,5,6,11,12,13,14,16,18,19,21.
```

Für jedes Ereignis in `B_N` kommen eine freie Uhr und ein freies Gewicht hinzu.
Die vollständige freie Dimension ist damit 28 für N25 und 30 für N26.
Insbesondere bleiben die Uhren an 15,17,20,22 frei: Ein festes Nullgewicht
setzt deren Uhrableitung wegen der ausgehenden Paarbeiträge nicht generell
gleich null.

Die 18 Randargumente sind in der folgenden Reihenfolge angeordnet:

```text
y0,y1,y2,y3, w0,w1,w2,w3,
y7,y8,y9,y10, w7,w8,w9,w10, tau,W.
```

Dabei stehen `tau=y_t` und `W=w_t` für eigene Argumentplätze. `tau` und `y7`
bleiben vor jeder Ableitung unabhängig. Der gemeinsame archivierte Zahlenwert
2 wird erst bei der Auswertung eingesetzt. Ein Pullback `tau=y7` vor der
Ableitung würde entlang einer gemeinsamen Variation die beiden Reaktionen
addieren und könnte ihre getrennten Werte nicht mehr bestimmen. Dieser
Pullback gehört nicht zum Vertrag.

Die vier festen Nullgewichte sind keine weiteren Randargumente. Keine der
18 gehaltenen Reaktionen wird als zusätzliche freie Nullgleichung auferlegt.

## 3. Hüllensatz für die vollständig stationäre Lösung

Schreibe die Wirkung nach der Stratumrestriktion als `Q_N(z,b)`, wobei `z`
sämtliche tatsächlich freien Koordinaten und `b` die 18 getrennten
Randargumente bezeichnet. Der vorherige vollständige Zertifikatstest liefert
für jedes gehaltene Parameter-Tupel die ursprüngliche freie stationäre
Lösung und einen dort nichtsingulären vollständigen freien Jacobian. Die
invertierbaren Zeilen- und Koordinatentransformationen der Vorstudie
identifizieren diese Regularität mit derjenigen von `∂²Q_N/∂z²`.

Der Satz über implizite Funktionen liefert somit um jede solche Lösung einen
lokalen glatten Zweig `z_star(b)`. Die Eindeutigkeit in der ursprünglichen
Vollbox identifiziert den entsprechenden lokalen zertifizierten Zweig. Es
wird weder ein globaler Parameterzweig noch eine physikalische Entwicklung
behauptet. Auch bei einem einpunktigen archivierten Parameterintervall ist
die hier verwendete Ableitung die mathematische Ableitung der lokalen
Wirkungsfunktion im getrennten Umgebungsargument; sie ist keine ausgeführte
Änderung der archivierten Präparation.

Für jede Randkomponente gilt die vollständige Kettenregel

\[
\frac{d Q_{N,\mathrm{on}}}{db_\alpha}
=\frac{\partial Q_N}{\partial b_\alpha}
+\sum_k\frac{\partial Q_N}{\partial z_k}
       \frac{\partial z_{\star,k}}{\partial b_\alpha}
=\left.\frac{\partial Q_N}{\partial b_\alpha}\right|_{z_\star(b)}.
\]

Der letzte Schritt benutzt sämtliche freien Stationaritätsgleichungen. Er
ist kein willkürliches Weglassen der inneren Ableitungen. Das Theorieprogramm
prüft zusätzlich die vollständige erste Variation des tatsächlichen
Polynoms, indem alle aktiven Argumente unabhängig verschoben werden. Die
anschließende Auslöschung der inneren Beiträge auf der Lösung folgt aus den
bereits zertifizierten freien Gleichungen.

## 4. Vorzeichen und Faktorbrücke

Mit der gemeinsamen positiven, während der Variation gehaltenen Skala

\[
T_i=s y_i,\qquad s^2=\frac{2}{19a},\qquad a>0,
\]

lautet die native Wirkung des eingefrorenen Modells, bis auf Beiträge, die
von den betrachteten T- und w-Variablen unabhängig sind,

\[
S_N(T,w)=-\frac12\sum_jw_j
-\frac a4\sum_{i\prec j}\kappa_{ij}w_j(T_j-T_i)^2.
\]

Die genaue Identität ist `Q_N(y,w)=−38 S_N(sy,w)`. Für die im Vertrag
festgelegte Konvention `p=−dS_on` folgt deshalb

\[
p_{y_i}=\frac1{38}\frac{\partial Q_N}{\partial y_i},\qquad
p_{T_i}=\frac{p_{y_i}}s,\qquad
p_{w_i}=\frac1{38}\frac{\partial Q_N}{\partial w_i}.
\]

Dies gilt ebenso für die terminalen Argumente. Das Programm prüft die
vollständige Wirkungsidentität für beide Größen N und die native
Ableitungsidentität für jede einzelne der 36 Randkomponenten. Eine numerische
Wahl von a oder s erfolgt nicht. Eine frühere unnormierte Größe wird nicht
ohne diese Faktorbrücke als Randkovektor übernommen.

## 5. Alle Randkomponenten aus der vollständigen Paarwirkung

Für jede gehaltene Uhrstelle k liefert die direkte Ableitung

\[
38p_{y_k}
=2w_k\sum_{i\prec k}\kappa_{ik}(y_k-y_i)
-2\sum_{k\prec j}\kappa_{kj}w_j(y_j-y_k).
\]

Für jedes gehaltene Gewicht gilt

\[
38p_{w_k}=19+\sum_{i\prec k}\kappa_{ik}(y_k-y_i)^2.
\]

Beide Formeln werden erst an der vollständig stationären inneren Lösung
ausgewertet. Auch die späten Uhr- und Gewichtsreaktionen werden vollständig
erfasst. Die vier Stratumgewichte werden nach dieser Ableitung auf null
gesetzt; für alle aktiven Variablen wird unabhängig geprüft, dass dies mit
der vorangehenden Stratumrestriktion kommutiert.

Der terminale Punkt besitzt keine Nachfolger. Schreibt man
`d_i=κ_{i,t}` für die alten terminalen Koeffizienten und verwendet die
tatsächlichen neuen inneren Variablen, folgt insbesondere

\[
38p_\tau=2W\left[
\sum_{i\in O}d_i(\tau-y_i)+\sum_{j\in B_N}(\tau-y_j)\right],
\]

\[
38p_W=19+\sum_{i\in O}d_i(\tau-y_i)^2
+\sum_{j\in B_N}(\tau-y_j)^2.
\]

Die zwei N26-Innenereignisse werden dabei vor der Variation nicht zu einer
einzigen Variablen zusammengezogen. Alle 18 Komponenten stehen für jedes N
mit seinen tatsächlichen Paarkoeffizienten im Theorieregister.

## 6. Vier exakte frühe Gewichtsidentitäten

Die tatsächlichen Ordnungen erfüllen: `I={0,1,2,3}` ist ein Anfangsideal.
Jeder Vorgänger eines Ereignisses aus I liegt wieder in I. Auf I stimmen die
beiden alten Wirkungen und alle einlaufenden Paarkoeffizienten überein. Es
folgen die exakten, nicht numerischen Identitäten

\[
\begin{aligned}
38p_{w_0}&=19,\\
38p_{w_1}&=19+(y_1-y_0)^2,\\
38p_{w_2}&=19-9(y_2-y_0)^2+(y_2-y_1)^2,\\
38p_{w_3}&=19+16(y_3-y_0)^2-9(y_3-y_1)^2+(y_3-y_2)^2.
\end{aligned}
\]

Jede der vier Identitäten wird getrennt für N25 und N26 aus der vollständigen
Wirkung geprüft. Bei demselben frühen Uhrtupel sind die vier gepaarten
Differenzen deshalb exakt null: **EXACT_EQUAL**. Dieser Befund benötigt weder
einen Vergleich gleich aussehender Intervalle noch die freie Innenlösung.
Er gilt für die mathematischen Gewichtskovektoren in beiden Koordinatenkarten.

## 7. Gemeinsame Parameter und die vier frühen Uhrdifferenzen

Für die frühen Uhrkomponenten werden nur die Summanden, die ausschließlich
von gemeinsamen gehaltenen Parametern abhängen, vor der Intervallauswertung
exakt gekürzt. Die gemeinsame frühe Komponente C_i lautet

\[
\begin{aligned}
19C_0={}&w_1(y_0-y_1)-9w_2(y_0-y_2)+16w_3(y_0-y_3),\\
19C_1={}&w_1(y_1-y_0)+w_2(y_1-y_2)-9w_3(y_1-y_3),\\
19C_2={}&w_2[-9(y_2-y_0)+(y_2-y_1)]+w_3(y_2-y_3),\\
19C_3={}&w_3[16(y_3-y_0)-9(y_3-y_1)+(y_3-y_2)].
\end{aligned}
\]

Schreibe `p_yi,N=C_i+R_i,N`. Der Prüfer extrahiert C_i aus beiden vollständig
abgeleiteten Polynomen, bestätigt ihre Identität und kontrolliert

\[
\Delta p_{y_i}:=p_{y_i,N26}-p_{y_i,N25}
=R_{i,N26}-R_{i,N25}.
\]

Die verbliebenen freien Variablen tragen getrennte Kennungen für N25 und N26.
Die frühen gehaltenen Uhren und Gewichte sind gemeinsame Symbole. Keines der
vier Differenzpolynome ist algebraisch identisch null. Das allein beweist
keine Verschiedenheit der stationären Werte: Sie könnten auf einer
eingeschränkten Lösungsmenge trotzdem übereinstimmen. Deshalb entscheidet
erst die getrennte rationale Auswertung über die tatsächlich zertifizierten
Boxen `X25×X26×P`, wobei P der gemeinsame gehaltene Parameterraum ist.

Eine nullfreie äußere Einschließung begründet **UNIFORMLY_SEPARATED** für das
betreffende gemeinsame Parameter-Tupelgebiet. Ein nullhaltiges Intervall
bleibt **OPEN** und beweist weder Gleichheit noch einen vorhandenen
Parameterpunkt mit Gleichheit. Beide Regeln gelten auch nach der zulässigen
algebraischen Kürzung. Bei derselben positiven Skala ist die native
Uhrdifferenz `Δp_T=Δp_y/s`; ihr Vorzeichen und ihre Nullfreiheit bleiben
erhalten, ohne s numerisch festzulegen.

## 8. Gemeinsame Uhrverschiebung und Randbilanz

Die Wirkung hängt von Uhren nur über Differenzen ab. Daher gilt bereits
außerhalb jeder stationären Lösung

\[
Q_N(y+h\mathbf 1,w)=Q_N(y,w),\qquad
\sum_{k=0}^{N-1}\frac{\partial Q_N}{\partial y_k}=0.
\]

Da jede Uhr entweder frei oder einer der neun gehaltenen Uhrargumentplätze
ist, folgt die exakt geprüfte Identität

\[
38\left(\sum_{i\in I}p_{y_i}
+\sum_{i\in L}p_{y_i}+p_\tau\right)
=-\sum_{k\in F_y}\frac{\partial Q_N}{\partial y_k}.
\]

Erst die vollständige freie Stationarität macht die rechte Seite null. Auf
dem zertifizierten Zweig gilt somit

\[
\boxed{\sum_{i\in I}p_{y_i}+\sum_{i\in L}p_{y_i}+p_\tau=0.}
\]

`y7` und `tau` werden getrennt gezählt. Die freien Uhren an den festen
Nullgewichten gehören zur rechten Seite und dürfen nicht weggelassen werden.
Die unabhängige Summe äußerer Intervallhüllen muss nicht das Einzelintervall
`[0,0]` ergeben; sie darf jedoch die identisch verschwindende tatsächliche
Summe nicht ausschließen. Der eigentliche Identitätsbeweis ist algebraisch.

## 9. Umfang des ausgeführten Theorieaudits

| Exakte Kontrolle | Anzahl |
| --- | ---: |
| Native vollständige Wirkungsidentität | 2 |
| Vollständige Randableitung gegen direkte Paarformel | 36 |
| Kommutieren von aktiver Ableitung und fester Stratumrestriktion | 36 |
| Native Normierung jeder Randkomponente | 36 |
| Frühe Gewichtsidentitäten | 8 |
| Vollständige gemeinsame Uhrverschiebung der Wirkung | 2 |
| Summe aller Uhrableitungen | 2 |
| Randbilanz gegen Summe aller freien Uhrgleichungen | 2 |
| Vollständige unabhängige erste Variation | 2 |
| Identität der gehaltenen gemeinsamen Teile früher Uhrreaktionen | 4 |
| Korrekte Kürzung der gepaarten frühen Uhrdifferenzen | 4 |
| Gepaarte frühe Gewichtsgleichheiten | 4 |

Der Prüfer reproduziert die Register mit SymPy 1.14.0 bytegleich und lesend:

```sh
python3 -B audit_theorie/theorie_pruefen.py --check
```

Eine neue Nullstellensuche, eine Wahl neuer Parameter oder Skalen und eine
adaptive Verfeinerung gehören nicht zu diesem Theorieaudit. Die numerischen
Einschließungen und die fünf festgelegten Bildschnitte werden getrennt geprüft.

## 10. Aussagegrenze

Der volle gehaltene Kragen enthält frühe und späte Daten. Ein nachgewiesener
Unterschied früher mathematischer Uhrkovektoren bedeutet daher: Gleiche
gehaltene frühe Koordinaten gewährleisten in diesem Modell keine Gleichheit
des um diese Kovektoren ergänzten mathematischen frühen Datensatzes. Der
Befund wäre weder ein physikalischer Akausalitätsnachweis noch eine
retardierte Anfangswerttheorie. Auch ein Gleichheitsbefund würde eine solche
Theorie nicht begründen.

Die physikalische Herkunft des modifizierten Kerns und der Randgeräte,
physikalische Anfangsimpulse, Materietransfer und das physikalische
Skalarprodukt bleiben gesondert herzuleiten.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls
und Materietransfer NOT_DERIVED; vollständige gemeinsame physikalische
Anfangspräparation NOT_PROVED.**
