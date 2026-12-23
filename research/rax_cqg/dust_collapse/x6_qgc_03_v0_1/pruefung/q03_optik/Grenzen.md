# X6-QGC-03 · Toleranzen zwischen den beiden Versetzern

**Entwurfsrechnung für MTP-P0. Hardware NOT_RUN. P3 HOLD.** Grundlage ist die in X6-QGC-02 geprüfte Folge $Q(+45°),W(45°+\phi/4),Q(-45°)$ in Ausbreitungsrichtung. Der Solldrehwinkel der mittleren Platte darf modulo 90° gewählt werden. Das Vorzeichen einer solchen Umstellung ist im Ideal beiden Strahlen gemeinsam. Die Schranken gelten für jeden Sollwinkel, auch zwischen den Messstellungen.

## Ergebnis für die Auswahl

$a$ begrenzt den Betrag jedes Achsfehlers. $f$ begrenzt jeden Verzögerungsfehler in Wellen, also $|r_j|\le 2\pi f$. Beide Grenzen gelten an **jedem** der zwei Strahlorte. Sechs lokale Achsfehler und sechs lokale Verzögerungsfehler dürfen beliebig voneinander abweichen. $s$ begrenzt den verbleibenden Unterschied der skalaren Phasen beider Strahlen. $L$ ist ein Anteil der einfallenden Leistung im Einphotonenmodell, $D$ begrenzt den absoluten Fehler jeder ideal analysierten Ergebniswahrscheinlichkeit **bedingt auf die Mitte**.

| Achse | Verzögerung | $s$ in rad | Seitenlicht höchstens | $D$ in Prozentpunkten höchstens |
|---:|---:|---:|---:|---:|
| 0,1° | λ/100 | 0 | 0,8910 % | 0,9929 |
| 0,1° | λ/300 | 0 | 0,1006 % | 0,7316 |
| 0,05° | λ/300 | 0 | 0,0992 % | 0,3805 |
| 0,05° | λ/200 | 0 | 0,2226 % | 0,4199 |
| 0,05° | λ/200 | 0,010 | 0,2226 % | 0,9179 |

Für die beispielhafte Teilanforderung $L,D\le 0{,}005$ erlaubt die Schranke bei λ/200 und 0,05° noch $s=0{,}001614257$ rad. Bei festem $s=0$ kann man **wahlweise** den Achsfehler auf 0,061455° oder $f$ auf 0,007201081 anheben. Bei λ/300 und $s=0$ sind 0,067045° zertifizierbar. Die Kombination 0,1° und λ/100 lässt bei $L,D\le0{,}01$ nur 0,000146251 rad nach dieser Schranke übrig. Die Rastergrenzen grösstmöglicher **zertifizierter** Einzelparameter folgen aus monotoner Bisektion der unten angegebenen Obergrenzen. Sie sagen nichts über Kosten, Verfügbarkeit oder die exakte physische Machbarkeitsgrenze.

## Lokale Amplituden und Nullstellen

BD1 legt H auf $d$, V auf 0. Nach den lokal unitären Stapeln $T_H,T_V$ und BD2 sind $c=(T_H)_{VH}$ und $b=(T_V)_{HV}$ die Amplituden in der Mitte. $L_H=1-|c|^2$ geht nach $2d$, $L_V=1-|b|^2$ nach 0. Bei gleichem Stapel sind beide Verluste gleich. Bei H-Anteil $p$ bleibt $q=p|c|^2+(1-p)|b|^2$ in der Mitte. Bei $q=0$ gibt es keine bedingte Verteilung. Bei $bc=0$ gibt es keine relative Phase. Bei nur einem Nullzweig wird die maximale Distanz 1 als Supremum verstanden.

Der ideale Tausch, die folgende Hadamard-Platte und der bekannte Z-Rahmen können für den Vergleich abgezogen werden. Es bleibt $K=\mathrm{diag}(c,b e^{-i\phi})$ relativ zur idealen Identität. Für einen reinen Eingang ist das Quadrat des Spurabstands zum normierten Ausgang $p(1-p)|c-be^{-i\phi}|^2/q$. Dies gilt auch für eine Reinigung mit unverändertem Hilfssystem. Maximieren bei $p=|b|/(|c|+|b|)$ ergibt für jeden Eingang und jede gleiche Messung

$$
D_{\max}=\frac{|c-be^{-i\phi}|}{|c|+|b|},\qquad
D_{\max}^2=g_{\rm ist}^2+(1-g_{\rm ist}^2)\sin^2(\epsilon/2),
$$

mit $g_{\rm ist}=||c|-|b||/(|c|+|b|)$ und $\epsilon=\arg(bc^*e^{-i\phi})$. An einer idealen Dunkelstelle beträgt die bedingte Fehlwahrscheinlichkeit höchstens $D^2$, weil der zugehörige positive Messeffekt den idealen Zustand vernichtet. Relative Quotienten durch die Sollnull entfallen. Das Seitenlicht bleibt ein eigenes Ergebnis. Für unbedingte Verteilungen mit separaten Seitenorten gilt als grobe Schranke $1-q+qD$. Die Differenzdämpfung ist bereits in $D$ enthalten.

## Beweis für die drei Platten

Alle Winkel der Rechnung sind im Bogenmass. Mit Pauli-Matrizen $X,Y,Z$ sei $R(\alpha)=\exp(-i\alpha Y)$ und $N(h)=Z\cos 2h+X\sin 2h$. Nach Abspaltung der skalaren Phase ist die ideale Platte $P_j=\exp(-i\delta_j N(h_j)/2)$ für $\delta=(\pi/2,\pi,\pi/2)$. Die gestörte Platte ist exakt $R(\alpha_j)P_j E_j R(-\alpha_j)$ mit $E_j=\exp(-ir_j N(h_j)/2)$. Setze $F_j=P_j\cdots P_1$ und $[M]_j=F_j^\dagger M F_j$. Dann ist der relative Stapel

$$
F_3^\dagger T=[R(\alpha_3)]_3[E_3]_2[R(\alpha_2-\alpha_3)]_2
[E_2]_1[R(\alpha_1-\alpha_2)]_1 E_1 R(-\alpha_1).
$$

Es gelten $[Y]_1=-Z$, $[Y]_2=Z$. Damit erzeugen die inneren R-Drehungen auf der H-Komponente die Phase $\alpha_1+\alpha_3-2\alpha_2$, betragsmässig höchstens $A=4a$. Die fünf übrigen Generatoren liegen in der XY-Ebene. Das folgt aus $N_1=X$, $N_3=-X$ und der Spiegelung der XZ-Ebene an der Achse der idealen Halbwellenplatte. An jedem Ende stehen die beiden benachbarten Generatoren senkrecht zueinander, denn $Y\perp N_j$ und die Konjugation mit $P_j$ erhält $N_j$.

Setze $u=\tan a$, $v=\tan(\pi f)$ und $h^2=u^2+v^2$. Im betrachteten kleinen Winkelbereich hat jedes Endpaar nach Division durch das Produkt seiner beiden Kosinuswerte einen Diagonaleintrag $1\pm i\tan\alpha_j\tan(r_j/2)$. Der Betrag seines Nebendiagonaleintrags ist höchstens $h$ durch Orthogonalität. Nach Abziehen einer Z-Drehung von höchstens $uv$ bleibt eine transversale SU(2)-Drehung mit positivem Diagonaleintrag und Verhältnis Nebendiagonale zu Diagonale höchstens $h$. Z-Drehungen können ans Ende verschoben werden, weil ihre Konjugation nur die Richtung in der XY-Ebene ändert.

Es bleiben drei transversale Faktoren mit Verhältnissen höchstens $h,v,h$. Die Beträge der Nebendiagonalen eines Produkts addieren sich höchstens, also $L=(2h+v)^2$. Nach Division der drei Matrizen durch ihre positiven Diagonaleinträge haben sie die Form $((1,z_j),(-z_j^*,1))$. Die obere Diagonale des Produkts ist $1-\sum_{i>j} z_i z_j^*$ mit Realteil mindestens $1-3h^2$. Der Betrag des Imaginärteils ist höchstens $3\sqrt3 h^2/2$. Denn bei festen zwei komplexen Zahlen ist er der Betrag einer affinen Funktion der dritten. Ein Maximum ist deshalb auf allen drei Kreisrändern möglich. Bei kleinerem Winkelabstand $w\in[0,\pi]$ der beiden äusseren Richtungen trägt das äussere Paar höchstens $h^2\sin w$ bei. Die zwei übrigen Terme tragen zusammen höchstens $2h^2\sin(w/2)$ bei, entsprechend der Sehnenlänge. Die Summe wird bei $w=2\pi/3$ maximal.

Somit gelten für $3h^2<1$, $L<1$

$$
B=2uv+\frac{3\sqrt3 h^2}{2(1-3h^2)},\qquad
|\epsilon|\le P=2(A+B)+s,\qquad
g=\frac{L}{(1+\sqrt{1-L})^2},\qquad D=\sqrt{g^2+(P/2)^2}.
$$

$B$ ist eine Schranke pro Strahl und enthält alle höheren Ordnungen. Der Faktor zwei vor $A+B$ erlaubt beide lokalen Fehler. Die Phasenabweichung aus Achsen beginnt linear, die aus reiner Verzögerung im SU(2)-Teil quadratisch.

## Gegenproben und Grenzen

- **Unbeschränkte skalare Phase.** Der physische Betrag und die Polarisation eines Zweigs ändern sich durch $e^{i\chi}$ nicht. Schon $\chi=\pi$ im V-Zweig vertauscht helle und dunkle Z-Ausgänge bei perfektem Tausch und $\phi=0$. Damit bleibt ohne Schranke nur $D\le1$. In der Jones-Konvention mit fester schneller Phase ist der Zusatz $\sum_j(r_{j,V}-r_{j,H})/2$ höchstens $6\pi f$ im Betrag. Für $\phi=0$ und beide Viertelwellenplatten mit Fehlern $+2\pi/100$ am V-Ort und $-2\pi/100$ am H-Ort bei idealer Mittelplatte verschwindet das Leck exakt. Trotzdem ist $p_0(Y,+)=0{,}437333383$ statt 0,5. Eine physische mittlere optische Weglänge folgt allein aus der Verzögerungsspezifikation nicht.
- **Achsfehler.** Bei $\phi=0$, $(-a,+a,-a)$ und idealen Verzögerungen ist $\epsilon=2\arctan(\tan(4a)/\cos(2a))$. Für 0,1° beträgt der Y-Fehler 0,6981 Prozentpunkte. Damit scheitert das engere Ziel selbst bei perfekter Verzögerung. Für den reinen Mittelachsenfehler gilt $\epsilon=4\alpha_2$ ohne Seitenlicht.
- **Vier Platten.** Die Variante $Q(+45°),W(\theta),Q(+45°),W(+45°)$ hat bei $\phi=0$ vier parallele Achsen. Vier gleiche Fehler $r=2\pi/100$ geben exakt $\sin^2(2r)=0{,}0157084$ Seitenlicht trotz idealer bedingter Verteilung. Für drei Platten liefern $(r,r,-r)$ bei dieser Phase $\sin^2(3r/2)=0{,}0088564$ an einem Strahlort. Der andere kann unabhängig davon ideal sein.

Das Modell setzt verlustfreie lokale Platten, getrennte Seitenorte, idealen Eingang, ideale Versetzer, perfekte Modenüberdeckung und ideale Analyse voraus. Ein Fehler je Strahlort beschreibt keine beliebige Verzerrung quer durch den Strahl. Bei realen Spektren und Driften müssen die Schranken im gesamten beanspruchten Bereich gültig sein. Aus einem Pilotwert folgt dies nicht. Eine direkte Schranke der **gesamten** Restphase ersetzt $P$, falls sie dieselben Plattenfehler schon erfasst. Andere Verluste, Detektion und Statistik bleiben separat. Keine dieser Zahlen ist ein Messwert oder ein Abnahmekriterium für das Gesamtgerät.

## Reproduktion

Im Ordner dieses Dokuments mit Python 3.12 ausführen.

```sh
python3 -IBS grenzen.py | diff -u Grenzen.txt -
```

Die Obergrenzen verwenden rationale Arithmetik mit $\pi<355/113$, $\sqrt3<1{,}732051$, $\tan x\le x/(1-x^2/2)$ für die verwendeten positiven Argumente und $\sqrt{1-L}\ge1-L/(2-L)$. Quadratwurzeln im Zähler werden mit ganzzahliger Wurzel aufgerundet. Die nachfolgenden Jones-Proben mit Gleitkommazahlen prüfen explizite Gegenbeispiele und 131072 Kombinationen aus 32 Phasen und 64 lokalen Ecken je Strahl. Der Beweis deckt das Kontinuum ab.
