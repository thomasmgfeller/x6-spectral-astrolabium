# Parallele Erweiterung bei festgehaltenen alten Feldern

## Voraussetzungen

Die alten Ordnungen und alle alten stationären Daten bleiben bestehen. Die Zeitgleichungen an $I=\{3,\dots,n-2\}\setminus\{8,9,10\}$ bleiben Pflicht. Die Reaktionen an den übrigen alten Zeiten dürfen sich ändern. Die neuen Ereignisse sind maximal und paarweise unvergleichbar. Jedes erhält ein Vorgängerideal $S_z$ im alten Archiv, eine als Randwert wählbare Zeit $T_z$ strikt oberhalb aller eigenen Vorgängerzeiten und ein freies Gewicht $0<w_z<1$.

Für $i\in S_z$ gilt $b_{iz}=\beta(|\mathrm{Fut}(i)\cap S_z|)$ mit $\beta=(1,-9,16,-8,0,\ldots)$. Ausserhalb von $S_z$ sei $b_{iz}=0$. Der Zusatz zur Wirkung ist genau

$$
-\frac12\sum_z w_z F_z(T_z),\qquad F_z(T)=19+\sum_i b_{iz}(T-t_i)^2 .
$$

Alte Intervalle verändern sich dabei nicht. Die zusätzlichen Bedingungen sind

$$
F_z(T_z)=0,\qquad \Delta J_i=\sum_z w_z b_{iz}(T_z-t_i)=0\quad(i\in I).
$$

Der neue Rand hat die Reaktionen $J_z=-w_z F'_z(T_z)/2$. Bei freier neuer Zeit müsste zusätzlich $J_z=0$ gelten. Ein vorgeschriebener Wert für $J_z$ wäre eine andere Randaufgabe.

## Klassifikation der Wurzeln

Die 22 S1-Boxen stammen aus den ganzzahligen Zentren von Zeugen.json mit Einheit $10^{-72}$ und Koordinatenradius $10^{-64}$. Der Prüfer ruft für sie die Originalfunktionen kopplungen und fall aus kontrollweg.py mit den geprüften Eingabebytes direkt auf. Für 30 weitere Boxen in Zentren_neu.json ist der zertifizierte Radius $10^{-58}$ aus der Vorgängeruntersuchung Voraussetzung. Die Negativkontrolle bei N26, Endzeit 8,45 mit $w_6<0$ bleibt ausgeschlossen. Für die folgenden Aussagen genügt jeweils die Zeitbox.

Man fügt alle alten Orte nach aufsteigender Anzahl ihrer Vorgänger ein. Jedes bisher erzeugte Ideal bleibt erhalten. Zusätzlich nimmt man seine Vereinigung mit dem aktuellen Ort genau dann auf, wenn sämtliche Vorgänger enthalten sind. Induktion über die Ortsliste ergibt sämtliche 470 bzw. 506 Ideale einschliesslich des leeren.

Für ein nichtleeres Ideal sei $m=\max_{i\in S}t_i$. Mit $x=T-m$ gilt $F=Ax^2+2Bx+C$ und

$$
A=\sum_i b_i,\qquad B=\sum_i b_i(m-t_i),\qquad C=19+\sum_i b_i(m-t_i)^2,\qquad D=B^2-AC.
$$

In diesen Summen genügen die Indizes aus $S$. Verschiebt man jede alte Zeit um höchstens $R$, so verschiebt sich $m$ um höchstens $R$, auch bei einem Wechsel des Maximierers. Die aus den Mittelpunkten berechneten Werte haben daher Fehlerschranken

$$
e_B=2R\sum_i|b_i|,\qquad
e_C=4R\sum_i |b_i|(m-t_i+R),\qquad
e_D=e_B(2|B|+e_B)+|A|e_C.
$$

Alle 25’216 nichtleeren Kombinationen von Box und Ideal erfüllen $|D|-e_D>0{,}397$. Für $A=0$ liefert die lineare Gleichung eine positive Wurzel genau bei $BC<0$. Sonst gibt es bei negativem $D$ keine reelle Wurzel. Bei positivem $D$ und $AC<0$ gibt es eine positive Wurzel. Bei $AC>0$ sind beide Wurzeln positiv genau für $AB<0$. Sämtliche nötigen Vorzeichen sind auf ihren Boxen getrennt. Da an einer Wurzel $(F'/2)^2=D$ gilt, ist in jedem betrachteten Fall mit freiem Gewicht eine freie neue Zeit unmöglich. Das leere Ideal liefert $F=19$.

## Maximalpunktargument

Für 1’744 Kombinationen mit $7\in S$ oder $n-1\in S$ bleiben folgende Möglichkeiten. Jede aufgeführte Kombination hat genau eine zulässige Wurzel.

| Boxen | Maximale Elemente von $S$ | $b_7$ |
|---|---|---:|
| S1 N25 mit $10^6d=1971$ oder $2099$ | $9,24$ | $16$ |
| alle 23 N26-Boxen | $7,25$ | $1$ |
| zusätzlich S1 N26 mit $10^6d=2001$ | $10$ | $-8$ |

In 51 Boxen verbietet $\Delta J_7=0$ jeden dieser Typen, da die Zeiten strikt steigen und die Gewichte positiv sind. Enthält die Vereinigung der verbleibenden Ideale einen inneren Ort, wähle darin einen maximalen inneren Ort $i$. Keiner seiner Nachfolger kann jetzt ein Randort sein. Die Orte 8, 9 und 10 hätten 7 bereits erzwungen, der Endort ist ausgeschlossen und 0, 1, 2 sind keine Nachfolger innerer Orte. Also ist $i$ in jedem ihn enthaltenden Ideal maximal. Seine Beiträge haben sämtlich $b_i=1$ und damit $\Delta J_i>0$. Folglich bleiben nur die leere Menge und die drei Anfangsabschnitte von $0,1,2$. Nur $S=\{0,1\}$ liefert eine zulässige Zeit $(\sqrt{161}-1)/8$.

In der Ausnahmebox braucht jede Erweiterung über solche Anfangskopien hinaus beide Sondertypen. Schreibe $X=\downarrow\{10\}$ und $Y=\downarrow\{7,25\}$. Mit den Gesamtgewichten $W_X,W_Y$ und den eindeutigen Zeiten $T_X,T_Y$ folgt

$$
W_Y/W_X=8(T_X-t_7)/(T_Y-t_7).
$$

Nur diese Typen können 8, 9, 10 oder 25 enthalten. Daher müssen die Änderungen $\Delta J_8,\Delta J_{10},\Delta J_{25}$ strikt positiv und $\Delta J_9$ strikt negativ sein. Bei 18 ist $b_{18,X}=0$ und $b_{18,Y}=-9$. Es bedarf weiterer positiver Beiträge. Da die alte Zukunft von 18 genau aus 7, 8, 9 und 10 besteht, muss ein weiterer neuer Ort direkt auf 18 folgen. Wegen $T_Y<t_{10}$ scheitert die stärkere Forderung, alle neuen Zeiten oberhalb sämtlicher alten Zeiten zu wählen.

## Positives Zertifikat

Für die Ausnahmebox gibt es 112 Ideale mit einer und drei Ideale mit zwei zulässigen Zeiten. Die 20 ausgewählten Spalten stehen als Liste SUPPORT in kompensation.py. Ihre Erzeuger und die Näherungswerte in Millionsteln wurden numerisch gesucht. Der Prüfer bestätigt jede Zeit durch entgegengesetzte strikte Vorzeichen auf beiden Seiten eines rationalen Intervalls der Breite $10^{-40}$. Die Vorzeichen gelten für die ganze alte Box. Die Abstände zu allen Vorgängern sind positiv. Auch $F'/2$ ist auf dem gesamten jeweiligen Intervall von null getrennt.

Die 19 inneren Zeilen mit Einträgen $b_{iz}(T_z-t_i)$ und eine zusätzliche letzte Einsenzeile bilden die Matrix $\widehat M$. Die Normierung $\sum_z w_z=1$ wählt eine Lösung der homogenen inneren Gleichungen. Für die rationale Mittelpunktmatrix $M$ wird $A=M^{-1}$ exakt berechnet und durch $AM=1_{20}$ kontrolliert. Mit $r=10^{-40}/2$ ist jede absolute Zeilensumme von $\widehat M-M$ durch $e_i=(R+r)\sum_z|b_{iz}|$ beschränkt, die letzte durch null. Deshalb gilt

$$
\|A(\widehat M-M)\|_\infty\le q=\max_j\sum_i|A_{ji}|e_i<2{,}61\cdot10^{-36}.
$$

Die Neumann-Reihe beweist Invertierbarkeit. Für den letzten Einheitsvektor $u$ und $w_0=Au$ erhält man

$$
\|\widehat M^{-1}u-w_0\|_\infty\le\frac{q}{1-q}\|w_0\|_\infty<2{,}46\cdot10^{-36}.
$$

Damit liegen alle Gewichte strikt zwischen $3{,}45\cdot10^{-9}$ und $0{,}942$. Alle 20 Beträge $|J_z|$ überschreiten $3{,}5\cdot10^{-9}$. An sämtlichen sieben alten Randzeiten ändern sich in dieser Lösung die Reaktionen. Vier neue Orte liegen oberhalb von 18. Die Spalten 10 und 18 erhalten direkte Links von 18, die Spalten 19 und 20 enthalten 18 tiefer in ihrer Vergangenheit. Keine der 20 Vergangenheiten ist exakt die alte Vorgängermenge von 18.

Die 20 Reaktionsspalten sind affin unabhängig und ihre konvexe Hülle enthält null im Innern von $\mathbb R^{19}$. Für diese Auswahl sind alle 20 erforderlich. Eine globale Minimalzahl folgt daraus nicht. Beliebig viele endliche Kopien lassen sich durch positives Aufteilen eines Gewichts hinzufügen. Die Rechnung zeigt Existenz für gemeinsam angepasste Randdaten. Sie gibt keine lokale Auswahlregel für die hinzugefügten Orte, keine Aussage zur dynamischen Stabilität und keine Fortsetzung bei neu festgehaltenen Randreaktionen.

## Zusatzbedingung einer erneuten globalen S2-Rollenerkennung

Der ursprüngliche Test roles aus versuch.py nimmt die geordneten Anfangsorte $(0,1,2)$ und die Steller $(3,7)$ entgegen. Die Sonde $q=22$ ist der eindeutige direkte Nachfolger von 1 mit Elternmenge $\{1,17,20\}$. Der Test verlangt unter anderem genau einen direkten Nachfolger von $q$ ausserhalb von $\{7\}$. Im alten Graphen ist das 21. Die alten Links bleiben bei jeder parallelen Erweiterung erhalten. Soweit der Test seine früheren Schritte weiterhin besteht, ist 22 damit noch immer die eindeutig bestimmte Sonde. Ein zusätzlicher direkter Nachfolger von 22 schliesst das Bestehen des Tests aus.

In der Ausnahmebox ergeben sich alle folgenden Fälle. Gezählt werden die verschiedenen Ideale mit mindestens einer zulässigen Nullstelle des neuen $F_z$.

| $(b_{22},b_{21})$ | Ideale | Wurzeln | Beitrag zu $(\Delta J_{22}+9\Delta J_{21})/w_z$ je Spalte |
|---|---:|---:|---|
| $(0,0)$ | 64 | 67 | $0$ |
| $(-9,1)$ | 13 | 13 | $9(t_{22}-t_{21})$ |
| $(16,-9)$ | 4 | 4 | $-65(T_z-t_{21})+16(t_{21}-t_{22})$ |
| $(0,-8)$ | 1 | 1 | $-72(T_z-t_{21})$ |
| $(1,0)$ | 33 | 33 | $T_z-t_{22}$ |

Die zweite Zeile ist negativ wegen $t_{22}<t_{21}$. In der dritten Zeile gehört immer 23 oder 24 zum Ideal. Daher gilt $T_z>6{,}45$ und mit $5{,}13<t_{22}<t_{21}<5{,}23$ ist auch dieser Beitrag negativ. Die vierte Zeile gehört allein zu $Y$ und ist strikt negativ. Jede nichttriviale Erweiterung enthält mindestens ein $Y$. Positive Beiträge sind mithin zwingend, und sie kommen ausschliesslich aus der fünften Zeile. Alle diese Ideale haben 22 als maximales Element.

Somit verletzt **jede nichttriviale verträgliche Erweiterung der Ausnahmebox** die globale S2-Rollenerkennung. Die 20-spaltige Lösung enthält drei direkte Nachfolger von 22 in den Spalten 7, 9 und 14. Mit festgehaltenen alten Rollen darf die Rechnung dennoch verwendet werden. Ein weiterer Test, der sich auf den ursprünglichen Teilgraphen beschränkt, würde ein anderes Verfahren definieren.

Die Kopien mit $S=\{0,1\}$ bleiben im globalen S2-Test strukturell zulässig. Als neue direkte Nachfolger allein von 1 haben sie die Elternmenge $\{1\}$. Sie erfüllen kein Auswahlkriterium für die Sonde und ändern keine weiteren verwendeten Eltern- oder Kindermengen. Das gilt für jede endliche Anzahl solcher Kopien. Der Test der Rollen allein entscheidet weder über die zusätzliche Randzuweisung noch über den Umgang mit gleichen Uhren in der separaten Auswahlregel.
