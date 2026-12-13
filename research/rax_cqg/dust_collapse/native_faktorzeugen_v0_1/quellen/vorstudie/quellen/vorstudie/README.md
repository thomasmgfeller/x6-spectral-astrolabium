# CST-DUST: Gemischte mathematische Randkarte für N25 und N26

**Der veröffentlichte symbolische Anschlussvertrag ist ausgeführt.**
Die beiden vollständigen Systeme mit 32 beziehungsweise 34 Gleichungen
und ebenso vielen Unbekannten sind aus der unveränderten Wirkung aufgebaut.
Alle 2.180 Einträge ihrer Jacobi-Matrizen nach den Unbekannten und alle
1.188 Ableitungen nach den 18 Kartenargumenten stimmen exakt mit der
Zusammensetzung aus den ursprünglichen Hesse-Blöcken überein.

Die bereits zertifizierte Regularität der Innen-Jacobians und der vier-Uhr-
Randantwortblöcke ermöglicht damit an jedem der 32 vorhandenen stationären
Archivzustände eine **eindeutige lokale mathematische Umparametrisierung**:
Vier frühe Uhrkovektoren ersetzen lokal die vier späten Uhrvorgaben.
Die späten Uhrwerte werden Ausgaben der implizit definierten Karte.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Vier späte Gewichte
und zwei Terminaldaten bleiben Eingaben. Physikalischer Randimpuls,
Materietransfer und retardierte Dynamik bleiben `NOT_DERIVED`; eine gemeinsame
vollständige physikalische Anfangspräparation bleibt `NOT_PROVED`.

## 1. Ausgangspunkt und Quellen

Diese Studie führt den [veröffentlichten Anschlussvertrag](quellen/vorstudie/Anschlussvertrag.md)
der [Blocknormstudie](quellen/vorstudie/README.md) aus.
Der Quellstand ist [PR #467](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/467),
Merge-Commit [f330e163ec69ea144f2d42253ccb54fbdcf57520](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/f330e163ec69ea144f2d42253ccb54fbdcf57520).
Sämtliche 164 Dateien der Vorstudie sind unter `quellen/vorstudie` bytegleich
archiviert. Die vollständige Dateimenge und Prüfsummen stehen in
[Quellen.json](Quellen.json). Der [Ausführungsplan](Pruefplan.md) wurde vor
der neuen Ergebnisrechnung lokal gehasht. Dies ist keine externe oder
blinde Präregistrierung.

Die vorherige Stufe hatte acht offene feste Randantwortblöcke durch den
exakten Normtest geschlossen. Zusammen mit den 24 früheren Zertifikaten
sind somit 32 Blöcke uniform invertierbar. Diese Nachweise und die bereits
zertifizierten vollständigen Innen-Jacobians sind hier Voraussetzungen.
Es werden keine neuen numerischen Regularitätsgrenzen berechnet.

## 2. Tatsächlich ausgeführte Systeme

Die unveränderte skalierte Wirkung des modifizierten `archived_pairs`-Modells
ist

```text
Q_N = 19 Σ_j w_j + Σ_(i,j) c_ij w_j (y_j − y_i)².
```

Die sechs schon deklarierten Änderungen gegenüber dem reinen BD-Kern
bleiben unverändert und erhalten keine neue physikalische Begründung.
Die vier Gewichte w15,w17,w20,w22 bleiben null; ihre zugehörigen Uhren
bleiben freie Innenvariablen. Die Terminaluhr τ und y7 sind verschiedene
Argumentplätze.

| Grösse | N25 | N26 |
| --- | ---: | ---: |
| Ursprünglich freie Uhren | 16 | 17 |
| Ursprünglich freie Gewichte | 12 | 13 |
| Innenvariablen z | 28 | 30 |
| Zusätzlich unbekannte späte Uhren l | 4 | 4 |
| Gleichungen und Unbekannte insgesamt | **32** | **34** |
| Kartenargumente | 18 | 18 |
| Vollständige Jacobi-Einträge nach den Unbekannten | 1.024 | 1.156 |
| Davon nicht identisch null | 272 | 317 |
| Jacobi-Einträge nach allen Kartenargumenten | 576 | 612 |
| Maximaler Polynomgrad der Gleichungen | 2 | 2 |

Die vollständigen Gleichungen sind im [Hauptregister](Gemischte_Karte_Register.json)
als exakte rationale Termlisten gespeichert, einschliesslich sämtlicher
Zeilen- und Spaltenbezeichnungen. Sie werden nicht durch eine abstrakte
Dimensionszählung ersetzt. Die Reihenfolge ist fest:

```text
e = (y0,y1,y2,y3)
l = (y7,y8,y9,y10)
c = (w0,w1,w2,w3,w7,w8,w9,w10,τ,W)
z = (ursprüngliche freie Uhren, danach ursprüngliche freie Gewichte)
u = (z,l)
x = (e,c,pbar0,pbar1,pbar2,pbar3)
```

Die ursprünglichen Residuen sind zuerst die freien Dichtegleichungen,
danach die freien Flussgleichungen. Ihre konstante invertierbare
Zeilenabbildung L ordnet den Gradienten entsprechend um und multipliziert
die Uhrgradienten mit −1/2. Deshalb gilt verbindlich:

```text
F = L Q_z,                 J = F_z = L H_zz,
p_I = Q_e/38,
G(z,l; e,c,pbar) = (F, p_I − pbar) = 0.
```

J ist der ursprüngliche Residuen-Jacobian. Er wird nicht mit der symmetrischen
Hesse-Matrix H_zz gleichgesetzt. Der Faktor 1/38 entspricht der bisherigen
Normierung Q=−38 S(sy,w); eine numerische physikalische Skala wird nicht gewählt.

## 3. Schur-Nachweis und lokale Karte

Die tatsächliche direkte Ableitung liefert

```text
G_u = [[J,          F_l],
       [H_ez/38, H_el/38]],          F_l = L H_zl.

H_el = 0,
B = (H_el − H_ez J⁻¹ L H_zl)/38.
```

Der direkte frühe/späte Hesse-Block ist exakt null. Die stationäre Antwort
B enthält dagegen die Rückwirkung über die Innenlösung. Sie ist genau der
bereits zertifizierte vier-Uhr-Block. Aus H_el=0 folgt daher kein verschwindender
stationärer Antwortblock.

Setzt man C=H_ez/38 und D=H_el/38, so ergibt die beidseitige Blockelimination

```text
[[I, 0], [−C J⁻¹, I]] G_u [[I, −J⁻¹ F_l], [0, I]] = diag(J,B).
```

Die beiden Dreiecksmatrizen haben Determinante eins. Somit folgt exakt

```text
det(G_u) = det(J) det(B) ≠ 0.
```

Die Voraussetzungen sind für die 32 benannten stationären Archivfälle
vorhanden. Der Satz über implizite Funktionen liefert um jeden dieser
Zustände eine lokale Karte `(e,c,pbar) → (z,l)`. Der zugehörige Referenzwert
von pbar ist der jeweilige frühe Kovektor des betreffenden Zustands.
Es wird kein gemeinsamer pbar-Wert für N25 und N26 gewählt.

Die Karte ist implizit festgelegt; dieser Schritt berechnet weder neue
Lösungen noch Radien ihrer Fortsetzungsumgebungen. Die formale offene
Umgebung ersetzt keine zertifizierte endliche Parameterbox. Auch ursprünglich
einelementige Parameterintervalle behalten ihren bisherigen Geltungsbereich.

## 4. Exakte implizite Ableitungen

Bei festgehaltenem `(e,c)` gilt:

```text
∂l/∂pbar = B⁻¹,
∂z/∂pbar = −J⁻¹ F_l B⁻¹.
```

Bei festem `(pbar,c)` lautet der frühe Antwortblock derselben stationären
Randantwort

```text
R_II = (H_ee − H_ez J⁻¹ F_e)/38,
∂l/∂e = −B⁻¹ R_II.
```

Diese Formeln sind exakte Blockidentitäten. Die [getrennte Theorieprüfung](audit_theorie/HERLEITUNG.md)
prüft die Reihenfolge der Matrixprodukte, Faktoren und Vorzeichen.
Es wurde keine grosse neue Vollinverse ausgerechnet und keine numerische
Schranke für B⁻¹ behauptet.

## 5. Welche Daten bleiben vorgegeben?

| Rolle | Daten | Anzahl |
| --- | --- | ---: |
| Frühe Koordinaten | y0,…,y3 und w0,…,w3 | 8 |
| Frühe mathematische Uhrkovektoren | pbar0,…,pbar3 | 4 |
| Weiterhin gehaltene späte Gewichte | w7,…,w10 | 4 |
| Weiterhin gehaltene Terminaldaten | τ,W | 2 |
| **Gesamtzahl der Kartenargumente** | | **18** |

Die vier frühen Gewichtskovektoren sind keine vier weiteren unabhängig
einstellbaren Daten. Beide Ordnungen liefern exakt dieselben Polynome:

```text
p_w0 = 1/2,
p_w1 = [19 + (y1−y0)²]/38,
p_w2 = [19 − 9(y2−y0)² + (y2−y1)²]/38,
p_w3 = [19 + 16(y3−y0)² − 9(y3−y1)² + (y3−y2)²]/38.
```

Bei gemeinsamen frühen Uhren sind diese Werte bereits festgelegt.
Die Haupt- und Theorieprüfung bestätigen 344 Nullableitungen nach allen
anderen aktiven Wirkungsargumenten. Die unabhängige Implementierung
bezieht zusätzlich die vier pbar-Plätze je Ordnung ein und prüft dadurch
376 Nullableitungen. Das sind verschiedene Zählumfänge desselben Befunds.

Die Aufzählung der 18 Argumente zählt mathematische Daten. Sie identifiziert
keine 18 physikalischen Freiheitsgrade und liefert noch keine Entwicklung
ausschliesslich aus frühen Daten. Die vier späten Uhren werden zwar ersetzt,
aber die sechs späten beziehungsweise terminalen Argumente bleiben im
jetzigen Vertrag als Eingaben vorgegeben. Ihre tatsächliche Unentbehrlichkeit
oder unabhängige Wirkung wird erst im folgenden Rangtest untersucht.

## 6. Warum dies kein neues Variationsprinzip ist

Der Zusatz `−38 pbar·e` zur Wirkung ist bei festgehaltenem e hinsichtlich
aller Ableitungen nach z und l konstant. Er erzeugt somit keine
neue Gleichung `p_I=pbar`. Würde e stattdessen freigegeben, änderte sich
der bisherige Vertrag der Anfangskoordinaten. Würde man l einfach zusätzlich
frei variieren, entstünden Bedingungen für die späten Kovektoren.

Der ausgeführte Gegenstand ist deshalb die ausdrücklich definierte
algebraische Relation G=0 mit ihrer lokalen Umparametrisierung. Ein neues
physikalisches Wirkungsprinzip, eine physische Legendre-Transformation und
ein kanonischer oder retardierter Signalpropagator werden nicht hergeleitet.

## 7. Prüfung und Reproduktion

Die Hauptrechnung differenziert die vollständige Wirkung mit SymPy 1.14.0
und vergleicht sämtliche 4.420 Hesse-Einträge mit den unveränderten bisherigen
Quellen. Die unabhängige Gegenrechnung verwendet eigene dünn besetzte
Polynome mit rationalen Python-Fraction-Koeffizienten, eigene Ableitungen
und einen direkten Aufbau über die ursprüngliche Kanteninzidenz.

Beide Ergebnisse werden vor ihrem nachgelagerten vollständigen Vergleich
getrennt gehasht. Sie teilen Rohdaten und Ausgabeformat, importieren aber
keine wissenschaftliche Implementierung voneinander. Dies ist interne
Implementationsunabhängigkeit, keine externe Replikation und kein Beweis
mit einem formalen Beweisassistenten.

Der vollständige Vergleich ist bestanden: **7.406 Polynomzellen in 30
Matrixregistern** sind exakt gleich, einschliesslich 1.666 nichtverschwindender
Zellen und 5.535 rationaler Koeffiziententerme. Alle Variablenrollen,
Masken und Bezeichnungen stimmen überein. Die getrennte Theorieprüfung
bestätigt zusätzlich 22 nichtkommutative Blockidentitäten.

Der [Vergleichsbeleg](audit_unabhaengig/Vergleichsregister.json), der
[Theoriebeleg](audit_theorie/Theorieregister.json) und das
[Integrationsregister](Integrationsregister.json) dokumentieren die jeweiligen
Prüfungen. [Alles prüfen](alles_pruefen.py) führt die neue Studie einschliesslich
der vollständigen unveränderten Vorstudie lesend aus:

```bash
PYTHONDONTWRITEBYTECODE=1 python -B alles_pruefen.py
```

Die interne [Validierung.json](Validierung.json) ist eine deterministische
Prüfreferenz. Der tatsächliche Erfolg eines vollständigen Laufs wird erst
nach dessen Ausführung ausgegeben. Die externen Auslieferungsnachweise
protokollieren getrennt den Lauf im versiegelten Ordner und den Lauf aus
einer frisch entpackten ZIP-Kopie, jeweils mit vollständiger Kontrolle von
Dateimenge, Bytes und Änderungszeiten.

## 8. Geltungsbereich und nächster Schritt

Die zuvor festgestellte Trennung früher Kovektorwerte bei denselben
archivierten späten Uhrwerten bleibt gültig. Getrennte lokale Umkehrbarkeit
zeigt keine Überlappung der N25-/N26-Kovektorbildgebiete. Eine gemeinsame
vollständige Präparation benötigt einen eigenen Kompatibilitätsnachweis.
Die verschiedenen Vorzeichen der N26/light-Minoren an diskreten Archivgewichten
werden weiterhin nicht zu einer Singularität auf einem unbewiesenen
gemeinsamen stetigen Zweig interpoliert.

Es wurden null neue Nullstellensuchen, Parameterpunkte, Antwortintervalle,
Bildschnitte oder Skalenwahlen ausgeführt. Die bisherigen reinen BD-Ausschlüsse
behalten ihren benannten Geltungsbereich. Den nächsten begrenzten Auftrag
beschreibt der [Anschlussvertrag](Anschlussvertrag.md), Status
`NEXT_CONTRACT_NOT_RUN`.

Dieser Anschluss soll die tatsächliche lokale Abhängigkeit von den sechs
weiterhin gehaltenen Argumenten q=(w7,w8,w9,w10,τ,W) prüfen. Da
`D_q u=−G_u⁻¹ G_q` und G_u regulär ist, genügt eine Rangprüfung von G_q.
Zwei symbolische Rangzeugen sollen vor einer einmaligen Bewertung auf den
32 vorhandenen Zustandsboxen fixiert werden. Ein generischer Rang allein
beweist keinen Rang auf dem stationären Zweig; nullhaltige Zeugenintervalle
müssen offen bleiben. Diese Anschlussrechnung wurde nicht vorweg ausgeführt.

**P3 HOLD.** Die acht Pilotradien und 60 Prüfpunkte bleiben `NOT_RUN`.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben
`NOT_DERIVED`; gemeinsame vollständige physikalische Anfangspräparation
und gemeinsame N25-/N26-Bildüberlappung bleiben `NOT_PROVED`.
