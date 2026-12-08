# Randaudit: Masken, Wirkungsdifferential und notwendige Lastbilanz

**Algebra und Reproduktion: PASS. Quellenidentifikation: FAIL_GEOMETRIC_KERNEL_IDENTIFICATION.**
Physischer Randimpuls, Materietransfer und gemeinsame native Präparation bleiben
NOT_DERIVED; P3 bleibt HOLD, acht Pilotradien und 60 Prüfpunkte NOT_RUN.

## 1. Vertrag und konkrete Operatoren

Der unveränderte ursprüngliche Prüfplan und sein transparenter Nachtrag werden
beide gehasht geprüft. Die Quellen sind auf Commit
`e02a0df9b43ae70808d640923b0e4f65336d8b6c` gepinnt. Elf Quellkopien werden anhand
von Bytezahl, SHA-256 und Git-Blob-SHA1 verifiziert. Der Prüfer importiert keinen
anderen Audit. Er verwendet die drei originalen lokalen Funktionen
`_real_finite`, `gamma` und `dust_action` mittels AST-Extraktion; dadurch werden
unbenutzte historische Adapterimporte nicht benötigt.

Die Varianten `pure_BD` und `archived_pairs` werden auf N23, N25 und N26
getrennt berechnet. Der Originalvertrag nennt den unmodifizierten BD-Operator;
der archivierte Kernel enthält sechs geerbte andere Paargewichte. Vier lauten
99999999999/100000000000 statt 1; hinzu kommen −81/8 statt 1 und 101 statt 1.
Alle sechs offenen Intervalle sind leer, alle Änderungen liegen im alten Block.
Die achtzehn Abweichungen über drei Ordnungen bleiben ein sichtbarer negativer
Quellenbefund. Die Γ-Wirkungsform und die konkrete Operatorwahl sind getrennte
Eingaben. `archived_pairs` bezeichnet die algebraische Rekonstruktion dieser
Quelldaten und keinen unbemerkt reparierten reinen BD-Operator.

Alle sechs vollen Γ-Wirkungen stimmen jeweils mit ihrer eigenen Paardarstellung
überein. Ihre nichtverschwindende Differenz ist genau

\[
D_O=-\frac a4\sum_{(y,x)\in\mathcal M}
w_x\bigl(c^{\rm arch}_{(y,x)}-c^{\rm BD}_{(y,x)}\bigr)(T_x-T_y)^2.
\]

Dabei enthält \(\mathcal M\) die sechs im Register aufgeführten alten Paare.
Exakt gerechnet sind \(D_{23}=D_{25}=D_{26}\) und damit
\(\Delta S_{\rm arch}=\Delta S_{\rm BD}\). Erst nach dieser Kontrolle wird
die gemeinsame Erweiterungswirkung im folgenden Randaudit benutzt. Beide
neue-neue Terme in N26 und der neue-neue Term in N25 sind enthalten.

Die alten stationären Zustandsmengen werden nicht gleichgesetzt. Insbesondere:

\[
E^{\rm arch}_{O,T_{15}}-E^{\rm BD}_{O,T_{15}}
=-\frac{a w_{16}(T_{16}-T_{15})}{2\cdot10^{11}}<0
\]

für \(a>0,w_{16}>0,15\prec16\). Erfüllt eine alte Belegung die archivierte
v15-Gleichung, so ist ihre reine BD-v15-Ableitung strikt positiv. Dieselben Werte
können unter diesen Bedingungen nicht für beide vollen Wirkungen stationär sein.
Es wird kein Boxmittelpunkt als exakte Lösung eingesetzt.

## 2. Werte festhalten ist keine Änderung der Variationsmasken

Die alten freien Uhrorte sind
`{4,5,6,11,12,13,14,15,16,17,18,19,20,21,22}`; die freien Gewichtsorte sind
`{4,5,6,11,12,13,14,16,18,19,21}`. Gehaltene alte Uhrorte sind
`{0,1,2,3,7,8,9,10}`. Diese Mengen sind unabhängig direkt aus dem Snapshot geprüft.

Die Gewichte an `{15,17,20,22}` sind in beiden alten N23-Archivboxen exakt null
und besitzen in diesem Vertrag keine freie infinitesimale Gewichtsvariation.
Ihre Uhren sind dennoch frei. Das Einsetzen dieser vier Nullgewichte löscht
die aus neuen Wirkungszeilen kommenden Uhrableitungen nicht.

| Erweiterung | Neue freie Uhren und Gewichte | Neuer gehaltener Terminalort |
| --- | --- | --- |
| N25 | v23 | v24 |
| N26 | v23,v24 | v25 |

Die Idealeigenschaft des alten Blocks, die alte Ordnung und seine Koeffizienten
sind innerhalb jeder Variante unverändert. Numerische Labels werden nicht als
zusätzliche Zeitordnung verwendet.

## 3. Gehaltene Reaktion an v3 und freie Last an v15

Für jeden alten Ort gilt aus der vollständigen Differenzwirkung

\[
\Delta q_{T_k}=\frac a2\sum_{z\in Z}w_zc_{(k,z)}(T_z-T_k),
\qquad \partial_{w_k}\Delta S=0.
\]

Das Register enthält alle sechzehn gehaltenen Uhrkomponenten über beide
Erweiterungen. Nur v3 ist nicht null:

\[
\Delta q^{25}_{T_3}=-4a w_{23}(T_{23}-T_3),
\]
\[
\Delta q^{26}_{T_3}=-4a\left[w_{23}(T_{23}-T_3)
                         +w_{24}(T_{24}-T_3)\right].
\]

Bei den benannten positiven neuen Gewichten und tatsächlichen strikten
Relationen sind diese Beiträge negativ. Sie sind an v3 als Randreaktionen
auszuweisen; dort wird keine zusätzliche freie Nullgleichung verlangt.
Die anderen sieben gehaltenen alten Uhrkomponenten verschwinden.

Am freien v15 lauten die Beiträge analog mit T15 anstelle von T3. Hier bleibt
die alte freie Gleichung erhalten. Die gleichen Vorzeichen entstehen aus
positiven Summanden für die tatsächlichen Ordnungslücken; deren unabhängige
Wählbarkeit oder Optimierbarkeit wird nicht behauptet.

Alle 46 alten Gewichtsableitungen der gemeinsamen Erweiterungswirkung sind
null. An den festen Nullgewichten ist das eine polynomiale Kontrollidentität,
keine zugelassene Dichtevariation oder physische Gewichtskraft.

## 4. Wirkungsdifferential, Support-Orientierung und Rohbrücke

Die vorhandene spezielle Randkonstruktion benutzt
\(p_{\rm support}=-dS\), während das Wirkungsdifferential selbst \(q=dS\)
lautet. Die vier Komponenten ihres ursprünglichen erzeugenden Ausdrucks werden
mit dieser Orientierung kontrolliert. Für die gemeinsame Erweiterung ist die
formale Supportkomponente deshalb \(-\Delta q\), nicht \(+\Delta q\).
Das definiert noch keinen physikalischen Impuls an den aktuellen Trägern.

Mit \(s=\sqrt{2/(19a)}\) und \(T=s\,y\) ergibt sich für beide vollständigen
Operatorvarianten separat

\[
S_{\rm native}(T(y),w)=-\frac1{38}S_{\rm raw}(y,w),
\quad
S_{\rm raw}=\sum_xw_x\left[19+\sum_{y\prec x}c_{(y,x)}(y_x-y_y)^2\right].
\]

Für alle 46 alten Uhrkomponenten wird die Kettenregel geprüft:

\[
\partial_{y_k}\Delta S=s\,\partial_{T_k}\Delta S
=\frac1{19}\sum_{z\in Z}w_zc_{(k,z)}(y_z-y_k).
\]

Die Gleichungen bezeichnen die ausdrücklich definierte Roh-Normierung. Es wird
keine anders benannte archivierte Residualkonvention ohne Quellenbeleg
gleichgesetzt und keine endtypspezifische Kalibrierung gewählt.

## 5. Notwendige Bilanz ohne Wahl einer Zusatzwirkung

Bei tatsächlich identifizierten und gemeinsam variierten Randrichtungen wäre
die notwendige Verklebungsbilanz

\[
dS_{\rm links}+dS_{\rm rechts}+dS_{\rm extra}=0.
\]

Ohne Zusatzterm lautet dies in der genannten Orientierung
\(dS_{\rm rechts}=p_{\rm support,links}\). Um die alten freien Gleichungen bei
unveränderten alten Werten durch einen zusätzlichen Term zu erhalten, wäre
notwendig

\[
d_F S_{\rm comp}=-d_F\Delta S.
\]

Das Register gibt die rechte Seite für alle dreißig alten freien Uhrkomponenten
an. Beispielsweise müsste sie an v15 in N25
\(+4a w_{23}(T_{23}-T_{15})\) und in N26
\(+4a[w_{23}(T_{23}-T_{15})+w_{24}(T_{24}-T_{15})]\) betragen.
Dies sind **ungewählte notwendige Ableitungen**, keine vorgeschlagene Reparatur
oder bereits vorhandene Haltekraft. Es wird kein S_comp hinzugefügt; ein realer
zusätzlicher Term müsste auch in allen anderen freien Variationen berücksichtigt
werden. Die v15-Uhr wird nicht nachträglich zu einem gehaltenen Randdatum gemacht.

Die Summe aller alten und neuen Uhrableitungen von ΔS verschwindet exakt durch
die gemeinsame Verschiebungsinvarianz. Das ist eine Wirkungsidentität, kein
abgeleitetes Eichgesetz und keine Auswahl einer Randpräparation. Das Setzen
aller neuen Gewichte auf null macht ΔS null; es liefert keine physisch
präparierte Vakuumfortsetzung und keine Aussage über alle neuen ambienten
Gewichtsableitungen am Nullatom.

## 6. Endlicher Schluss und verbleibende Entscheidung

Der Haupttest setzt alte Stationarität jeweils unter dem ausdrücklich benannten
Kernel voraus. Die negative freie Last ist mit der Forderung unvereinbar, die
gesamte alte stationäre Restriktion unverändert zu erhalten. Andere vollständige
stationäre Fortsetzungen sind damit nicht ausgeschlossen: Nach Anpassung alter
Werte kann E_O ungleich null sein und die neue Last ausgleichen. Eine gemeinsame
exakte Anfangslösung nur ab `{v0,v1,v2,v3}` wird hier weder hergestellt noch
ausgeschlossen. Gemeinsame Konfigurationsdaten an v3 würden seine Randreaktion
oder eine dafür nötige Präparation noch nicht festlegen.

Auch Retardierung und stationäre Variation sind getrennt. Obwohl B[3,23]=0,
enthält die neue Uhrableitung an v3 den Term
`d(Delta q_T3)/dT23 = -4*a*w23`. Die vertauschte gemischte Wirkungsableitung ist
gleich. Das ist kein Nachweis physikalischer Akausalität und keine Prüfung einer
noch nicht spezifizierten retardierten Anfangswertdynamik.

Die vorhandene bedingte Randreduktion betrifft eine Vier-Vorgänger-Kette mit
festen vergangenen Nullgewichten, speziellen F1/F2-Constraints und zusätzlich
festen t_star,w_star. Sie wird nicht auf diese Geometrien übertragen. Der
isolierte Nullatomzweig erhält keinen erfundenen globalen Gewichtimpuls.
Der bereits veröffentlichte kanonische Zusatzapparat wird weder neu gerechnet
noch mit den nativen Vorgeschichtsverträgen gleichgesetzt.

Nach Abschluss dieses endlichen Konsistenztests bleibt eine konkrete
Modellentscheidung: Welche nativen gemeinsamen Anfangsdaten und tatsächlich
geteilten Randrichtungen sollen gelten, und wie werden die aus derselben
Wirkung folgenden Randkovektoren behandelt? Dieser Audit trifft diese Wahl
nicht und rechnet die nächste Stufe nicht vorweg.

## 7. Reproduktion und Quellen

Aus dem Studienroot mit Python ab 3.10 und SymPy 1.14.0:

```sh
python3 -B audit_rand/rand_pruefen.py --check
```

Ohne `--check` werden ausschließlich die beiden eigenen Dateien
`Randregister.json` und `RAND.md` deterministisch erzeugt. Die Prüfung ist
offline; Netzwerk, Quelländerungen und kostenpflichtige Rechnungen sind nicht
erforderlich. Der Quellenfehlbefund wird bei jedem Lauf neu festgestellt.

- [Ursprünglicher Prüfplan](../Pruefplan.md) und [fixierter Nachtrag](../Pruefplan_Nachtrag.md).
- [Originaler Stationaritätssnapshot](../quellen/Stationaritaetsdaten.json.gz).
- [Native Wirkungsimplementierung](../quellen/wirkung_model.py), [Vertrag](../quellen/wirkung_contract.json) und [Herleitung](../quellen/wirkung_Herleitung.md).
- [Vorhandene Randherleitung](../quellen/rand_Herleitung.md) und [Randvertrag](../quellen/rand_contract.json).
- [Gepinnte Herkunft und Git-Identitäten](../Quellen.json).
