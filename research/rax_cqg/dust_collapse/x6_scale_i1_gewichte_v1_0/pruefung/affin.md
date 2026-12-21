# Affine Gewichtsregeln im Bereich der I1.3-Lösungen

Die Aussage betrifft die eindeutige stationäre Lösung innerhalb jeder zertifizierten I1.3-Box für L, B und U. Verwendet werden die ursprünglichen Radien, Fixpunktabbildungen und die beiden in `lokal.py` abgelegten Prognosefamilien. U besitzt dort keine Prognose. Die globale Eindeutigkeit für die festen Daten wird separat in [eindeutigkeit.md](eindeutigkeit.md) nachgewiesen.

## Prüfung

```sh
python3 -IBS affin.py PFAD_ZU_I1_3
```

Der Pfad bezeichnet den Ordner mit `intervall.py`. Alle Schranken in der JSON-Ausgabe sind ganzzahlig in Einheiten von $10^{-24}$ angegeben. Vorzeichen und Anzahlen stehen direkt in der Ausgabe. Das Vorzeichen bezieht sich auf die Lösung abzüglich der Vorhersage. Die drei Prüfstellen sind der linke Rand, die Mitte und der rechte Rand.

## 1. Gleichmässige Krümmung

Sei $a$ der affine Parameter auf $[-1,1]$. Mit $D=10^6d$ und den jeweiligen Grenzen $D_-,D_+$ gilt $a=(2D-D_--D_+)/(D_+-D_-)$. Für jede Komponente der Korrektur $v$ der linearen I1.3-Interpolation gilt

$$
v_i=T_i(a,v)=A_i+B_i a+C_i a^2+L_i v+a M_i v+N_i(v,v).
$$

Dabei sind $l_i,m_i,n_i$ die Summen der Absolutwerte der Koeffizienten von $L_i,M_i,N_i$, jeweils mit den zugehörigen Boxradien $r_j$ oder Produkten $r_jr_k$ gewichtet. Wir verwenden $\|v\|_r=\max_i|v_i|/r_i$. Mit

$$
q=\max_i\frac{l_i+m_i+2n_i}{r_i}<1
$$

ist $I-T_v$ invertierbar. Die I1.3-Lösungen liegen strikt im Innern der Box und die lokale implizite Funktion stimmt dort wegen Eindeutigkeit mit dem Fixpunkt überein. Ableitungen beziehen sich auf $a$. Die Gleichungen

$$
(I-T_v)v'=T_a,\qquad
(I-T_v)v''=T_{aa}+2T_{av}v'+T_{vv}[v',v']
$$

liefern

$$
\|v'\|_r\le P=\max_i\frac{|B_i|+2|C_i|+m_i}{r_i(1-q)},\quad
\|v''\|_r\le H=\max_i\frac{2|C_i|+2m_iP+2n_iP^2}{r_i(1-q)}.
$$

Somit gilt komponentenweise

$$
|v_i''-2C_i|\le 2m_iP+2n_iP^2+(l_i+m_i+2n_i)H.
$$

Für beide Gewichte auf allen sechs Zweigen ist diese rechte Seite kleiner als $2C_i$. Die lineare Interpolation hat keine Krümmung. Also sind beide Gewichte als Funktionen von $a$ und von $d$ streng konvex. Schon auf jedem Teilintervall positiver Länge ist eine exakte affine Reproduktion ausgeschlossen.

## 2. Fehler der bisherigen Prognose

Der Rest nach Abzug des quadratischen Polynoms im Fixpunkt hat Betrag höchstens $l_i+|a|m_i+n_i$. An den beiden Enden liefert

$$
\rho=\max_{a=\pm 1}\|T(a,0)\|_r/(1-q)<1
$$

die schärfere Schranke $\rho(l_i+m_i+n_i)$. Die konvexen Fehlerfunktionen nehmen ihr Maximum an einem Ende an. Für eine untere Hülle werden beide quadratischen Ausdrücke auf $[-1,0]$ und $[0,1]$ jeweils an den Rändern und am gegebenenfalls enthaltenen Scheitel geprüft.

| Familie | Untere Schranke für $\max(\lvert e_x\rvert,\lvert e_y\rvert)$ an jedem Punkt | Obere Schranke für $\lvert e_x\rvert$ | Obere Schranke für $\lvert e_y\rvert$ | Nullstellen von $e_x$, $e_y$ |
|---|---:|---:|---:|---:|
| L− | $2{,}88\cdot10^{-13}$ | $7{,}980\cdot10^{-10}$ | $2{,}019\cdot10^{-11}$ | 0, 0 |
| L+ | $2{,}06\cdot10^{-13}$ | $8{,}251\cdot10^{-10}$ | $2{,}076\cdot10^{-11}$ | 2, 0 |
| B− | $3{,}32\cdot10^{-13}$ | $6{,}104\cdot10^{-10}$ | $1{,}493\cdot10^{-11}$ | 0, 1 |
| B+ | $1{,}05\cdot10^{-13}$ | $6{,}298\cdot10^{-10}$ | $1{,}538\cdot10^{-11}$ | 2, 1 |

Bei L bleibt $e_y$ auf beiden Zweigen negativ, bei B− bleibt $e_x$ negativ. Für B+ ist $e_x<0$ auf $|a|\le0{,}999$. Auf den beiden schmalen äusseren Teilen eliminiert die Kombination $e_y-ce_x$ mit $c=C_y/C_x>0$ den expliziten quadratischen Anteil. Ihr verbleibender affiner Anteil bleibt auf jedem der beiden Randintervalle von null getrennt, auch nach Abzug beider Restschranken. Es gilt $\max(\lvert e_x\rvert,\lvert e_y\rvert)\ge |e_y-ce_x|/(1+c)$. Die zertifizierten Vorzeichen und die strikte Konvexität bestimmen die Zahl der Einzelnullstellen. Die beiden Fehler verschwinden nie gemeinsam.

## 3. Grenzen jeder affinen Näherung

Für ein beliebiges affines $g$ und ein einzelnes Gewicht $w$ ist

$$
4\|w-g\|_\infty\ge |w(-1)-2w(0)+w(1)|.
$$

Eine untere Schranke des besten Maximalfehlers ist daher $(C_i-\rho(l_i+m_i+n_i)-l_i-n_i)/2$. Eine zugehörige obere Schranke folgt durch Subtrahieren der affinen Interpolation und von $A_i+B_i a$. Die verbleibende konvexe Funktion $C_i a^2+\text{Rest}$ liegt zwischen $m=-(l_i+n_i+m_i^2/(4C_i))$ und $b=C_i+\rho(l_i+m_i+n_i)$. Die untere Grenze folgt durch quadratische Ergänzung, die obere aus den Endpunkten. Hinzufügen der Konstante $(m+b)/2$ zur affinen Näherung garantiert einen Fehler von höchstens $(b-m)/2$.

Die Aussagen erlauben getrennte Parameter für jedes Gewicht und jeden Zweig. Sie sind mathematische Fehlergrenzen für die stationären Lösungen. Eine physikalische Präparation der Gewichte wird damit nicht hergeleitet.
