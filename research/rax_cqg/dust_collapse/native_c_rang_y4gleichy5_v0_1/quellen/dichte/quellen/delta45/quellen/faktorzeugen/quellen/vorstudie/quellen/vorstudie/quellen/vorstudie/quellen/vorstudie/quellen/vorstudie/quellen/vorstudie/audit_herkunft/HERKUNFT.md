# Gehaltene Randwerte und Herkunft der vollständigen Stationaritätszertifikate

Stand: 8. Dezember 2026, Europe/Zurich. Gepinnter Repository-Stand:
`5edbfaad828886c1a181a6f34ce89f82b4d56d83`.

## 1. Ergebnis und genauer Umfang

Alle **32 ursprünglichen vollständigen Stationaritätszertifikate** der N25-/N26-Archive wurden mit ihren gespeicherten rationalen Zentren, unveränderten Gleichungen und tatsächlichen gehaltenen Intervallen erneut geprüft. Für jede Belegung dieser gehaltenen Parameterbox existiert genau eine vollständige freie Lösung in der jeweiligen ursprünglichen Kontraktionsbox. Die ursprünglichen Positivitäts- und Ordnungsbedingungen gelten in diesen Boxen.

Dieser Nachweis betrifft den vollständigen Kernel **`archived_pairs`**. Er lässt sich wegen der sechs abweichenden alten Paarkoeffizienten nicht auf **`pure_BD`** übertragen. Das Register ordnet daher 32 tatsächlich anwendbare und 32 ausdrücklich nicht übertragbare Zertifikatsfälle zu. Ein Ausschluss der reinen Kernelvariante durch eine gesonderte Residuenrechnung ist eine andere Beweisart und wird nicht aus der fehlenden Übertragbarkeit gefolgert.

Mit der bereits bewiesenen eindeutigen inneren Elimination folgt für `archived_pairs` **reduzierte Existenz durch Projektion** in jeder alten Archivbox. Die Eindeutigkeit aus diesem Zertifikatsreplay gilt zunächst nur für reduzierte Lösungen, deren rekonstruierter neuer Block innerhalb der ursprünglichen vollständigen Kontraktionsbox liegt. Eine Eindeutigkeit auf der gesamten alten Projektion wird hier nicht aus bloßen Koordinatenüberlappungen abgeleitet. Für eine zusätzliche endliche Einschließungsprüfung sind die ursprünglichen neuen Uhr- und Gewichtsboxen ausdrücklich im Register verfügbar.

Es wurde keine neue Nullstelle vorgeschlagen, kein neuer physikalischer Randwert gewählt und keine neue Intervallunterteilung durchgeführt. Die fünf vorhandenen Einschließungsschritte der neun enger archivierten Fälle wurden als frühere Beweise rekonstruiert.

## 2. Die tatsächlich gehaltenen Koordinaten

Die alten freien Uhren sind

```text
4,5,6,11,12,13,14,15,16,17,18,19,20,21,22
```

und die alten freien positiven Gewichte sind

```text
4,5,6,11,12,13,14,16,18,19,21.
```

Damit bleiben acht alte Uhren an `0,1,2,3,7,8,9,10` und zwölf alte Gewichte an `0,1,2,3,7,8,9,10,15,17,20,22` gehalten. Die vier Gewichte an `15,17,20,22` sind exakt null und bleiben Stratumdaten; ihre Uhren gehören weiterhin zu den freien Variablen. Pro Archivfall kommen die beiden exakt gehaltenen Terminalkoordinaten hinzu, insgesamt **22 gehaltene Koordinaten**.

| Vorbereitung | Exakte alte Uhr-Singletons im aktuellen Archiv | Gehaltene alte Uhrintervalle mit positiver Breite | Gehaltene Gewichtsintervalle mit positiver Breite |
| --- | --- | --- | --- |
| heavy | `y2=-3`, `y7=2` | `y0,y1,y3,y8,y9,y10` | `w7,w8,w9` |
| light | `y0=-5`, `y1=-4`, `y2=-3073/1024`, `y7=2` | `y3,y8,y9,y10` | `w7,w8,w9` |

In beiden Vorbereitungen gelten `w0=w1=w2=w3=1/8`; `w10` ist ein genau gespeicherter rationaler Singleton und die vier Stratumgewichte sind null. Die light-Gewichte außerhalb des frühen Bereichs `0,1,2,3` stammen aus der dokumentierten Skalierung um `1/16`.

Die Terminaldaten bleiben in allen Fällen

```text
y_terminal = y7 = 2,
w_terminal = 2^(-m), m=20,...,27.
```

N25 verwendet Terminal 24, N26 Terminal 25. Die Gleichheit zweier gehaltener Uhrwerte identifiziert keine freien Variationen. Alle Angaben beziehen sich auf die ursprünglichen dimensionslosen Rohuhren `y`; die native Brücke bleibt `T=s y`, `s²=2/(19a)`, `a>0`. Es wird kein numerischer Wert für `a` festgelegt.

Sämtliche exakten Endpunkte stehen in `Randparameterregister.json`. Die alten gehaltenen Werte sind innerhalb jeder heavy-/light-Familie über **alle 16 Fälle** — beide Ereigniszahlen und sämtliche acht Exponenten — exakt identisch. Heavy besitzt neun nichtentartete Parameterintervalle, light sieben. Die beiden alten Parameterboxen werden nicht miteinander gleichgesetzt.

## 3. Herkunft: frühere Punktwahl, spätere Einschließung, heutiger Beweisparameter

Drei verschiedene Bedeutungen müssen erhalten bleiben:

1. **Explizite Singletons.** Die oben angegebenen Uhranker, die vier Gewichte `1/8`, die Nullgewichte und die jeweiligen Terminalwerte sind im aktuellen Archiv exakte rationale Daten.
2. **Früher gelöste Koordinaten.** Die heavy-Uhren `y0,y1` wurden im früheren N22-`QB`-Problem als zusätzliche unbekannte Variablen zusammen mit Ladungs- und Dichtemassenzielen gelöst. Das heutige Archiv enthält ihre Einschließungen, keinen eindeutig ausgeschriebenen exakten Punktwert. Insbesondere dürfen sie nicht durch `-5` und `-4` ersetzt werden.
3. **Einschließungen früher fest gewählter rationaler Daten.** Die übrigen gehaltenen nichtentarteten Intervalle gehen auf eine dokumentierte ältere Konstruktion zurück: `n22/anfangsbasis.py::experiment` wählte bereits damals die rationalen Mittelpunkte einer vorangegangenen eingeschlossenen Referenz. `n22/stationaer.py::solve` hielt diese Daten bei der N22-Rechnung fest; `n22/pruefen.py::run` exportierte die Intervallwerte. Die expliziten älteren rationalen Punkte werden hier ausschließlich zur Herkunftsklärung aus `n22/fruehe_randwerte.json` rekonstruiert und auf Mitgliedschaft im exportierten Intervall geprüft.

Die dritte Feststellung ist **keine neue Wahl von Boxmittelpunkten**. Die heutige Rechnung ersetzt keines dieser Intervalle durch den historisch gewählten Punkt oder einen anderen Mittelpunkt. Ebenso wird die frühere numerische Punktwahl nicht zu einer physikalisch hergeleiteten Präparation aufgewertet.

Der entscheidende technische Befund steht im ursprünglichen N25-/N26-Prüfer: `native/pruefen.py::fields` übernimmt die gesamten `clock_box`- und `weight_box`-Intervalle der gehaltenen N22-Koordinaten. Erst die tatsächlich freien Uhren und Gewichte werden durch die freien Variablen ersetzt. Dadurch behandelt die ursprüngliche vollständige Kontraktionsprüfung die gesamten geerbten Intervalle als mathematische Parameterbox. Das trifft auch auf die beiden aus früheren Lösungen stammenden heavy-Uhrintervalle zu.

Die Herkunft einer Intervallbreite und ihr Einsatz als mathematischer Parameterbereich werden im Register getrennt benannt. Ein uniformer Satz über diese Box benötigt keine nachträgliche Auswahl eines konkreten physikalischen Parameters.

## 4. Was genau die wiederholte Kontraktionsprüfung beweist

Sei `z` der vollständige freie Variablenvektor einschließlich neuer innerer Uhren und Gewichte. Er hat Dimension 28 für N25 beziehungsweise 30 für N26. `p` bezeichnet die gehaltenen Koordinaten in ihrer festen Parameterbox `P`. Die ursprünglichen Residuen sind in der Reihenfolge der freien Dichtegleichungen, danach der freien Uhrgleichungen angeordnet; die Spalten der Jacobi-Matrix verwenden zuerst freie Uhren, dann freie Gewichte. Diese Reihenfolgen sind für jeden Fall im Register enthalten.

Aus dem gespeicherten rationalen Zentrum `z0` und den ursprünglichen Radien

```text
10^(-7) für jede freie Uhr,
10^(-10) für jedes freie Gewicht
```

ergibt sich die ursprüngliche vollständige Box `X`. Ein rationaler quadratischer Vorkonditionierer `R` wird genau wie in der Quelle vorgeschlagen. Die dabei benutzten Mittelpunkte der Intervall-Jacobi-Matrix bestimmen nur diesen Hilfsoperator. Sie ersetzen keine gehaltenen Randparameter. Sämtliche anschließenden Ungleichungen verwenden exakte Brüche und volle Intervalle.

Für jede Zeile werden geprüft:

\[
q_i=\sum_j\sup\left|\delta_{ij}-(R J(X,P))_{ij}\right|\frac{r_j}{r_i},
\qquad
\eta_i=q_i+\frac{\sup|(R F(z_0,P))_i|}{r_i}.
\]

Beide entscheidenden Auswertungen enthalten **die gesamte Parameterbox**: `F(z0,P)` und `J(X,P)`. In allen 32 Fällen gilt `max q_i<1` und `max η_i<1`. Über sämtliche Fälle sind nach außen gerundete exakte obere Schranken

\[
\max q_i\leq\frac{7420014988593859}{10^{18}}
=0.007420014988593859<1,
\]

\[
\max\eta_i\leq\frac{22910144994951631}{5\cdot10^{17}}
=0.045820289989903262<1.
\]

Für jedes feste `p∈P` bildet `z↦z−R F(z,p)` die vollständige Box strikt in sich ab und ist dort eine Kontraktion. Weil `||I−RJ||<1`, ist `RJ` invertierbar, damit auch das quadratische `R`; die Fixpunkte sind genau die Nullstellen von `F`. Somit existiert für **jedes** erlaubte Parameter-Tupel genau eine vollständige freie Nullstelle in `X`.

Die alten und neuen strikten Ordnungsabstände sind auf `X` positiv; alle nicht zum Nullstratum gehörenden Gewichte sind auf `X` strikt positiv und kleiner als eins. Es entsteht daher kein verdeckter unzulässiger Zweig.

Der neue Registereintrag enthält den vollständigen rationalen Vorkonditionierer, das ursprüngliche Zentrum, die Radien sowie nach außen gerundete zeilenweise Schranken. Zusätzlich stimmen die im alten Archiv auf 14 Dezimalstellen ausgegebenen maximalen Kontraktions- und Bildschranken exakt mit der Nachrechnung überein. Die Dezimal-Prozedur zur Wahl von `R` ist kein Beweisschritt; ausschließlich die anschließend geprüften rationalen Ungleichungen tragen den Satz.

## 5. Vollständige Zuordnung der 32 Archivfälle

| Direkte Quelle | Fälle | Zustand im aktuellen Snapshot |
| --- | ---: | --- |
| `native/Ergebnisse.json` mit den beiden gespeicherten Startpunktdateien; `m=20,21` | 8 | Ursprüngliche vollständige Kontraktionsbox `X` |
| `transfer/Neue_Praeparationen.json.gz`; `m=22,23` | 8 | Ursprüngliche vollständige Kontraktionsbox `X` |
| `transfer/Folgepraeparationen.json.gz`; `m=24,25`, ohne `N26_heavy_25` | 7 | Ursprüngliche vollständige Kontraktionsbox `X` |
| `grenze/Grenzregister.json.gz`; `m=26,27` und Überschreibung `N26_heavy_25` | 9 | Fünf bereits archivierte, nach außen gerundete Bildschnitte innerhalb von `X` |

Die Überschreibung von **`N26_heavy_25`** ist wesentlich. Der später geladene Grenzregister-Eintrag hat dasselbe gespeicherte Zentrum und dasselbe ursprüngliche Zertifikat wie der frühere Folgeeintrag, aber eine engere Archivbox. Der Snapshot verwendet diese spätere engere Box. Die Ladesemantik steht in `export/pruefen_kausal.py::sources`.

Für die neun engeren Fälle werden exakt die fünf früheren Bildschnitte aus `grenze/einschliessen.py::tighten` rekonstruiert. Jeder bereits bekannte Fixpunkt bleibt in seinem Bild und im Schnitt mit der alten Box. Die Radien werden jeweils auf dem Gitter `10^(-28)` nach außen gerundet; die gespeicherten Radien sämtlicher fünf Schritte stimmen exakt. Die eindeutige ursprüngliche Nullstelle bleibt daher in der engeren Archivbox. Die Eindeutigkeit dort folgt aus der bereits bewiesenen Eindeutigkeit auf `X`.

Alle 32 rekonstruierten vollständigen Zustände stimmen über ihre kanonischen `source_state_sha256` mit dem Snapshot überein. Auch die einzelnen Uhr- und Gewichtsintervalle, Ordnungen und vollständigen archivierten Koeffizienten stimmen. Eine Übereinstimmung nur gerundeter Dezimalwerte genügte dieser Prüfung nicht.

## 6. Übertragung auf die reduzierte Aufgabe

Auf der bewiesenen inneren Domäne sei `u=U(x,p)` die eindeutige zulässige neue Lösung. Jeder zertifizierte vollständige Punkt `(x,u)` erfüllt dann die reduzierten alten Gleichungen und liegt mit `x` in der alten Projektion der Archivbox. Damit gilt für jeden der 32 `archived_pairs`-Fälle:

\[
\forall p\in P\quad\exists x\in\pi_{\rm alt}(A)
\quad F_{\rm red}(x,p)=0.
\]

Hier ist `A=X` für die 23 ursprünglichen Boxen und `A⊆X` die erhaltene engere Archivbox für die neun übrigen Fälle. Diese Aussage ist eine echte Existenzübertragung aus einem vollständigen Einschließungsnachweis; sie folgt nicht aus einem Residuenintervall, das null enthält.

Zwei reduzierte Lösungen können durch diesen vollständigen Beweis nur dann unmittelbar miteinander verglichen werden, wenn beide rekonstruierten Punkte `(x,U(x,p))` in `X` liegen. Auf dieser kompatiblen Teilmenge gibt es höchstens eine reduzierte Lösung. Dasselbe gilt für die noch kleinere Kompatibilitätsmenge in `A`. Die vorherige komponentenweise Überlappungsprüfung der inneren Werte garantiert nicht, dass `U` die gesamte alte Projektion in die ursprüngliche neue Box abbildet.

Das Register legt deshalb `original_inner_clock_boxes` und `original_inner_weight_boxes` für jeden Fall offen. Eine gesonderte, endliche vollständige Bild-Einschließung kann den Eindeutigkeitsbereich weiter bestimmen. Das vorliegende Herkunftsregister erhebt diesen zusätzlichen Anspruch nicht.

## 7. Gemeinsamer gehaltener Rand ist kein gemeinsamer vollständiger Altzustand

Innerhalb jeder heavy-/light-Familie ist die alte gehaltene Parameterbox für alle 16 Fälle identisch. Daher gilt punktweise: Für jedes gemeinsame Parameter-Tupel in dieser Box besitzen alle 16 `archived_pairs`-Probleme ihre jeweils zertifizierte vollständige stationäre Lösung. Die freien alten Uhren und Gewichte dürfen dabei verschieden sein. Diese endliche gemeinsame Existenz widerspricht dem bereits bewiesenen Ausschluss derselben **vollständigen** Altbelegung für N25 und N26 nicht.

Der gehaltene frühe Teil `{0,1,2,3}` ist ein Anfangsideal der alten Ordnung. Der gesamte gehaltene Kragen `{0,1,2,3,7,8,9,10}` ist **kein** Anfangsideal. Bereits die freie alte Uhr 4 liegt vor jeder der gehaltenen späten Uhren 7, 8, 9 und 10. Die vollständige Liste fehlender Vorgängerbeziehungen ist im Randparameterregister enthalten.

Die uniformen Zertifikate betreffen somit stationäre Aufgaben mit frühen und späten Randdaten. Sie begründen weder eine retardierte Anfangswerttheorie noch eine physikalisch gemeinsame Anfangspräparation. Die konkrete physikalische Bedeutung des alten Kernels und der festgehaltenen Werte bleibt ein eigener offener Vertrag.

## 8. Quellen und Reproduktion

`Quellen.json` pinnt **28 unveränderte Quelldateien** mit Repository-Pfad, Ausgangscommit, Bytezahl, SHA-256 und Git-Blob-SHA-1. Die Originaldateien liegen vollständig unter `source/`. Die folgenden Zeilenangaben beziehen sich auf diese bytegleichen Quelldateien; die Zuordnung zu den vollständigen Repository-Pfaden steht im Manifest. Die automatisch aus dem Syntaxbaum ermittelten Funktionsbelege sind zusätzlich unter `evidence_locators` maschinenlesbar:

| Quelldatei unter `source/` | Zeilen | Beleg |
| --- | --- | --- |
| `native/quellen/modell.py` | 10–14, 33–43 | Alter Kragen, freie Masken, Nullstratum, vier Gerätepaare und Koeffizienten |
| `native/pruefen.py` | 25–35 | Vollständige freie Variablen: alte Masken plus innere neue Ereignisse |
| `native/pruefen.py` | 44–67 | Archivkernel mit den beiden zusätzlichen Änderungen an `(22,21)` und `(22,7)` |
| `native/pruefen.py` | 70–78 | Ganze gehaltene Intervalle, freie Ersetzungen und exakte Terminalwerte |
| `native/pruefen.py` | 81–105 | Residuen, Jacobi-Matrix und Reihenfolgen |
| `native/pruefen.py` | 195–211, 269–270 | Ursprüngliche Radien, Kontraktion, Bildschranke und Ausgabe |
| `native/quellen/brueche.py` | 30–46 | Rationaler Vorkonditionierer als Hilfsvorschlag |
| `export/basislauf.py` | 22–55 | Export der ursprünglichen weiten Boxen |
| `export/pruefen_kausal.py` | 26–50 | Vorrang der späteren Grenzregister-Einträge |
| `transfer/generieren.py` | 9–79 | Erzeugung und Zertifizierung der Fälle `m=22,23` |
| `transfer/folgetest.py` | 14–50 | Frühere Folgefälle `m=24,25` |
| `grenze/einschliessen.py` | 38–69 | Fünf alte, nach außen gerundete Bildschnitte |
| `grenze/pruefen_grenze.py` | 51–209 | Grenzregister einschließlich späterer engerer Zustände |
| `n22/anfangsbasis.py` | 17–28 | Historische rationale Punktwahl aus früheren Einschließungen |
| `n22/stationaer.py` | 14–104 | Historisch feste Parameter und freie QB-Zusatzkoordinaten |
| `n22/pruefen.py` | 13–85 | Historische Einschließung und Export |

Insbesondere unterscheiden sich die alten Kernel um `−1/10^11` an den vier Paaren `(15,16)`, `(16,18)`, `(17,18)`, `(18,7)`, um `+100` an `(22,21)` und um `−89/8` an `(22,7)`; die angegebenen Änderungen beschreiben `archived_pairs − pure_BD`. Diese ursprünglichen Quellzeilen bestätigen unabhängig, weshalb unveränderte neue Blockdifferenzen die alten Zertifikate nicht auf den anderen Kernel übertragen.

Der gewöhnliche Aufruf ist lesend:

```sh
python3 -B herkunft_pruefen.py --check
```

`--source-root` und `--snapshot` erlauben alternative lokale Quellorte unter denselben zwingenden Prüfsummen. Nur das ausdrücklich gesetzte `--write` schreibt die drei abgeleiteten Register. Die alten Newton-Vorschlagsfunktionen und die alte Suche nach weiteren Präparationen werden nicht aufgerufen.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalische Randpräparation NOT_DERIVED.**
