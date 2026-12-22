# I1.6 · Wie viele stetige reelle Signale braucht das Gewichtspaar?

Modus und Zweig seien fest bekannt. Die [Paarregel](abschluss.md) legt damit das Ende fest. Für das jeweilige Präparationsintervall $[l,h]$ verwenden wir

$$
u=\frac{2D-l-h}{h-l},\qquad
v=\frac{a}{1{,}5\cdot10^{-9}},\qquad
z=\frac{W-2049}{0{,}01}.
$$

Jede freie Koordinate durchläuft unabhängig $[-1,1]$. Der Sender kennt die Eingabe und übermittelt eine feste Zahl reeller Werte, die stetig von ihr abhängen. Der Empfänger darf eine beliebige, auch unstetige Funktion dieser Werte verwenden. Er erhält **keine weiteren variablen Nebeninformationen**, auch keinen zusätzlichen Impuls, Messwert oder auswählbaren Kanalindex. Gesucht sind $x=w_{16}$ und $y=w_{19}$.

| Freie Koordinaten | Feste Vorgabe | Exakte Ausgabe | Fehler strikt unter beiden Toleranzen |
| --- | --- | ---: | ---: |
| $u,v,z$ | keine | 2 | 2 |
| $u,v$ | $z=0$ | 2 | 2 |
| $v,z$ | $u=0$ | 2 | 2 |
| $u,z$ | $v=0$ | 2 | 1 |

Die Tabelle nennt die minimale Zahl stetiger reeller Signale in jeder der sechs Familien. Es gelten $e_x=2{,}2\cdot10^{-9}$ und $e_y=5{,}3\cdot10^{-11}$. Zwei Signale genügen stets, denn die exakten Gewichte selbst sind stetig. Das folgt etwa aus der gleichmässigen Kontraktion der stetigen Fixpunktabbildung. Für die Toleranzen reichen schon die beiden affinen Näherungen. Diese oberen Schranken betreffen die Übertragung und setzen die Berechnung beim Sender voraus.

## Ein Skalar erzeugt eine Kollision

Wähle eines der drei Quadrate der Tabelle und nenne seine Koordinaten $i,j$. Auf dem Rand hat jeder Punkt $p$ die Norm $\|p\|_\infty=1$. Für einen stetigen Skalar $f$ hat $f(p)-f(-p)$ an gegenüberliegenden Punkten entgegengesetzte Werte. Entlang eines halben Randumlaufs gibt es daher nach dem Zwischenwertsatz ein Paar mit $f(p)=f(-p)$. Der Empfänger muss dort dasselbe Paar ausgeben.

Sei $F=(x,y)$ und $\eta$ der grösste absolute Fehler des Empfängers über beide Punkte und beide Koordinaten, jeweils geteilt durch die zugehörige Toleranz. Für die halbe Differenz $b=(F(p)-F(-p))/2$ gilt dann $|b_x|\le\eta e_x$ und $|b_y|\le\eta e_y$.

Die [zertifizierten Polynome](zertifikat.py) vierten Grades haben lineare Spalten $c_k=(X_k,Y_k)^\top$ für $k=i,j$. Alle geraden Grade verschwinden in der halben Differenz. Daher gilt

$$
b=c_i p_i+c_j p_j+r,\qquad |r_x|\le\rho_x,\qquad |r_y|\le\rho_y.
$$

Je Koordinate ist $\rho$ die Summe der Beträge aller auf dem Quadrat verbleibenden kubischen Koeffizienten zuzüglich der zertifizierten Restschranke des Polynoms. Die Halbierung gleicht die beiden Restbeiträge aus der Dreiecksungleichung aus.

Mindestens eine Komponente von $p$ hat Betrag eins. Bilde die Determinante mit der jeweils **anderen** Spalte $c_k$. Für $d=|\det(c_i,c_j)|$ folgt $d=|\det(c_k,b-r)|$. Die Dreiecksungleichung liefert genau die in `engpass` geprüfte Schranke

$$
\eta\ \ge\
\min_{k\in\{i,j\}}
\frac{d-|Y_k|\rho_x-|X_k|\rho_y}{|Y_k|e_x+|X_k|e_y}.
$$

Für $(u,v)$ ist die rechte Seite grösser als $1{,}40$, für $(v,z)$ grösser als $1{,}42$ und für $(u,z)$ grösser als $0{,}028$. Damit scheitert ein Skalar auf allen drei Quadraten an der exakten Aufgabe. Auf den ersten beiden scheitert er auch an der Toleranz. Schon die Einschränkung auf eines dieser Quadrate schliesst einen Skalar für den ganzen Würfel aus.

## Bei verschwindendem Zusatzimpuls reicht ein Skalar für die Toleranzen

Für $v=0$ sende $m=X_u u+X_z z$. Mit den konstanten Polynomtermen $X_0,Y_0$ und $\gamma=Y_u/X_u$ setze

$$
\widehat x=X_0+m,\qquad \widehat y=Y_0+\gamma m .
$$

Der Fehler in $x$ liegt unter $1{,}04\cdot10^{-9}$. Bei $y$ bleibt vom linearen Teil höchstens $|Y_z-\gamma X_z|$. Die Addition der Beträge aller höheren Terme ohne $v$ und der Restschranke ergibt weniger als $4{,}2\cdot10^{-11}$. Ganz ohne Signal wäre die Ausgabe konstant. Schon bei $u=\pm1$ und $v=z=0$ übersteigt der halbe Abstand in $x$ die Toleranz, denn $|X_u|$ abzüglich der affinen Fehlerschranke ist grösser als $e_x$.

Die Rechnung zählt reelle Kanäle bei idealer Genauigkeit. [Die getrennte Untersuchung der Quellen](quellen.md) zählt dagegen die Symbole eines endlichen Alphabets bei vorgegebenen Nebeninformationen und erlaubt unstetige Klassengrenzen. Aus der Zahl reeller Kanäle folgt keine bestimmte Bitzahl.

Nachrechnung mit `python3 -IBS zertifikat.py` im entpackten Paket.
