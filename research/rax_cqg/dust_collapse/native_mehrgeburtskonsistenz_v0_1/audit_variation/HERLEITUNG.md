# Vollständige Variation der beiden Gewichtungsvarianten

Stand: 8. Dezember 2026. Quellenpin:
`e02a0df9b43ae70808d640923b0e4f65336d8b6c` nach PR #461.

**Algebraische Prüfung: PASS. Identifikation des archivierten Paargewichtskerns
mit dem reinen geometrischen BD-Kernel: FAIL_GEOMETRIC_KERNEL_IDENTIFICATION.**
Diese beiden Ergebnisse sind ausdrücklich verschieden. Der negative
Quellenvergleich wurde nicht durch Ändern eines Quellwerts behoben. Der
[ursprüngliche Prüfplan](../Pruefplan.md) bleibt erhalten; der transparente,
vor diesen Ergebnisrechnungen fixierte [Nachtrag](../Pruefplan_Nachtrag.md)
legt die beiden jetzt getrennt untersuchten Varianten fest.

Für beide Varianten gilt ein enger Ausschluss: Eine vollständig unveränderte
alte stationäre N23-Belegung kann unter den beibehaltenen alten freien
Uhrgleichungen nicht mit den vorhandenen positiven N25-/N26-Geburten fortgesetzt
werden. Dabei muss die alte Stationarität stets für **dieselbe** Variante
vorausgesetzt werden. Der Audit überträgt keine alte Archivlösung auf den
reinen BD-Kernel und beweist keine neue stationäre Lösung.

## 1. Wirkung und Operatorwahl

Der [gepinnten Originalquelle](../quellen/wirkung_model.py) und ihrem
[Wirkungsvertrag](../quellen/wirkung_contract.json) wird die endliche Form

\[
\Gamma_x[T]=\frac12\left[B(T^2)_x-2T_x(BT)_x+T_x^2(B1)_x\right],
\qquad S_C=-\frac12\sum_x w_x(1+\Gamma_x[T])
\]

entnommen. Die Originalmodule werden nicht ausgeführt; sie importieren weitere
historische Module. Der neue Prüfer implementiert die Produktidentität selbst
und vergleicht sie mit der unabhängig assemblierten Paarwirkung

\[
S_C=-\frac12\sum_xw_x
-\frac a4\sum_{i\prec j}w_j c_{(i,j)}(T_j-T_i)^2.
\]

Das Tupel `(i,j)` hat die Reihenfolge Vergangenheit, Zukunft; der Matrixeintrag
lautet `B[j,i]=a*c_(i,j)`. Der gemeinsame Parameter a ist strikt positiv.
Die gemeinsame Diagonale −a hebt sich in Γ exakt auf. Für den Archivkern
wird damit keine unabhängig gemessene oder archivierte Diagonale behauptet.

Die Varianten lauten:

| Variante | Konkrete Gewichtung |
|---|---|
| `pure_BD` | Aus den offenen Ordnungsintervallen rekonstruierte Schichtwerte 1,−9,16,−8 und sonst 0. Dies ist die Operatorwahl des originalen Wirkungsvertrags. |
| `archived_pairs` | Sämtliche tatsächlich im Snapshot gespeicherten Paargewichte. Ihre Verwendung in derselben Γ-Form ist eine ausdrücklich bezeichnete algebraische Rekonstruktion, keine Gleichsetzung mit dem unmodifizierten BD-Modell. |

Für N23, N25 und N26 werden beide vollständigen Wirkungen gespeichert. Der
Prüfer importiert weder den Ordnungsprüfer noch den Root-Prüfcode. Die
Intervallzahlen werden auch hier direkt aus den Originalrelationen bestimmt;
Nullgewichtspunkte bleiben dabei Bestandteile der Ordnung.

## 2. Die sechs alten Abweichungen bleiben sichtbar

An genau sechs verschiedenen alten Paaren stimmen die gespeicherten Gewichte
nicht mit der geometrischen BD-Vorschrift überein. Alle sechs offenen
Intervalle sind leer. Die Abweichungen treten in jeder der drei Ordnungen
identisch auf, insgesamt also an 18 Einträgen.

| Paar | Archivgewicht | Reiner BD-Wert | Differenz |
|---|---:|---:|---:|
| (15,16) | 99999999999/100000000000 | 1 | −1/100000000000 |
| (16,18) | 99999999999/100000000000 | 1 | −1/100000000000 |
| (17,18) | 99999999999/100000000000 | 1 | −1/100000000000 |
| (18,7) | 99999999999/100000000000 | 1 | −1/100000000000 |
| (22,7) | −81/8 | 1 | −89/8 |
| (22,21) | 101 | 1 | 100 |

Mit `D_O=S_archived_pairs−S_pure_BD` ergibt die vollständige Rechnung

\[
\begin{aligned}
D_O={}&\frac{a}{4\cdot10^{11}}\bigl[
w_{16}(T_{16}-T_{15})^2+w_{18}(T_{18}-T_{16})^2\\
&\qquad+w_{18}(T_{18}-T_{17})^2+w_7(T_7-T_{18})^2\bigr]\\
&+\frac{89a}{32}w_7(T_7-T_{22})^2
-25a w_{21}(T_{21}-T_{22})^2.
\end{aligned}
\]

Dies sind geerbte Daten, keine neuen Kopplungen oder numerischen Fits. Die
vollständig expandierten Polynome für alle drei Ordnungen stehen im
[Variationsregister](Variationsregister.json). Sie erfüllen exakt

\[
D_{25}=D_{26}=D_{23}=D_O.
\]

### Stationarität darf nicht zwischen den Varianten übertragen werden

Die alte freie Uhr v15 tritt nur im ersten der sechs Sonderpaare auf. Daher

\[
\partial_{T_{15}}D_O
=-\frac{a}{2\cdot10^{11}}w_{16}(T_{16}-T_{15})<0
\]

unter a>0, w16>0 und T16>T15. Die Relation `15≺16` sowie die strikt positiven
w16-Untergrenzen in beiden archivierten N23-Familien werden separat aus den
Originaldaten bestätigt. Der positive-Lücken-Nachweis benutzt keinen
Intervallmittelpunkt und keinen numerischen Rest einer alten Gleichung.

Falls eine Belegung `E_T15^archived_pairs=0` erfüllt, folgt unter diesen
Voraussetzungen `E_T15^pure_BD>0`. Sie kann also nicht gleichzeitig für beide
vollständigen Wirkungen stationär sein. Das ist eine bedingte Konsequenz der
exakten Wirkungsdifferenz. Eine alte Stationarität wird hier nicht neu anhand
einer Box berechnet oder als gegebenes Ergebnis auf die andere Variante
übertragen.

## 3. Vollständige Mehrgeburtswirkung

Die Originalrelationen bestätigen, dass O={v0,…,v22} ein Anfangsideal ist.
Die Fortsetzungsmengen sind Z25={v23,v24} und Z26={v23,v24,v25}. Alte
Intervalle und alte Koeffizienten bleiben **innerhalb jeder Variante**
unverändert. Alle neu hinzukommenden Koeffizienten stimmen zwischen den
beiden Varianten überein.

Die vollständige Differenzwirkung ist deshalb

\[
\Delta S=-\frac12\sum_{z\in Z}w_z
-\frac a4\sum_{z\in Z}\sum_{i\prec z}
w_z c_{(i,z)}(T_z-T_i)^2.
\]

Der zweite Summand enthält auch sämtliche neuen-neuen Beziehungen:

| Erweiterung | Neue-neue Paare | Beitrag zur Wirkung |
|---|---|---|
| N25 | (23,24), Koeffizient 1 | −a w24(T24−T23)²/4 |
| N26 | (23,25),(24,25), beide Koeffizient 1 | −a w25[(T25−T23)²+(T25−T24)²]/4 |

Die volle Polynomsubtraktion bestätigt

\[
\Delta S_{\rm archived\_pairs}=\Delta S_{\rm pure\_BD}.
\]

Diese Gleichheit der **Erweiterungswirkungen** repariert weder den
fehlgeschlagenen Vergleich der vollen Kerne noch die unterschiedlichen
Stationaritätsvoraussetzungen des alten Blocks.

## 4. Alle alten und neuen Variationszeilen

Für jeden alten Ort k ergibt die vollständige Differentiation

\[
\Delta E_{T_k}=\frac a2\sum_{z\in Z}w_zc_{(k,z)}(T_z-T_k),
\qquad \Delta E_{w_k}=0.
\]

Es werden alle 46 alten Uhr- und alle 46 alten Gewichtszeilen der beiden
Erweiterungen geprüft. Die Zahlen verschiedener Zeilen sind:

| Alte Richtungen | Frei | Gehalten |
|---|---:|---:|
| Uhren | 30 | 16 |
| Gewichte | 22 | 24 |

Jede Zeile wird für **beide** Operatorvarianten gerechnet: 60/32
Uhrprüfungen und 44/48 Gewichtsprüfungen. Das sind 184 Prüfungen von
92 verschiedenen alten Zeilen, keine zusätzlichen Geometrien. Die
vollständigen Ergebniszeilen beider Varianten stimmen exakt überein.

Die 24 gehaltenen Gewichtszeilen enthalten acht Zeilen an den festen
Nullatomen v15,v17,v20,v22 über beide Erweiterungen. Ihre Ableitungen sind
polynomiale Kontrollen der ambienten Wirkung. Im isolierten Nullstratum
wird keine freie infinitesimale Gewichtsvariation angenommen. Daraus wird
auch keine physikalische Randkraft abgeleitet. Die Uhrvariationen an diesen
Orten bleiben nach dem vorgegebenen Vertrag frei.

Die neuen Gleichungen werden vollständig gespeichert, einschließlich der
oben genannten neuen-neuen Terme:

| Erweiterung | Neue freie Uhren und Gewichte | Neue gehaltene Uhren und Gewichte |
|---|---|---|
| N25 | v23 | v24 |
| N26 | v23,v24 | v25 |

Die gehaltenen terminalen Originaldaten werden für alle zugehörigen
Archivzustände mitgeführt. Ein gespeicherter Wirkungsgradient ist noch
keine erfüllte Gleichung; insbesondere werden die gehaltenen Terminalzeilen
nicht nachträglich als freie Nullbedingungen verlangt.

Für alte gehaltene Uhren zeigt sich ebenfalls eine Last. Beispielsweise
ergibt v3 in N25 `−4a w23(T23−T3)`, in N26
`−4a[w23(T23−T3)+w24(T24−T3)]`. Diese Zeile ist eine Randreaktion,
kein zusätzlicher freier Ausschlusszeuge. Das Register führt neben
`Delta E_T` die entgegengesetzte Größe für die vorhandene bedingte
Orientierung `p_support=−dS` auf. Diese formale Orientierung ist keine
Herleitung eines physischen Randimpulses.

## 5. Exakter Ausschluss an der weiterhin freien Uhr v15

In der vollständigen Erweiterungswirkung sind die nichtverschwindenden
neuen Koeffizienten an v15 ausschließlich −8. Die tatsächlichen Relationen
rechtfertigen positive Lücken `delta_z=T_z−T15>0`. Daraus folgen

\[
\Delta E_{T_{15}}^{N25}=-4a w_{23}\delta_{23}<0,
\]

\[
\Delta E_{T_{15}}^{N26}
=-4a\bigl(w_{23}\delta_{23}+w_{24}\delta_{24}\bigr)<0.
\]

Die neuen Gewichte sind strikt positiv. Der jeweilige gehaltene Terminalort
hat an dieser Zeile Koeffizient null. Die Beiträge beider N26-Zwischengeburten
haben dasselbe Vorzeichen und können sich nicht aufheben. Die positiven
Lücken sind Platzhalter für tatsächliche Ordnungsbedingungen; es wird keine
unabhängige freie Wahl aller physikalischen Lücken behauptet.

Die Zeile wird aus der vollständigen symbolischen Ableitung, aus der
Koeffizientensumme und zusätzlich durch die exakte zentrale Differenz der
quadratischen Differenzwirkung kontrolliert. Voraussetzung bleibt die
ursprüngliche freie Gleichung `E_T15^old=0` in derselben Variante. Bei
unverändertem alten Feld erfüllt die erweiterte Wirkung diese Gleichung
dann nicht mehr. „Eingefroren“ bezeichnet die alten Werte, nicht ein
nachträgliches Halten ihrer bisher freien Variationen.

Beide Erweiterungen erhalten deshalb für beide benannten Varianten das
Urteil `EXCLUDED_UNDER_FROZEN_OLD_STATIONARY_HISTORY_CONTRACT`.
Eine ungewählte kompensierende Zusatzwirkung müsste an diesen weiterhin
freien Richtungen die entgegengesetzte Last liefern. Das legt weder einen
physikalischen Mechanismus noch einen neuen Randvertrag fest; hier wird
keine solche Wirkung gewählt.

## 6. Rohbrücke einschließlich der Kettenregel

Die ausdrücklich definierte algebraische Rohpolynom-Normierung lautet

\[
R(y,w)=\sum_x w_x\left[19+\sum_{i\prec x}c_{(i,x)}(y_x-y_i)^2\right].
\]

Mit `s=sqrt(2/(19a))` und `T=s*y` gilt für jede volle Wirkung beider Varianten

\[
S(T(y),w)=-\frac{R(y,w)}{38}.
\]

Für die hier definierten Rohresiduen
`G_raw,k=−(1/2)partial R/partial y_k` und
`D_raw,k=partial R/partial w_k` ergeben sich

\[
\partial_{y_k}S(T(y),w)
=s\,\partial_{T_k}S\big|_{T=sy}
=\frac{G_{{\rm raw},k}}{19},
\]

\[
\partial_{w_k}S\big|_{T=sy}=-\frac{D_{{\rm raw},k}}{38},
\qquad \Gamma_k[T(y)]+1=\frac{D_{{\rm raw},k}}{19}.
\]

Jeder dieser drei Brückentypen wird an 74 Orten pro Variante geprüft,
insgesamt 148 Mal. Die alten Erweiterungszeilen werden zusätzlich direkt
in Rohkoordinaten verglichen. Der Name `G_raw` bezeichnet hier dieses
Wirkungsresiduum, keinen retardierten Green-Operator. Die Definition ersetzt
keine Quellenprüfung einer möglicherweise anders benannten historischen
Residualkonvention.

Die positive gemeinsame Skala ist kein Fit und keine neue physikalische
Uhrenkalibrierung. Insbesondere bleibt auch die kleine alte
Stationaritätsdifferenz erhalten:

\[
\partial_{y_{15}}D_O(T(y),w)
=-\frac{w_{16}(y_{16}-y_{15})}{19\cdot10^{11}}.
\]

## 7. Formale Nullkontrolle und Grenzen

Setzt man alle neuen Gewichte formal auf null, verschwinden ΔS und alle
alten Uhrlasten; auch die neuen Uhrableitungen verschwinden. Die neuen
ambienten **Gewichtsableitungen** verschwinden dagegen nicht identisch.
Sie werden ausdrücklich gespeichert. Die Einschränkung einer Wirkung auf
w=0 und ihre Gewichtsdifferentiation sind hier verschiedene Operationen.
Der Test konstruiert keine physische Vakuumpräparation und setzt am isolierten
Nullatom keine freien Dichtegleichungen voraus.

Der Ausschluss betrifft nur den festgelegten vollständigen alten stationären
Block, die vorhandenen positiven Geburten und unveränderte freie Richtungen
ohne neue Kompensationsquellen. Er schließt angepasste stationäre
Fortsetzungen, anders begründete Randverklebungen oder eine gemeinsame
Lösung ab dem kleineren Ideal `{v0,…,v3}` nicht aus. Eine solche Lösung und
eine native retardierte Anfangswertdynamik werden hier nicht hergeleitet.
Die zukünftigen Beiträge zu Wirkungsgradienten sind kein Nachweis physischer
Akausalität. Die vorhandene kanonische Zusatzapparatur bleibt eine getrennte
bedingte Referenz und wird nicht erneut gerechnet.

## 8. Reproduktion

Im Verzeichnis `audit_variation` reproduziert

```bash
python3 -B variation_pruefen.py --check
```

das vollständige Register lesend. Der Aufruf ohne Option ist ebenfalls
lesend; `--write` regeneriert ausdrücklich die Datei. Verwendet wird
SymPy 1.14.0. Alle Quelldateien des Root-Manifests werden nach Größe,
SHA256 und Git-Blob-SHA1 kontrolliert; beide fixierten Prüfplandigests
werden geprüft. Das Ergebnis enthält außerdem den Hash des Prüfers.

Der Quellenidentifikationsfehler bleibt als eigener Status erhalten.
PASS bezeichnet die überprüfte Algebra und Reproduktion der nach dem
Nachtrag offen getrennten Varianten. Physischer Materietransfer und
Klassifikation bleiben nicht nachgewiesen, P3 bleibt **HOLD**, acht
Pilotradien und 60 Prüfpunkte **NOT_RUN**. Arealradius und physikalische
Massenkalibrierung werden nicht bestimmt.
