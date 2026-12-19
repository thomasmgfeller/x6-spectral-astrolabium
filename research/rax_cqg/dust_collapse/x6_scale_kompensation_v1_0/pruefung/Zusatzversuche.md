# Zusätzliche Quellen und ein formal kompensierender Term

Diese Versuche ändern die Fortsetzungshypothese. Die 76 Zeilen, der Parameterbereich und die Matrix des Quellenapparats stehen in grundlagen/X6_SCALE_S1_Wirkung.md. Die Übertragung auf vier neue Nullorte und der Bezug auf 18 sind eigene Zusatzannahmen.

## Vier neue Nullorte

Ergänze genau vier Orte $q_i$ mit festem Gewicht null, mit $18\prec q_i\prec z$, und einen gewöhnlichen positiven Ort $z$. Jeder $q_i$ sieht als alte Vorgänger genau $J^-[18]$. Die innere Ordnung der $q_i$ ist vorerst frei. Alle alten Orte haben mindestens vier Zwischenorte zum Ziel. Die entsprechenden Paarwerte sind daher null. Setze $x_i=t_{q_i}-t_{18}$ und $y=t_z-t_{18}$. Die Zusatzwirkung ist

$$
-\frac{w}{2}\left[19+\sum_i b_i(y-x_i)^2\right]
-\pi^\top(x-\tau)+\frac{1}{2K}\pi^\top M\pi,
\quad M=I+\mathbf1\mathbf1^\top.
$$

Hier ist $b_i=\beta(\#\{j:q_i\prec q_j\})$ und $w=w_z$. Mit $d_i=y-x_i$ ergeben die vier Arten freier Variablen

$$
F=19+\sum b_i d_i^2=0,\quad G=\sum b_i d_i=0,\quad
\pi_i=w b_i d_i,\quad x=\tau+M\pi/K .
$$

Die referenzbedingte Änderung an 18 ist $\sum\pi_i=wG=0$. Die Gleichungen setzen eine stationäre gemeinsame Auswertung voraus. Zeit und Gewicht von $z$ sind frei. Die Gewichte der vier neuen Quellen sind wie beim alten Gerät fest null. Zusätzliche Kopplungsausnahmen an neuen Paaren gibt es nicht.

### Kopie der vorhandenen Tabelle

Bei $K\ge2^{21}$ und $\|\pi\|_\infty\le10^{-7}$ gilt $|x_i-\tau_i|\le r=5\cdot10^{-7}/2^{21}$. Wir lassen sogar jede mögliche Impulsbelegung in dieser Hülle zu. Sämtliche $2^{12}$ gerichteten Teilrelationen auf vier beschrifteten Punkten ohne Schleifen werden auf Transitivität geprüft. Damit verbleiben genau 219 strikte Ordnungen. Die 76 Tabellenzeilen ergeben 16’644 Kombinationen. Nur 4’180 überstehen bereits den notwendigen Test $\tau_j+r>\tau_i-r$ für $q_i\prec q_j$.

Für $A=\sum b_i$, $B=\sum b_i x_i$, $C=19+\sum b_i x_i^2$ gilt $G^2-AF=B^2-AC$. Im Zentrum $\tau$ nennen wir die berechneten Werte $B_0,C_0$. Der Betrag der rechten Seite ist mindestens

$$
|B_0^2-AC_0|-e_B(2|B_0|+e_B)-|A|e_C,
$$

wobei $e_B=r\sum |b_i|$ und $e_C=r\sum|b_i|(2|\tau_i|+r)$. Die Untergrenze übersteigt in allen 4’180 Fällen $6{,}361$. Damit scheitert die gemeinsame Nullstelle bereits an $F,G$, auch bei $A=0$. Ein gemeinsamer Zeitversatz aller Sollwerte ändert $B^2-AC$ nicht. Die Prüfung umfasst keine anderen relativen Kalibrierungen.

### Neu konstruierte Sollzeiten

Ordne $18\prec q_4\prec q_3\prec q_2\prec q_1\prec z$ als Kette. Setze

$$
s=\sqrt{152/89},\quad d=s(1,2,3,31/8),\quad y=6,\quad
w=2^{-30},\quad K=2^{21},\quad b=(1,-9,16,-8).
$$

Dann ist $0<d_1<\cdots<d_4<6$, $\sum b_i d_i=0$ und $\sum b_i d_i^2=-19$. Mit $x_i=6-d_i$, $\pi_i=w b_i d_i$ und $\tau_i=x_i-\pi_i/K$ gelten alle vier Arten Gleichungen. Die Impulsgrenze bleibt eingehalten. Der gemeinsame Anteil von $M\pi$ verschwindet. Die Sollwerte sind neu gewählt und die beiden mittleren verschieden. Wäre zusätzlich eine feste Präparation gefordert, müsste sie die berechneten Impulse liefern.

**Lokale Eindeutigkeit des gemeinsamen stationären Problems.** Bei freien neuen Impulsen folgt aus $G=0$ die Darstellung $d_i=(y-\tau_i)/(1+wb_i/K)$. Die Nenner sind positiv. In den beiden reduzierten Gleichungen $G,F$ setze $C_i=b_i^2/(1+wb_i/K)$ und $m_j=\sum_i C_i d_i^j$. Mit $\sum b_i=0$ und $G=0$ folgt am Lösungspunkt

$$
G_y=-wm_0/K,\quad G_w=-m_1/K,\qquad
F_y=2wG_w,\quad F_w=-2m_2/K.
$$

Somit ist die Determinante $2w(m_0m_2-m_1^2)/K^2>0$. Der Klammerausdruck ist $\sum_{i<j}C_i C_j(d_i-d_j)^2$. Der Satz über implizite Funktionen gibt lokale Eindeutigkeit in den Unbekannten sowie eine Lösung für hinreichend kleine freie Änderungen der Sollwerte. Es folgt keine dynamische Stabilität. Die Nachrechnung in quellen.py benutzt rationale Koeffizienten von $s$ und das rationale $s^2$.

**Warum damit keine sukzessive Geburt gelöst ist.** Fehlt $z$ noch, dann verlangen die unveränderten Gleichungen $\pi=0$ und $x=\tau$. Nach der Geburt sind alle vier Impulse ungleich null. Bei festgehaltenen vorherigen Nullorten wäre dieser Übergang unmöglich. Bei fest vorgegebenem von null verschiedenem $\pi$ wäre bereits die erste Stufe nicht stationär. Der Zusatz erlaubt eine gemeinsame stationäre Lösung mit unberührtem altem N26- oder N25-Zustand. Er liefert keine Abfolge stationärer Präfixe.

## Ein algebraischer Kompensator mit nur einer neuen Hilfsvariablen

Auch eine scheinbar einfachere Änderung kann täuschen. Setze $F=F_z$, $X=F-19$, ergänze eine freie Variable $u$ und definiere mit $0<\kappa<1/19$ die neue Wirkung durch

$$
-2\Delta I=wF+\kappa[(X-u)^2+u^2].
$$

Die Variation von $w,u$ verlangt $F=0$ und $u=X/2$. Jede Zeitableitung ist proportional zu $(w+2\kappa(X-u))\partial_t F$. Bei einer einfachen Nullstelle ergibt die freie Zielzeit $w=19\kappa\in(0,1)$. Alle alten Reaktionen sind dann unverändert. Es wäre voreilig, daraus einen positiven beobachtbaren Staubbeitrag abzuleiten. Die umkehrbare Variablentransformation

$$
\widetilde w=w+\kappa(F-38)/2,\qquad v=u-X/2
$$

liefert exakt $-2\Delta I=\widetilde w F+2\kappa v^2+361\kappa/2$. Auf der Lösung ist $\widetilde w=0$. Die Umparametrisierung gilt algebraisch, die Grenzen für das nominelle $w$ sind entsprechend mit zu transformieren. Das Beispiel behandelt die stationären Ableitungen. Ein additiver Beitrag pro Geburt kann in einem Vergleich unterschiedlicher Anzahlen durchaus relevant sein. Ohne unabhängige Messung des nominellen $w$ ist hier keine nichtverschwindende wirksame Last nachgewiesen.

Allgemeiner sei eine glatte Zusatzfunktion $V(a,b)$ der alten Felder $a$ und neuen Variablen $b$ auf einem offenen Produktgebiet gegeben. Wenn $\partial_b V$ dort identisch null ist, dann ist $V$ auf jeder zusammenhängenden Komponente in $b$ konstant. Ihre alten Ableitungen können dort keine mit $b$ veränderliche Gegenlast liefern. Dieser Befund verlangt unveränderte neue Gleichungen im gesamten Gebiet. Allein die Übereinstimmung auf einer Lösungsmenge wäre eine schwächere Bedingung.
