# Mathematische Randantwort: feste rationale Einschließung

## Ergebnis des vereinbarten Laufs

Die neue Rechnung führt den [veröffentlichten Anschlussvertrag](../quellen/vorstudie/Anschlussvertrag.md) unter dem vor der Auswertung festgehaltenen [Prüfplan](../Pruefplan.md) und der gesonderten [Implementationsfestlegung](../Implementationsfestlegung.md) aus.

| Gegenstand | Ergebnis |
| --- | ---: |
| Unveränderte Archivfälle | 32 |
| Eingeschlossene Antwortkomponenten | 1.280, je ein 4×10-Block |
| Vorab festgelegte 4×4-Minoren | 32 |
| Uniform zertifizierter Rang vier | 24 Fälle |
| Offene Minoren | 8 Fälle |
| Neue Bildschnitte | 0 |
| Neue Nullstellensuchen oder Parameterpunkte | 0 |
| Neumann-Terme je Fall | Genau neun: M⁰ bis M⁸ |
| Festes internes Rundungsgitter | 2^(−256) |
| Exakte Residuen-Jacobian/Hessian-Eintragsvergleiche | 26.944 |

**Alle Fälle mit m=22,...,27 erhalten `UNIFORM_RANK_FOUR`. Alle acht Fälle mit m=20,21 bleiben `OPEN`.** Das gilt jeweils für N25/N26 und heavy/light. Die zwölf zertifizierten heavy-Minoren sind negativ; die zwölf zertifizierten light-Minoren sind positiv. Ein nullhaltiges Intervall beweist keinen Rangdefekt und keinen singulären Parameterpunkt. Die offenen Fälle werden mit denselben festen Daten und ohne nachträgliche Verbesserung des Verfahrens berichtet.

Die Zeilen des Zielblocks sind `p_y0,p_y1,p_y2,p_y3`. Seine Spalten sind unverändert

```text
y7,y8,y9,y10,w7,w8,w9,w10,tau,W.
```

Der einzige geprüfte Minor verwendet die ersten vier dieser Spalten. Eine alternative Minorwahl wurde nicht durchgeführt.

## 1. Verbindliche Quellen und unveränderte Boxen

Ausgangspunkt ist der veröffentlichte Commit `c33e9d85711ee13654dcc49cbf4957b2d3f1df43`. Das vollständige 102-Dateien-Vorstudienpaket liegt unter `quellen/vorstudie/` und wird vor jedem Zahlenlauf anhand seiner vollständigen Dateimitgliedschaft und sämtlicher Manifesthashes geprüft. Die Verweise auf ursprüngliche Vorkonditionierer und Normen im Antwortregister sind relativ zum neuen Paketstamm angegeben. Die Dateiliste im Quellenregister benennt ihre Einträge relativ zum dort ausgewiesenen Vorstudienverzeichnis.

Die ursprünglichen Zentren, rationalen Vorkonditionierer A, ursprünglichen Radien D und schon zertifizierten Kontraktionsschranken q stammen aus dem ursprünglichen Zertifikatsregister. Ihre exakte Übereinstimmung mit den in der Kovektorstudie verwendeten Daten wird erneut geprüft. Als q wird ausdrücklich das dort gespeicherte `contraction_upper` verwendet, also die schon zertifizierte rationale äußere Schranke mit 18 Dezimalstellen, nicht die gröbere ursprüngliche 14-stellige Berichtsausgabe.

Die Werteboxen sind ausschließlich die bereits nach fünf Schritten vorliegenden vollständigen Boxen der Kovektorstudie. Der Prüfer kontrolliert die fünf vorhandenen Schrittlisten, ihre Reihenfolge, monotone Radien, Wurzelerhaltungsstatus und endgültigen Koordinaten sowie alle strikten Ordnungsabstände und das feste Nullstratum. Der gesamte Quellen-Replay reproduziert die ursprünglichen Zertifikate und die vorhandenen Bildschnitte. Die Antwortrechnung fügt keinen Schritt hinzu.

Die beiden verbindlichen Hashes lauten:

```text
Pruefplan.md
318099ba239af992ecaca7f957e287261664759b90bc923dcfb66081fcf4f257

Implementationsfestlegung.md
08d694af1a467b2db2564347fcf9873523aee32e122c635a0a165772c9fd2792
```

Die Ergänzung legt lediglich eine feste auswärts gerichtete rationale Einschließungsarithmetik fest. Sie ändert keine wissenschaftlichen Eingaben, ursprünglichen Boxen, Termzahlen, Minorwahl oder Statusregel und wurde vor der ersten numerischen Antwortauswertung festgehalten.

## 2. Vollständige Hessianblöcke und richtige Zeilenabbildung

Für die volle skalierte Wirkung

\[
Q(y,w)=19\sum_jw_j+\sum_{i\prec j}\kappa_{ij}w_j(y_j-y_i)^2
\]

werden sämtliche benötigten Hessianblöcke direkt aus den Paarbeiträgen aufgebaut. Die freien Variablen z stehen in der ursprünglichen Reihenfolge: zuerst alle freien Uhren, danach alle freien Gewichte. Ihre Anzahlen sind k=16 und l=12 für N25 beziehungsweise k=17 und l=13 für N26. Die 18 Randargumente stehen in der Reihenfolge der Vorstudie. Alle Uhren sind entweder frei oder gehalten; nur die vier festen Nullgewichte sind kein zusätzlicher Variationsplatz.

Für einen Paarbeitrag mit d=y_j−y_i sind die nichtverschwindenden zweiten Ableitungen

```text
H_yi,yi += 2 kappa_ij w_j,
H_yj,yj += 2 kappa_ij w_j,
H_yi,yj = H_yj,yi += −2 kappa_ij w_j,
H_yi,wj = H_wj,yi += −2 kappa_ij d,
H_yj,wj = H_wj,yj +=  2 kappa_ij d.
```

Die Gewichts-Gewichts-Blöcke verschwinden. Auch bei einem festen Nullgewicht bleibt die entsprechende Uhr in allen anderen Paarbeiträgen enthalten. Terminaluhr tau und y7 bleiben vor der Auswertung verschiedene Koordinaten.

Die ursprünglichen Residuen sind **nicht** der Gradient in derselben Reihenfolge. Sie lauten

\[
F=(Q_w,-Q_y/2)=L\nabla_zQ,
\qquad
L=\begin{pmatrix}0_{l\times k}&I_l\\-I_k/2&0_{k\times l}\end{pmatrix}.
\]

Daher gilt

\[
J=LH_{zz},\qquad H_{zz}^{-1}=J^{-1}L.
\]

Der Prüfer vergleicht jeden einzelnen Eintrag des direkt aufgebauten Hessians nach dieser Zeilenpermutation und Skalierung mit der unveränderten ursprünglichen Jacobianimplementierung. Insgesamt stimmen 26.944 Intervalleinträge exakt überein. Das setzt J nicht stillschweigend mit H_zz gleich. Der formale allgemeine Zusammenhang und die Strukturidentitäten werden zusätzlich im Theorieaudit hergeleitet.

## 3. Neumann-Reihe mit ursprünglichem q und ursprünglichen Radien

Für jedes tatsächliche J auf der zertifizierten Box setze

\[
E=I-AJ,\qquad M_{\rm true}=D^{-1}ED.
\]

Die ursprüngliche radiusgewichtete Schranke erfüllt `||M_true||_infinity <= q < 1`. Die neue exakte rationale Auswertung auf der vorhandenen engeren Box wird außerdem mit demselben q verglichen. Ihr möglicherweise kleinerer Normwert wird im Register dokumentiert, aber **nicht** zur Verbesserung des Restes eingesetzt.

Es gilt mit genau neun Termen

\[
J^{-1}=D\left[\sum_{k=0}^{8}M_{\rm true}^k+R_E\right]D^{-1}A,
\qquad
\|R_E\|_\infty\le\beta=\frac{q^9}{1-q}.
\]

Die Reihenfolge der Faktoren ist wesentlich: A steht rechts vom inversen Neumannfaktor. Mit den vier frühen Uhrzeilen I und zehn festgelegten Spalten B erhält man

\[
C_{\rm true}=H_{Iz}D,\qquad
V_{\rm true}=D^{-1}A L H_{zB},
\]

\[
R_{IB}=\frac{H_{IB}-C_{\rm true}
\left[\sum_{k=0}^{8}M_{\rm true}^k+R_E\right]V_{\rm true}}{38}.
\]

Diese direkte Auswertung der benötigten rechten Seiten ist algebraisch dieselbe festgelegte Inversenformel. Es wird keine zusätzliche Randantwortmatrix außerhalb des vereinbarten 4×10-Zielblocks berechnet.

## 4. Feste dyadische Rundung und komponentenweiser Rest

Das durchgehend vorgegebene Gitter ist h=2^(−256). Für jedes rationale Intervall [a,b] wird mit ganzen Zahlen

\[
\operatorname{round}([a,b])=
[h\lfloor a/h\rfloor,h\lceil b/h\rceil]
\]

gebildet. Jede Rundung wird auf Einschließung geprüft. Die Matrizen M,C,V und B0=H_IB werden nach ihrem vollständigen exakten rationalen Aufbau eintragsweise einmal gerundet. Ein Matrixprodukt verwendet die exakte Summe aller Intervallprodukte des jeweiligen Eintrags und rundet **erst diese vollständige Dot-Summe** nach außen. Die Implementierung verwendet äquivalente ganzzahlige Gitterkoordinaten; innerhalb der Dot-Summe findet keine Gleitkommarechnung statt.

Die genaue Reihenfolge ist

```text
T0 = V,
Tk = round(M T(k−1)), k=1,...,8,
S8 = T0+...+T8,
K = round((B0−round(C S8))/38).
```

Die Addition der neun dyadischen Matrizen erfolgt exakt. Induktiv enthält jedes Tk den tatsächlichen Term M_true^k V_true, weil Multiplikation und Rundung einschließen. Ein möglicherweise größerer Normwert der gerundeten Matrixbox M ändert die ursprüngliche Schranke für die tatsächliche Matrix nicht.

Für jede benötigte Antwortkomponente gilt

\[
|(C_{\rm true}R_EV_{\rm true})_{ij}|
\le \|C_{i,:}\|_1\,\beta\,\|V_{:,j}\|_\infty.
\]

Die Normen verwenden jeweils den maximalen absoluten Intervallendpunkt der gerundeten, daher weiterhin einschließenden Matrizen C,V. Der vollständige Ausdruck wird exakt rational berechnet, durch 38 geteilt und danach einmal nach oben auf h gerundet:

\[
\varepsilon_{ij}=\operatorname{ceil}_{h}
\left(\|C_{i,:}\|_1\frac{q^9}{1-q}\|V_{:,j}\|_\infty/38\right).
\]

Das Ergebnisintervall lautet `K_ij + [-epsilon_ij,+epsilon_ij]`. Der symmetrische Rest erfasst auch das Vorzeichen des subtrahierten Schurterms korrekt. Die Größe epsilon, ihre exakte rationale Vorstufe, sämtliche Normwerte und die neun Termhashes stehen im Register.

## 5. Genau ein festgelegter Minor je Fall

Aus den fertigen Antwortintervallen werden ausschließlich die vier späten Uhrspalten y7,y8,y9,y10 gewählt. Ihre Determinante wird über alle 24 Permutationen mit dem festgelegten Leibniz-Ausdruck eingeschlossen. Jedes Produkt und die abschließende Summe bleiben vollständig rational; es gibt dabei keine Zwischenrundung, Pivotstrategie, alternative Minorwahl oder Boxunterteilung.

Ein positiver oder negativer Determinantenbereich ist ein gleichmäßiger Nichtnullnachweis für jedes ursprüngliche gehaltene Parameter-Tupel. Da der Zielblock vier Zeilen besitzt, folgt daraus Rang genau vier dieses 4×10-Blocks. Ein nullhaltiger Bereich bleibt `OPEN`.

| Archivfamilie | m=20,21 | m=22,...,27 | Vorzeichen der zertifizierten Minoren |
| --- | --- | --- | --- |
| N25 heavy | Zwei OPEN | Sechs UNIFORM_RANK_FOUR | Negativ |
| N25 light | Zwei OPEN | Sechs UNIFORM_RANK_FOUR | Positiv |
| N26 heavy | Zwei OPEN | Sechs UNIFORM_RANK_FOUR | Negativ |
| N26 light | Zwei OPEN | Sechs UNIFORM_RANK_FOUR | Positiv |

Die vollständigen rationalen Endpunkte aller 1.280 Antwortkomponenten und aller 32 Determinanten sind die Primärdaten. Kürzere Dezimalanzeigen im Register sind nach außen gerundet. Es wurden keine zusätzlichen Versuche unternommen, um die acht offenen Fälle nach Kenntnis des Ergebnisses zu schließen.

## 6. Unabhängigkeit, Reproduktion und Dateien

Der neue Hauptprüfer verwendet deklariertermaßen die gepinnte ursprüngliche rationale Intervallklasse und die ursprüngliche Residuen-/Jacobianroutine. Die Hessianassemblierung, Zeilenabbildung, feste Neumann-Auswertung, gerichtete ganzzahlige Matrixarithmetik und Leibniz-Determinante sind neu implementiert. Die unabhängige Rolle verwendet einen getrennten Rechenweg; deren abgeschlossener Vergleich wird im Integrationsnachweis geführt.

Vom neuen Paketstamm aus lautet der gewöhnliche lesende Aufruf:

```sh
python3 -B audit_intervalle/antwort_pruefen.py
```

Der Standardaufruf prüft Quellen und Vertragsdateien und reproduziert sämtliche Register bytegleich. Nur `--write` erzeugt Register. `--source-root` kann den Pfad zum unveränderten Vorstudienpaket explizit setzen. Optimierung mit `-O` wird abgelehnt, damit alle exakten Assertions aktiv bleiben.

- [Antwortregister](Antwortregister.json): alle rationalen Antwort- und Determinantenintervalle, feste Leibniz-Terme, Normen, Reste, Matrixhashes und Herkunftsdaten.
- [Zusammenfassung](SUMMARY.json): Ergebniszählung und Beweisgrenzen.
- [Quellenregister](Quellen.json): vollständige Dateiprüfsummen der Vorstudie und deklarierte Codewiederverwendung.

## 7. Bedeutung und Grenzen

Die 24 positiven Rangentscheidungen betreffen die formalen Ableitungen der lokalen offenen Fortsetzung des vollständig stationären Wirkungsproblems. Ein aktuell einelementiges gehaltenes Parameterintervall wird dadurch nicht zu einem tatsächlich zugelassenen Variationsbereich erweitert. Ein sechs-dimensionaler physikalischer Lösungsraum wird aus zehn Argumenten und vier Reaktionen nicht gefolgert.

Die festgehaltene positive Skala übersetzt rohe Uhrargumente und Kovektoren in native Einheiten. Für den reinen frühen/späten Uhrblock gilt die Transformation mit den entsprechenden Faktoren 1/s auf beiden Seiten; sein 4×4-Minor wird mit dem positiven Faktor s^(−8) skaliert. Nullfreiheit und Rang bleiben bei derselben positiven Skala erhalten. Eine numerische Wahl von s findet nicht statt.

Die sechs alten Modifikationen des Paarkerns bleiben Modellannahmen. Der Lauf erfasst nur dieselben 32 `archived_pairs`-Archivfälle und acht diskrete Terminalgewichte. Er zertifiziert weder Zwischenwerte noch einen Grenzübergang. Strukturidentitäten des stationären Randproblems begründen keine Retardierung oder physikalische Rückwärtswirkung.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation NOT_PROVED.**
