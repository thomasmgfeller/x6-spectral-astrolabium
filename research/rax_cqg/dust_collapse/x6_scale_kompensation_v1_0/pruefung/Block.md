# Beliebig grosse endliche Blöcke nach Leser 18

**Satz.** Unter den Annahmen von #580 ist auch eine simultane Erweiterung um einen nichtleeren endlichen Block $Y$ ausgeschlossen, wenn jeder neue Ort dieselbe **alte** Vergangenheit $S$ mit $18\in S$ hat. Die innere Ordnung von $Y$ ist beliebig. Vorausgesetzt sind eine alte stationäre N25- oder N26-Lösung als Anfangsideal, unveränderte alte Felder, Rollen, Quellen, Kopplungen und Pflichtgleichungen sowie ausschliesslich gewöhnliche S1-Zusatzterme. Alle neuen Uhren sind frei, streng ordnungserhaltend, alle neuen Gewichte frei und strikt positiv. Alte Randreaktionen an $R=\{0,1,2,8,9,10,T\}$ mit $T=N-1$ dürfen sich ändern.

**Beweis.** Schreibe $k_i=|\{j\in S:i\prec j\}|$, $m_z=|\{y\in Y:y\prec z\}|$. Für $i\in S$ liegen genau $k_i+m_z$ Punkte zwischen $i$ und $z$. Mit $\beta=(1,-9,16,-8,0,\ldots)$ ist der Zuwachs der alten Zeitreaktion

$$
d_i=\sum_{z\in Y}\beta(k_i+m_z)w_z(t_z-t_i).
$$

Für $i\notin S$ ist $d_i=0$. Die alten Pflichtgleichungen verlangen $d_i=0$ für alle $i\notin R$.

**Falls $8\in S$**, liegt von der Kette $8\prec9\prec10$ ein Anfangsstück der Länge $r\in\{1,2,3\}$ in $S$. Als Zeuge $i$ dient bei $r=1,2,3$ jeweils $12,14,7$. Deren strikte alte Zukunft ist der Reihe nach $\{14,7,8,9,10\}$, $\{7,8,9,10\}$, $\{8,9,10\}$. Also ist $k_i=3$. Die minimalen neuen Orte tragen sämtlich mit $-8w_z(t_z-t_i)<0$ bei, die übrigen mit null. Es gibt mindestens einen minimalen Ort. Daher ist $d_i<0$ an einem alten Pflichtort.

**Falls $8\notin S$**, fehlen auch 9 und 10. Die Orte 0 und 1 haben bereits in $J^-[18]$ mindestens vier Nachfolger. Ist $T\in S$, hat auch 2 mindestens vier, denn zu 15, 16, 18 kommt mindestens $T$ hinzu. Also bleibt höchstens eine mögliche Randreaktion, an 2 oder $T$.

Jeder neue Paarterm trägt entgegengesetzte Zeitreaktionen an seinen Enden. Ihre mit der jeweiligen Zeit gewichtete Summe beträgt $-\beta w_z(t_z-t_i)^2$. Summiert man über alle Paare mit neuem Ziel, einschliesslich der Paare innerhalb von $Y$, ergeben $J_z=0$ und $F_z=19+\sum_{i\prec z}\beta(|I(i,z)|)(t_z-t_i)^2=0$ für jedes $z\in Y$

$$
\sum_{i\in R}d_i=0,\qquad
\sum_{i\in R}t_i d_i=19\sum_{z\in Y}w_z>0.
$$

Die erste Summe erzwingt das Verschwinden der einzigen möglichen Reaktion. Das widerspricht der zweiten. Damit sind beide Fälle ausgeschlossen. $\square$

**Etwas grössere Klasse.** Auch bei verschiedenen alten Vergangenheiten $S_z$ greift der erste Fall, wenn **alle** neuen Orte nach 8 liegen. Wähle die kleinste auftretende Länge $r$ und den zugehörigen Zeugen. Seine alte Nachfolgerzahl in $S_z$ beträgt stets mindestens drei. Ein minimaler neuer Ort mit dieser kleinsten Länge existiert, denn jeder seiner neuen Vorgänger hätte dieselbe Länge. So entsteht mindestens ein negativer und kein positiver Beitrag. Der zweite Fall greift für verschiedene $S_z$ immer dann, wenn insgesamt höchstens ein alter Randort eine Zusatzreaktion erhalten kann. Andere Mischungen bleiben durch diesen Beweis offen.

**Kontrolle.** Das Programm **block.py** prüft die alten Ideale und die Zeugen. Die Aussage über beliebig viele neue Punkte folgt aus dem Beweis.

| Ordnung | Alle Ideale | Mit 18 | Kein Randort aktiv | Nur 2 | Nur $T$ | Zeuge 12 | Zeuge 14 | Zeuge 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| N25 | 470 | 110 | 88 | 2 | 8 | 4 | 4 | 4 |
| N26 | 506 | 132 | 104 | 2 | 8 | 6 | 6 | 6 |
