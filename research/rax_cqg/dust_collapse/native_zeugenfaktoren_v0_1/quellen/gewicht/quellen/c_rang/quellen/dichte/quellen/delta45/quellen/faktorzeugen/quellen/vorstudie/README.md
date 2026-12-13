# CST-DUST: Abhängigkeit von sechs späten und terminalen Eingaben

**Der veröffentlichte Sechsargument-Vertrag ist ausgeführt. Der generische
Rang beträgt für N25 und N26 jeweils sechs. Alle 32 vorgeschriebenen
stationären Zertifizierungsversuche bleiben jedoch OPEN.**

Die Hauptrechnung und die getrennte Gegenrechnung stimmen bei den vollständigen
Ableitungsblöcken, der festen Pivotwahl, den beiden Rangzeugen und ihren
rationalen Intervallgrenzen überein. Der Status `PASS` bezeichnet die korrekte
Ausführung und Reproduktion. Er ersetzt kein stationäres Rangzertifikat:
Jedes der 32 vorab festgelegten Zeugenintervalle enthält null.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Die tatsächliche
stationäre Unabhängigkeit der sechs Eingaben bleibt offen. Es ist ebenso
wenig ein Rangabfall nachgewiesen.

## 1. Ausgangspunkt und unveränderte Daten

Diese Studie führt den [vorher veröffentlichten Anschlussvertrag](quellen/vorstudie/Anschlussvertrag.md)
aus. Die [gemischte Randkartenstudie](quellen/vorstudie/README.md) ist in
[PR #468](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/468)
zusammengeführt, Quellcommit
[c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970).
Alle 197 Dateien sind unter `quellen/vorstudie` bytegleich aufgenommen;
[Quellen.json](Quellen.json) bindet die vollständige Dateimenge und Prüfsummen.

Unverändert bleiben die Wirkung des `archived_pairs`-Modells, dessen sechs
bereits deklarierte Änderungen gegenüber dem reinen BD-Kern, die Masken,
Variablenrollen und die 32 vorhandenen stationären Archivfälle. Insbesondere
bleiben w15,w17,w20,w22 null, während ihre Uhren frei sind. Die Terminaluhr
tau und y7 bleiben verschiedene Argumentplätze.

Der [Ausführungsplan](Pruefplan.md) wurde vor der neuen Rangrechnung lokal
gehasht. Haupt- und Gegenrechnung wurden getrennt erstversiegelt. Danach
wurden die festgelegten Zeugen, der Bewertungscode und die vollständigen
Eingaben im [Zeugensiegel](Zeugenversiegelung.json) gebunden, bevor die neuen
stationären Zeugenintervalle betrachtet wurden. Diese Festlegung ist intern;
sie ist keine externe oder blinde Präregistrierung.

## 2. Welche Abhängigkeit wurde untersucht?

Die bereits konstruierte lokale Karte besitzt 18 Eingaben. Die vier späten
Uhren l sind jetzt Ausgaben, während q weiterhin vorgegeben wird:

```text
e = (y0,y1,y2,y3),                 l = (y7,y8,y9,y10),
a = (e,w0,w1,w2,w3,pbar0,pbar1,pbar2,pbar3),
q = (w7,w8,w9,w10,tau,W),         u_N = (z_N,l).

G_N(u_N;a,q) = (F_N,Q_e/38-pbar) = 0,
F_N = L Q_z,                     M_N = G_u,
C_N = G_q,                      D_q u_N = -M_N^-1 C_N.
```

C wird partiell nach q bei festem u und a gebildet, bevor eine stationäre
Lösung eingesetzt wird. Die Ableitung der schon identisch erfüllten Relation
G=0 entlang einer Lösung wäre ein anderer Vorgang. Die vorhandenen Belege
für die Regularität von M an den tatsächlichen 32 stationären Zuständen
bleiben Voraussetzungen. Dort folgt deshalb exakt

```text
rank(D_q u_N) = rank(C_N).
```

Der [Theorieaudit](audit_theorie/HERLEITUNG.md) prüft diese Unterscheidung und
die impliziten Ableitungsidentitäten. Eine neue grosse Vollinverse ist für
die Rangfrage nicht nötig und wurde nicht berechnet.

## 3. Vollständige symbolische Ergebnisse

| Prüfung | N25 | N26 |
| --- | ---: | ---: |
| Grösse von C_N | 32 × 6 | 34 × 6 |
| Vollständig verglichene Polynomzellen | 192 | 204 |
| Nicht identisch verschwindende Zellen | 52 | 48 |
| Rationale Koeffiziententerme in C_N | 94 | 88 |
| Generischer Rang | **6** | **6** |
| Grad des festen Zeugen | 6 | 6 |
| Terme des expandierten Zeugen | 32 | 32 |

Die Hauptrechnung differenziert die gespeicherten vollständigen G-Polynome
direkt und vergleicht sämtliche **396** Ergebnisse mit den letzten sechs
Spalten von G_c. Die unabhängige Implementierung rekonstruiert dieselben
Blöcke aus den ursprünglichen Wirkungskanten mit eigener Fraction-
Polynomarithmetik. Insgesamt stimmen **100 nichtverschwindende Zellen und
182 rationale Koeffiziententerme** überein. Vollständige Polynome und
Bezeichnungen stehen im [Hauptregister](Abhaengigkeitsregister.json) und
im [unabhängigen Register](audit_unabhaengig/Symbolisches_Register.json).

Die festgelegte bruchfreie Elimination bearbeitet die Spalten von links nach
rechts und nimmt jeweils den ersten nicht identisch verschwindenden Eintrag
der verbleibenden Zeilenfolge. Jede Division geht exakt auf. Es gibt keine
numerische Pivotwahl. Die ursprünglichen Zeilen in Pivotreihenfolge sind:

```text
N25: [14,15,16,18,12,13],
N26: [15,16,17,19,13,14],
Beschriftungen jeweils:
(flow_y6,flow_y11,flow_y12,flow_y14,flow_y4,flow_y5).
Spalten jeweils: (w7,w8,w9,w10,tau,W).
```

Die zugehörige 6×6-Unterdeterminante der ursprünglichen Matrix wird zusätzlich
mit der vollständigen Leibnizsumme exakt nachgerechnet. Ihre expandierte
Polynomdarstellung stimmt mit dem letzten Bareiss-Pivot überein. Die Zeugen
sind nicht identisch null; sechs Spalten liefern gleichzeitig die globale
obere Ranggrenze sechs. Die symbolischen Hilfsnenner sind dokumentiert und
vollständig beseitigt. Die endgültigen Zeugen sind echte Polynome.

Dies beweist Rang sechs im freien rationalen Funktionenkörper. Der stationäre
Lösungszweig könnte trotzdem in einer Nullmenge eines solchen Zeugen liegen.
Darum ist eine gesonderte Prüfung der vorhandenen Zustandsboxen erforderlich.

## 4. Die 32 festgelegten Intervallversuche

Verwendet wurde ausschliesslich das letzte bereits zertifizierte `final_state`
jedes Archivfalls. Alle Zustandshashes stimmen mit den referenzierten
`source_final_state_sha256` im bisherigen Antwortregister überein. Der
[Eingabennachweis](Eingabenregister.json) enthält die vollständigen Zustände
und ihre Argumentzuordnung: N25 nutzt tau=y[24], W=w[24]; N26 tau=y[25],
W=w[25]. Alle 576 gehaltenen ursprünglichen Parameterintervalle bleiben
unverändert. Es gibt keine erfundenen pbar-Intervalle; C und die Zeugen
hängen nicht von pbar ab.

| Ordnung und Familie | Vorgeschriebene Fälle | Rang sechs zertifiziert | OPEN |
| --- | ---: | ---: | ---: |
| N25 heavy, m=20,…,27 | 8 | 0 | 8 |
| N25 light, m=20,…,27 | 8 | 0 | 8 |
| N26 heavy, m=20,…,27 | 8 | 0 | 8 |
| N26 light, m=20,…,27 | 8 | 0 | 8 |
| **Gesamt** | **32** | **0** | **32** |

Die Bewertung verwendet exakt die vorab versiegelte expandierte Termliste:
rationale Koeffizienten, exakte Intervallpotenzen und Produkte, anschliessend
die feste lexikographische Monomsumme. Wiederholt auftretende Variablen werden
nicht durch Punktmitten ersetzt. Es gibt keine nach innen gerundeten Grenzen,
Faktorisierung zur Verbesserung der Schranke, Teilboxen oder neuen Wurzeln.

Alle exakten Endpunktbrüche und sämtliche 1.024 Monomintervalle stehen im
[Zeugen-Intervallregister](Zeugen_Intervallregister.json). Die unabhängige
Auswertung derselben zwei Zeugen auf denselben 32 Boxen wird getrennt
protokolliert. Die Wiederholungen zur Reproduktion schaffen keine weiteren
wissenschaftlichen Fälle und wählen keine zusätzlichen Minoren. Der
[separate statische Audit](audit_paket/STATIC_RANK_INTERVAL_AUDIT.md) prüft
zusätzlich Siegel, Rechenregeln und die Grenzen der Aussagen.

**Alle 32 Intervalle enthalten null.** Das vorgesehene Nullfreiheitskriterium
liefert daher in keinem Fall ein stationäres Rang-sechs-Zertifikat. Ein
nullhaltiges Einschlussintervall beweist nicht, dass der Zeuge an der Lösung
null ist. Ebenso wenig lässt sich aus dem allgemeinen Rang eine stationäre
Unabhängigkeit ableiten. Ob die offenen Intervalle von Überabschätzung, einem
tatsächlich verschwindenden Zeugen oder beidem herrühren, ist in diesem
begrenzten Test nicht entschieden.

## 5. Datenbilanz und Bedeutung für die Anfangsfrage

| Rolle | Daten | Anzahl |
| --- | --- | ---: |
| Frühe Koordinaten | y0,…,y3 und w0,…,w3 | 8 |
| Frühe mathematische Uhrkovektoren | pbar0,…,pbar3 | 4 |
| Weiterhin vorgegebene späte Gewichte | w7,…,w10 | 4 |
| Weiterhin vorgegebene Terminaldaten | tau,W | 2 |
| **Kartenargumente insgesamt** | | **18** |

Die vorherige lokale Umparametrisierung bleibt gültig: Vier frühe Uhrkovektoren
ersetzen lokal die vier späten Uhrvorgaben. Die sechs weiteren Argumentplätze
bleiben im gegenwärtigen Kartenvertrag Eingaben. Der neue Test weist generischen Rang sechs des formalen partiellen
Ableitungsblocks C nach, aber noch nicht sechs unabhängige stationäre
Einflussrichtungen auf den Archivfällen. Ihre lokale Unentbehrlichkeit oder
Redundanz ist dort weiterhin nicht bewiesen.

Auch ein späterer erfolgreicher Rangnachweis würde mathematische Abhängigkeit
der gewählten u-Koordinaten betreffen. Er wäre keine Zählung physikalischer
Freiheitsgrade und keine Aussage über sämtliche eichinvarianten Observablen.
Ein globaler Inversensatz, ein quantitatives Präparationsfenster und eine
gemeinsame N25-/N26-Kovektorbildmenge werden nicht hergeleitet.

## 6. Reproduktion und Grenzen der Unabhängigkeit

Die Hauptimplementierung nutzt SymPy 1.14.0 für direkte Differentiation und
Polynomdivision. Die Gegenrechnung nutzt die bereits gepinnte eigene
Fraction-Polynomarithmetik, direkten Kantenaufbau, selbst implementierte
Polynomdivision und eigene Intervalloperationen. Die implementierten
Rechenwege teilen unveränderte Rohdaten, Variablenkonventionen und das
vereinbarte kanonische Ausgabeformat. Dies ist interne Implementations-
unabhängigkeit, keine externe Replikation oder Beweisassistenz.

Der [symbolische Vergleich](audit_unabhaengig/Vergleichsregister.json), der
[Intervallvergleich](audit_unabhaengig/Intervallvergleichsregister.json), der
[Theoriebeleg](audit_theorie/Theorieregister.json) und das
[Integrationsregister](Integrationsregister.json) halten Ausführungsstatus
und wissenschaftlichen Status getrennt. Der vollständige lesende Prüflauf
enthält auch die unveränderte Vorstudie und ihre bisherigen Nachweise:

```bash
PYTHONDONTWRITEBYTECODE=1 python -B alles_pruefen.py
```

Die interne [Validierung.json](Validierung.json) ist eine deterministische
Prüfreferenz. Die tatsächlichen vollständigen Läufe im versiegelten Original
und aus einer frisch entpackten ZIP werden separat protokolliert, einschliesslich
Kontrolle von Dateimenge, Bytes und Änderungszeiten. Ein erfolgreich gebautes
Paket oder eine erzeugte Prüfreferenz allein gilt nicht als ausgeführter Replay.

## 7. Begrenzter Anschluss

Der [nächste Anschlussvertrag](Anschlussvertrag.md) bleibt
`NEXT_CONTRACT_NOT_RUN`. Er soll die beiden bereits fixierten Zeugen exakt
faktorisieren, diese Darstellung vor weiteren Bewertungen versiegeln und
anschliessend auf denselben 32 unveränderten Boxen nach einer festen
Faktorregel bewerten. Damit wird nur die Einschliessung desselben Polynoms
untersucht. Es gibt keine neue Rangzeugenwahl, keine stärkere physikalische
Annahme und keine Garantie, dass die offenen Fälle dadurch geschlossen werden.

Die neue Studie umfasst null neue Nullstellensuchen, Parameterpunkte,
Bildschnitte, numerische Skalen und Zustandsverfeinerungen. Alle ursprünglichen
einelementigen Parameterdomänen behalten ihren bisherigen Geltungsbereich.
Die verschiedenen diskreten N26/light-Vorzeichen früherer Randantwortminoren
werden weiterhin nicht zu einer Singularität entlang einer unbewiesenen
gemeinsamen stetigen Familie interpoliert.

**P3 HOLD.** Die acht Pilotradien und 60 Prüfpunkte bleiben `NOT_RUN`.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben
`NOT_DERIVED`; eine gemeinsame vollständige physikalische Anfangspräparation
und gemeinsame N25-/N26-Bildüberlappung bleiben `NOT_PROVED`.
