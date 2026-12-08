# Ordnungsprüfung und exakte alte Lastzeilen

## Ergebnis mit zwei getrennten Statusangaben

Die beiden vorhandenen Mehrgeburtsfortsetzungen sind unter dem ausdrücklich
eingefrorenen alten Stationaritätsvertrag ausgeschlossen. Dieses bedingte
Urteil gilt getrennt für **pure_BD** und **archived_pairs**, jeweils unter der
Annahme einer alten N23-Belegung, die für genau die betreffende Wirkung auf
ihren alten freien Richtungen stationär ist.

Der ursprüngliche Quellenidentitätstest ist dagegen
**FAIL_GEOMETRIC_KERNEL_IDENTIFICATION**. Die archivierten Paargewichte sind
nicht überall der reine geometrische BD-Kernel. Der erste Fehlbefund bleibt
unverändert in [Quellenidentitaet_Fehlbefund.json](Quellenidentitaet_Fehlbefund.json).
**execution_status=PASS** im abschließenden
[Ordnungsregister](Ordnungsregister.json) bezeichnet die korrekte Durchführung
der nach dem transparenten Nachtrag festgelegten Prüfungen. Der negative
Quellenbefund wird dadurch nicht aufgehoben.

Der [ursprüngliche Prüfplan](../Pruefplan.md), sein
[Nachtrag](../Pruefplan_Nachtrag.md) und der unveränderte
[Snapshot](../quellen/Stationaritaetsdaten.json.gz) werden bei jedem Lauf
anhand ihrer Pins geprüft. Der Quellcommit ist
e02a0df9b43ae70808d640923b0e4f65336d8b6c, veröffentlicht mit PR461.
Weder eine neue Geometrie noch ein Kontaktgesetz, Parameterfit oder neuer
materieller Empfangsort wurde eingeführt.

## 1. Fehlgeschlagene vollständige Kernelidentifikation

Alle 1.830 geordneten Paarstellen der drei Ordnungen wurden kontrolliert,
einschließlich sämtlicher im dünn gespeicherten Archiv ausgelassener Nullen.
Die Nichtnullstützen stimmen überein. An sechs alten Stellen unterscheiden
sich jedoch die exakten Werte, in jeder der drei Ordnungen identisch:

| Paar (Vergangenheit, Zukunft) | Offenes Intervall | Reines BD | Archiv | Archiv minus BD |
|---|---|---:|---:|---:|
| (15,16) | leer | 1 | 99999999999/100000000000 | −1/100000000000 |
| (16,18) | leer | 1 | 99999999999/100000000000 | −1/100000000000 |
| (17,18) | leer | 1 | 99999999999/100000000000 | −1/100000000000 |
| (18,7) | leer | 1 | 99999999999/100000000000 | −1/100000000000 |
| (22,7) | leer | 1 | −81/8 | −89/8 |
| (22,21) | leer | 1 | 101 | 100 |

Es sind **18 abweichende Einträge**, verteilt auf sechs verschiedene alte
Paarstellen. Sie werden als unveränderte Quelldaten geführt. Insbesondere
werden die beiden größeren Abweichungen nicht zu Rundungsfehlern erklärt.

Die Matrixdarstellung verwendet für beide Varianten die gemeinsame
Rekonstruktionsdiagonale \(B_{xx}/a=-1\). In der Γ-Produktidentität fällt dieser
Beitrag exakt heraus. Die Paarwirkung hängt nur von den strikten Paaren ab;
aus den gespeicherten Paargewichten wird keine separat gemessene
Archivdiagonale behauptet.

Die vollständigen Paarwirkungs-Polynome werden mit einer kleinen unabhängigen
rationalen Polynomarithmetik aufgebaut. Ihre Differenz lautet in jeder
Ordnung exakt

\[
D_O=S_{\mathrm{arch}}-S_{\mathrm{BD}}
=-\frac a4\sum_{(y,x)\in P_{\mathrm{sonder}}}
w_x\bigl(c^{\mathrm{arch}}_{(y,x)}-c^{\mathrm{BD}}_{(y,x)}\bigr)
(T_x-T_y)^2.
\]

Der gemeinsame Korrekturterm enthält nach Zusammenfassen 16 Monome. Alle
Sonderpaare liegen im alten Ideal O. Damit bestätigt die vollständige
Polynomrechnung

\[
D_{25}=D_{26}=D_{23},
\qquad
\Delta S_{\mathrm{arch}}=\Delta S_{\mathrm{BD}}.
\]

Diese Gleichheit der Erweiterungsdifferenzen identifiziert weder die
vollständigen Wirkungen noch ihre alten stationären Zustandsmengen. Am freien
alten Ort v15 ergibt die unabhängig berechnete Korrektur:

\[
\partial_{T_{15}}D_O
=-\frac{a\,w_{16}(T_{16}-T_{15})}{2\cdot10^{11}}<0
\]

unter \(a>0,\ w_{16}>0,\ 15\prec16\). Eine dort für den Archivkern stationäre
Belegung besitzt deshalb für den reinen BD-Kernel eine strikt positive
Uhrableitung. Archivstationarität wird nicht auf pure_BD übertragen.

## 2. Alte Ordnung, neue Beziehungen und Variationseigenschaften

O={v0,…,v22} ist in beiden Fortsetzungen ein Anfangsideal. Die alte Relation
mit ihren 161 strikten Paaren bleibt jeweils erhalten. Alle alten offenen
Intervalle stimmen einschließlich ihrer vollständigen Elementmengen überein;
Nullgewichtspunkte werden bei keiner Intervallzählung entfernt.

Innerhalb jeder Kernfamilie bleiben sämtliche alten Koeffizienten
unverändert. Alle neuen Zeilen sind zwischen beiden Familien identisch.
Die neuen internen Beziehungen sind vollständig:

| Fortsetzung | Neue Menge | Sämtliche strikten neuen-neuen Beziehungen |
|---|---|---|
| N23→N25 | {v23,v24} | v23≺v24 |
| N23→N26 | {v23,v24,v25} | v23≺v25 und v24≺v25 |

v23 und v24 sind in N26 unvergleichbar. Die drei genannten Beziehungen sind
Links mit Koeffizient +1. Das Register enthält außerdem alle übrigen
neuen-neuen Paarstellen, einschließlich Diagonal- und Rückwärtsnullen.
Die entsprechenden Wechselwirkungen sind in den vollständigen
Erweiterungs-Polynomen enthalten.

Die alten freien Uhrorte sind
{v4,v5,v6,v11,v12,v13,v14,v15,v16,v17,v18,v19,v20,v21,v22}.
Die gehaltenen alten Uhrorte sind {v0,v1,v2,v3,v7,v8,v9,v10}.
Die elf alten freien Gewichtsorte sind
{v4,v5,v6,v11,v12,v13,v14,v16,v18,v19,v21}.

v15, v17, v20 und v22 haben festes Nullgewicht. Ihre **Uhren bleiben frei**;
ihre Gewichte besitzen im vorgegebenen Vertrag keine freie infinitesimale
Dichtevariation. An diesen Nullgewichten berechnete Ableitungen sind
ambient-polynomiale Kontrollidentitäten.

Bei den neuen Orten sind in N25 v23 und in N26 v23/v24 für Uhr und Gewicht
frei. Uhr und Gewicht des Terminalorts v24 beziehungsweise v25 bleiben
gehaltene Randdaten. Alle neuen Gewichte werden im Vorzeichenargument
gleichwohl als strikt positiv vorausgesetzt.

## 3. Sämtliche alten Uhrenlastzeilen

Die nachstehende vollständige Tabelle zeigt \(c_{(k,z)}\) in der Reihenfolge
der neuen Orte. Für jeden alten Ort gilt in beiden Kernvarianten:

\[
\Delta E_{T_k}
=\frac a2\sum_{z\in Z}w_zc_{(k,z)}(T_z-T_k),
\qquad
\Delta E_{w_k}=0.
\]

Für die Rohkoordinaten \(T=\sqrt{2/(19a)}\,y\) ist der entsprechende
Uhrenlast-Vorfaktor \(c_{(k,z)}/19\). Die im Register gespeicherten Zeilen
unterscheiden diesen Faktor von \(a\,c_{(k,z)}/2\).

| Alter Ort | Uhr | Gewicht | N25: (v23,v24) | N26: (v23,v24,v25) |
|---|---|---|---|---|
| v0 | gehalten | gehalten | (0,0) | (0,0,0) |
| v1 | gehalten | gehalten | (0,0) | (0,0,0) |
| v2 | gehalten | gehalten | (0,0) | (0,0,0) |
| v3 | gehalten | gehalten | (−8,0) | (−8,−8,0) |
| v4 | frei | frei | (1,−9) | (1,1,16) |
| v5 | frei | frei | (1,−9) | (1,1,16) |
| v6 | frei | frei | (1,−9) | (1,1,16) |
| v7 | gehalten | gehalten | (0,0) | (0,0,0) |
| v8 | gehalten | gehalten | (0,0) | (0,0,0) |
| v9 | gehalten | gehalten | (0,0) | (0,0,0) |
| v10 | gehalten | gehalten | (0,0) | (0,0,0) |
| v11 | frei | frei | (0,0) | (0,0,0) |
| v12 | frei | frei | (0,0) | (0,0,0) |
| v13 | frei | frei | (0,0) | (0,0,0) |
| v14 | frei | frei | (0,0) | (0,0,0) |
| v15 | frei | festes Nullgewicht | (−8,0) | (−8,−8,0) |
| v16 | frei | frei | (16,−8) | (16,16,0) |
| v17 | frei | festes Nullgewicht | (16,−8) | (16,16,0) |
| v18 | frei | frei | (0,0) | (0,0,0) |
| v19 | frei | frei | (−9,16) | (−9,−9,−8) |
| v20 | frei | festes Nullgewicht | (16,−8) | (16,16,0) |
| v21 | frei | frei | (1,−9) | (1,1,16) |
| v22 | frei | festes Nullgewicht | (−9,16) | (−9,−9,−8) |

Die Uhrableitung eines alten Orts hängt von den zukünftigen Gewichten ab,
nicht von seinem eigenen Gewicht. Ein freier Uhrort wird deshalb auch bei
eigenem Nullgewicht nicht aus dem Test entfernt.

In N25 liefert v15 das einzige unmittelbar einheitliche Vorzeichen unter
den freien Zeilen; neun freie Zeilen sind gemischt, fünf null. In N26 sind
sieben freie Zeilen strikt positiv, drei strikt negativ und fünf null.
Gemischten Zeilen wird ohne weiteren Beweis kein universelles Vorzeichen
zugeordnet. Eine unabhängige freie Wählbarkeit der Uhrlücken wird nicht
vorausgesetzt.

## 4. Ausschlusszeugnis v15 und gehaltene Reaktion v3

Die offenen Intervalle von v15 zu den intermediären neuen Orten bestehen
jeweils aus {v16,v19,v21}. Ihre Mächtigkeit ist drei, daher ist der
Koeffizient −8. Zum Terminalort enthält das Intervall zusätzlich v23
beziehungsweise v23 und v24; der terminale Koeffizient ist null.
Damit:

\[
\Delta E^{25}_{T_{15}}
=-4a\,w_{23}(T_{23}-T_{15})<0,
\]

\[
\Delta E^{26}_{T_{15}}
=-4a\left[w_{23}(T_{23}-T_{15})
 w_{24}(T_{24}-T_{15})\right]<0.
\]

Alle verwendeten Lücken sind aufgrund tatsächlicher strikter Relationen
positiv. Die Gewichte sind strikt positiv und \(a>0\). Die Summe aller
Geburtsbeiträge kann deshalb an dieser weiterhin freien alten Uhr nicht
verschwinden. Die übrigen neuen Beziehungen und der gehaltene Terminalort
wurden nicht weggelassen; sie kompensieren diese Zeile nicht.

Für eine alte N23-Belegung, deren betreffende freie Gleichung bereits
stationär ist, ergibt die neue vollständige Gleichung somit einen
Nichtnullrest. Das Urteil lautet für jede Kernfamilie gesondert:

**EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT**.

v3 besitzt dieselben Koeffizientenzeilen. Seine intermediären Intervalle
enthalten {v4,v5,v6}; der Terminalkoeffizient ist wieder null. v3 ist der
einzige gehaltene alte Uhrort mit einer Neulast. Diese Ableitung ist eine
**gehaltene Randreaktion**, keine zusätzlich auferlegte freie Nullgleichung.
Das Wirkungsdifferential und die mögliche Orientierung eines Randimpulses
\(p_{\mathrm{support}}=-dS\) bleiben zu unterscheiden.

Die algebraische Kontrolle mit sämtlichen neuen Gewichten gleich null
liefert \(\Delta S=0\) und verschwindende alte Lasten. Sie behauptet keine
physische Vakuumpräparation und kein Verschwinden aller neuen ambienten
Gewichtsableitungen am Nullatom.

## 5. Vollständiger Transport und Reproduktion

Jede der drei Ordnungen wird mit einer nichttrivialen Bijektion umbenannt
und in geänderter Aufzählung geprüft. Transportiert werden Relation,
alte/neue Menge, freie/gehaltene Uhr- und Gewichtsmarken, alte Nullatome und
sämtliche archivierten Sonderpaargewichte. Die Sondergewichte werden nach
der Umbenennung nicht erneut an numerische Labels angeheftet.

Geprüft werden 556 transportierte offene Intervalle, 3.660 Koeffizientenwerte
über beide Varianten, 74 vollständige Ortsmarkierungen, sechs vollständige
Wirkungen und alle 46 alten Lastzeilen. Die allgemeine Äquivarianz folgt aus
\(I_{f(C)}(f(y),f(x))=f(I_C(y,x))\) und dem Transport der Paarmarkierungen.
Die konkrete Kontrolle ist keine erschöpfende Enumeration aller Permutationen.

Vom Studienroot:

    python -B audit_ordnung/ordnung_pruefen.py --check

Der Standardaufruf ohne Option ist ebenfalls read-only. **--write** schreibt
ausschließlich Ordnungsregister.json neu. Der historische Fehlbefund bleibt
in beiden Modi unverändert. Der Prüfer verwendet nur die Python-Standardbibliothek;
kein SymPy-, Root- oder anderer Auditcode wird importiert.

| Gezählt wird | Anzahl |
|---|---:|
| Ursprüngliche Ordnungen / Erweiterungen | 3 / 2 |
| Vollständige Wirkungsvarianten | 6 |
| Geordnete Paarstellen im Quellenvergleich | 1.830 |
| Archivierte Nichtnullpaare / abweichende Einträge | 363 / 18 |
| Neue Zeilenwerte, gleich zwischen den Varianten | 128 |
| Alte-neue Lastkoeffizienten | 115 |
| Verschiedene alte Uhr-/Gewichtszeilen | 46 / 46 |
| Davon freie Uhr-/Gewichtszeilen | 30 / 22 |
| Davon gehaltene Uhr-/Gewichtszeilen | 16 / 24 |
| Polynomiale alte Ableitungsvergleiche über beide Varianten | 184 |

Die 184 Kontrollen zählen die 92 verschiedenen alten Uhr-/Gewichtszeilen
jeweils unter zwei Kernvarianten. Die 46 verschiedenen Uhrzeilen werden
dadurch nicht zu 92 unabhängigen Geometriefällen.

Das Urteil schließt keine neu angepassten vollständigen stationären Lösungen,
keine gemeinsame Lösung ab {v0,…,v3}, keine anders begründete Randverklebung
und keine noch zu spezifizierende retardierte Anfangswertdynamik aus.
Es ist kein Nachweis physischer Akausalität. Die vorhandene bedingte
kanonische Apparatur wird erhalten und hier nicht erneut gerechnet.
Materieller Transfer und physischer Randimpuls bleiben **NOT_DERIVED**,
eine gemeinsame exakte Anfangslösung **NOT_PROVED**, P3 **HOLD**;
acht Pilotradien und 60 Prüfpunkte bleiben **NOT_RUN**.
