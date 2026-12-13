# CST-DUST: Reduzierte native Verklebung

**Der begrenzte Anschlussauftrag ist ausgeführt.** Für N25 und N26 sind unter beiden alten Kernvarianten alle 26 verbleibenden freien Gleichungen und ihre vollständigen 26×26-Jacobi-Matrizen hergeleitet. Die 32 ursprünglichen Archivboxen sind unter beiden Kernen geprüft, insgesamt 64 Fälle.

**Die beiden Wirkungsverträge führen zu unterschiedlichen Ergebnissen:** Alle 32 Archivboxen sind für den reinen geometrischen BD-Kern ausgeschlossen. Für den dokumentierten modifizierten Paarkern bestehen alle 32 ursprünglichen vollständigen Existenz- und Eindeutigkeitszertifikate, uniform über die gehaltenen Randparameterintervalle. Ihre Übertragung auf die reduzierte Aufgabe ist genau abgegrenzt. Bei neun Fällen lässt sich die reduzierte Eindeutigkeit zusätzlich auf der gesamten aktuellen alten Projektionsbox nachweisen.

Diese Bilanz begründet keine physikalische Auswahl des modifizierten Kerns. **P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.**

## 1. Ergebnisübersicht

| Gegenstand | Ergebnis | Geltungsbereich |
| --- | --- | --- |
| Reduzierte freie Gleichungen | 104 exakte Gleichungen | 26 je N25/N26 und alter Kernfassung |
| Vollständige reduzierte Jacobi-Matrizen | 2.704 symbolische Einträge geprüft | Vier Matrizen mit je 26×26 Einträgen; Schur-Komplement und Kettenregel |
| Reiner geometrischer Kern `pure_BD` | 32 von 32 Archivboxen ausgeschlossen | Striktes Gegenzeugnis in der freien Gewichtszeile w21; keine Aussage über andere Boxen |
| Modifizierter Kern `archived_pairs` | 32 vollständige uniforme Zertifikate reproduziert | Für jedes gehaltene Parameter-Tupel genau eine Lösung in der jeweiligen ursprünglichen Vollbox |
| Reduzierte Existenz | 32 von 32 Fällen zertifiziert | Projektion der vollständigen Lösung auf die jeweilige aktuelle alte Archivbox |
| Reduzierte Eindeutigkeit auf der ganzen aktuellen alten Projektion | 9 Fälle zertifiziert | Zusätzlich bestätigte Einschließung des eliminierten neuen Blocks in die ursprüngliche neue Vollbox |
| Übrige reduzierte Eindeutigkeitsbereiche | 23 kompatible Bereiche | Eindeutigkeit bei Hebung in die ursprüngliche Vollbox; keine nachgewiesene Mehrdeutigkeit außerhalb dieses Bereichs |
| Reduzierte Regularität | Alle 32 zertifizierten Lösungen regulär | Bei neun Fällen sogar die ganze aktuelle alte Projektionsbox, jeweils mit ihren gehaltenen Parametern |
| Gemeinsamer alter Randkragen | Je 16 Fälle teilen exakt dieselben gehaltenen Intervalle | Getrennt für heavy und light; frühe und späte Randdaten |
| Physikalische Anfangspräparation und Randimpuls | Nicht hergeleitet | Die mathematischen Randwertsätze ersetzen keinen physikalischen Anfangswertvertrag |

Die reinen BD-Ausschlüsse und die positiven Zertifikate des modifizierten Kerns werden getrennt geführt. Null enthaltende Residuenintervalle allein werden weiterhin nicht als Existenzbeweis gewertet.

## 2. Quellen, Arbeitsplan und endlicher Umfang

Ausgangsstand ist [PR #463](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/463), Commit [5edbfaad828886c1a181a6f34ce89f82b4d56d83](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5edbfaad828886c1a181a6f34ce89f82b4d56d83). Der vorherige [Anschlussvertrag](quellen/Anschlussvertrag_vorher.md) und die benötigten Eingaben sind unverändert kopiert. Die Quellenregister enthalten vollständige Repository-Pfade, Bytezahlen, SHA-256- und Git-Blob-Prüfsummen.

Der [Prüfplan](Pruefplan.md) entstand nach der ersten parallelen Quellensichtung. Sein Zeitpunkt ist ausdrücklich dokumentiert; es wird keine blinde oder externe Präregistrierung behauptet. Drei Rollen bearbeiten die vollständige symbolische Reduktion, die rationale Fallprüfung und die Herkunft der Randwerte sowie früheren Zertifikate. Die neuen wissenschaftlichen Implementierungen importieren einander nicht. Eine gesonderte Integration vergleicht ihre Register und prüft die zusätzliche Bildinklusion.

Untersucht werden ausschließlich N25/N26, heavy/light und die ursprünglichen Exponenten m=20,...,27 unter `pure_BD` und `archived_pairs`. Die Terminaldaten bleiben `τ=2` in Rohkoordinaten und `W=2^(−m)`. Es gibt keine neue Nullstellensuche, keine neuen Zentren, keine neuen Terminalzahlen und keine Unterteilung oder Erweiterung der Archivboxen. Die fünf bereits archivierten Bildschnitte in neun Fällen werden exakt reproduziert; sie sind keine in diesem Lauf neu gewählten Verfeinerungen.

## 3. Vollständige Wirkung und alte Kernvarianten

Für die native Skala a>0 setzen wir `T=s·y` mit `s²=2/(19a)`. Die einheitlich skalierte Wirkung lautet:

```text
Q = −38 S(s·y,w)
  = 19 Σ_j w_j + Σ_(i≺j) κ_ij w_j (y_j−y_i)².
```

Konstante, von den variierten Staubvariablen unabhängige Beiträge beeinflussen die hier untersuchten Gleichungen nicht. Die vollständigen Paarbeiträge einschließlich der gehaltenen Randwerte bleiben erhalten. Insbesondere wird eine alte Uhrgleichung nicht weggelassen, weil ihr eigenes Gewicht null ist.

Der geometrische 4D-BD-Kern verwendet für offene Intervalle mit 0,1,2,3 inneren Ereignissen die Koeffizienten `1,−9,16,−8`, danach null. Der archivierte Paarkern enthält zusätzlich genau sechs alte Änderungen:

| Altes Paar | `pure_BD` | `archived_pairs` |
| --- | ---: | ---: |
| 15→16 | 1 | 1−10^(−11) |
| 16→18 | 1 | 1−10^(−11) |
| 17→18 | 1 | 1−10^(−11) |
| 18→7 | 1 | 1−10^(−11) |
| 22→7 | 1 | −81/8 |
| 22→21 | 1 | 101 |

Mit der Menge D_dev der ersten vier Paare ergibt sich die vollständige alte Wirkungsdifferenz:

```text
Q_O,archived − Q_O,pure
  = −10^(−11) Σ_(i,j)∈D_dev w_j (y_j−y_i)²
    +100 w21 (y21−y22)² − (89/8) w7 (y7−y22)².
```

Die neuen Erweiterungsbeiträge stimmen für beide Varianten überein. Das identifiziert weder ihre alten freien Gleichungen noch ihre stationären Lösungen. Der frühere Befund `FAIL_GEOMETRIC_KERNEL_IDENTIFICATION` bleibt erhalten.

## 4. Freie Variablen, gehaltene Werte und neue Elimination

Der verbleibende freie Vektor ist fest angeordnet:

```text
z = (y4,y5,y6,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,
     w4,w5,w6,w11,w12,w13,w14,w16,w18,w19,w21).
```

Das sind 15 alte Uhren und elf alte Gewichte. Die Nullgewichte an 15,17,20,22 bleiben feste Stratumdaten; ihre Uhren bleiben frei. Alte gehaltene Uhren liegen an 0,1,2,3,7,8,9,10. Alle 161 alten strikten Ordnungsrelationen bleiben Bestandteil der zulässigen Domäne.

N25 besitzt ein freies neues Uhr-Gewicht-Paar, N26 zwei. Die beiden inneren N26-Ereignisse sind unvergleichbar. Sie werden vor der Variation nicht zu einer einzigen Variablen zusammengezogen. Ihre Gleichheit folgt erst aus der eindeutigen bedingten Lösung.

Für die aus der Originalordnung bestimmten neuen Koeffizienten c_i und terminalen Koeffizienten d_i gilt mit ν=1 beziehungsweise ν=2:

```text
B = Σ_i c_i y_i,       C = Σ_i c_i y_i²,       Σ_i c_i = 18,
D = B² − 18(C+19),     g = √D,
r = (B+g)/18,         u = W(τ−r)/g,
R_N(τ) = Σ_i d_i(τ−y_i)².
```

Zulässig sind ausschließlich die bereits bewiesenen Bedingungen `a>0`, `W>0`, die alte strikte Ordnung, `D>0` und `L<r<τ`, mit `L=max(y4,y5,y6,y21)`. Alle aktuellen Archivboxen erfüllen diese Bedingungen uniform. Die ursprüngliche vollständige innere Lösung ist `(r,u)` beziehungsweise zweimal `(r,u)`.

Die reduzierte vollständige Wirkung lautet:

```text
Q_eff,N,v = Q_O,v + W [19 + R_N(τ) + ν(τ−r)²].
```

Die Parameter τ und y7 sind getrennte gehaltene Plätze. Ihr gleicher Archivwert 2 begründet keine gemeinsame freie Variation.

## 5. Sämtliche 26 reduzierten Gleichungen

Wir verwenden `F=∇_z Q_eff`. Für jede freie alte Uhr i gilt:

```text
F_yi = 2 [ w_i Σ_(h≺i) κ_hi(y_i−y_h)
           − Σ_(i≺j) κ_ij w_j(y_j−y_i)
           + νu c_i(y_i−r) + Wd_i(y_i−τ) ].
```

Für jedes freie alte Gewicht j gilt unverändert:

```text
F_wj = 19 + Σ_(i≺j) κ_ij(y_j−y_i)².
```

Die Summen in den alten Beiträgen laufen über O={0,...,22}. Die neue reduzierte Wirkung hängt von keinem alten Gewicht ab. Deshalb kann die Elimination keine alte freie Gewichtsgleichung verändern oder reparieren.

Das [Theorieregister](audit_theorie/Theorieregister.json) enthält alle 104 Einzelgleichungen der vier Familien ausgeschrieben. Die [Herleitung](audit_theorie/HERLEITUNG.md) und der ausführbare Prüfer vergleichen sie mit den vollständigen ursprünglichen Wirkungen; es handelt sich nicht nur um eine nachträglich angesetzte reduzierte Formel.

## 6. Vollständige Jacobi-Matrix und tatsächliches Schur-Komplement

Die vollständige reduzierte Matrix hat die Blöcke `J_yy=M+H`, `J_yw=N`, `J_wy=Nᵀ`, `J_ww=0`. M und N stammen aus der vollständigen alten Wirkung. Die Eliminationskorrektur H betrifft ausschließlich den Uhr-Uhr-Block.

Mit `q_i=c_i(r−y_i)` lautet sie:

```text
H_ij = 2(Wd_i+νu c_i) δ_ij
       − (2νu/g)(c_i q_j+c_j q_i)
       + [2ν(W+18u)/g²] q_i q_j.
```

Die letzten beiden Terme sind wesentlich. Die bloße Übernahme des alten Hauptblocks oder das Konstantsetzen der eliminierten Größen r,u liefert nicht die vollständige Jacobi-Matrix. Unabhängig ergibt sich dieselbe Korrektur als `2νW[r_i r_j−(τ−r)r_ij]+2Wd_i δ_ij`.

Für jedes tatsächliche neue Paar besitzt der innere Hesse-Block der skalierten Wirkung die Einträge:

```text
C_pair = 2 [[18u+W, g], [g, 0]],        det(C_pair)=−4D.
```

Bei N26 wird der vollständige Vier-Variablen-Block `diag(C_pair,C_pair)` verwendet; seine Determinante ist `16D²`. Auf der zulässigen Domäne sind beide Blöcke invertierbar. Die vollständige Reduktion erfüllt eintragsweise:

```text
J_reduced = H_old,old − H_old,new · H_new,new^(−1) · H_new,old.
```

Die ursprünglichen Zertifizierer ordnen die Residuen anders an: erst die Dichtezeilen, dann den negativen halben Uhrgradienten. In der hier verwendeten Normierung gilt `R_original=(F_w,−F_y/2)`. Zeilenumordnung, Vorzeichen, Skalierung und die volle Variablenpermutation sind im Theorieaudit ausdrücklich geprüft.

Für native Koordinaten und `L_s=diag(s I15,I11)` gilt:

```text
∇S_eff = −L_s^(−T) F/38,
Hess(S_eff) = −L_s^(−T) J L_s^(−1)/38.
```

Die skalierten Restwerte sind somit keine gemessenen Kräfte. Ihre Nullstellen und die überprüften Rangbedingungen entsprechen exakt denen des nativen Problems.

## 7. Strikter Ausschluss aller 32 reinen BD-Archivboxen

Das gemeinsame Gegenzeugnis ist die freie Gewichtszeile w21. Nur ein eingehender Koeffizient dieser Zeile unterscheidet die beiden alten Kerne: κ22,21=1 beziehungsweise 101. Daher gilt exakt:

```text
F_w21,pure − F_w21,archived = −100 (y21−y22)².
```

Da 22≺21, ist der Unterschied auf der strikten Ordnungsdomäne negativ. Eine stationäre alte Uhrbelegung des archivierten Modells kann daher nicht zugleich dieselbe Gewichtszeile des reinen Modells erfüllen. Daraus folgt kein genereller Ausschluss anderer reiner BD-Lösungen mit anderen alten Uhren.

Die direkte rationale Intervallauswertung über allen 32 ganzen alten Archivboxen ergibt die folgende zusätzliche, quantitative Ausschlussbilanz. Die Dezimalzahlen sind exakte nach außen gewählte rationale Schranken auf dem Gitter 10^(−8):

| Boxfamilie | Äußere Einschließung von F_w21,pure |
| --- | --- |
| N25 heavy | [−0.83574281, −0.83370837] |
| N25 light | [−0.73319998, −0.66489095] |
| N26 heavy | [−0.83783563, −0.83577462] |
| N26 light | [−0.78208689, −0.73402975] |

Über alle Fälle gilt:

```text
−0.83783563 ≤ F_w21,pure ≤ −0.66489095 < 0.
```

Der Abstand von null ist mindestens `13297819/20000000 = 0.66489095`. Dieses Zeugnis ist unabhängig von der neuen Elimination und wurde zusätzlich unmittelbar aus den alten Originalkoeffizienten nachgerechnet. Auch die Uhrzeilen y21,y22 schließen in allen reinen BD-Fällen null aus. Neun Fälle zeigen weitere nullfreie Komponenten; alle Einzelintervalle bleiben im [Intervallregister](audit_intervalle/Intervallregister.json) erhalten.

Die Ausschlüsse gelten einschließlich der gehaltenen Parameterintervalle über den gesamten benannten Archivboxen. Sie berechtigen weder zur Auswahl des anderen Kerns als physikalisch richtig noch zu einem Nichtexistenzsatz außerhalb dieser Boxen.

## 8. Herkunft und tatsächliche Reproduktion der 32 Vollzertifikate

Die 32 positiven Resultate für `archived_pairs` folgen aus vollständigen Kontraktionszertifikaten. Die ursprünglichen gespeicherten Zentren werden unverändert verwendet; es wird kein neuer Nullstellenvorschlag erzeugt. Die eindeutige Zuordnung lautet:

| Ursprüngliche Quellgruppe | Fälle | Im aktuellen Snapshot enthaltene Box |
| --- | ---: | --- |
| Native Fälle m=20,21 | 8 | Ursprüngliche vollständige Kontraktionsbox |
| Neue Präparationen m=22,23 | 8 | Ursprüngliche vollständige Kontraktionsbox |
| Folgepräparationen m=24,25, ohne N26 heavy 25 | 7 | Ursprüngliche vollständige Kontraktionsbox |
| Grenzregister m=26,27 plus N26 heavy 25 | 9 | Fünf bereits archivierte sichere Bildschnitte der ursprünglichen Box |

`N26_heavy_25` wird durch einen späteren engeren Grenzregistereintrag überschrieben. Zentrum und ursprüngliches Zertifikat bleiben dabei gleich. Das Herkunftsaudit reproduziert diese Überschreibung, alle fünf historischen Schritte der neun betroffenen Fälle und sämtliche 32 kanonischen Zustandsprüfsummen. Kein Fall wird doppelt gezählt.

Die ursprünglichen vollen Variablenzahlen sind 28 für N25 und 30 für N26. Die anfänglichen Radien betragen 10^(−7) für freie Uhren und 10^(−10) für freie Gewichte. Alle nicht zum Nullstratum gehörenden Gewichte sind auf den ursprünglichen Vollboxen strikt positiv; sämtliche Ordnungsabstände sind dort strikt positiv.

## 9. Warum die Zertifikate uniform über gehaltene Intervalle gelten

Sei X die ursprüngliche vollständige freie Box mit Zentrum z0 und positiven Radien ρ, P das kartesische Produkt der gehaltenen Parameterintervalle. Der ursprüngliche Prüfer verwendet die ganzen Intervalle sowohl in `R(z0,P)` als auch in `J_R(X,P)`. Die Mittelpunktwahl dient lediglich zur Erzeugung eines rationalen Vorkonditionierers A; sie ersetzt keine gehaltene Randpräparation.

Für die feste Abbildung `G_p(z)=z−A R(z,p)` werden zeilenweise exakt eingeschlossen:

```text
q_i = Σ_j sup |(I−A J_R(X,P))_ij| · ρ_j/ρ_i,
b_i = q_i + sup |(A R(z0,P))_i|/ρ_i.
```

Die Bedingungen `max_i q_i<1` und `max_i b_i<1` machen G_p für jedes p∈P zu einer Kontraktion und einer strikten Selbstabbildung der ursprünglichen Box. Die erste Bedingung ist die radiusgewichtete Unendlichkeitsnorm `||Dρ^(−1)(I−A J_R)Dρ||∞<1`, nicht die ungewichtete Norm.

Sie erzwingt außerdem die Invertierbarkeit von A und J_R: Ein nichttrivialer Nullvektor würde der Normschranke widersprechen. Die Fixpunkte von G_p sind deshalb genau die Nullstellen von R. Für jedes feste Parameter-Tupel ergibt sich genau eine vollständige freie stationäre Lösung in X.

Über alle 32 Fälle wurden folgende rationale obere Schranken reproduziert:

```text
q_max ≤ 0.007420014988593859 < 1,
b_max ≤ 0.045820289989903262 < 1.
```

Die ursprünglichen auf 14 Dezimalstellen ausgegebenen Schranken stimmen ebenfalls exakt mit dem Replay überein. Bei den neun engeren Fällen behalten die fünf bereits archivierten Bildschnitte jede ursprüngliche Nullstelle induktiv bei. Die nach außen gerundeten historischen Radien sind vollständig nachgerechnet.

Damit gilt für `archived_pairs`: Für jedes p in seiner unveränderten gehaltenen Parameterbox existiert eine vollständige Lösung aller ursprünglich freien Gleichungen in der jeweils aktuellen Archivbox. Die sechs abweichenden alten Koeffizienten verhindern die Übertragung dieser Zertifikate auf `pure_BD`.

## 10. Reduzierte Existenz, Eindeutigkeitsbereiche und Regularität

Die vollständige Lösung projiziert sich auf eine reduzierte Lösung in der aktuellen alten Archivbox. Umgekehrt hebt die eindeutige bedingte neue Lösung jede zulässige reduzierte Nullstelle eindeutig zum vollständigen System. Der unmittelbare Eindeutigkeitsbereich ist jedoch an die ursprüngliche Vollbox gebunden:

```text
U_red(p) = { z_old in X_old :
             der Zweig ist zulässig und u_star(z_old,p) liegt in X_new }.
```

Hier bezeichnet u_star den ganzen eliminierten neuen Uhr-Gewicht-Block. Die vollständige Eindeutigkeit in X gilt unmittelbar für dieses kompatible Urbild. Eine Koordinatenüberlappung allein beweist nicht, dass jede alte Belegung in die ursprüngliche neue Box gehoben wird.

Das Integrationsaudit vergleicht deshalb die bereits berechneten äußeren Einschließungen von r,u mit den ursprünglichen neuen Boxen. Zusätzlich rekonstruiert es diese Boxen aus Zentren und Radien und prüft die Einbettung der aktuellen alten Boxen sowie die Identität ihrer gehaltenen Parameter.

**Genau neun Fälle bestehen diese zusätzliche uniforme Bildinklusion:** N25 heavy/light mit m=26,27; N26 heavy/light mit m=26,27; zusätzlich N26 heavy mit m=25. Damit gibt es für jedes gehaltene Parameter-Tupel genau eine reduzierte Lösung auf der gesamten jeweiligen aktuellen alten Projektionsbox.

Die übrigen 23 äußeren Einschließungen liefern diesen stärkeren Nachweis nicht. Das beweist weder zusätzliche Lösungen noch Nichteindeutigkeit. Für sie bleiben uniforme reduzierte Existenz und Eindeutigkeit auf dem kompatiblen Urbild erhalten.

Aus der gewichteten Vollzertifikatsschranke folgt die Nichtsingularität des vollständigen Jacobians. Zusammen mit den invertierbaren Koordinaten- und Zeilentransformationen und dem tatsächlich invertierbaren inneren Block folgt über das Schur-Komplement die Nichtsingularität des reduzierten Jacobians auf kompatiblen zulässigen Hebungen. Das umfasst alle 32 zertifizierten reduzierten Lösungen. Bei den neun Fällen mit vollständiger Bildinklusion gilt die Regularität sogar auf der ganzen aktuellen alten Projektionsbox mit ihren gehaltenen Parametern.

Globale Eindeutigkeit wird dabei aus der Vollbox-Eindeutigkeit und der Hebung gefolgert. Punktweise Jacobi-Invertierbarkeit allein wäre dafür nicht ausreichend.

## 11. Welche gehaltenen Randwerte sind tatsächlich festgelegt?

Pro Fall gibt es 22 gehaltene Koordinaten: acht alte Uhren, zwölf alte Gewichte und zwei neue Terminalkoordinaten. Das [Randparameterregister](audit_herkunft/Randparameterregister.json) enthält jeden rationalen Endpunkt und seine historische Herkunft.

| Familie | Exakte alte Uhrwerte im aktuellen Archivvertrag | Nicht einelementige gehaltene Uhrintervalle | Nicht einelementige gehaltene Gewichtsintervalle |
| --- | --- | --- | --- |
| heavy | y2=−3, y7=2 | y0,y1,y3,y8,y9,y10 | w7,w8,w9 |
| light | y0=−5, y1=−4, y2=−3073/1024, y7=2 | y3,y8,y9,y10 | w7,w8,w9 |

Die übrigen gehaltenen Gewichte sind exakte Singletons. Dazu gehören w0,...,w3=1/8, das jeweilige w10 und die festen Nullgewichte an 15,17,20,22. Die Terminalwerte sind exakt 2 und 2^(−m). Heavy besitzt neun, light sieben nicht einelementige gehaltene Parameterintervalle.

Die heavy-Uhren y0,y1 sind Einschließungen früher gelöster QB-Koordinaten. Für sie ist kein exakter Punkt durch das Archiv festgelegt; insbesondere dürfen sie nicht durch die nahegelegenen Werte −5,−4 ersetzt werden. Andere gehaltene Intervalle umschließen historisch ausdrücklich gewählte rationale Werte. Diese frühere dokumentierte Punktwahl wurde zur Herkunftsbestimmung rekonstruiert. In den aktuellen Zertifikaten bleiben trotzdem die vollständigen Intervalle erhalten.

Die Herkunftskategorie, die mathematische Rolle als Parameterbox und eine physikalische Präparation sind drei verschiedene Aussagen. Der uniforme Beweis funktioniert ohne eine neue physikalische Punktwahl. Eine solche physikalische Begründung wird durch ihn nicht nachgeliefert.

## 12. Gemeinsamer Randkragen und kausale Anfangsdaten

Innerhalb jeder Familie ist der gehaltene alte Randkragen über alle 16 Fälle exakt identisch: beide Geometrien und sämtliche acht Terminalgewichte. Deshalb gelten die Existenzsätze gleichzeitig: Für jedes feste gemeinsame Parameter-Tupel gibt es alle 16 jeweiligen stationären Lösungen. Ihre freien alten Uhren und Gewichte dürfen sich unterscheiden.

Das widerspricht nicht dem vorherigen Zwei-Komponenten-Zertifikat. Dieses schließt eine identische vollständige alte Belegung für N25 und N26 unter demselben alten Kernel und derselben Skala aus. Es schließt unterschiedliche alte Lösungen bei gleichen gehaltenen Randwerten nicht aus.

Der frühe gehaltene Teil `{0,1,2,3}` ist ein Anfangsideal. Der vollständige gehaltene Uhrkragen `{0,1,2,3,7,8,9,10}` ist keines: Bereits das freie Ereignis 4 ist Vorgänger jedes gehaltenen späten Ereignisses 7,8,9,10. Der bewiesene gemeinsame Vertrag enthält folglich frühe und späte Randdaten.

Der neue Befund ist damit ein stationärer Randwertsatz für den angegebenen endlichen Wirkungsvertrag. Er beweist weder eine ausschließlich aus früheren Daten bestimmte retardierte Entwicklung noch eine gemeinsame vollständige physikalische Anfangspräparation. Auch die begriffliche Vollständigkeit der frühen Anfangsdaten darf nicht ohne weitere Herleitung angenommen werden.

## 13. Reproduktion, unabhängige Prüfungen und Dateien

Das vollständige Paket enthält alle benötigten Quellkopien, drei wissenschaftliche Prüfer, eine gesonderte Integrationsprüfung, die Register, Herleitungen und diesen eigenständigen HTML-Bericht. Bei installiertem gepinntem SymPy ist für die Reproduktion keine Netzwerkverbindung erforderlich.

```sh
python3 -m pip install -r requirements.txt
python3 -B alles_pruefen.py
```

Der gewöhnliche Aufruf ist lesend, verlangt aktive Assertions und prüft die vollständige Dateimitgliedschaft sowie alle SHA-256-Einträge vor und nach dem Lauf. Nur ausdrücklich benannte Erzeugungsoptionen schreiben Register. Das ursprüngliche Eingabeformat und die Python-Abhängigkeiten sind festgehalten.

| Prüfung | Umfang |
| --- | ---: |
| Vollständige reduzierte Einzelgleichungen | 104 |
| Symbolische Jacobi-, Kettenregel- und Schur-Einträge je Vergleich | 2.704 |
| Ursprüngliche Dichte- und negative Halbflusszeilen | 116 |
| Vollständige ursprüngliche Hesse-Blockeinträge | 3.056 |
| Rationale Gradientenintervalle | 1.664 |
| Rationale vollständige Jacobi-Intervalle | 43.264 |
| Reproduzierte ursprüngliche Vollzertifikate | 32 |
| Reproduzierte historische Bildschnitte | 45 |
| Zusätzliche neue Komponenten-Einschließungsvergleiche | 96 |
| Alte freie Koordinaten gegen ursprüngliche Boxen | 832 |
| Gehaltene Parameteridentitäten | 640 |

Die Intervallrechnung verwendet exakte Brüche während der Operationen, nach außen eingeschlossene Quadratwurzeln mit 100 Binärstellen und abschließende äußere Ausgabegrenzen mit 96 Binärstellen. Die kurzen Berichtszahlen werden nochmals nach außen auf ein Dezimalgitter gelegt. Es werden keine Gleitkommawerte als Einschließungsbeweis verwendet.

Die separate Theorie- und Intervallprüfung kontrollieren verschiedene Herleitungen der Eliminationskorrektur. Der Herkunftsprüfer verwendet die gepinnten ursprünglichen Residuen und rekonstruiert ihre endlichen Zertifikatsungleichungen. Die Übereinstimmung dieser Residuen mit dem vollständigen Wirkungsgradienten wird ausdrücklich vom Theorieprüfer kontrolliert. Der zusätzliche Bildinklusionsschluss ist unabhängig gegengelesen und nachgerechnet.

Die internen [Integrationsnotizen](Integrationsnotizen.md) dokumentieren die vorgenommenen Präzisierungen und Grenzen. Die [Validierung](Validierung.json) enthält die endgültige maschinenlesbare Gesamtbilanz. Die 28 Herkunftsquellen, sieben direkten Vorstudienquellen und eine ausschließlich zur Darstellung verwendete Rendererquelle sind gesondert gepinnt; Quellen können dabei in mehreren Rollen bytegleich auftreten.

## 14. Wissenschaftlicher Stand und begrenzter Anschluss

Der vereinbarte Lauf endet mit dieser vollständigen Gleichungs-, Parameter- und Zertifikatsbilanz. Die reine BD-Fassung wurde nicht durch den erfolgreichen modifizierten Kern ersetzt. Die gegebenen Archivboxen wurden nicht verändert, um ein gewünschtes Ergebnis zu erzielen. Die physikalische Bedeutung der sechs alten Änderungen muss gesondert begründet werden.

Der nächste [Anschlussvertrag](Anschlussvertrag.md) betrifft die mathematischen Randkovektoren der vollständig stationären Lösungen und die Frage, ob N25 und N26 bei gleichem gehaltenem Randkragen auch dieselben frühen konjugierten Randdaten besitzen. Die vier festen Nullgewichte bleiben dabei Stratumdaten. Der Folgeauftrag ist **NEXT_CONTRACT_NOT_RUN** und enthält ein endliches Rechenbudget; er wählt keine neue physikalische Präparation.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls und Materietransfer NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation NOT_PROVED.**
