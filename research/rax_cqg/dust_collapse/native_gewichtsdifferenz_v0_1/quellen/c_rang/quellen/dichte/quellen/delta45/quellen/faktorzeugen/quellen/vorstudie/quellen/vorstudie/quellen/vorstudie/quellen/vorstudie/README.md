# CST-DUST: Mathematische Randantwort

**Der vereinbarte Randantwortauftrag ist ausgeführt. In 24 der 32 benannten
Archivfälle ist der festgelegte gemischte Antwortblock uniform von Rang vier.
Acht Fälle bleiben mit dem vorab festgelegten Determinantentest OPEN.**
Die zertifizierten Fälle liegen in allen vier Archivfamilien bei
`m=22,...,27`; die offenen Fälle bei `m=20,21`. Ein offenes Intervall beweist
keinen Rangdefekt und keinen singulären Parameterpunkt.

Die Rechnung bestimmt die lokale mathematische Reaktion der vier frühen
Uhrkovektoren auf zehn spätere und terminale Randargumente. Sie umfasst
**1.280 rationale Antwortintervalle**, **32 feste 4×4-Minoren** und genau
**neun Neumann-Terme je Fall**. Alle Ergebnisse stimmen zwischen zwei
getrennten Intervallimplementierungen exakt überein. Die ursprünglichen
32 Vollzertifikate und 160 bereits vorhandenen Bildschnitte werden
reproduziert; **kein neuer Bildschnitt und kein neuer Parameterpunkt** kommt
hinzu.

Das Resultat betrifft die formale lokale Fortsetzung eines stationären
Randwertproblems. **P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben
NOT_RUN.** Der nächste begrenzte Normtest auf den acht vorhandenen offenen
Blöcken ist vorbereitet und **NEXT_CONTRACT_NOT_RUN**.

## 1. Ausgangspunkt, Frage und festgelegter Umfang

Ausgangspunkt ist [PR #465](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/465),
Merge-Commit
[c33e9d85711ee13654dcc49cbf4957b2d3f1df43](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/c33e9d85711ee13654dcc49cbf4957b2d3f1df43).
Seine vollständige Studie mit **102 Dateien** liegt als unveränderte
[Vorstudie](quellen/vorstudie/README.md) unter `quellen/vorstudie/`. Der vorherige
[Anschlussvertrag](quellen/vorstudie/Anschlussvertrag.md), das
[Quellenregister](Quellen.json), der [interne Prüfplan](Pruefplan.md) und die
[feste Arithmetikergänzung](Implementationsfestlegung.md) bestimmen den Lauf.
Plan und Ergänzung wurden vor der neuen numerischen Auswertung gehasht;
dies ist eine interne Festlegung, keine externe oder blinde Präregistrierung.

Die Vorstudie verglich Werte früher Randkovektoren. Jetzt wird deren
**Ableitung nach den gehaltenen Randargumenten** untersucht: Welche frühen
Uhrreaktionen können auf voneinander unabhängige Änderungen späterer
Randargumente reagieren? Der untersuchte Operator ist eine zweite Ableitung
der stationären Wirkung.

Untersucht werden ausschließlich N25/N26, heavy/light und die acht
diskreten Gewichte `W=2^(−m)`, `m=20,...,27`, unter `archived_pairs`. Für
jedes gehaltene Parameter-Tupel der jeweiligen ursprünglichen Box wird die
bereits zertifizierte vollständige freie stationäre Lösung verwendet.
Die Begriffe heavy und light bleiben Archivbezeichnungen. Eine neue
physikalische Masseneichung, andere Ordnungen, Zwischengewichte oder ein
kontinuierlicher Grenzübergang gehören nicht zu dieser Aussage.

## 2. Ergebnisübersicht

| Gegenstand | Ergebnis |
| --- | --- |
| Ursprüngliche vollständige Zertifikate | 32 von 32 reproduziert |
| Bereits vorhandene Bildschnitte | 160 reproduziert, 0 neue |
| Mathematischer Zielblock | 4×10, auf 32 Fällen |
| Antwortkomponenten | 1.280 rationale Intervalle |
| Festgelegte Minoren | 32, jeweils dieselben vier Uhrspalten |
| Rangentscheidung | 24 UNIFORM_RANK_FOUR, 8 OPEN |
| Vorzeichen der zertifizierten Minoren | 12 negativ, 12 positiv |
| Numerische Übereinstimmung | Alle 1.280 Antwortintervalle und 32 Determinanten exakt gleich |
| Neumann-Auswertung | Neun Terme, Originalnorm, Originalradien |
| Interne Rundung | Festes auswärts gerichtetes Gitter 2^(−256) |

| Ordnung | Archivfamilie | m=20,21 | m=22,...,27 | Zertifiziertes Vorzeichen |
| --- | --- | --- | --- | --- |
| N25 | heavy | 2 OPEN | 6 Rang-vier-Zertifikate | Negativ |
| N25 | light | 2 OPEN | 6 Rang-vier-Zertifikate | Positiv |
| N26 | heavy | 2 OPEN | 6 Rang-vier-Zertifikate | Negativ |
| N26 | light | 2 OPEN | 6 Rang-vier-Zertifikate | Positiv |

Alle 32 inneren Lösungen bleiben durch die ursprünglichen vollständigen
Existenz- und Eindeutigkeitszertifikate abgesichert. **OPEN betrifft
ausschließlich den hier geprüften gemischten Randantwortminor.**
Die Verteilung der Zertifikate über acht diskrete Gewichte begründet weder
eine physikalische Schwelle noch eine Aussage über ungeprüfte Zwischenwerte.

## 3. Vollständige Wirkung und getrennte Argumentplätze

Die vollständige skalierte Wirkung lautet

```text
Q(y,w) = −38 S(s y,w)
       = 19 Σ_j w_j + Σ_(i≺j) κ_ij w_j (y_j−y_i)²,
s² = 2/(19a),   s>0,   a>0.
```

Die sechs alten Änderungen von `archived_pairs` gegenüber dem geometrischen
BD-Kern bleiben Modellannahmen. Die früher ausgeschlossenen 32 reinen
BD-Archivboxen werden durch diese Rechnung nicht ersetzt oder umgedeutet.

Die freien Koordinaten stehen in der ursprünglichen Reihenfolge: zuerst
sämtliche freien Uhren, dann sämtliche freien Gewichte. Bei N25 sind dies
16 Uhren und zwölf Gewichte, bei N26 17 Uhren und 13 Gewichte. Die Gewichte
`w15,w17,w20,w22` bleiben feste Nullstratumdaten; ihre Uhren bleiben frei.
Daneben werden genau 18 Randargumente getrennt geführt:

| Rolle | Argumente | Anzahl |
| --- | --- | ---: |
| Frühe Uhren | y0,y1,y2,y3 | 4 |
| Frühe Gewichte | w0,w1,w2,w3 | 4 |
| Späte Uhren | y7,y8,y9,y10 | 4 |
| Späte Gewichte | w7,w8,w9,w10 | 4 |
| Terminal | τ,W | 2 |

`τ` und `y7` werden unabhängig differenziert. Ihre gemeinsamen Archivwerte
2 identifizieren die Argumentplätze nicht. Die tatsächlichen neuen
N26-Ereignisse bleiben ebenfalls getrennte Variablen. Gehaltene Reaktionen
werden nicht als zusätzliche freie Nullgleichungen eingeführt.

## 4. Richtige Residuenordnung und vollständiger Schur-Operator

Mit k freien Uhren und m freien Gewichten lauten die ursprünglichen
Residuen und die genaue Zeilenabbildung

```text
z = (y_frei,w_frei),
F = (Q_w,−Q_y/2) = L grad_z Q,
L = [[0_(m×k), I_m], [−I_k/2, 0_(k×m)]],
J = L H_zz,     H_zz^(-1) = J^(-1) L.
```

Der ursprüngliche Residuen-Jacobian J darf deshalb nicht mit dem
symmetrischen Hesse-Block H_zz gleichgesetzt werden. Die
[Theorieherleitung](audit_theorie/HERLEITUNG.md) und das
[Theorieregister](audit_theorie/Theorieregister.json) prüfen alle Faktoren,
Zeilen- und Variablenpermutationen sowie die tatsächlichen ungleichen
Blockgrößen. Sie vergleichen 4.420 vollständige Hessianeinträge mit einer
direkten Paarzusammenstellung, 1.684 Einträge von `J=L H_zz` und 1.044
Einträge der entsprechenden Randableitung `F_b=L H_zb`.

Die ursprünglich zertifizierte Kontraktionsnorm sichert die Invertierbarkeit
von J und damit von H_zz. Der Satz über implizite Funktionen liefert an der
stationären Lösung einen lokalen glatten Zweig `z_star(b)`. Vollständige
freie Stationarität und Hüllensatz ergeben

```text
dz_star/db = −H_zz^(-1) H_zb,
p_b = −d_b S_on = (∂_b Q)/38,
R = dp_b/db = [H_bb − H_bz H_zz^(-1) H_zb]/38.
```

Die komplette ursprüngliche Wirkung, einschließlich rein gehaltener
Paarbeiträge, geht in diese Blöcke ein. Die Matrixformel wird zusätzlich
durch exakte abstrakte Schur-Identitäten überprüft. Die Einschließung der
Blöcke auf ganzen Boxen enthält insbesondere ihre Werte an den vollständig
stationären Lösungen.

## 5. Exakte Strukturkontrollen und Nativeinheiten

**R ist symmetrisch.** Die vollständigen Hesse-Blöcke sind symmetrisch
angeordnet, und der inverse reguläre Innenblock erhält diese Eigenschaft
im Schur-Komplement. Ferner besitzt R die gemeinsame Uhrverschiebung als
Nullrichtung: Einsen an allen neun gehaltenen Uhrplätzen einschließlich τ,
Nullen an allen Gewichtplätzen. Der Prüfer bestätigt dazu die tatsächlichen
Identitäten

```text
H_zz u_z + H_zb u_b = 0,
H_bz u_z + H_bb u_b = 0,
daraus R u_b = 0.
```

Die freien Uhren an den festen Nullgewichten sind in u_z enthalten. Ein
regulärer 4×4-Mischblock widerspricht dieser gemeinsamen Verschiebungsrichtung
nicht; die Verschiebung betrifft zugleich frühe, späte und terminale Uhren.

Die vier frühen Gewichtskovektoren hängen nur von frühen Uhren ab.
Ihre zehn späten/terminalen Ableitungen verschwinden daher exakt: **80
symbolische Nullantworten**, 40 für jede Ordnung, gelten in allen Archivfällen.
Zusätzlich ist der direkte Zielblock **H_IB=0** für beide Ordnungen exakt
nachgewiesen. Die gesuchte frühe Uhrantwort gegenüber späteren Argumenten
stammt somit vollständig aus dem inneren stationären Schur-Term. Dies allein
bestimmt ihren Rang nicht.

Die Ergebnisse werden in der Rohkoordinatennormierung `p_y=Q_y/38`
angegeben. Für native Koordinaten gilt bei festem positivem s

```text
R_native = L_b^(-T) R_raw L_b^(-1),
L_b = diag(s an neun Uhrplätzen, 1 an neun Gewichtplätzen).
```

Im Zielblock werden Uhrspalten deshalb durch `s²`, Gewichtspalten durch s
geteilt. Die Determinante des festen vier-Uhr-Minors skaliert mit `s^(−8)`.
Rang und Vorzeichen bleiben erhalten; eine numerische Skalenwahl findet
nicht statt. Auch sämtliche 4.420 nativen Hessian-Normierungsrelationen
werden exakt geprüft.

## 6. Festes Einschließungsverfahren

Die numerischen Zeilen sind `(p_y0,p_y1,p_y2,p_y3)`, die zehn Spalten
`(y7,y8,y9,y10,w7,w8,w9,w10,τ,W)`. Der einzige Rangtest verwendet die
ersten vier dieser Spalten. Die ursprünglichen Zentren, Vorkonditionierer A,
gehaltenen Parameterboxen und positiven ursprünglichen Radien in D bleiben
unverändert. Die fünf vorhandenen Bildschnitte je Fall werden nur reproduziert.

Für jedes tatsächliche J der eingeschlossenen Box gilt mit dem ursprünglichen
zertifizierten q

```text
M_true = D^(-1)(I−A J)D,       ||M_true||_∞ ≤ q < 1,
J^(-1) = D [Σ_(k=0)^8 M_true^k + Rest] D^(-1) A,
||Rest||_∞ ≤ q^9/(1−q).
```

Die Stellung von A rechts und die zusätzliche Residuenabbildung L sind
wesentlich. Für den Zielblock werden

```text
C = H_Iz D,     V = D^(-1) A L H_zB,     B0 = H_IB
```

eingeschlossen. Der endliche Teil enthält genau die neun Terme
`V,MV,...,M^8V`. Eine direkte komponentenweise Restfortpflanzung liefert

```text
eps_ij ≥ ||C_i,:||_1 · [q^9/(1−q)] · ||V_:,j||_∞ /38.
```

Die Normen verwenden maximale absolute Intervallendpunkte. Der symmetrische
Rest `[-eps,+eps]` berücksichtigt das Vorzeichen des subtrahierten
Schur-Terms. Abhängigkeiten der Matrizen von gemeinsamen Variablen werden
durch konservative Intervalle eingeschlossen; eine Unabhängigkeitsannahme
ist nicht erforderlich.

Das feste Gitter `h=2^(−256)` begrenzt das Nennerwachstum. Jede Rundung
verbreitert ein rationales Intervall auf `[floor(a/h)h,ceil(b/h)h]`.
Matrixprodukte verwenden exakte vollständige Dot-Summen vor der Rundung.
Die ursprüngliche Schranke q gilt für jede wahre Matrix M_true, selbst
wenn die absichtlich verbreiterte Intervallmatrix eine größere Normhülle
besitzt. Sie wird nicht durch einen nachträglich günstigeren Wert ersetzt.

Die [Intervallherleitung](audit_intervalle/INTERVALLE.md) dokumentiert alle
Rundungsstellen und Restfaktoren. Die endgültigen Minoren werden mit dem
festen Leibniz-Ausdruck über 24 Permutationen vollständig rational
ausgewertet. Weitere Terme, höhere Präzision, andere Minoren oder zusätzliche
Unterteilungen sind nicht eingesetzt worden.

## 7. Alle 32 Determinantenintervalle

Die Tabellen übernehmen die nach außen gerundeten Endpunkte mit **24
Dezimalnachkommastellen** aus dem [Integrationsregister](Integrationsregister.json).
Die vollständigen rationalen Endpunkte im
[Antwortregister](audit_intervalle/Antwortregister.json) sind die Primärdaten.
Es gilt jeweils `W=2^(−m)`. „Rang 4“ bezeichnet `UNIFORM_RANK_FOUR`.
Ein nullfreies Intervall zertifiziert Rang vier für jedes gehaltene
Parameter-Tupel des benannten Falls. Ein nullhaltiges Intervall bleibt OPEN.

### N25 · heavy

| m | Untere Grenze | Obere Grenze | Status |
| ---: | ---: | ---: | --- |
| 20 | -0.000000020122123944996576 | 0.000000015480523229537405 | OPEN |
| 21 | -0.000000020022252711874027 | 0.000000014949149144907910 | OPEN |
| 22 | -0.000000002644072722956638 | -0.000000002644014436303115 | Rang 4 |
| 23 | -0.000000002697723214355987 | -0.000000002697665162753157 | Rang 4 |
| 24 | -0.000000002724524723606204 | -0.000000002724466789097964 | Rang 4 |
| 25 | -0.000000002737919554778837 | -0.000000002737861678710566 | Rang 4 |
| 26 | -0.000000002744615490831973 | -0.000000002744557643956914 | Rang 4 |
| 27 | -0.000000002747963089141334 | -0.000000002747905256856187 | Rang 4 |

### N25 · light

| m | Untere Grenze | Obere Grenze | Status |
| ---: | ---: | ---: | --- |
| 20 | -0.000000007161564035693814 | 0.000000007163951506580485 | OPEN |
| 21 | -0.000000000200355572589906 | 0.000000000201026118915933 | OPEN |
| 22 | 0.000000000000194492437867 | 0.000000000000194492437869 | Rang 4 |
| 23 | 0.000000000000141523600048 | 0.000000000000141523600049 | Rang 4 |
| 24 | 0.000000000000117946689888 | 0.000000000000117946689889 | Rang 4 |
| 25 | 0.000000000000106770250867 | 0.000000000000106770250868 | Rang 4 |
| 26 | 0.000000000000101323228083 | 0.000000000000101323228084 | Rang 4 |
| 27 | 0.000000000000098633669347 | 0.000000000000098633669349 | Rang 4 |

### N26 · heavy

| m | Untere Grenze | Obere Grenze | Status |
| ---: | ---: | ---: | --- |
| 20 | -0.000000019750325356523704 | 0.000000013538212752017219 | OPEN |
| 21 | -0.000000019851221656962238 | 0.000000013992989259508210 | OPEN |
| 22 | -0.000000002840340046852952 | -0.000000002840282690333714 | Rang 4 |
| 23 | -0.000000002795853456140289 | -0.000000002795795868086750 | Rang 4 |
| 24 | -0.000000002773589012993480 | -0.000000002773531308740596 | Rang 4 |
| 25 | -0.000000002762451495037137 | -0.000000002762393732576147 | Rang 4 |
| 26 | -0.000000002756881410781442 | -0.000000002756823619189245 | Rang 4 |
| 27 | -0.000000002754096037186343 | -0.000000002754038231021745 | Rang 4 |

### N26 · light

| m | Untere Grenze | Obere Grenze | Status |
| ---: | ---: | ---: | --- |
| 20 | -0.000000000008891575646870 | 0.000000000008679982124919 | OPEN |
| 21 | -0.000000000017920751595092 | 0.000000000017874686002749 | OPEN |
| 22 | 0.000000000000030051530785 | 0.000000000000030051530786 | Rang 4 |
| 23 | 0.000000000000061034808680 | 0.000000000000061034808682 | Rang 4 |
| 24 | 0.000000000000077946690445 | 0.000000000000077946690448 | Rang 4 |
| 25 | 0.000000000000086809291896 | 0.000000000000086809291899 | Rang 4 |
| 26 | 0.000000000000091349801855 | 0.000000000000091349801858 | Rang 4 |
| 27 | 0.000000000000093648383068 | 0.000000000000093648383071 | Rang 4 |

Unter den **24 zertifizierten Fällen** stammt die kleinste berechnete sichere
untere Determinanten-Abstandsschranke aus **N26 light, m=22**. Ihre nach
unten gerundete Darstellung lautet

```text
δ_det = 0.000000000000030051530785 = 3.0051530785 × 10^(−14) > 0.
```

Dies ist eine gemeinsame sichere Untergrenze für die Beträge der
zertifizierten Minoren in der angegebenen Normierung. Sie gilt nicht als
Trennungsschranke für die acht offenen Fälle und bestimmt nicht das exakte
Minimum der tatsächlichen Determinanten. In nativen Uhrkoordinaten lautet
die entsprechende Schranke `δ_det/s^8`. Negative und positive
Minorvorzeichen sind Orientierungsbefunde dieses Blocks; daraus folgt keine
Aussage über dynamische Stabilität oder ein physikalisches Skalarprodukt.

## 8. Getrennte Gegenprüfung und Fehlerkontrollen

Die Theorie verwendet den Rohsnapshot und SymPy. Die numerische Hauptrolle
darf die gepinnten ursprünglichen Residuen- und Intervallroutinen zur
Zertifikatsreproduktion verwenden. Der unabhängige Prüfer verwendet die
vorherige eigene rationale Intervall- und Polynomimplementierung lesend
weiter und erklärt diese Wiederverwendung. Seine neue Antwortrechnung
übernimmt keine wissenschaftlichen Zwischenresultate der neuen Hauptrolle
als Rechenbasis.

Die [unabhängige Auditdarstellung](audit_unabhaengig/AUDIT.md) und ihr
[Register](audit_unabhaengig/Unabhaengiges_Register.json) bestätigen exakte
Übereinstimmung sämtlicher **1.280 Antwortintervalle**, **1.280
Restschranken**, **32 Determinanten**, **288 Neumann-Termhashes** und
**224 Matrixhashes**. Die ursprünglichen Vorkonditionierer und Restnormen
stimmen in allen 32 Fällen überein. Der formale Abgleich umfasst alle
4.420 Hesse-Blockeinträge, 1.684 J-Einträge und 1.044 Rand-Jacobi-Einträge.
Zusätzlich werden 26.944 numerische Einträge der ursprünglichen
Jacobian-Hessian-Zuordnung geprüft.

Vier gezielte Fehlerarten werden für beide Ordnungen erkannt: fehlender
Faktor `1/38`, falsche Gleichsetzung `J=H_zz`, unzulässiges Verschieben von
A über den Neumann-Faktor und eine fehlende Terminaluhr in der
Verschiebungsrichtung. Das sind acht Implementationskontrollen. Sie erweitern
die wissenschaftliche Parameterfallmenge nicht. Die getrennten Rechenwege
bilden eine interne Gegenprüfung, keine externe Replikation und keine
Verifikation durch einen Beweisassistenten.

## 9. Nachträgliche Breitenanalyse vorhandener Daten

Nach Feststehen der Ergebnisse wurde ausschließlich die gespeicherte Breite
der **128 Einträge** in den acht offenen 4×4-Blöcken ausgewertet. Mit w_K
als Breite des bereits berechneten endlichen Anteils und eps als vorhandener
Restschranke beträgt die Gesamtbreite `w_K+2eps`. Für alle diese Einträge
ist der Restanteil nach oben begrenzt durch

```text
2eps/(w_K+2eps) ≤ 0.000000204701539113,
also höchstens 0.000020470154 Prozent.
```

Der größte protokollierte Anteil liegt bei N26 heavy, m=21, Zeile y3,
Spalte y7. Die kleinste gespeicherte Verhältnisuntergrenze
`w_K/(2eps)` beträgt `4885160.119614`. Die vorhandene Hülle wird somit
überwiegend durch ihren endlichen Anteil bestimmt.

Dies ist ausdrücklich eine **post-hoc-deskriptive Analyse vorhandener
Schranken**. Es wurden dabei weder neue Antworten noch neue Determinanten
berechnet. Die Analyse erklärt keine tatsächliche Singularität und beweist
nicht, dass eine kleinere Restschranke unter keinen Umständen eine knappe
Determinantenentscheidung ändern könnte. Sie begründet lediglich die Wahl
einer anderen, gesonderten Regularitätsprüfung auf denselben Intervallen.

## 10. Mathematische Bedeutung und physikalische Grenzen

In den 24 zertifizierten Fällen sind vier formale Reaktionsrichtungen
mathematisch unabhängig: Bei festgehaltenen übrigen Randargumenten besitzt
die lokale Abbildung von den vier späten Uhrargumenten auf die vier frühen
Uhrkovektoren einen invertierbaren Jacobian. Das ist eine lokale Aussage;
eine globale Umkehrabbildung oder eine zeitliche Entwicklungsregel ist damit
nicht hergeleitet.

Aus Symmetrie folgt exakt `R_LI=R_ILᵀ`. Der reguläre Mischblock ist also
in beiden Richtungen regulär. Dies bezeichnet reziproke partielle
Ableitungen stationärer mathematischer Randreaktionen. Es bedeutet nicht,
dass jeder einzelne Matrixeintrag ungleich null sein muss. Es ist auch
kein Signalpropagator: Weder physikalische Retardierung noch ihre Verletzung
wird dadurch bewiesen.

Der gehaltene Kragen umfasst weiterhin frühe und späte Daten. Die formale
offene Fortsetzung, in der Ableitungen definiert sind, vergrößert keine
archivierten einelementigen Parameterintervalle zu physikalisch erlaubten
Präparationen. Ein Rangbefund liefert weder einen vollständigen physikalischen
Cauchy-Datensatz noch aus bloßem Zählen eine sechsdimensionale physikalische
Lösungsfamilie. Die physikalische Begründung des modifizierten Kerns,
physikalischer Anfangsimpulse, eines Skalarprodukts und des operativen
P3-Vertrags bleibt offen.

## 11. Nächster begrenzter Vertrag: fester P4-Test

Der neue [Anschlussvertrag](Anschlussvertrag.md) betrifft ausschließlich die
**acht vorhandenen offenen 4×4-Antwortblöcke**. Ihre bisherigen Endpunkte,
sämtliche 1.280 Antwortintervalle und alle ursprünglichen
Leibniz-Determinanten bleiben unverändert. Für jeden offenen Block wird
künftig genau seine rationale Mittelpunktmatrix als Hilfsmatrix betrachtet.
Ist sie exakt invertierbar, darf ihre über Adjunkte und Determinante
berechnete Inverse P4 für genau einen Intervallnormtest verwendet werden:

```text
Z = I4−P4 B,    r4 = max_i Σ_j max(|Z_ij.unten|,|Z_ij.oben|).
```

Ein Beweis `r4<1` würde alle im festen Intervallblock B enthaltenen Matrizen
als invertierbar zertifizieren. Ein Homotopieargument würde außerdem ihr
gemeinsames Determinantenvorzeichen bestimmen. Eine singuläre
Mittelpunktmatrix oder eine unzureichende Normschranke beendet den Fall
weiterhin offen; alternative Mittelpunkte, Skalierungen oder Minoren sind
nicht vorgesehen.

Der Hilfsmittelpunkt muss keinem physikalischen Parameterpunkt entsprechen
und ersetzt die Intervallmatrix nicht. P4 ersetzt auch nicht den
ursprünglichen Vorkonditionierer A. Der Folgevertrag ist nach Sichtung der
abgeschlossenen Ergebnisse und ihrer Breiten formuliert worden. **Er ist
NEXT_CONTRACT_NOT_RUN; Hilfsinversen und neue Rangentscheidungen sind nicht
Teil dieses Berichts.** Ein Erfolg wird nicht vorausgesetzt.

## 12. Reproduktion und Auslieferungsnachweis

Die vollständigen Quellen, Herleitungen, Prüfer und rationalen Register
gehören zum Paket. Bei installierten gepinnten Abhängigkeiten ist der
gewöhnliche Lauf offline und lesend ausführbar:

```sh
python3 -m pip install -r requirements.txt
python3 -B alles_pruefen.py
```

Die Umgebung verwendet SymPy **1.14.0** und mpmath **1.3.0**. Der Prüflauf
verlangt aktive Assertions, verifiziert Eingaben und Dateiinventar und
reproduziert die wissenschaftlichen Rollen sowie ihre Integration. Die
[Validierung](Validierung.json) dokumentiert die abschließende Prüfbilanz.
Der gewöhnliche Lauf aus einer frisch entpackten ZIP-Kopie wird als
gesonderter Auslieferungsnachweis außerhalb des versiegelten Pakets
protokolliert; dieser Bericht behauptet dessen Erfolg nicht vorweg.

Die HTML-Fassung übernimmt den Bericht mit seinen Tabellen und lokalen
Begleitlinks. Ihre vorgesehene Prüfung umfasst Struktur und vollständigen
Inhalt. Eine zusätzliche visuelle Browserprüfung wird nicht behauptet.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame
vollständige physikalische Anfangspräparation NOT_PROVED.**
