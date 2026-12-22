# I1.7 · Gegenprobe C mit einem dritten gemeinsamen Kind

**Für N27 gibt es mit den festgelegten Anfangsreaktionen in keinem der drei Parameterquader eine zulässige stationäre Lösung.** Der Ausschluss gilt für alle zulässigen Zeiten und Gewichte. Damit fehlt für alle 84 Prognosen der stationäre Vergleichswert für $w_{16}$ und $w_{19}$. Für diese Eingaben ist kein Gewichtsfehler definiert. Die unveränderten Felder lassen sich dagegen direkt prüfen. Sie verletzen überall dieselben elf Reaktionsgleichungen.

[Festlegung](Plan.md) · [Prüfer](drittes.py) · [Modell und ursprüngliche Gleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md)

## 1. Die Paarregel und die erzwungene Ordnung

Das Signal bleibt $s=+1$. Daher fordert der unveränderte Lauf bei 21 genau zwei Kinder an. Wir fügen extern ein drittes Kind mit denselben direkten Eltern 4, 5, 6 und 21 hinzu. Nach Eingang aller Meldungen liegen drei Hauptmeldungen aus 23, 24, 25 und die beiden reinen Meldungen aus 11, 13 vor. Die [Paarregel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/abschluss.md) bietet jede der drei Zweierauswahlen zusammen mit 11 und 13 an. Kein Angebot erfasst alle drei Kinder. Auch bei früherer Auswertung enthält jedes Angebot nur zwei von ihnen.

Für die getrennte Zahlenprobe erhält $T=26$ per Vorgabe die fünf direkten Eltern 11, 13, 23, 24, 25. Der transitive Abschluss zählt 222 Relationen. Die Endspalte folgt aus dem Schichtkern $(1,-9,16,-8,0)$ für null bis vier oder mehr Zwischenereignisse. Keine der sechs Sonderkorrekturen betrifft die Endspalte.

| Ursprung $i$ | $c_{iT}$ in N26 mit 11 und 13 | $c_{iT}$ in N27 |
| --- | ---: | ---: |
| 6 | −8 | 0 |
| 11 und 13 | 1 | 1 |
| 19 | −8 | 0 |
| 21 | 16 | −8 |
| 22 | −8 | 0 |
| 23 und 24 | 1 | 1 |
| Neues Kind 25 | entfällt | 1 |

Alle übrigen Koeffizienten der Endspalte sind null. Die frühere Kopplung von 19 nach T verschwindet. Der Eingriff verlässt damit auch die in I1.5 untersuchte Klasse mit festgehaltenen Kopplungen aus dem Ideal bis 19.

## 2. Direkter Test des kopierten Feldsatzes

Die Polynome von I1.6, einschliesslich der Endzeit, bleiben unverändert. Kind 25 erhält Zeit und Gewicht von 23. Schreibe $u=t_{23}$ und $v=w_{23}$. Alle vorgeschriebenen Zeitgleichungen $F$ bleiben gleich oder werden für das dritte Kind kopiert. Dasselbe gilt für die Reaktionsgleichungen der Kinder. Für jeden alten inneren Ort $i$ lautet die Änderung der Reaktion

$$
\Delta J_i = c_{i,25}^{\mathrm{neu}} v(u-t_i)
 + (c_{iT}^{\mathrm{neu}}-c_{iT}^{\mathrm{alt}})w_T(t_T-t_i).
$$

Die elf betroffenen Zeilen sind 3, 4, 5, 6, 15, 16, 17, 19, 20, 21 und 22. Für jedes benötigte Feldpolynom liefert der konstante Koeffizient plus und minus der Summe der Beträge aller übrigen Koeffizienten ein Intervall auf dem normierten Würfel. Für jede der elf Änderungen folgt $|\Delta J_i|>2{,}4\cdot10^{-7}+7\cdot10^{-21}$. Mit der [Restschranke von I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md) bleibt der neue Restbetrag jeder betroffenen Zeile grösser als $2{,}4\cdot10^{-7}$. Die anderen vorgeschriebenen Zeilen behalten die alte Schranke.

Die besonders deutliche Verletzung bei 21 wird zusätzlich direkt berechnet. Mit $G_j=\sum_{i\prec j}c_{ij}(t_j-t_i)$ gilt auf allen drei Quadern

$$
-7{,}38\cdot10^{-5} <
J_{21}=3v(u-t_{21})-8w_T(t_T-t_{21})-w_{21}G_{21}
< -7{,}25\cdot10^{-5}.
$$

An den 84 vorab festgelegten Eingaben kontrolliert das Programm zusätzlich alle 37 vorgeschriebenen Zeilen einzeln. Die 14 Zeitgleichungen und 12 der 23 Reaktionsgleichungen erfüllen jeweils die Restschranke. Zeitordnung und Gewichtsschranken sind beim kopierten Feldsatz eingehalten. Die Ausgänge 8, 9, 10 und T bleiben offen.

## 3. Welche Zeitwurzeln jede zulässige Lösung verwenden müsste

Die folgenden Schranken setzen **keine** Werte aus dem kopierten Feldsatz voraus. Sie gelten gleichzeitig für C und für die [Zusatzprobe D](Zusatzplan.md) mit zwei synchronen Ausgängen. Für D dürfen die beiden letzten Spalten zur Berechnung der inneren Reaktionen durch ihr arithmetisches Mittel ersetzt werden, weil die Endzeiten gleich und beide Gewichte $w_T/2$ sind. Hier bezeichnet $w_T=2^{-20}$ das gesamte Endgewicht. Beide offenen Endzeilen bleiben frei.

Schreibe $b=c_{21,T}$, $h=c_{19,T}$ und $\lambda_j=c_{jT}$ für jedes gemeinsame Kind $j$. Beim geteilten Ende stehen hier die gemittelten Koeffizienten.

| Ordnung | D1 bis D4 | D5 | D6 | D7 |
| --- | ---: | ---: | ---: | ---: |
| $b$ bei N25 | −9 | −9 | −4 | −4,5 |
| $b$ bei N26 | 16 | 3,5 | 8,5 | 8 |

In C gilt $b=-8$. Für sämtliche genannten Spalten prüft die gemeinsame Funktion `zeiten(c)` die Voraussetzungen $|b|\ge3{,}5$, $|h|\le16$, $0<\lambda_j\le1$, $|c_{11,T}|\le1$ und $c_{iT}=0$ für $i$ aus 3, 7, 8, 9, 10, 12, 14, 18. Die inneren Kopplungen sind identisch. Die folgenden Schritte begründen, warum diese Prüfungen genügen.

### Grobe Zeithüllen

Es gelten $S=2^{21}$, $K=2S$, $\epsilon=10^{-11}$, H und $k=32$. Die Zeiten der vier Nullgewichte sind $t_i=\tau_i+p_i/K$, wobei $d=D/10^6$ und

$$
(p_{15},p_{17},p_{20},p_{22})
=(0,(a-\epsilon d)/2,(a+\epsilon d)/2,-a).
$$

Die rationale Wurzeleinschliessung aus [modell.py](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/modell.py) deckt die Quellen mit $|p_i|<10^{-7}$ ab. Aus den ersten $F$-Zeilen folgt je eine zeitlich zulässige Wurzel bei 16 und 19. Bei 18 und 21 bleiben zunächst beide Wurzeln.

Wie im [Ausgangsnachweis, Abschnitt 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md) gilt $t_3<4$. Für $z=t_3\ge4$ wäre $F_4(x)=3+8(x-2)^2-9(x-t_2)^2+(x-z)^2$ bei $x=z$ bereits negativ und danach streng fallend. Aus $F_{13}=0$ folgt $5(t_{13}-z)^2<19$, also $t_4,t_5,t_6,t_{13}<6$. Die quadratischen Gleichungen für 11 und jedes Kind liegen bei 25 bzw. 30 bereits im positiven, steigenden Bereich. Folglich gilt mit bis zu drei Kindern

$$
|J_3|<3\cdot6+16\cdot25+8\cdot6+24\cdot30+26\cdot4=1290.
$$

Aus $J_3=S(t_3-19/6)-(W-2048)$ folgt $3{,}165<t_3<3{,}169$. Der Prüfer zerlegt dieses Intervall in 100 geschlossene Teile. Auf jedem Teil isoliert er bei 4, 5, 6, 11, 12, 13, 14 und 23 jeweils die einzige zeitlich zulässige Wurzel. Alle Kinder haben dieselbe Zeit $u$ und denselben Faktor $g=G_{23}$. Für $x=u-t_{21}$, $y=u-t_{19}$, $z'=t_{21}-t_{19}$ erhält man auf der gemeinsamen Hülle

$$
1<x<y<1{,}5,\qquad z'>0{,}2,\qquad g>19,\qquad |G_{21}|<0{,}004.
$$

Ausserdem gelten $G_{14}<-10$, $G_{19}<0$ und $t_{19}<t_{18}<t_{14}$.

### Die Bilanzen bei 21 und 18

Setze $L=w_T(t_T-u)>0$ und $\Lambda=\sum_j\lambda_j\le3$. Aus den Kinderzeilen folgt $w_j=\lambda_j L/g$. Die Zeile bei 21 lautet

$$
w_{21} G_{21}=(b+\Lambda x/g)L + bxw_T.
$$

Wegen $|b|-\Lambda x/g>3$ haben beide Summanden das Vorzeichen von $b$. Insbesondere ist $3(L+w_T)<0{,}004w_{21}$. Bei positivem Leitkoeffizienten und $F'_{21}=2G_{21}$ erfordert negatives $b$ die kleinere Wurzel, positives $b$ die grössere. **N27 erzwingt daher die kleinere Wurzel bei 21**, obwohl die Präparation $s=+1$ beibehalten wird. Das Signal allein schreibt keine Wurzel vor.

Für die affine Funktion

$$
H(v)=w_7(t_7-v)-9w_8(t_8-v)+16w_9(t_9-v)-8w_{10}(t_{10}-v)
$$

gilt nach den Zeilen 14 und 19

$$
H(t_{14})=w_{14}G_{14}<0,\qquad
H(t_{19})=w_{19}G_{19}-R_{19},\qquad
R_{19}=z'w_{21}+(h-9\Lambda y/g)L+hy w_T.
$$

Damit folgt $R_{19}>0{,}2w_{21}-24(L+w_T)>0$. Beide Werte von H sind negativ. Durch Interpolation gilt $H(t_{18})<0$. Die Gleichung $H(t_{18})=w_{18}G_{18}+\epsilon w_7(t_7-t_{18})$ erzwingt $G_{18}<0$ und die kleinere Wurzel bei 18.

### Engere Hüllen für die inneren Zeiten

Jedes Kind hat $w_j<0{,}004/(3\cdot19)<10^{-4}$. Die positiven Beiträge zu $J_3$ bleiben unter $3(t_4-t_3)+16(t_{11}-t_3)<28$. Die negativen Beiträge haben zusammen Betrag unter $G_3/8+8(t_{13}-t_3)+24(u-t_3)/10^4<28$. Hier ist $G_3>0$. Somit reicht $|S(t_3-19/6)|\le30$ für alle $|W-2049|\le0{,}01$.

Der neue Beitrag bei 11 hat Betrag höchstens $L+30w_T<1<t_7$. Für $X_i=w_it_i$ geben die Zeilen 11, 12 und 14 nach Isolieren des jeweils negativen Ausgangsterms

$$
8X_8<(16+1+26+8+1)t_7<56t_7,\quad
8X_9<(16\cdot7+1+20+8)t_7<144t_7,\quad
8X_{10}<(1+16\cdot18+43+8)t_7<344t_7.
$$

Die Zahlen 26, 20 und 43 sind die Betragsummen der eingehenden Kopplungen. Die unveränderte Zeile 7 ergibt $|J_7|<1000t_7$, also $|t_7-7|<7000/(S-1000)<0{,}0034$.

Bei festen Quellen prüft der Code auf der groben Hülle rekursiv

$$
\frac{dt_j}{dt_3}=\frac{\sum_i c_{ij}(t_j-t_i)\,dt_i/dt_3}{G_j}.
$$

Die Nenner und die Ableitungen für 4, 5, 6, 11, 12, 13, 14, 23 schliessen null aus. Die Wurzeln sind einfach und auf den Teilintervallen eindeutig, ihre lokalen Funktionen schliessen daher lückenlos aneinander an. Die Auswertung an den beiden Grenzen $S(t_3-19/6)=\pm30$ liefert mit der jeweiligen Monotonierichtung die benötigten Zeithüllen. Bei 16, 18, 19, 21 sind die gewählten Zeiten von $t_3$ unabhängig.

## 4. Ein globaler Widerspruch für N27

Es genügt eine einzige Linearkombination. Bei 17 und 20 unterscheiden sich die ausgehenden Kopplungen ausschliesslich um $\epsilon$ bei 18. Die Differenz der Quellenzeiten beträgt $\epsilon d/K$. Folglich verlangt die normierte Differenz der beiden Reaktionszeilen

$$
w_{18}(t_{18}-t_{17})-\frac dK\sum_j c_{20,j}w_j-d=0.
$$

Multipliziere diese Gleichung mit $m$ und addiere die übrigen Reaktionsreste mit den Faktoren $Y_i$ aus `ausschluss(c)` in [drittes.py](drittes.py). Die rationalen Faktoren sind ein Prüfzeugnis. Sie gehen weder in die Präparation noch in die Vorhersagen ein. Die Faktoren an 3, 7, 20 und allen Ausgängen verschwinden. Die normierte Differenz ersetzt die Zeile 20, die Zeile 17 bleibt zusätzlich erhalten. Der Koeffizient des Gewichts $w_j$ ist

$$
B_j=\sum_i c_{ij}(Y_i-Y_j)(t_j-t_i)
+m\,\mathbf 1_{j=18}(t_{18}-t_{17})-m\frac dKc_{20,j}.
$$

Zur Suche nach den Faktoren diente zuerst ein lineares System bei festen inneren Zeiten nahe $t_3=19/6$, $t_7=7$ und $D=1941$. Als Ausgangspunkt wurde die Zeilenkombination gewählt, die unter den freien Gewichten allein $w_9$ isoliert. Weitere Zeilenkombinationen glichen die negativen Intervalluntergrenzen der übrigen Spalten aus. Nach Normierung auf $Y_0=1000$ und Rundung wurden vier Faktoren so gesetzt, dass die Ausgangszeiten exakt entfallen. Der Beweis benötigt nur die resultierenden Brüche und prüft ihre Wirkung auf dem gesamten Bereich.

In allen Spalten verschwinden die Koeffizienten der vier Ausgangszeiten exakt. Der Prüfer sammelt für jedes $j$ zuerst die Faktoren derselben Zeit und setzt dann die rationalen Intervalle aus Abschnitt 3 ein. Für $d$ genügt die grössere Hülle $[0{,}0019,0{,}0021]$. Die festen Gewichte liegen an $P=\{0,1,2,3,7,15,17,20,22,T\}$. Mit den vorgeschriebenen Anfangsreaktionen $J_i^{\rm soll}$ setze

$$
C=\sum_{j\in P} w_j B_j -\sum_{i=0}^2Y_iJ_i^{\rm soll}
-Y_{17}p_{17}-Y_{22}p_{22}-md.
$$

Nach der Intervalleinschliessung der $B_j$ sind alle übrigen Beiträge in $D$ und $a$ affin. Die vier Ecken je Modus genügen. Der Prüfer bestätigt auf jedem der drei Quader

$$
C>0{,}041,\qquad B_j>0{,}00004\quad(j\notin P).
$$

Die notwendige Identität $0=C+\sum_{j\notin P}B_j w_j$ widerspricht damit unmittelbar der Positivität der 17 freien Gewichte. Dieser Ausschluss umfasst auch weit entfernte Lösungen. Eine Annahme über die Eindeutigkeit eines numerisch gefundenen Zustands ist überflüssig.

Lässt man ausschliesslich die drei Anfangsreaktionen frei, muss jede sonst zulässige Lösung $\sum_{i=0}^2Y_i(J_i-J_i^{\rm soll})>0{,}041$ erfüllen. Division durch $\sum_{i=0}^2 |Y_i|$ ergibt $\max_{0\le i\le2}|J_i-J_i^{\rm soll}|>2{,}42\cdot10^{-5}$. Das ist eine notwendige Änderung der Anfangsreaktionen. Ob eine solche Änderung genügt, bleibt offen.

## 5. Nachrechnung

Im entpackten Ordner mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS drittes.py
~~~

Das Programm prüft die Festlegung gegen die gespeicherten Vorhersagen, konstruiert N27 und rechnet die Feldprobe sowie das Ausschlusszeugnis mit Brüchen nach. Die Wurzeln werden durch ganzzahlige Quadratwurzeln nach aussen eingeschlossen. Die Prüfung von C benötigt keine Lösung aus D. Die gemeinsamen Zeitgrenzen werden bei den Prüfungen von D mit deren jeweiligen Endspalten ausgewertet.
