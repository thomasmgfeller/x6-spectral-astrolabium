# MTP-001 · Eine ausrechenbare Referenz für den Übergang zur Optik

Die folgende Abbildung ist der neue Vorschlag dieser Prüfung. Sie verwendet das archivierte **atomare Referenzinstrument CST-DUST-COHERENT-BOUNDARY-001**. Die mathematischen Effekte und die Modellphasen folgen aus diesem konkreten Versuch. Die optische Kodierung, die Hilfsmoden und die zusätzlichen Eingangsprüfungen sind Entscheidungen dieser Arbeit. Wir vergleichen bekannte, öffentliche Fälle. Eine vorab unbekannte Naturvorhersage liegt nicht vor.

## 1. Ein kontrollierter Ausschnitt des Modells

Rechengrundlage sind der [Originalplan](original/plan.json) und [Herleitung §§1, 4–6, 8](original/DERIVATION.md). Das Modell benutzt ein eigenes endliches Mass. Neu hinzukommende Ereignisse tragen strikt geordnete Uhren aus $-1,-1/2,0,1/2$ und Gewichte aus $0,1/2$. Ein fester Vorfahr bei $-2$ hat Gewicht null. Die Zahl $n$ der neuen Ereignisse reicht von 0 bis 4. Die 1, 1, 2, 7, 40 mit der jeweiligen Zeitordnung verträglichen transitiven Relationen ergeben mit Uhr- und Gewichtswahl zusammen 921 Datensätze $Y$. Die strikten Uhrmarken sind Teil der Daten. Diese Enumeration ist keine Summe über die Geburtswörter von I1.18.

Unter den normierten Gewichten $q_Y\propto 8^{-n}2^{-\alpha n(n-1)/2}$ gilt für die diagnostische Phase

$$
u_Y=i^{k_g(S_g-1)+k_d\,32S_d}.
$$

Umfasst eine Relation $y\prec x$ genau $k$ innere Ereignisse, hat sie den Koeffizienten $b_k=(1,-9,16,-8)$ für $k=0,1,2,3$ und sonst null. Mit dem Anker gilt $S_g-1=n-\sum b_k$ und $32S_d=-16\sum w_x-8\sum w_x b_k (T_x-T_y)^2$. Die zweite Summe läuft über Relationen. Der Exponent ist auf diesem Gitter ganzzahlig. Die zwei Werte $\alpha=1,2$ und sechs Paare $(k_g,k_d)$ stammen aus dem Plan.

Der Präfix am Schnitt $T=-1/4$ enthält $i=0,1,2$ neue Ereignisse. Sei $p_i$ seine Randwahrscheinlichkeit, $P=\operatorname{diag}(p)$, $r_n$ die Randwahrscheinlichkeit der Endzahl und

$$
W_{in}=\sum_{Y:\,i(Y)=i,\ n(Y)=n} q_Y u_Y,\quad v_i=\sum_n W_{in}.
$$

Zwei Auslesen aus dem Archiv ergeben die drei mal drei Matrizen

$$
A_{ij}=\overline v_i v_j,\quad (B_n)_{ij}=\overline{W_{in}}W_{jn}/r_n,\quad B=\sum_n B_n.
$$

A fragt nach dem Erfolg einer einzigen kohärenten Endprojektion über alle Endzahlen. B summiert die Erfolgswahrscheinlichkeiten der fünf separaten Endzahlprojektionen. Die Ausgänge dieser fünf Projektionen sind bei B zusammengefasst. Mit Cauchy-Schwarz gilt $0\le A\le B\le P$. Tatsächlich gilt für jedes $z$ zuerst $|\sum_n\sum_i W_{in}z_i|^2\le\sum_n|\sum_i W_{in}z_i|^2/r_n$. Auf jede feste Endzahl angewandt begrenzt dieselbe Ungleichung dies durch $\sum_Y q_Y|z_{i(Y)}|^2$.

**Kontrolle.** [kern.py](kern.py) rekonstruiert alle Eingaben aus dem historischen Plan und den angegebenen Formeln, einschliesslich der vollständigen Relationen durch Abschluss und Deduplikation. Das Programm liest keine Ergebnistabelle. In einem leeren Arbeitsordner erhält es nur den Plan und den neuen Code. Erst der [Vergleichsprüfer](../review/rang.py) liest die [Originaldaten](original/event_functionals.json). Er prüft beide komplexen Erfolgsmatrizen, Komplementmatrizen, Normierungen, 420 Hauptminoren und 768 Paare von Ereignissen. Exakte rationale Real- und Imaginärteile trennen die Rangberechnung von numerischen Toleranzen.

## 2. Isometrische Kompression für eine feste Einstellung

Wenn $P_i$ die drei orthogonalen Präfixprojektoren und $\psi$ der jeweilige Modellzustand sind, bilden $P_i\psi/\sqrt{p_i}$ ein Orthonormalsystem. Es definiert eine Isometrie $J$ vom dreidimensionalen Pfadraum in den Historienraum. Damit gilt je festem Schnitt und Modellfall

$$
s=(\sqrt{p_0},\sqrt{p_1},\sqrt{p_2})^T,\quad
E_X=J^\dagger E_X^{\rm historisch}J=P^{-1/2}XP^{-1/2},
\quad \langle s|E_X|s\rangle=\mathbf 1^\dagger X\mathbf 1 .
$$

Alle drei $p_i$ sind positiv. Die Orientierung folgt aus der Antilinearität im ersten Argument. Die Gewichtssumme über die **ganze** Matrix einschliesslich der Kreuzterme ist entscheidend. Die drei Pfade stehen für die normierten Projektionen auf die Präfixklassen. Sie tragen weder 921 Einzelhistorien noch 55 Milliarden unabhängige kohärente Zustände. Vollständig erhalten sind die angegebenen Effekte auf diesem Unterraum, auch für komplexe Superpositionen. Ein Zustand nach der Messung oder eine wiederverwendbare Folge von Instrumenten erfordert weitere Daten.

Die [historische Negativkontrolle](original/negative_controls.json) liefert $D_+=\frac1{10}\begin{pmatrix}4&-2\\-2&1\end{pmatrix}$. Der Erfolg hat Wahrscheinlichkeit $1/10$. Die erste Diagonale dividiert durch diese Erfolgswahrscheinlichkeit ist **4**. Sie kann keine Klickwahrscheinlichkeit sein. Für einen Gesamterfolg null ist selbst diese Normierung verboten.

## 3. Wie viele aufgelöste optische Moden sind nötig?

Vorausgesetzt sind ein einzelnes Photon, drei mögliche Eingangsmoden, weitere Eingänge im Vakuum, eine feste verlustfreie Isometrie pro Einstellung, eine ausgelesene Rang-eins-Mode je Ausgang und exakte Gültigkeit auf dem ganzen dreidimensionalen Eingangsraum. Zuerst gilt eine feste eindeutige Zuordnung jedes Ausgangs zu genau einem Ergebnis. Zusätzliche Zufallsquellen, klassisch wechselnde Messbasen und Zeitmultiplex sind hier ausgeschlossen. Eine elektrische Kanalzahl folgt erst nach der Wahl der Auslesetechnik.

Für eine vollständige Messung mit Effekten $F_j$ sind genau $\sum_j\operatorname{rank}F_j$ Ausgänge nötig. Jeder Klick liefert eine Matrix $w^\dagger w$ vom Rang höchstens eins. Das beweist die Untergrenze. Faktorisiere umgekehrt $F_j=V_j^\dagger V_j$ mit genau so vielen Zeilen und staple die Faktoren. Wegen $\sum F_j=I$ ist das Ergebnis eine Isometrie, die sich unitär ergänzen lässt. Das ist eine endliche Naimark-Dilatation. Kongruenz durch $P^{-1/2}$ erhält Rang und Positivität.

| Auswertung | Effekte vor Kongruenz | Zwei Fälle mit $k_g=k_d=0$ | Übrige zehn Fälle |
|---|---|---:|---:|
| Nur A | $A,P-A$ | 3 | 4 |
| Nur B | $B,P-B$ | 5 | 6 |
| A und B verschachtelt | $A,B-A,P-B$ | 5 | 7 |
| A und B mit nachgelagerter Zufallszuordnung | dieselben Zielgrössen | 3 | 4 |
| Endzahl bei Erfolg aufgelöst | $B_0,\ldots,B_4,P-B$ | 7 | 8 |

Die exakten Rangfolgen für $A,P-A,B,P-B,B-A$ sind $(1,2,3,2,2)$ und $(1,3,3,3,3)$. Für nur ein festes bekanntes Eingangssignal gäbe es die Untergrenze nicht. Jeder einzelne vorgegebene Dreiervektor von Wahrscheinlichkeiten ist durch passende Aufteilung eines Strahls darstellbar.

**Auch andere gemeinsame binäre Gruppierungen helfen im direkten Fall nicht.** Rang eins von A erzwingt für die vier gemeinsamen Effekte vor der Kongruenz $uA,(1-u)A,B-A+uA,P-B-uA$ mit $0\le u\le1$. Der Fall $u=1$ scheitert an der negativen ersten Diagonale des letzten Terms. Bei $0<u<1$ benötigen die zehn nichttrivialen Fälle mindestens $1+1+3+2=7$ Modi. Bei Nullphase ist $u=0$ durch den Erwartungswert an $\mathbf 1$ erzwungen.

**Vier Ausgänge mit vorher festgelegter Zufallsregel.** Schreibe $R^\dagger R=P-A$ mit unabhängigen Zeilen. Auf dem Träger existiert ein $0\le L\le I$ mit $B-A=R^\dagger L R$. Wähle eine invertierbare Auswahl von Spalten $R_J$ und setze $L=(R_J^{-1})^\dagger (B-A)_{JJ}R_J^{-1}$. Die Gleichheit auf dem ganzen Raum folgt aus $\ker R\subseteq\ker(B-A)$. Diagonalisiere $L=U\operatorname{diag}(\lambda)U^\dagger$. Neben einer A-Zeile genügen die Zeilen von $U^\dagger R$, jeweils auf die Pfadbasis umgerechnet. Klick $k$ in diesen Zeilen wird mit Wahrscheinlichkeit $\lambda_k$ als zweites und sonst als drittes Ergebnis gewertet. Der rohe Port bleibt gespeichert. Bei reinem Mittelwertvergleich ist die feste Gewichtung nach $\lambda_k$ rauschärmer als eine zusätzliche Zufallsziehung. Das ergibt keine direkt beobachteten ganzzahligen Ereignisse der neuen Kategorien.

Drei Ausgänge würden eine quadratische unitäre Matrix und somit kommutierende klassisch nachbearbeitete Effekte erzwingen. Das Kriterium $AP^{-1}B=(AP^{-1}B)^\dagger$ scheitert exakt für alle zehn nichttrivialen Fälle. Drei genügen bei Nullphase. Die Aussage betrifft eine feste Isometrie mit nachfolgender Verarbeitung. Sie gilt nicht für klassisch zufällig wechselnde Messbasen.

## 4. Was diese Kompression ausschliesst

1. **Keine feste Messung für alle Kopplungen unter derselben Pfadidentifikation.** Bei festem $\alpha$ ist $E_A(0,0)=|s\rangle\langle s|$ ein Projektor. Jeder gemeinsam messbare Effekt muss damit kommutieren, weil seine gemeinsamen Teilwirkungen auf dem Projektor bzw. seinem Komplement getragen werden. Die übrigen Rang-eins-Effekte haben $0<\langle s|E_A|s\rangle<\mathrm{tr}(E_A)$. Ihre Strahlen sind weder parallel noch orthogonal. Die Eingangsisometrie $J$ des ursprünglichen Instruments hängt selbst von der Phase ab. Ein rekonfigurierbares Netz je Fall bleibt erlaubt.
2. **A und alle einzelnen Endzahlen lassen sich nicht gemeinsam messen.** Die Strahlen der fünf Rang-eins-Effekte $E_{B_n}$ sind jeweils vom Strahl von $E_A$ verschieden. Der Prüfer zeigt dies über $\operatorname{rank}(A+B_n)=2$. Jeder positive gemeinsame Teil unter zwei solchen Wirkungen ist null. Damit müsste $E_A\le I-E_B$ gelten. Der erste Diagonaleintrag von $P-B-A$ ist jedoch strikt negativ. Diese Unvereinbarkeit gilt für beliebige gemeinsame POVM auf diesem Eingangsraum. Die beiden Auswertungen sind getrennt zu fahren.
3. **Keine Gleichsetzung mit einem beliebigen Zwei-Photonen-Gatter.** Sechs räumlich und intern vollständig bestimmte Einphotonenmoden haben sechs Basiszustände. Bei zwei ununterscheidbaren Photonen sind es 21 Besetzungen, darunter sechs Doppelbelegungen. Passive verlustfreie Optik wirkt dort durch die symmetrische zweite Potenz der Modenunitären. Sie liefert keine beliebige 21-dimensionale Unitäre. Schwellenklicks mit Verlust unterscheiden Doppelbelegung und Einzelverlust im Allgemeinen nicht.

## 5. Ausführung und Gegenproben

[kompiler.py](kompiler.py) zerlegt jede Spaltenisometrie durch benachbarte Zweimodenrotationen. Die [48 Listen](Netze.json) und die [zwölf Zahlmessungen](Zahlnetze.json) verwenden nullbasierte Modenindizes. Eingangsphasen in Radiant zuerst anwenden, danach für jedes Tupel $(i,j,t,a,b)$ in Listenreihenfolge den Block

$$
\begin{pmatrix}x&-\overline y\\y&\overline x\end{pmatrix},\quad
x=e^{ia}\cos t,\quad y=e^{ib}\sin t.
$$

Die Gatterlisten beziehen sich auf den Analysator. Die Präparation von $s$ oder der Prüfzustände ist eine eigene Operation. Die Listen sind ideale Matrizen und enthalten keine Spannungen, Ausrichtungswerte oder Chip-Fertigungsdaten. Keine Kalibrierung aus Testdaten. Die numerische Toleranz $10^{-11}$ gilt ausschliesslich für Software. Der Prüfer rekonstruiert die gesamte Unitäre und alle komprimierten Effekte neu.

**Trennende Eingänge.** Je Einstellung dienen die drei Basiszustände und je Paar $i<j$ die Superpositionen $(|i\rangle+|j\rangle)/\sqrt2$ und $(|i\rangle+i|j\rangle)/\sqrt2$ zur Rekonstruktion. Für den komplexen Test ist $\mathrm{Im}\,E_{ij}=(E_{ii}+E_{jj})/2-p_{+i}$. Eine komplexe Konjugation des gesamten Analysators bleibt für reelle Eingänge unsichtbar. Bei $\alpha=1,(k_g,k_d)=(0,1)$ ergibt der Test auf den Pfaden 0 und 1 für A **0,427141139** statt **0,276763256** beim konjugierten Modell. Dies ist eine ausgewählte, nachgerechnete Diagnose, keine verblindete Messung.

**Quantitative Dreimodengrenze.** Für $K=[E_A,E_B]$ folgt aus Rang höchstens zwei, Spurfreiheit und Antihermitizität $\|K\|^2=\sum_{ij}|K_{ij}|^2/2$ in Operatornorm. In den zehn Fällen liegt die Norm strikt zwischen 0,05523 und 0,08521. Kommutierende Effekte $F,G$ erfüllen $\|K\|\le\|E_A-F\|+\|E_B-G\|$, indem man beim Aufspalten des Kommutators $E_B$ und $F$ um $I/2$ zentriert. Stimmen alle 18 Testwahrscheinlichkeiten bis auf $\delta$ überein, liegt pro Effekt der Fehler in Operatornorm höchstens bei $(1+4\sqrt2)\delta$. Die Diagonalen weichen höchstens um $\delta$ und Real- bzw. Imaginärteile der Nebendiagonalen je um höchstens $2\delta$ ab. Die maximale absolute Zeilensumme liefert die Behauptung. Deshalb muss eine feste Dreimodenauslese mindestens eine der 18 Wahrscheinlichkeiten um **mehr als 0,00414** verfehlen.

Diese Zahl ist eine Modelltrennschranke. Sie ist keine zugesicherte Gerätetoleranz. Im Labor müssten maximale Abweichung plus simultane Unsicherheit einschliesslich Systematik und der Abweichungen der Präparation darunterliegen. Aus der Schranke folgt weder ein Quantenvorteil noch die Widerlegung klassischer Wellenoptik.
