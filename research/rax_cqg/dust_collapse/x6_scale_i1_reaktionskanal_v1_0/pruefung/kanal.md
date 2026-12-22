# I1.12 · Kann ein einziges Signal beide Endreaktionen übertragen?

## 1. Vom Schnitt zur Ableitung

Der [ursprüngliche Schnittterm](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/pruefung/Nachweis.md) ergänzt die auf zwei induzierten Ordnungen separat berechneten Wirkungen. Mit Δ für die Differenz zwischen gemeinsam und getrennt gezählten Intervallen ist er

$$
 S_{\partial}=-\sum_{ij}\left[g\,\Delta a_{ij}+\tfrac12 w_j\Delta c_{ij}(t_j-t_i)^2\right].
$$

Wir trennen ausschliesslich die maximalen, unvergleichbaren Enden ab. Kein Ende kann ein Zwischenereignis eines Stammpaars sein. Deshalb ändern sich im Stamm keine Intervallzahlen. Die sechs Sonderkopplungen bleiben unberührt. Es fehlen nur Paare zu den Enden. Die Geometrie hängt bei fester Ordnung von keiner Uhr ab. Der Einzelterm $-19w_j/2$ gehört zum abgetrennten Teil und fällt in der Schnittdifferenz weg. Die Ableitung der wieder zusammengesetzten Wirkung [S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) liefert für jedes Ende separat

$$
 \Pi_j=-w_j\sum_i c_i^j(t_j-t_i),\qquad
 \partial_{t_i}\Pi_j=w_j c_i^j.
$$

Die Ableitung wird **vor** Wahl einer Lösungsfamilie gebildet. Wir setzen am offenen Rand weder $\Pi_j=0$ noch $F_j=0$. Bei einem Ende gibt es genau einen zeitkonjugierten Impuls. Bei zwei Enden ist die Arbeitsform

$$
 \Pi_A\,dt_A+\Pi_B\,dt_B=(\Pi_A+\Pi_B)\,dT+(\Pi_A-\Pi_B)\,du,
 \qquad t_A=T+u,\quad t_B=T-u.
$$

Beschränkt man die Auslese von Anfang an auf $du=0$, sieht man nur die Summe. Damit ist der Differenzimpuls weder bestimmt noch beseitigt. Die separate Frage nach allen sieben Lasten der ursprünglichen offenen Variante A wird [hier](gesamt/rand.md) behandelt.

**Kriterium.** Im Sinn von [I1.11](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/pruefung/rand.md) soll bei festen Endzeiten und festen Hilfszuständen die Änderung beider Ausgangsimpulse durch dieselbe veränderliche reelle Grösse gehen. Bei differenzierbarer Kopplung hat die Antwort dann Rang höchstens eins. Wir erlauben im Ausschlusstest sogar einen beliebigen stetigen Sender und eine beliebige eindeutige Auswertung, die ausser dem reellen Wert keine mitveränderten Daten erhält. Ein zeitlich aufgelöstes Signal mit Gedächtnis wäre ein anderes Modell.

## 2. Zwei zulässige Anschlüsse derselben Vorbereitung

Wir verwenden die [offenen Gleichungen und Endklasse](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md) mit $N=26$ vor Teilung und $s=+1$. Der unveränderte Stamm hat 25 Orte. Beide Enden haben Gewicht $h=2^{-21}$. A besitzt die direkten Eltern 11, 13, 23, 24. In der Kontrolle D1 hat B dieselben Eltern. In D2 hat B nur 23 und 24. Insbesondere stellt die Vereinigung beider Vergangenheiten noch immer die ursprüngliche Vergangenheit dar. Neuzählen der Zwischenereignisse ergibt die folgenden und sonst nur verschwindende Einträge.

| Ende | 4 | 5 | 6 | 11 | 13 | 19 | 21 | 22 | 23 | 24 | Summe |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A, auch B in D1 | 0 | 0 | −8 | 1 | 1 | −8 | 16 | −8 | 1 | 1 | −4 |
| B in D2 | 16 | 16 | 16 | 0 | 0 | −8 | 16 | −8 | 1 | 1 | 50 |

Der Minor der Spalten 6 und 11 der zwei Zeilen ist −16. Das beweist den Rang zwei bei virtueller Einspannung. Der folgende Nachweis lässt alle 35 Gleichungen mitreagieren. Die [Klassifikation](spalten/rang.md) aller Ordnungen ist davon unabhängig.

Die Eingaben sind $m,D,a,s,W$. Es gilt $|a|\le A_0=1{,}5\cdot10^{-9}$ und $|W-2049|\le W_0=0{,}01$. Wir behandeln zusätzlich **jedes** $|u|\le1/128$ einzeln. Das ist ein bewiesenes Teilintervall, keine postulierte allgemeine Grenze. Die Mittelzeit T wird mit den übrigen Feldern gelöst. In den 22 geschlossenen Reaktionszeilen (alle Stammorte ausser 8, 9, 10) wird gegenüber dem gemeinsamen Zeitwert nur

$$
 h(c_i^A-c_i^B)u
$$

addiert. Die 13 Gleichungen $F=0$, die vorgegebenen Anfangsreaktionen, der Bezug der Quellen und die beiden Steller bleiben erhalten. Es wird kein zusätzliches Gerät angekoppelt. Die Gewichtsschranken $0<w_i<1$ ausser an den festgelegten Nullquellen und alle strikten Zeitordnungen werden für die gesamte Familie geprüft. An 8, 9, 10 wird mit $X_i=w_it_i$ gerechnet. Beide Endspalten sind dort null.

### Rechenbeweis

[kanal.py](kanal.py) verwendet die ursprünglichen Gleichungsgeneratoren des Archivs. Für $H=0$ wird der affinen Basis eine Korrektur x hinzugefügt. In jeder Box wird $\Phi=x-PH$ als Selbstabbildung mit Kontraktionsschranke unter 0,055 in einer gewichteten Maximumsnorm bestätigt. Aus $I-\Phi_x=PH_x$ folgt die Invertibilität beider quadratischer Faktoren. Damit ist der Fixpunkt tatsächlich stationär, innerhalb der Box eindeutig und glatt von den Eingaben abhängig. Für das Gegenbeispiel ist keine globale Eindeutigkeit ausserhalb dieser Box nötig. Die relative Uhr trägt im Code den Index −50. So bleibt sie von den Hilfsquellen des Differenzprüfers getrennt.

Für jede äussere Koordinate k lösen wir $Y=\Phi_xY+\Phi_k$. Zu einem vorgeschlagenen Tangentenwert $Y_0$ werden positive Radien R gesucht. Komponentenweise muss

$$
 |\Phi_k+\Phi_xY_0-Y_0|+|\Phi_x|R<R
$$

auf der ganzen Box gelten. Die Ableitung der affinen Basis wird hinzugerechnet. Alle entscheidenden Ungleichungen verwenden Brüche, die protokollierten Ganzzahlintervalle sind nach aussen gerundet. Näherungen dienen nur der Wahl von Zentren, Vorfaktoren und Radien.

**Gleiche Vorbereitung.** Zum Vergleich D2 minus D1 bei identischen fünf Daten und identischem u verwenden wir den [Differenzprüfer](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb6692324fb4fff98e638d45f45fc620d414ca79/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/vergleich.py). Er zieht die beiden Systeme nach Verschiebung auf denselben Ursprung voneinander ab. Weil die Abbildung quadratisch ist, ist die Sekante exakt die Ableitung am Mittelpunkt. Eine komponentenweise Resteinschliessung liefert folgende nach aussen erweiterte Bereiche in Einheiten $10^{-15}$.

| Modus | D | Änderung von Uhr 3 | Änderung von Gewicht 19 |
|---|---|---:|---:|
| L | 1938,81 bis 1948,07 | [−93 777, −91 535] | [−18 879, −18 128] |
| B | 1901 bis 2050 | [−94 232, −91 930] | [−18 355, −17 665] |
| U | 1940,9995 bis 1941,002 | [−92 542, −91 921] | [−18 741, −18 312] |

Hier dürfen die gelösten Mittelzeiten verschieden sein. Das ist ein Vergleich stationärer Geschichten. Er gibt keine Richtung der Verursachung vor.

## 3. Andere Probe mit exakt festgehaltenen Endzeiten

Wir bleiben nun **innerhalb** von D2, halten m und u fest und variieren erlaubte Vorbereitungen. Mit $C_j=\sum_i c_i^j$, $b_j=\sum_i c_i^j t_i$ und $\ell_j=\Pi_j/h=b_j-C_jt_j$ gilt bei festem u

$$
 \Delta_3=\det\frac{\partial(T,\ell_A,\ell_B)}{\partial(D,a,W)}
 =\det\frac{\partial(T,b_A,b_B)}{\partial(D,a,W)}.
$$

Die Zeilenoperation erfolgt vor der Intervallauswertung. Ein direktes Intervallprodukt der nahezu parallelen Rohzeilen würde durch die mehrfach eingehende T-Zeile die Aussage verlieren. $T_D$ ist überall positiv. Auf einer Fläche mit festem T liefert die Elimination von D den Faktor $\Delta_2=\Delta_3/T_D$ für die Ableitung von $(\ell_A,\ell_B)$ nach $(a,W)$. Für die physikalisch im Modell definierten Impulse ist die Determinante $h^2\Delta_2$.

| m | untere Schranke $T_D$ | $10^{16}\Delta_3$ | $10^{12}\Delta_2$ | Abstand von $D_0$ höchstens |
|---|---:|---:|---:|---:|
| L | 0,0044738 | [8 846 100, 8 847 805] | [197 728, 197 767] | 0,00006 |
| B | 0,0002889 | [571 343, 571 497] | [197 711, 197 765] | 0,00091 |
| U | 0,0044589 | [8 802 123, 8 803 998] | [197 400, 197 446] | 0,00006 |

Sei $D_0$ die Mitte des jeweiligen D-Intervalls, $T_0=T(D_0,0,2049)$ bei vorgegebenem u. Für das ganze Quadrat $v=a/A_0$, $z=(W-2049)/W_0$ mit $|v|,|z|\le1$ gibt es genau ein D auf diesem Zweig, das $T=T_0$ ergibt. Aus Monotonie und Zwischenwertsatz folgt dies, da

$$
 |D-D_0|\le\frac{A_0\sup|T_a|+W_0\sup|T_W|}{\inf T_D}
$$

kleiner als die halbe Breite des D-Intervalls bleibt. Beide Uhren stehen also tatsächlich bei $T_0\pm u$. Die Anpassung von D beschreibt eine Vergleichsfläche, kein kausales Verfahren zur Präparation und keine nachträgliche Kalibrierung des Gesetzes.

**Sogar endliche Unterschiede.** Die Ableitungen der drei Zeilen sind über den ganzen konvexen Quader eingeschlossen. Die entlang einer geraden Verbindung zweier Eingaben gemittelte Matrix liegt in denselben komponentenweisen Intervallen. Auch für diese Matrix ist die Determinante positiv, weil wir unabhängig eingeschlossene Einträge verwenden. Die Abbildung auf $(T,\ell_A,\ell_B)$ ist damit im Quader injektiv. Bei identischen Endzeiten eliminiert man die Differenz in D in der ersten Zeile. Man erhält für jede Sekante $\delta\ell=M(\delta v,\delta z)^t$ mit

$$
 M_{jk}=s_k\left(b_{j,k}-b_{j,D}\,T_k/T_D\right),\qquad
 k=a,W,\quad (s_a,s_W)=(A_0,W_0).
$$

Dabei sind die Einträge auf der rechten Seite die **vor** der Elimination gemittelten Ableitungen. Für $\det M$ gilt das Intervall $A_0W_0\Delta_2$. Bei D1 sind die Zeilen identisch und die W-Antwort ist strikt positiv. Dort beträgt der Rang genau eins, auch wenn die beiden Impulse bei $u\ne0$ um einen konstanten Betrag versetzt sind.

### Ein Paar mit derselben ersten Reaktion

Vom Zentrum aus gehe man zu $v=1$. Weil $M_{12}>|M_{11}|$ und $M_{12}>0$ ist, gibt es genau ein z mit unverändertem $\Pi_A$. Für diese Sekante gilt

$$
 z=-M_{11}/M_{12},\qquad \delta\ell_B=-\det M/M_{12}.
$$

Damit ist für D2 in jedem Modus $-3{,}71\cdot10^{-17}<\delta\Pi_B<-3{,}69\cdot10^{-17}$. Bei D1 beträgt die Änderung exakt null. Die erste Reaktion entspricht bei festen Zeiten bis auf konstante Skalierung und Versatz der alten Endspalte **am aktuellen Stamm**. Die separat gelöste alte Geschichte wird hier nicht als identisch vorausgesetzt.

## 4. Wie viel verliert ein beliebiges stetiges skalares Signal?

Wir messen den maximalen absoluten Fehler über beide Impulse und das ganze normierte Quadrat, bei jeweils festem m und u. Der Sender darf das ganze Feld kennen. Die Auswertung darf auf diese Fläche abgestimmt sein. Diese Erleichterungen machen den Ausschluss stärker. Es handelt sich um einen mathematischen Vergleich mit beliebiger Genauigkeit, ohne Messrauschen.

**Untergrenze.** Auf dem Quadratrand nimmt ein stetiger reeller Sender an mindestens einem Paar gegenüberliegender Punkte denselben Wert an. Die Differenz zwischen dem Wert an einem Punkt und seinem Gegenpunkt wechselt beim Umlauf über die halbe Grenze das Vorzeichen. Das Paar hat Abstand 2 in der Maximumsnorm. Mit

$$
 d_-=A_0W_0\inf\Delta_2,\quad d_+=A_0W_0\sup\Delta_2,\qquad
 K=\max_k\sum_{j=1}^2\sup|M_{jk}|
$$

gilt $\|M^{-1}\|_\infty\le K/d_-$ über die explizite Inverse. Daher kann dieselbe Ausgabe nicht beide Endimpulse an beiden Punkten mit einem Fehler kleiner als $h d_-/K$ treffen. Die Schranken verwenden jeweils die äusseren Intervallgrenzen.

**Obergrenze.** Der Sender gebe $r=\ell_A-\ell_B$ weiter. An zwei Punkten mit gleichem r sind beide Reaktionsänderungen gleich. Der Betrag jeder normierten Änderung ist $|\delta v|\det M/(M_{12}-M_{22})$. Weil $|\delta v|\le2$, erreicht die Mitte zwischen kleinstem und grösstem Wert auf jeder kompakten Niveaumenge einen maximalen Fehler von höchstens $h d_+/\inf(M_{12}-M_{22})$. Die zweite Komponente folgt aus r. Die Auswertung lässt sich sogar stetig wählen. r wächst streng mit z und ist in v je Modus streng monoton. Somit bilden die zulässigen v je r ein Intervall mit stetigen Endpunkten, z ist dort eindeutig und stetig. Entlang dieses Intervalls fällt $\ell_A$ streng mit v. Das ist eine Informationsschranke, kein unabhängig verfügbarer Mechanismus zur Bildung von r.

Über alle drei Modi gilt für den bestmöglichen gleichmässigen Fehler pro festem m und u

$$
 7{,}39\cdot10^{-18}<E_*<7{,}41\cdot10^{-18}.
$$

Die jeweils benutzten engeren oberen und unteren Grenzen unterscheiden sich relativ um weniger als 0,1 Prozent. Bei Beschränkung auf das Signal $\Pi_A$ allein liegt der optimale Fehler zwischen $3{,}69\cdot10^{-17}$ und $3{,}71\cdot10^{-17}$. Die Untergrenze folgt auf der zentralen Niveaulinie von $v=-1$ bis $v=1$, die Obergrenze wieder durch die Mitte des Wertebereichs. Weder die Zahl der übertragbaren Bits noch eine experimentelle Nachweisgrenze ist hier festgelegt.

## 5. Folgerung für die Einzelregel

S1 bestimmt die Randarbeit für eine gegebene Ordnung. Sie schreibt keine Invarianz beim Wechsel auf eine andere Ordnung vor. D2 erfüllt sogar die Erhaltung des Gesamtgewichts und der Vereinigung der beiden Vergangenheiten. Die Kopplung eines einzelnen veränderlichen Signals ist somit kein allgemeiner Satz dieser Randwirkung. Das widerlegt keine besondere Apparatur aus I1.11. Der [Summenvergleich](spalten/rang.md) und die gesonderte Untersuchung der relativen Zeit geben hinreichende Zusatzbedingungen. Die Entstehung einer solchen Bedingung im physikalischen Aussenraum bleibt offen. P3 bleibt auf HOLD.
