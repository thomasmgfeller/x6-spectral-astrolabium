# Eindeutigkeit und Ausschluss bei 21 Endverknüpfungen

**Satz.** Halte die Ordnung einschliesslich der Endverknüpfung, die Präparation, die Quellen, das Stellwort, die drei Anfangsreaktionen und das Endgewicht fest. Jeder zulässige stationäre Zustand stimmt in den inneren Zeiten, allen Gewichten und den vier Ausgangsprodukten mit jedem vorhandenen Sternzustand derselben Daten überein.

Ein **Sternzustand** ist hier eine algebraische Hilfslösung. Für seine freien Gewichte gelten keine Vorzeichen- oder Grössenschranken. Insbesondere kann er dazu dienen, eine zulässige Lösung **auszuschliessen**. Ein lokaler Eindeutigkeitsnachweis im Umfeld des berechneten Fixpunkts allein würde dafür nicht ausreichen.

## 1. Klasse und Voraussetzungen

Wir verwenden die offene Variante A mit Reihe H, $k=32$, $S=2^{21}$, $K=2S$, $\epsilon=10^{-11}$, $T=N-1$, $w_T=2^{-20}$ und den sechs bisherigen Kopplungskorrekturen. Es gelten

$$
0{,}0019\le d\le0{,}0021,\quad |a|\le1{,}5\cdot10^{-9},\quad
2048\le W\le2050,\quad
(p_{15},p_{17},p_{20},p_{22})=(0,(a-\epsilon d)/2,(a+\epsilon d)/2,-a).
$$

Die Summe der Quellen ist null und $t_{20}-t_{17}=\epsilon d/K$. Im entpackten Prüfarchiv stehen das Modell und die Ausgangsabschätzungen in `ref/old/i13/anfangsreaktionen.md`, §§ 1–3. Der Sekantentest erweitert `ref/old/eindeutigkeit.md`.

Für den Sternzustand $\star$ gelten alle vorgeschriebenen Gleichungen in den Koordinaten $t_i$ für $i\notin O$ und $X_j=w_jt_j$ für $j\in O=\{8,9,10,T\}$. Dabei werden die $X_j$ als eigene Unbekannte behandelt. Ein Beitrag zu einem Ausgang hat die Form $c_{ij}(X_j-w_jt_i)$. Von Ausgängen führen keine Kanten zu inneren Ereignissen. Vorausgesetzt sind ausserdem

- $-32\le S(t_3^\star-19/6)\le34$ und $|t_7^\star-7|\le0{,}0034$,
- $t_j^\star>t_i^\star$ für jeden Vorgänger $i$ jeder vorgeschriebenen $F_j$-Zeile,
- $G_{18}^\star<0$ und $(2N-51)G_{21}^\star>0$, mit $G_j=\sum_{i\prec j}c_{ij}(t_j-t_i)$.

Die Funktion `stern(n,t,r)` prüft diese Zusatzbedingungen auf der jeweils verwendeten Box. Die Existenz der algebraischen Hilfslösung folgt aus der getrennten Fixpunktrechnung. Der Vergleich verlangt weder die Zeitordnung an den Ausgängen noch die Division durch ein möglicherweise verschwindendes Sterngewicht.

## 2. Was die Endverknüpfung ändert

Zugelassen sind nur neue Relationen zum Endereignis T. Alle bisherigen Relationen bleiben erhalten. Es gibt neun mögliche zusätzliche Vorgänger. Von deren 512 Teilmengen pro Ordnung bleiben nach transitivem Abschluss und Festhalten der Kopplungen von 16 und 19 nach T die folgenden sieben in N25 übrig.

$$
\varnothing,\quad \{11\},\quad \{13\},\quad \{11,12\},\quad
\{11,13\},\quad \{11,12,13\},\quad \{11,12,13,14\}.
$$

In N26 kann bei jeder dieser Mengen zusätzlich 18 aufgenommen werden. Der Prüfer wertet die letzte Kopplungsspalte aus den Intervallgrössen neu aus. Geändert werden können lediglich die Zeilen 4, 5, 6, 11, 12, 13, 14 und 18. Sämtliche vorgeschriebenen $F$ bleiben unverändert. Das gilt auch für alle Kopplungen aus dem Ordnungsideal bis einschliesslich 19.

**Hauptfall N26 mit 13.** Die einzige neue Relation ist $13\prec25$. Alle Vorgänger von 13 waren schon Vorgänger von 25. Die Kopplung von 13 nach 25 erhält den Wert 1. Für die drei Paare von 4, 5, 6 nach 25 erhöht sich die Zahl der Zwischenereignisse von zwei auf drei, der Koeffizient wechselt von 16 auf $-8$. Keine weitere Kopplung ändert sich. Alle zur Wurzelwahl und zu den Zeitgrenzen benötigten Reaktionszeilen bleiben in diesem Fall erhalten.

## 3. Zeithüllen jeder zulässigen Vergleichslösung

Für die zweite Lösung $'$ gelten sämtliche Zulässigkeitsbedingungen. Wir zeigen, weshalb sie dieselben inneren Zeithüllen wie der Sternzustand erfüllt. Die Zeilen $F$ und $J_3$ ergeben wie bisher $3{,}165\le t_3\le3{,}169$. Die Rechnung `broad("H")` und die 100 Teilintervalle in `vorgrenzen()` schliessen zunächst **beide** Wurzeln bei 18 und 21 ein.

Die Reaktionen bei 21, 23 und gegebenenfalls 24 sind unverändert. Mit $L=w_T(t_T-t_{23})>0$ liefern sie wie in § 2.2 der Referenz das Vorzeichen $(2N-51)G_{21}>0$ und

$$
8L+9w_T<0{,}067w_{21}.
$$

Hierfür wird noch keine obere Schranke für $t_7$ gebraucht. Die Reaktion bei 19 bleibt gleich. Für die affine Funktion

$$
H_0(v)=w_7(t_7-v)-9w_8(t_8-v)+16w_9(t_9-v)-8w_{10}(t_{10}-v)
$$

ergibt § 2.3 der Referenz daher weiterhin $H_0(t_{19})<-0{,}11w_{21}$. Eine Zusatzkante von 14 nach T hat Koeffizient 1. Ihr positiver Beitrag wird von $w_{14}G_{14}<0$ abgezogen, um $H_0(t_{14})$ zu erhalten. Also ist $H_0(t_{14})<0$ auch mit dieser neuen Kante.

Für beide Wurzeln bei 18 gilt $4{,}99<t_{19}<t_{18}<5{,}73$ und $t_{14}>6{,}32$. Affine Interpolation liefert

$$
H_0(t_{18}) < -0{,}11 w_{21}\frac{t_{14}-t_{18}}{t_{14}-t_{19}}
< -0{,}04 w_{21}.
$$

Der Quotient ist grösser als $(6{,}32-5{,}73)/(6{,}32-4{,}99)$. Eine mögliche Zusatzkante von 18 nach T trägt höchstens

$$
w_T(t_T-t_{18}) < L+1{,}5w_T \le (8L+9w_T)/6 < 0{,}012w_{21}
$$

bei. Auch nach Addition dieses Beitrags bleibt die linke Seite negativ. Nach $J_{18}=0$ entspricht sie $w_{18}G_{18}+\epsilon w_7(t_7-t_{18})$. Damit gilt zwingend $G_{18}<0$.

Für die grobe Schranke bei 7 sind die Ausgangsprodukte an 8, 9 und 10 zu kontrollieren. In den dafür verwendeten Zeilen 11, 12 und 14 hat jeder mögliche neue Term Betrag kleiner als

$$
16(0{,}067/8+30w_T)<0{,}135<t_7.
$$

Hier gehen $t_{23}<30$, $t_i>0$ und die Schranke für L ein. Damit dürfen wir in den drei Abschätzungen aus § 2.1 der Referenz jeweils einen weiteren Summanden $t_7$ zulassen. Es gilt immer noch

$$
8X_8\le52t_7<56t_7,\quad
8X_9\le142t_7<144t_7,\quad
8X_{10}\le341t_7<344t_7.
$$

Aus der unveränderten Zeile 7 folgt $|J_7|<1000t_7$ und somit $|t_7-7|<0{,}0034$. Die Abschätzung $w_{23}=L/G_{23}<1/2000$ gilt auch für das zweite Kind in N26. Deshalb ergeben sich aus $J_3$ wie in § 2.4 der Referenz $|J_3|<32$ und $-32\le S(t_3-19/6)\le34$. Sämtliche angegebenen Hüllen gelten daher vor jedem Vergleich mit einem Sternzustand.

## 4. Warum der Sternzustand keine positiven Gewichte braucht

Setze $\Delta v=v'-v^\star$. Aus den quadratischen $F_j$-Zeilen folgt für die Mittelwerte der Zeiten exakt

$$
G_j(\bar t)\,\Delta t_j
=\sum_{i\prec j}c_{ij}(\bar t_j-\bar t_i)\Delta t_i.
$$

Die geprüften Hüllen schliessen für die Nenner null aus. Rekursion liefert $\Delta t_i=\rho_i\Delta t_3+\mathbf 1_{i=7}\Delta t_7$ ausserhalb von O. Insbesondere verschwinden die Differenzen bei 16, 18, 19 und 21. Für die Sternzeiten allein unterteilen wir den Bereich von $S(t_3^\star-19/6)$ in vier Intervalle. Die in `broad` geprüfte Monotonie und die Endwerte in `edge_time` liefern je Intervall engere Hüllen. Für die zweite Lösung bleibt der Gesamtbereich zugelassen.

Setze $u_j=t_j$ ausserhalb von O und $u_j=0$ auf O. Der entscheidende asymmetrische Produktunterschied lautet für $i\notin O$

$$
\Delta f_{ij}=c_{ij}\big[
\mathbf 1_{j\in O}\Delta X_j+
(u_j^\star-t_i^\star)\Delta w_j+
w_j'(\Delta u_j-\Delta t_i)
\big].
$$

Der letzte Summand verwendet ausschliesslich das Gewicht der **zulässigen** Lösung. Sterngewichte treten in der Matrix nicht als Koeffizienten auf. Die Zeile $(J_{20}-J_{17})/\epsilon$ ergibt nach Subtraktion

$$
(t_{18}^\star-t_{17}^\star)\Delta w_{18}
-\frac dK\sum_j c_{20,j}\Delta w_j=0.
$$

Das folgt aus der festen Differenz der Quellzeiten und der einzigen Differenz zwischen den Kopplungen der beiden Zeilen bei 18. Die gemeinsame Zusatzpräparation a fällt aus der Subtraktion heraus.

## 5. Zertifikat der Invertierbarkeit

Der Vektor z umfasst $S\Delta t_3$, $S\Delta t_7$, die vier Produktdifferenzen und alle freien Gewichtsdifferenzen. Die Reaktionsgleichungen ergeben $Az=0$. Der Prüfer konstruiert $A_0$ aus den Mittelpunkten der Sternzeit- und d-Intervalle und lässt den letzten Summanden der Produktdifferenz dort weg. Er kontrolliert rational $YA_0=I$. Die beiden Produktformeln aus Abschnitt 4 bestimmen alle Einträge von A.

Für jede Zeile von Y fasst der Prüfer die Zeitkoeffizienten gleicher Zielereignisse zusammen. Die Beträge der verbleibenden Zeitanteile werden mit den Schranken der **zweiten** Gewichte und der Hülle von $\rho$ abgeschätzt. Für die freien Gewichtsspalten reichen die Radien der Sternzeiten und von d, da die Koeffizienten darin affin sind. Die Produktspalten sind exakt. So entsteht eine nichtnegative Matrix $H\ge |Y(A-A_0)|$ komponentenweise.

Für den im Prüfer angegebenen positiven Vektor r gilt über je vier Zellen pro Endverknüpfung

$$
q=\max_i (Hr)_i/r_i < 0{,}385\quad(N25),\qquad
q < 0{,}455\quad(N26).
$$

Bei N26 mit einzigem Zusatz 13 gilt sogar $q<0{,}454097$. Aus $|z|\le H|z|$ folgt in der Norm $\max_i|z_i|/r_i$ sofort $z=0$.

Damit gibt es für jede feste Variante höchstens eine zulässige Lösung. Hat der algebraische Sternzustand ein negatives freies Gewicht, kann keine zulässige Lösung existieren. Dasselbe gilt bei einem Verstoss gegen die erforderliche Ordnung der Ausgangszeiten. So muss etwa auf $8\prec9$ bei positiven Gewichten $X_9w_8-X_8w_9>0$ gelten. Ein nichtpositiver Wert ist mit der erzwungenen Übereinstimmung unvereinbar. Über Hilfslösungen ausserhalb der angegebenen Sternbedingungen oder die physikalische Realisierbarkeit einer Endwahl wird keine Aussage getroffen.

## 6. Nachrechnung

Im entpackten Prüfarchiv prüft [sekanten.py](sekanten.py) mit Python 3.12 die gemeinsamen Vorgrenzen, die Endspalten und alle 84 Sekantenzellen. Die separate Existenzrechnung prüft die Sternbedingungen je Kandidat.

~~~sh
python3 -IBS sekanten.py
~~~
