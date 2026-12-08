# Bedingte native Randrelation: vollständige analytische Lösung

## 1. Frage, Quellen und Reichweite

Diese Rechnung löst ausschließlich den in PR #462 veröffentlichten Anschlussvertrag: die stationäre Elimination der tatsächlich freien **neuen** Variablen des vorhandenen Zwei-/Dreigeburtsblocks. Die alten Uhren sind Argumente dieser bedingten Relation; sie werden dadurch in der vollständigen Geschichte nicht nachträglich zu Haltepunkten. Terminaluhr und Terminalgewicht behalten ihre schon festgelegte gehaltene Rolle. Es werden keine neuen Randzahlen ausgewählt.

Die Rechnung verwendet den unveränderten ursprünglichen Snapshot `Stationaritaetsdaten.json.gz`, SHA-256 `d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f`. Der eigenständige Prüfer liest die originalen Ordnungen und rekonstruiert die neuen Schichtkoeffizienten aus ihren offenen Intervallen. Er importiert keinen anderen neuen Prüfer und keine historische Modellimplementierung.

Die Erweiterungswirkung ist für `pure_BD` und `archived_pairs` dieselbe. Die alten vollständigen Wirkungen und ihre stationären Zustände werden nicht gleichgesetzt. Die sechs alten Sonderkoeffizienten, der negative Quellenidentitätsbefund und der frühere bedingte Ausschluss einer vollständig eingefrorenen alten stationären Geschichte bleiben erhalten. Die hier gewonnenen bedingten Lösungen sind kein Nachweis einer vollständigen stationären Verklebung und keine physische Präparation.

Der Prüfplan wurde nach ersten analytischen Strukturbefunden festgehalten. Diese Untersuchung ist kein Blindtest.

## 2. Tatsächliche gemeinsame Zwischenzeile und die zwei Terminalzeilen

Sei `K={3,4,5,6,15,16,17,19,20,21,22}` und `b_i=T_i` für `i∈K`. Jeder freie neue Zwischenort besitzt denselben Vektor `c_i`. Die verschiedenen alten Terminalvektoren heißen `r_i^(25)` und `r_i^(26)`:

| i | c_i | r_i^(25) | r_i^(26) |
| ---: | ---: | ---: | ---: |
| 3 | −8 | 0 | 0 |
| 4 | 1 | −9 | 16 |
| 5 | 1 | −9 | 16 |
| 6 | 1 | −9 | 16 |
| 15 | −8 | 0 | 0 |
| 16 | 16 | −8 | 0 |
| 17 | 16 | −8 | 0 |
| 19 | −9 | 16 | −8 |
| 20 | 16 | −8 | 0 |
| 21 | 1 | −9 | 16 |
| 22 | −9 | 16 | −8 |
| Summe | **18** | **−28** | **48** |

Definiere

```text
B(b) = Σ_(i∈K) c_i b_i,
C(b) = Σ_(i∈K) c_i b_i²,
Q(t;b) = Σ_(i∈K) c_i(t−b_i)² = 18t²−2Bt+C,
R_N(τ;b) = Σ_(i∈K) r_i^(N)(τ−b_i)².
```

Die vollen alten Vorgängermengen der Zwischenorte sind `P={0,1,2,3,4,5,6,15,16,17,19,20,21,22}`. Auch die Einträge mit Kernelwert null bleiben Ordnungsbedingungen. Die maximalen Elemente von P in der alten Ordnung sind genau `{4,5,6,21}`. Bei bereits streng ordnungserhaltenden alten Uhren sind daher sämtliche neuen alten-Vorgänger-Bedingungen gleichbedeutend mit `t>L`, wobei

```text
L = max(T4,T5,T6,T21).
```

N25 hat einen freien Zwischenort 23 und Terminal 24. N26 hat zwei unvergleichbare freie Zwischenorte 23 und 24 und Terminal 25. Alle Zwischenorte besitzen einen Link mit Koeffizient 1 zum jeweiligen Terminal. In N26 gibt es ausdrücklich weder `23≺24` noch `24≺23`.

## 3. Vollständige Blockwirkung

Schreibe `m=1` für N25 und `m=2` für N26. Die freien neuen Variablen heißen `(t_j,w_j)`, die gehaltenen Terminalparameter `(τ,W)`, wobei `a>0`, `W>0` und alle `w_j>0` gelten. Die vollständige Erweiterung lautet:

```text
ΔS_N = −W/2 − (aW/4) R_N(τ;b)
       − (1/2) Σ_(j=1)^m w_j [1+(a/2)Q(t_j;b)]
       − (aW/4) Σ_(j=1)^m (τ−t_j)².
```

Damit sind sämtliche neuen-neuen Paarterme enthalten. Für festgehaltene `(τ,W)` separieren sich die zwei inneren N26-Paare algebraisch. Dies ist eine Konsequenz der tatsächlichen vollständigen Wirkung und der Unvergleichbarkeit beider Zwischenorte. Es ist keine Ersetzung des Blocks durch einen anders gewählten Einzelgeburtstest. Die gemeinsamen Randargumente, der gehaltene Terminalort und seine gesamte alte Zeile bleiben Teil derselben Wirkung.

## 4. Originale kritische Gleichungen und vollständige Wurzelauswahl

Für jedes innere Paar sind die originalen Gleichungen

```text
F_w = −(1/2)[1+(a/2)Q(t;b)] = 0,
F_t = −(a/2)[w(18t−B)+W(t−τ)] = 0.
```

Die erste Gleichung ist unter `a>0` genau

```text
18t²−2Bt+C+2/a=0.
```

Setze `D=B²−18(C+2/a)`. Für `D>0` sind die beiden algebraischen Uhrenwurzeln `t_±=(B±√D)/18`, und es gilt `18t_±−B=±√D`. Erst jetzt wird die zweite Gleichung behandelt. Auf der verlangten offenen Domäne ist `τ−t>0`; mit `w,W>0` folgt aus

```text
w(18t−B)=W(τ−t)
```

zwingend `18t−B>0`. Die negative Wurzel ist ausgeschlossen. Für die positive Wurzel darf durch `√D>0` dividiert werden, und eindeutig folgt

```text
t = (B+√D)/18,
w = W(τ−t)/√D.
```

Rückeinsetzen in beide originalen Gleichungen ergibt exakt null. Kein Quadrierschritt wird zur Auswahl einer möglicherweise unzulässigen Wurzel benutzt.

## 5. Exakte notwendige und hinreichende Zulässigkeitsbedingungen

Seien `θ=(τ,W)` und die alten Uhren außerhalb K als `T_bar` festgehalten. Der bedingte Block hat genau dann eine zulässige kritische Lösung, wenn **alle** folgenden Bedingungen gelten:

1. `a>0` und `W>0`.
2. Sämtliche 161 strikten Relationen der alten N23-Ordnung erfüllen `T_i<T_j`.
3. `D>0`.
4. `L<(B+√D)/18<τ` mit `L=max(T4,T5,T6,T21)`.

Unter diesen Bedingungen sind die oben angegebenen inneren Gewichte automatisch strikt positiv. Alle alten Vorgänger liegen vor den Zwischenorten, alle Zwischenorte vor dem Terminal, und somit sind auch sämtliche direkten alten-Terminal-Relationen erfüllt. Die übrigen alten Uhren bleiben durch die 161 alten Relationen als kinematische Argumente beteiligt, obwohl die Erweiterungswirkung dort keine Ableitung hat.

Für N25 ist die einzige Lösung `(T23,w23)=(t,w)`. Für N26 ist die einzige Lösung

```text
T23=T24=t,   w23=w24=w.
```

Diese Uhrgleichheit ist zulässig: Die zwei Ereignisse sind unvergleichbar. Eine zusätzliche Bedingung `T23<T24` würde die vorgegebene Ordnung ändern und die richtige Lösung künstlich ausschließen. Die Labelvertauschung der beiden Zwischenorte erzeugt keinen zweiten verschiedenen Lösungspunkt.

Die Bedingungen enthalten keine Aussage, dass die zulässige Menge der alten Randargumente zusammenhängend sei. Die Lösung ist auf dieser möglicherweise unzusammenhängenden offenen Menge punktweise global eindeutig.

Eine äquivalente Darstellung ohne Radikalvergleiche ist möglich, ohne Vorzeichen zu verlieren. Setze `X=18L−B`, `Y=18τ−B`. Bei `D>0` gilt die untere Schranke automatisch für `X≤0`, andernfalls genau dann, wenn `D>X²`. Die obere Schranke gilt genau dann, wenn `Y>0` und `D<Y²`. Diese Alternativen ersetzen allein die beiden Schranken; die alten strikten Relationen und `a,W>0` bleiben notwendig.

## 6. Leere Bereiche, Nullnenner und ausgeschlossene Ränder

| Fall | Behandlung in den originalen Gleichungen |
| --- | --- |
| `D<0` | Die Gewichtsvariation hat keine reelle Uhrenwurzel; keine kritische Lösung. |
| `D=0` | Dann `t=B/18` und `18t−B=0`. Die Uhrvariation ist `aW(τ−t)/2>0` auf der strikten Domäne. Keine Lösung; es wird nicht durch null dividiert. |
| `D>0`, untere Wurzel | Ihr Faktor `18t−B` ist negativ, während `W(τ−t)>0`; ein positives w kann die Uhrgleichung nicht erfüllen. |
| Obere Wurzel `t≤L` | Mindestens eine vorgegebene strikte Vorgängerrelation ist verletzt oder kollabiert. |
| Obere Wurzel `t≥τ` | Die strikte Terminalrelation ist verletzt oder kollabiert; bei Gleichheit würde die nichtsinguläre Formel w=0 liefern. |
| `w=0` bei `W>0`, `τ>t` | Die originale Uhrvariation bleibt `aW(τ−t)/2>0`; dies ist kein zulässiger positiver Zweig. |
| `W=0` oder `a≤0` | Außerhalb des festgelegten Vertrags. Für `a=0` ist bereits die originale Gewichtsvariation −1/2; keine Fortsetzung durch die Formel mit 1/a. |
| Alte Ordnungsgrenze | Ebenfalls außerhalb der geforderten offenen Domäne; keine Grenzgleichheit wird als zulässige Uhrordnung ausgegeben. |

Der formale gemeinsame Rand `D=0` und `τ=t` kann in einem anderen, nichtstrikten Problem andere algebraische Eigenschaften besitzen. Er liegt nicht in dieser Relation. Aus seiner Existenz wird hier weder ein neuer Zweig noch ein physischer Nullgewichtssektor abgeleitet.

Damit sind alle innerhalb des vorgegebenen Parameterproblems möglichen verschwindenden Nenner und Wurzelzusammenstöße behandelt. **Es gibt keine zulässigen Mehrzweige und keine zulässige innere Hesse-Singularität.** Das ist ein Resultat der Rechnung, keine vorausgesetzte Auswahl eines regulären Bereichs.

## 7. Innere Hesse-Matrix und voller kritischer Rang

In der Reihenfolge `(t,w)` ist

```text
H_pair = [ −(a/2)(18w+W),  −(a/2)(18t−B) ]
         [ −(a/2)(18t−B),                 0 ].
```

Auf jeder zulässigen kritischen Lösung ist

```text
det(H_pair) = −a²D/4 < 0.
```

N25 besitzt somit eine positive und eine negative innere Hesse-Richtung. Für N26 ist die volle innere Hesse-Matrix in der Reihenfolge `(T23,w23,T24,w24)` exakt blockdiagonal aus zwei solchen Matrizen. Ihre Determinante ist `a⁴D²/16>0`, ihre Trägheit `(2 positiv, 2 negativ, 0 null)`.

Der volle Ableitungsoperator `d_(b,u)F` enthält `H_uu` als Minor seiner u-Spalten. Deshalb hat er auf der gesamten zulässigen kritischen Menge Rang 2 für N25 und Rang 4 für N26. Die Nichtsingularität von `H_uu` und die Regularität der kritischen Familie sind logisch verschiedene Kriterien; hier werden beide durch diesen expliziten nichtverschwindenden Minor nachgewiesen. Aus einer bloß singulären Hesse-Matrix außerhalb der offenen Domäne wird keine allgemeine Aussage über andere erzeugende Familien abgeleitet.

Der Satz über implizite Funktionen allein wäre nur lokal. Die globale Eindeutigkeit hier folgt zusätzlich aus der vollständigen algebraischen Wurzelklassifikation in den Abschnitten 4–6.

## 8. Vollständiger Randkovektor und exakte Lagrange-Graph-Eigenschaft

Vor der Elimination lautet jede alte Supportkomponente

```text
p_i = −∂_(b_i)ΔS_N
    = −(a/2)[Σ_(j=1)^m w_j c_i(t_j−b_i) + W r_i^(N)(τ−b_i)].
```

Auf der einzigen zulässigen kritischen Lösung ergibt sich vollständig

```text
p_i = −(a/2)[m w c_i(t−b_i) + W r_i^(N)(τ−b_i)],   i∈K.
```

Die Koeffiziententabelle in Abschnitt 2 spezifiziert damit alle elf Komponenten ohne ausgelassene Null- oder Terminalbeiträge. An alten Uhren außerhalb K und an sämtlichen alten Gewichten ist die Ableitung der Erweiterungswirkung exakt null. Die eigenen alten Nullgewichte von v15, v17, v20 und v22 werden nicht zu freien Gewichtsrichtungen.

Insbesondere `p15=4amw(t−T15)>0` und `p3=4amw(t−T3)>0`. Der erste Wert ist später an einer alten freien Uhr zu verkleben; v3 bleibt eine gehaltene Randreaktion. Beide Vorzeichen folgen aus der ausdrücklich gewählten Orientierung `p=−dS`. Die Held-Terminal-Reaktionen werden dadurch nicht zu zusätzlichen freien Gleichungen gemacht. Als Orientierungskontrolle gilt vor der Elimination exakt `Σ_(i∈K)p_i=∂_τΔS+Σ_j F_(t_j)`, auf der kritischen Menge also `Σp_i=∂_τΔS`.

Weil die freien Gewichtsbedingungen erfüllt sind, verschwindet der gesamte Term `Σ_j w_j[1+(a/2)Q(t_j)]` im kritischen Wirkungswert. Die reduzierte Funktion ist

```text
S_red(b;τ,W,T_bar) = −W/2 − (aW/4)[R_N(τ;b)+m(τ−t(b))²].
```

Sie ist auf der offenen zulässigen Menge glatt. Aus der definierten oberen Wurzel folgt

```text
∂_(b_i)t = c_i(t−b_i)/√D.
```

Die Kettenregel für `S_red` und die kritischen Gleichungen liefern exakt `p=−d_b S_red`; dies stimmt mit jeder direkten alten Wirkungsableitung überein. Der Prüfer bestätigt zusätzlich die Symmetrie der gemischten Randableitungen.

Für festes `(τ,W,T_bar,a)` ist die bedingte Relation daher ein **glatter eingebetteter exakter lagrangescher Graph** über ihrer zulässigen offenen Teilmenge des elfdimensionalen b-Raums. Der Beweis benötigt keine Übertragung einer früheren speziellen Reduktion: Die Parametrisierung `b↦(b,−d_bS_red)` ist wegen ihrer ersten Komponente eine Einbettung, hat Dimension 11 und zieht die kanonische symplektische Zweiform wegen `d²S_red=0` auf null zurück. Ihre kanonische Einsform zieht auf `−dS_red` zurück. Die Aussage gilt als mathematische Kotangentialkonstruktion; sie wählt keinen physischen CST-Phasenraum, kein Quantenmaß und keinen gemessenen Impuls.

## 9. Was für eine spätere Verklebung weiterhin fehlt

Für jede alte freie Uhr im Support ist weiterhin `∂_(T_i)S_old=p_i` zu erfüllen, jeweils mit der ausdrücklich gewählten alten Variante. Außerhalb des Supports bleiben die alten freien Uhrgleichungen unverändert; ebenso sämtliche alten freien Gewichtsbedingungen. Die Existenz und Eindeutigkeit der bedingten neuen Blocklösung beweist diese gemeinsamen alten Gleichungen nicht. Insbesondere wird der bereits ausgeschlossene eingefrorene alte stationäre Zustand nicht wieder eingeführt.

Die Rechnung stellt genau die verlangte bedingte Relation bereit: explizite vollständige Zulässigkeit, eine eindeutige Lösung, alle Randkomponenten, den kritischen Rang und alle ausgeschlossenen Ausnahmefälle. Eine physische Anfangspräparation, die Auswahl des alten Operatorvertrags und die physische Bedeutung der Randkovektoren bleiben gesondert zu begründen. **Physischer Materietransfer und Randimpuls NOT_DERIVED; globale stationäre Verklebung NOT_PROVED; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**

## 10. Während der Auswertung abgeleitetes Korollar: keine identische vollständige alte Belegung für beide Blöcke, auch bei verschiedenen zulässigen Terminaldaten

Dies ist eine unmittelbar aus der berechneten Relation und der vorhandenen Verklebungsbedingung folgende Aussage. Sie wurde während dieser Auswertung erkannt und wird nicht als blinde oder gesondert vorregistrierte Vorhersage bezeichnet. Es werden dafür keine Parameter gesucht, angepasst oder neu gewählt.

Zunächst ergibt sich ein einfacher Spezialfall. Nehmen wir an, beide Geometrien sollen dieselbe vollständige alte Belegung `(T_old,w_old)`, denselben alten Kernel und Skalenparameter a sowie dieselben gehaltenen Terminaldaten `(τ,W)` verwenden. Die oben bewiesene bedingte Eindeutigkeit erzwingt dann dasselbe t und w pro Zwischengeburt. Die Terminalkoeffizienten an v15 sind in beiden Geometrien null, der Zwischenkoeffizient ist jeweils −8. Deshalb gilt exakt:

```text
p15^(25) = 4aw(t−T15) > 0,
p15^(26) = 8aw(t−T15) = 2p15^(25),
p15^(26)−p15^(25) = 4aw(t−T15) > 0.
```

Die vollständige alte Ableitung `∂_(T15)S_old` ist bei denselben alten Werten und demselben alten Wirkungsvertrag identisch. Da v15 weiterhin frei ist, müsste eine gemeinsame vollständige alte Belegung gleichzeitig `∂_(T15)S_old=p15^(25)` und `∂_(T15)S_old=p15^(26)` erfüllen. Das ist wegen der strikten Differenz unmöglich. **Dafür wird keine isolierte Stationarität des alten Blocks vorausgesetzt.** Der neue Befund ist daher von der vorherigen Aussage über eine unverändert übernommene, bereits für sich stationäre Geschichte zu unterscheiden.

An v3 ergibt sich dieselbe Verdopplung der gehaltenen Randreaktion. Sie wird dokumentiert, aber nicht als zusätzliche freie Gleichung benutzt. Ein physisch gemessener Randimpuls wird mit keiner dieser algebraischen Komponenten behauptet.

### 10.1 Verstärkung auf die gesamte bereits vorgegebene symbolische Terminalfamilie

Für die beiden Blöcke dürfen jetzt beliebige jeweils zulässige positive gehaltene Terminaldaten `(τ25,W25)` und `(τ26,W26)` verwendet werden. Das ist eine universelle Aussage über die bereits vorgegebene mathematische Parameterfamilie. Es wird kein neues physisches Randdatum gewählt oder angepasst.

Bei denselben alten Uhren und demselben a bleibt die eindeutig zulässige Zwischenzeit t gleich, denn B, C und D hängen von den Terminaldaten nicht ab. Die einzelnen positiven Zwischengewichte heißen jetzt

```text
u25 = W25(τ25−t)/√D,
u26 = W26(τ26−t)/√D.
```

N26 hat weiterhin zwei gleiche Zwischengewichte u26. Schreibe `δp=p^(25)−p^(26)`. Aus den vollständigen Wirkungen folgt genau

```text
δp15 = 4a(u25−2u26)(t−T15),
δp16 = −8a(u25−2u26)(t−T16) + 4a W25(τ25−T16).
```

Beide Orte v15 und v16 besitzen laut ursprünglicher Maske freie alte Uhren. Eine identische vollständige alte Belegung mit demselben alten Wirkungsvertrag müsste deshalb an beiden Orten identische Randkovektoren haben. Aus `δp15=0` und `t>T15` wäre `u25=2u26` erzwungen. Dann bliebe jedoch

```text
δp16 = 4a W25(τ25−T16) > 0,
```

denn `a>0`, `W25>0` und `τ25>t>T16` gelten auf der originalen strikten Domäne. Die entscheidende Verschiedenheit der Terminalzeilen ist `r16^(25)=−8`, `r16^(26)=0`.

Die gleiche Unvereinbarkeit besitzt ein vollständig polynomiales Zertifikat ohne Division und ohne vorab erzwungene Gewichtsangleichung:

```text
(t−T15) δp16 + 2(t−T16) δp15
    = 4a W25 (t−T15)(τ25−T16) > 0.
```

Beide freien Differenzkomponenten können daher nicht gleichzeitig verschwinden. Der Prüfer kontrolliert diese Identität unmittelbar aus den beiden vollständigen Erweiterungswirkungen und bestätigt beide freien Rollen aus der ursprünglichen Maske. Keine neue numerische Suche und keine zusätzliche Modellannahme ist beteiligt.

Das stärkere Korollar schließt damit die gleichzeitige Verklebung **derselben vollständigen alten Belegung bei demselben alten Kernel und demselben a** an beide vorhandenen positiven Blöcke aus, **für alle jeweils zulässigen positiven gehaltenen Terminaldaten**. Unterschiedliche Terminaldaten beseitigen dieses Zwei-Komponenten-Hindernis nicht. Die ursprüngliche archivierte Terminalsubfamilie ist als Spezialfall enthalten; außerhalb dieser Subfamilie wird keine neue physische Präparation behauptet.

Nicht ausgeschlossen werden gemeinsame kleinere Anfangsdaten, unterschiedliche alte vollständige Lösungen, gesonderte alte Kernelverträge oder andere geometrische beziehungsweise Wirkungsverträge. Das Korollar entscheidet weder über eine kausale Anfangswerttheorie noch über physische Nichtlokalität, Quantenzustände oder P3.

## 11. Reproduktion des eigenständigen Theorieprüfers

Mit aktiven Assertions und SymPy 1.14.0:

```sh
python3 -B derive_boundary.py --check
```

Der Standardquellpfad ist relativ zum späteren Auditordner `../quellen/Stationaritaetsdaten.json.gz`; `--source PATH` kann ihn ausdrücklich ersetzen. SHA-256 bindet weiterhin die exakten Originalbytes. `--check` vergleicht das vollständig neu erzeugte Register bytegenau mit `Theoriepruefung.json` und schreibt keine Ergebnisse. `--output PATH` dient nur dem erstmaligen Aufbau des deterministischen Registers.

Geprüft werden 73 neue Relationskoeffizienten einschließlich der Nulleinträge, beide vollständigen Blockwirkungsidentitäten, alle 22 alten Supportkovektoren, die getrennten Wurzel- und Nullnennerfälle, beide Hesse-Matrizen und ihre Determinanten sowie die Orientierung und Symmetrie der reduzierten Randantwort. Die Verdopplungsidentitäten bei gemeinsamen Terminaldaten und das stärkere Zwei-Komponenten-Zertifikat für beliebige zulässige Terminaldaten werden direkt aus beiden vollständigen Erweiterungswirkungen geprüft. Die Ursprungsrelationen und die mathematischen Ableitungen werden ohne Nachbarimporte rekonstruiert.
