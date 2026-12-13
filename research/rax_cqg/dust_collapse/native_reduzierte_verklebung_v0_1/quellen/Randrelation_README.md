# CST-DUST: Eindeutige native Randrelation der Mehrgeburtsblöcke

**Der veröffentlichte Anschlussauftrag ist ausgeführt.** Für die tatsächlichen N25- und N26-Erweiterungsblöcke ist die bedingte native Randrelation vollständig bestimmt: Entweder ihre exakten Zulässigkeitsbedingungen scheitern, oder es gibt genau eine positive, streng ordnungserhaltende innere Lösung. Im zulässigen offenen Bereich besitzt sie keine inneren Hesse-Singularitäten und keine konkurrierenden Zweige. Alle 32 ursprünglichen Archivfälle liegen mit ihren gesamten alten Uhrboxen in diesem Bereich.

**Ein zusätzliches algebraisches Zertifikat begrenzt die gemeinsame Fortsetzung:** N25 und N26 können nicht denselben vollständigen alten Zustand unter demselben alten Wirkungsvertrag übernehmen und zugleich alle alten freien Gleichungen erfüllen. Das gilt auch bei unterschiedlichen jeweils zulässigen positiven Terminaldaten. Zwei alte freie Uhrkomponenten genügen für den Widerspruch. Eine gemeinsame frühere Präparation auf einem kleineren Anfangsideal wird dadurch nicht ausgeschlossen.

Stand: **8. Dezember 2026, Europe/Zurich**. Ausgangspunkt ist PR #462, Commit `30413d3801a31a9be891152e0d0930e408fb8317`; die ursprünglichen Geometriequellen bleiben auf PR #461 zurückgeführt. Untersucht wird ein endlicher deklarierter Wirkungskandidat. Physischer Materietransfer und physischer Randimpuls bleiben **NOT_DERIVED**. **P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.**

| Gegenstand | Ergebnis | Genaue Reichweite |
| --- | --- | --- |
| Innere neue Lösung | Eindeutig oder leer | Notwendige und hinreichende offene Zulässigkeitsbedingungen |
| Kritische Relation | Regulär | Voller Rang 2 für N25 und 4 für N26 |
| Randrelation | Exakter Lagrange-Graph | Elf alte Uhrargumente, gehaltene Terminalparameter |
| Archivprüfung | 32 von 32 ganzen alten Uhrboxen | Uniforme bedingte Existenz und Eindeutigkeit des neuen Blocks |
| Gemeinsamer vollständiger Altzustand | Ausgeschlossen für beide Anschlüsse zugleich | Derselbe alte Kernel und dieselbe Skala; beliebige zulässige positive Terminaldaten |
| Globale stationäre Verklebung eines einzelnen Anschlusses | NOT_PROVED_BY_THIS_RUN | Die alten freien Gleichungen bleiben zusätzlich zu lösen |
| Physischer Kollaps und P3 | HOLD | Keine Radius-, Massen- oder Messfreigabe |

## 1. Welche Frage jetzt beantwortet ist

Im vorherigen Lauf war ausgeschlossen worden, eine bereits für sich stationäre vollständige N23-Geschichte unverändert positiv nach N25 oder N26 fortzusetzen. Dieser Befund wird hier nicht als neuer Lauf wiederholt. Der aktuelle Auftrag fragt nach der Antwort des neuen Blocks auf alte Randargumente, während genau seine tatsächlich freien neuen Variablen stationär gestellt werden.

Die alten Uhren werden dafür bedingt als Argumente verwendet. Sie werden nicht nachträglich zu gehaltenen Variablen einer vollständigen Geschichte erklärt. Bei einer späteren Verklebung bleiben sämtliche alten freien Uhr- und Gewichtsvariationen erhalten.

Die sechs alten Geräte-/Linkänderungen bleiben ausdrücklich dokumentiert. `pure_BD` und `archived_pairs` sind verschiedene vollständige alte Modelle. Ihre alten Korrekturen fallen aus der Erweiterungsdifferenz heraus, weshalb beide dieselbe neue Blockwirkung besitzen. Das identifiziert weder ihre alten stationären Lösungen noch ihre physikalische Bedeutung. Der ursprüngliche Befund **FAIL_GEOMETRIC_KERNEL_IDENTIFICATION** wird nicht aufgehoben.

## 2. Originalgeometrie und vollständige Ordnungsdomäne

Der alte Block ist `O={0,…,22}`. In N25 ist `(T23,w23)` frei und `(T24,w24)` gehalten. In N26 sind `(T23,w23,T24,w24)` frei und `(T25,w25)` gehalten. Wir schreiben die jeweiligen gehaltenen Terminaldaten als `(τ,W)` und die Anzahl freier Zwischengeburten als `ν`: N25 hat `ν=1`, N26 hat `ν=2`.

Alle Zwischengeburten besitzen dieselbe vollständige alte Vorgängermenge

```text
P = {0,1,2,3,4,5,6,15,16,17,19,20,21,22}.
```

Der nichtverschwindende alte Wirkungssupport ist

```text
K = {3,4,5,6,15,16,17,19,20,21,22}.
```

Die Orte 0, 1 und 2 bleiben Vorgänger, obwohl ihre neuen Kernelkoeffizienten null sind. Unter sämtlichen 161 alten strikten Relationen sind 4, 5, 6 und 21 die maximalen Elemente von P. Deshalb genügt für die neuen Zwischenzeiten die zusätzliche untere Schranke `L=max(T4,T5,T6,T21)`. Diese Kurzform ersetzt die Prüfung der alten Ordnung nicht.

Der N25-Block enthält außerdem das Paar `(23,24)`. N26 enthält `(23,25)` und `(24,25)`. Alle drei neuen-neuen Koeffizienten sind 1. In N26 sind 23 und 24 unvergleichbar: Es wird weder eine künstliche Labelordnung noch die Bedingung `T23<T24` eingeführt. Alte Uhren außerhalb K bleiben kinematische Argumente und können die alte Ordnungsdomäne einschränken. Nicht jedes alte Ereignis ist Vorgänger des neuen Blocks.

## 3. Vollständige neue Wirkung und Koeffizienten

Sei `c_k` der gemeinsame Koeffizient eines alten Orts zu einer Zwischengeburt und `d_k` sein Koeffizient zum jeweiligen Terminal. Beide sind direkt aus den vollständigen Originalintervallen rekonstruiert:

| Alter Ort k | c_k | d_k für N25 | d_k für N26 |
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

Insbesondere ist `Σ c_k=18`. Mit inneren Paaren `(x_j,w_j)`, `j=1,…,ν`, setze

```text
A(x)   = Σ_(k in K) c_k (x−T_k)²,
R_N(τ) = Σ_(k in K) d_k^(N) (τ−T_k)².

ΔS_N = −(1/2) Σ_j w_j [1+(a/2) A(x_j)]
       −(W/2) [1+(a/2)(R_N(τ)+Σ_j(τ−x_j)²)].
```

Das ist die gesamte Erweiterungswirkung einschließlich der Terminalzeile und aller neuen-neuen Paarterme. Die inneren N26-Paare sind bei festem `(τ,W)` voneinander separiert, weil zwischen ihnen keine Ordnungsrelation besteht. Sie teilen dieselben alten Argumente und dieselben gehaltenen Terminaldaten; dies macht die Terminalzeile nicht entbehrlich.

## 4. Exakte Lösung und notwendige sowie hinreichende Bedingungen

Definiere aus den alten Uhren

```text
B = Σ c_k T_k,
C = Σ c_k T_k²,
D = B² − 18(C+2/a).
```

Für jedes innere Paar lauten die vollständigen stationären Gleichungen

```text
18 x² − 2 B x + C + 2/a = 0,
w(18x−B) = W(τ−x).
```

Auf der verlangten Domäne gelten `a>0`, `w>0`, `W>0` und `τ>x`. Die rechte Seite der zweiten Gleichung ist daher strikt positiv. Vor jeder Division folgt bereits `18x−B>0`. Von den beiden algebraischen Wurzeln bleibt folglich allein

```text
r = (B+sqrt(D))/18,
w = W(τ−r)/sqrt(D).
```

Eine Lösung existiert **genau dann**, wenn

```text
a>0, W>0,
alle 161 alten strikten Ordnungsrelationen,
D>0,
L < r < τ,    L=max(T4,T5,T6,T21).
```

Diese Bedingungen sind notwendig und hinreichend. Bei ihrem Vorliegen sind alle alten Vorgänger strikt vor r, alle neuen Zwischenereignisse strikt vor dem Terminal und alle neuen Gewichte positiv. Direktes Rückeinsetzen erfüllt sämtliche neuen freien Gleichungen. Andernfalls ist die verlangte bedingte Relation über diesen Randargumenten leer.

N25 besitzt damit `(T23,w23)=(r,w)`. N26 besitzt zwingend `T23=T24=r` und `w23=w24=w`. Gleiche Uhren an unvergleichbaren Ereignissen verletzen keine strikte Kausalrelation. Es handelt sich nicht um zwei konkurrierende Lösungszweige. Auch die Vertauschung der beiden gleich belegten N26-Orte erzeugt keinen weiteren Zustand in diesen Koordinaten.

Die Domäne kann mehrere Zusammenhangskomponenten besitzen; die Formel bestimmt dennoch an jedem zulässigen Randargument genau eine innere Lösung. Eine Aussage über die Zusammenhangsstruktur wird nicht aus lokaler Regularität abgeleitet.

## 5. Nullnenner und ausgeschlossene Grenzfälle

| Fall | Ergebnis aus den ursprünglichen Gleichungen |
| --- | --- |
| D<0 | Keine reelle Wurzel der freien Gewichtsgleichung |
| D=0 bei W>0 und τ>x | Die originale Uhrableitung ist aW(τ−x)/2>0; keine Lösung |
| Untere Wurzel bei D>0 | Der Nenner ist −sqrt(D); bei strikter Terminalordnung müsste w negativ sein |
| r≤L oder r≥τ | Mindestens eine erforderliche strikte Ordnungsrelation scheitert |
| w=0 bei W>0 und τ>x | Die originale Uhrgleichung kann nicht verschwinden |
| W=0 oder a≤0 | Außerhalb des festgelegten positiven Vertrags |
| Kollabierte alte Uhrrelation | Außerhalb der alten strikten Ordnungsdomäne |

Insbesondere wird ein Nullnenner nicht durch eine Grenzwertsubstitution als zusätzliche Lösung eingeführt. An ausgeschlossenen Grenzen können andere algebraische Strukturen auftreten. Dieser Lauf klassifiziert sie nicht als physische Vakuumzustände oder zusätzliche zulässige Präparationen.

Für eine rein polynomiale Prüfung der strikten Wurzelschranken kann man ohne falsches Quadrieren verwenden: Die obere Schranke ist äquivalent zu `q=18τ−B>0` und `D<q²`. Für jede untere maximale Vorgängeruhr gilt mit `v=18T_k−B`: entweder `v≤0`, oder `v>0` und `D>v²`. In beiden Fällen bleibt `D>0` vorausgesetzt.

## 6. Vollständiger Rang und reduzierter kritischer Wirkungswert

In der Reihenfolge `(x,w)` lautet die innere Hesse-Matrix eines Paars

```text
H_xx = −a(18w+W)/2,
H_xw = H_wx = −a(18x−B)/2,
H_ww = 0.

det H_pair = −a²(18x−B)²/4 = −a²D/4 < 0.
```

Jedes Paar besitzt genau eine positive und eine negative Richtung. Die kritischen Punkte sind Sattelpunkte, keine Minima. N25 hat die Trägheit `(1 positiv,1 negativ)`. N26 hat zwei solche Blöcke, Determinante `a⁴D²/16>0` und Trägheit `(2 positiv,2 negativ)`. Es bleiben keine inneren Nullrichtungen im zulässigen offenen Bereich.

Die innere Hesse-Matrix ist zugleich ein nichtverschwindender maximaler Minor des vollständigen Differentials `d_(b,u)F`, wobei `b=T|K` und `F=partial_u ΔS`. Dessen Rang ist deshalb 2 für N25 beziehungsweise 4 für N26. Diese beiden Regularitätsaussagen wurden getrennt geprüft; ihre Gleichsetzung wäre im allgemeinen Fall unzulässig.

Auf der eindeutigen kritischen Lösung verschwinden die Faktoren der freien inneren Gewichte. Der reduzierte kritische Wirkungswert lautet

```text
S_red,N(b;τ,W) = −W/2 − (aW/4)[R_N(τ;b)+ν(τ−r(b))²].
```

Für die Ableitung des kritischen Zweigs gilt `partial_(T_k) r = c_k(r−T_k)/sqrt(D)`. Zusammen mit der ursprünglichen Uhrgleichung liefert dies den unten angegebenen vollständigen Kovektor. Es wird nicht nur der explizite b-Anteil von `S_red` abgeleitet und die Abhängigkeit von r vergessen.

## 7. Die native Randantwort und ihre mathematische Bedeutung

Mit der im Vertrag festgelegten Orientierung `p_K=−partial_b ΔS` ist jede der elf Komponenten

```text
p_k = −(a/2)[ν w c_k(r−T_k)+W d_k^(N)(τ−T_k)].
```

Die alte Uhrantwort außerhalb K und sämtliche Ableitungen der Erweiterung nach alten Gewichten sind null. Das ändert die alten Variationsmasken nicht: Die Nullgewichte an 15,17,20,22 bleiben feste Stratumdaten, während ihre bisher freien Uhren frei bleiben. Am gehaltenen Ort 3 wird eine Randreaktion ausgewiesen; dort wird keine neue freie Nullgleichung verlangt.

Es gilt exakt `p=−d_b S_red`. Für feste zulässige `(a,τ,W,T_bar)` ist die Relation daher der glatte Graph dieser Ableitung über ihrer offenen elf-dimensionalen b-Domäne. Der Rückzug der kanonischen Einsform `Σ p_k db_k` ist `−dS_red`; ihre äußere Ableitung verschwindet. Zusammen mit der halben Dimension im 22-dimensionalen Kotangentialraum beweist dies unmittelbar die exakte Lagrange-Eigenschaft und die Einbettung. Die symmetrischen gemischten Randableitungen wurden zusätzlich algebraisch geprüft.

Diese Aussage verwendet die gewöhnliche mathematische Bedeutung einer erzeugenden Familie. Sie setzt keinen physikalischen CST-Phasenraum fest und überträgt keine frühere spezielle Dirac-Reduktion. Ein Kovektor ist hier eine exakt berechnete Wirkungsantwort, noch kein gemessener Impuls, kein Quantenregister und keine präparierte Materiekopplung.

Die gehaltenen Terminalreaktionen wurden ebenfalls aus der vollständigen Wirkung kontrolliert:

```text
q_τ = partial_τ S_red
    = −(aW/2)[Σ d_k^(N)(τ−T_k)+ν(τ−r)],

q_W = partial_W S_red
    = −1/2 − (a/4)[R_N(τ)+ν(τ−r)²].
```

Dies sind Ableitungen nach den gehaltenen Parametern, keine zusätzlichen stationären Gleichungen. Dass in den Archivfällen `T_terminal=T7` gilt, ist eine Gleichheit gehaltener Werte. Eine gemeinsame Variation beider Werte würde einen gesonderten Pullback mit beiden Reaktionen verlangen und wird hier nicht durchgeführt.

## 8. Neues Zwei-Komponenten-Zertifikat für verschiedene Fortsetzungen

Dieses Korollar wurde während der Auswertung aus der vollständigen Randantwort abgeleitet. Es war keine blinde Vorhersage und verwendet keine neuen Eingabedaten, passenden Terminalzahlen oder kompensierenden Kräfte.

Nehmen beide Fortsetzungen denselben vollständigen alten Uhrvektor und dieselbe Skala a an, ist ihre kritische Zwischenzeit r identisch. Erlaube zunächst sogar unterschiedliche jeweils zulässige positive Terminaldaten `(τ25,W25)` und `(τ26,W26)`. Die neuen Zwischengewichte `w25` und `w26` müssen dann nicht gleich sein.

Die beiden alten Orte 15 und 16 sind laut unveränderter Maske frei. Aus den vollständigen Wirkungen folgt mit `δp=p25−p26` die divisionsfreie Identität

```text
(r−T15) δp16 + 2(r−T16) δp15
  = 4 a W25 (r−T15)(τ25−T16) > 0.
```

Die Positivität folgt aus der wirklichen Ordnung `T15<r`, `T16<r<τ25`, `a>0` und `W25>0`. Daher können beide Kovektorkomponenten niemals gleichzeitig übereinstimmen. Äquivalent: Gleichheit an 15 würde `w25=2w26` erzwingen; an 16 bliebe dann der strikt positive Rest `4aW25(τ25−T16)`.

Bei identischen vollständigen alten Uhren **und Gewichten**, demselben benannten alten Kernel und derselben Skala sind die alten Ableitungen `partial_T15 S_O` und `partial_T16 S_O` für beide Fortsetzungen identisch. Die notwendigen Verklebungsbedingungen lauten jeweils `partial_Tk S_O=p_k`. Wegen des Zertifikats kann derselbe vollständige alte Zustand nicht beide Anschlussprobleme zugleich erfüllen. Dafür wird keine separate alte Stationarität vorausgesetzt.

Der gleichterminale Spezialfall ist besonders einfach: Bei denselben `(τ,W)` ist auch w gleich und `p26_15=2p25_15>0`. Am gehaltenen Ort 3 gibt es denselben Faktor zwei, aber dieser Ort liefert keine zusätzliche freie Verklebungsgleichung.

Das Zertifikat schließt keine gemeinsamen kleineren Anfangsideale, keine unterschiedlichen alten vollständigen Lösungen oder Gewichte, keine gesonderten alten Operatorverträge und keine anders begründete physische Anfangswerttheorie aus. Es ist auch kein robuster experimenteller Endtypdetektor: Die Wirkungsantworten skalieren mit positiven Terminalgewichten und können beim Grenzübergang gegen null beliebig klein werden. Messbarkeit, Fehlerbudget und physische Präparation sind damit nicht hergestellt.

## 9. Alle 32 Originalfälle ohne Mittelpunktannahme

Der Archivvergleich verwendet genau N25/N26, light/heavy und die acht Exponenten `m=20,…,27`. Es wurde kein Fall nachträglich ausgewählt oder ersetzt. Die ursprüngliche Normierung bleibt

```text
T = s y,    s=sqrt(2/(19a)),    a>0,
τ_y=2,    W=2^(−m).
```

In Rohuhrkoordinaten sind `B_y=Σc_k y_k`, `C_y=Σc_k y_k²` und `D_y=B_y²−18(C_y+19)`. Die Lösung lautet `r_y=(B_y+sqrt(D_y))/18`, `w=W(2−r_y)/sqrt(D_y)`. Es wurde kein numerischer Wert für a festgelegt. Der skalierte Kovektor ist `π=19s p_T`; diese Umrechnung enthält den Ableitungsfaktor und ist keine neue physische Kalibrierung.

Der unabhängige Archivprüfer verwendet ausschließlich rationale Intervallarithmetik und nach außen eingeschlossene Quadratwurzeln auf einem dyadischen Raster mit 100 Bit. Alle 161 alten Relationen bleiben in jeder alten Uhrbox strikt. Zusätzlich sind `D_y>0`, `r_y>L_y` und `2>r_y` für **jede** alte Uhrbelegung innerhalb jeder der 32 Boxen zertifiziert. Die daraus berechneten neuen Gewichte sind uniform positiv.

Die folgenden Dezimalgrenzen sind exakt darstellbare, nach außen geprüfte rationale Schranken auf dem Raster `10^(−8)`. Sie sind keine gerundeten Punktwerte:

| Originalgruppe, je acht Fälle | D_y | w/W |
| --- | --- | --- |
| N25 heavy | [339.67976008, 339.77064746] | [0.04378252, 0.04382112] |
| N25 light | [355.63596849, 365.63285631] | [0.03501595, 0.03811175] |
| N26 heavy | [339.58659478, 339.67832726] | [0.04382171, 0.04385862] |
| N26 light | [350.72381407, 355.53878472] | [0.03814319, 0.03974240] |

Über alle 32 Fälle gilt insbesondere `r_y−L_y ≥ 1.03899628` und `2−r_y ≥ 0.66955864`. Die strikten Voraussetzungen liegen damit in diesen Rohkoordinaten deutlich innerhalb der nachgewiesenen Domäne. Eine physikalische Zeitskala oder Toleranz folgt daraus nicht.

| Archivkontrolle | Anzahl |
| --- | ---: |
| Ganze alte Uhrboxen mit uniform eindeutigem neuen Zweig | 32 |
| Neue Uhr-/Gewichtspaare | 48 |
| Eingeschlossene Randkovektorkomponenten | 352 |
| Vollständige Archiv-Ordnungsrelationen | 6 320 |
| Alte Box-Ordnungsrelationen | 5 152 |

Alle abgeleiteten neuen Koordinateneinschließungen überlappen die jeweiligen ursprünglichen neuen Archivintervalle. Auch die originalen neuen Gleichungsresiduen schließen null ein. **Diese Überlappungen sind nur notwendige Kompatibilitätsprüfungen.** Sie beweisen weder einen gemeinsamen Punkt aller Intervalle noch die alten freien Gleichungen. Das eigentliche positive Resultat ist die bedingte neue Lösung für jede alte Uhrbelegung der Box, nicht eine neue Zertifizierung der vollständigen alten und neuen stationären Geschichte.

Die 32 Fälle besitzen im Allgemeinen verschiedene alte Belegungen. Ihre getrennte Zulässigkeit widerspricht deshalb dem Zwei-Komponenten-Ausschluss einer einzigen gemeinsamen vollständigen alten Belegung nicht. Ebenso darf der Faktor zwei für identische Randargumente nicht auf zwei numerisch verschiedene Archivboxen übertragen werden.

## 10. Unabhängige Rechnungswege und integrierte Reproduktion

Die drei Prüfer teilen die gepinnten Ausgangsdaten, importieren jedoch keine benachbarte mathematische Implementierung:

- `audit_theorie/derive_boundary.py` rekonstruiert alle neuen Intervallkoeffizienten und prüft vollständige Blockwirkung, Wurzeln, Rang, Randableitungen und das Zwei-Komponenten-Zertifikat symbolisch.
- `audit_unabhaengig/unabhaengig_pruefen.py` baut beide vollständigen alten und erweiterten Wirkungsvarianten aus den Originalordnungen auf, differenziert sie und vergleicht die kritischen Gleichungen, die Kovektoren, die gehaltenen Terminalantworten und die reduzierten Identitäten. Rationale synthetische Kontrollfelder prüfen Implementierungen; sie sind keine stationären alten Präparationen.
- `audit_archiv/archiv_pruefen.py` rekonstruiert die Ordnung nochmals eigenständig und beweist die Boxschranken mit der Python-Standardbibliothek und exakten Brüchen.

`alles_pruefen.py` verknüpft die Register, vergleicht die vollständigen Koeffizientenfamilien und Ordnungen, prüft Herkunft und Planhash, reproduziert jeden Prüfer sowie den eigenständigen HTML-Bericht und kontrolliert das vollständige Dateiinventar vor und nach dem Lauf. Ein PASS bezeichnet diese konkrete Reproduktion und den genannten mathematischen Geltungsbereich. Es ist keine externe Personalreplikation und kein experimenteller Nachweis.

## 11. Herkunft, Prüfverlauf und erhaltene Grenzen

Der ursprüngliche Anschlussvertrag, die vorherige Validierung, der vollständige Geometrie-/Zustandssnapshot und die beiden maßgeblichen Vorregister sind mit ihren Originalbytes, SHA-256-Werten und Git-Blob-Identitäten übernommen. Der historische interne Herkunftscommit des Snapshots wird nicht mit dem Veröffentlichungscommit des neuen Pakets verwechselt.

Der neue Prüfplan wurde nach ersten analytischen Strukturbeobachtungen, aber vor dem Aufbau des zusammengeführten Registers gehasht. Die Koeffizientensumme 18 und die Erwartung des positiven oberen Wurzelzweigs waren damals bereits bekannt und sind im Plan ausdrücklich genannt. Das verstärkte gemeinsame-Altzustand-Korollar wurde später als algebraische Konsequenz erkannt und ist als solche ausgewiesen. Es wurde keine externe Präregistrierung oder Verblindung behauptet.

Das sichtbare Pluszeichen-Erratum des vorherigen Pakets wird durch korrekte neue Gleichungen berücksichtigt; die archivierten Originaldateien des vorherigen Pakets werden nicht verändert. Der alte negative Quellenidentitätsbefund und die getrennten alten Kernelverträge bleiben Bestandteil der Interpretation.

## 12. Bedeutung für die weitere Staubball-Arbeit

Der neue Block muss nicht länger als ungelöstes inneres Randproblem behandelt werden. Seine zulässigen inneren Variablen können exakt eliminiert werden, seine Randantwort ist vollständig berechenbar und die notwendige alte Verklebung kann nun mit einer expliziten reduzierten Wirkung formuliert werden:

```text
S_eff,N(T_O,w_O;τ,W) = S_O(T_O,w_O) + S_red,N(T_K;τ,W).
```

Auf der nachgewiesenen Domäne ist die verbleibende stationäre Aufgabe damit auf die alten freien Variablen reduziert. Diese Gleichungen wurden im aktuellen Vertrag nicht neu gelöst. Die Archivvergleiche dürfen diese fehlende Aufgabe nicht ersetzen.

Der Zwei-Komponenten-Befund zeigt außerdem, dass eine gemeinsame vollständige Altgeschichte durch bloßes Umstellen positiver Terminaldaten nicht hergestellt werden kann. Eine Fortsetzung ab gemeinsamen kleineren Anfangsdaten müsste unterschiedliche spätere alte Belegungen zulassen und deren Entstehung aus einem ausdrücklich festgelegten gemeinsamen Anfangs- und Randvertrag erklären. Das ist präziser als ein freies Nachstellen von Gewichten, Haltekräften oder Kontaktfunktionen.

Der nächste begrenzte Anschlussauftrag steht in `Anschlussvertrag.md`. Er betrifft die reduzierte native Verklebung und ihre belegbaren Beziehungen zu den vorhandenen Archivfällen. Er ist **NEXT_CONTRACT_NOT_RUN**. Eine physische Wahl der gemeinsamen Anfangspräparation, eine Messung der Randkovektoren, Arealradius und unabhängige Massenkalibrierung bleiben offene Voraussetzungen für P3.

## 13. Reproduktion und Paketinhalt

Das vollständige Paket enthält diesen Bericht als Markdown und eigenständiges HTML, die ausführliche Herleitung, alle drei getrennten Prüfer, ihre exakten Register, sämtliche benötigten gepinnten Eingaben, Plan, Anschlussauftrag und `SHA256SUMS`. Der Browserbericht benötigt keine Skripte, externen Schriftarten oder nachgeladenen Formelbibliotheken. Die lesbare Formelnotation funktioniert offline.

Benötigt werden Python ab 3.10 und SymPy 1.14.0; ausgeführt wurde mit Python 3.12.16. Bei vorhandener Abhängigkeit benötigt die Reproduktion keinen Netzwerkzugriff:

```sh
python3 -B alles_pruefen.py
```

Der Standardaufruf schreibt keine Ergebnisdateien. Assertions dürfen nicht mit `-O` oder `PYTHONOPTIMIZE` abgeschaltet werden. Schreiboptionen der Einzelprüfer und `--write-summary` dienen ausschließlich dem dokumentierten erstmaligen Aufbau; das vollständige Paket wird danach mit unverändertem Inventar gelesen und geprüft. Der feste ZIP-Zeitstempel ist Reproduktionsmetadatum und kein Beleg einer Präregistrierung.

## Primärquellen und Herkunft

- [Veröffentlichter Anschlussvertrag aus PR #462](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/30413d3801a31a9be891152e0d0930e408fb8317/research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/Anschlussvertrag.md).
- [Vorheriges vollständiges Validierungsregister](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/30413d3801a31a9be891152e0d0930e408fb8317/research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/Validierung.json).
- [Vorherige native Randherleitung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/30413d3801a31a9be891152e0d0930e408fb8317/research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/audit_rand/RAND.md).
- [Vorheriges Variationsregister mit den originalen Terminaldaten](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/30413d3801a31a9be891152e0d0930e408fb8317/research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/audit_variation/Variationsregister.json).
- [Deklarierter ursprünglicher Wirkungsvertrag](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/30413d3801a31a9be891152e0d0930e408fb8317/research/rax_cqg/dust_collapse/native_mehrgeburtskonsistenz_v0_1/quellen/wirkung_contract.json).
- [Wenyuan Li, Existence of generating families on Lagrangian cobordisms, Mathematische Annalen 390 (2024), Definition 1.1](https://doi.org/10.1007/s00208-024-02913-w). Diese Referenz klärt die mathematische Terminologie erzeugender Familien; ihr Cobordismus-Existenzsatz wird hier nicht auf das CST-Modell übertragen. Die konkrete Graph- und Rangbehauptung wird oben direkt bewiesen.
