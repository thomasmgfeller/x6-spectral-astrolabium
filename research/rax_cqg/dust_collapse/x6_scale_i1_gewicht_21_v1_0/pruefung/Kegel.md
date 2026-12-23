# I1.14 · Welche Gleichung legt das Gewicht bei 21 fest?

Der strikte Vorbereich von 21 ist $P=\{0,1,2,15,16,17,19,20,22\}$. Das Ereignis 18 ist mit 21 unvergleichbar. Eine Rechnung, die nur Daten aus $P$ einliest, kann dennoch eine Modellgleichung für 18 verwenden. Auf diese Unterscheidung kommt es an.

**Satz.** In jeder der sechs Familien sei eine zulässige stationäre Lösung der Paarregel mit zwei gleich schweren Enden gegeben. Wir halten die gesamte Ordnung, die Präparation, alle Felder in $P$ und die Uhr bei 21 fest. Wir fordern sämtliche vorgeschriebenen Zeitgleichungen $F$ sowie die Reaktionsgleichungen $J$ auf $P\cup\{21\}$ und an den Hauptkindern. In diesem Teilsystem durchläuft $w_{21}$ ein offenes Intervall um den Ausgangswert. Dabei enthalten die Reaktionen alle Ausgänge über den Schnitt. Die hier gezeigte Freiheit verschwindet entlang dieser Variation, sobald auch die Reaktion bei 18 gefordert wird.

## Konstruktion

Es seien $G_j=\sum_{i\prec j}c_{ij}(t_j-t_i)$ und $R_i=J_i-J_i^{\rm soll}$. Die $m$ Hauptkinder haben dieselbe Uhr $u$, denselben Faktor $g=G_{23}$ und dasselbe Gewicht $r$. Das gesamte Endgewicht ist $H=2^{-20}$. Für $m=1,2$ gelten der Reihe nach $(b,h)=(-9,16),(16,-8)$ als Kopplungen von 21 bzw. 19 zu jedem Ende. Setze $M=m(u-t_{21})+bg$.

1. Variiere $w_{21}$ um $\xi$. Ändere jedes Kindgewicht um $\Delta r=G_{21}\xi/M$ und beide Enduhren um $g\Delta r/H$. Damit verschwinden die Änderungen von $R_{21}$ und allen Kindresten. Es gilt $M\ne0$ nach [I1.13](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/lauf/Kind.md). Die gleiche additive Verschiebung erhält den absoluten Abstand der Enduhren. Ihr relativer Versatz darf sich ändern.
2. Halte $R_{15}$ konstant durch die Wahl von $t_7$. Der Koeffizient ist $-8w_7\ne0$.
3. Halte $R_{17}$ und $R_{20}$ konstant durch die Wahl von $(w_8,X_8)$ mit $X_8=w_8t_8$. Die Zeilen $(8t_i,-8)$ haben Determinante $64(t_{20}-t_{17})>0$. Die Änderung der äusseren Beiträge an 16, 17, 20 ist dieselbe affine Funktion der Ursprungsuhr. Die Kopplungsunterschiede zu 18 und der Zusatz zu 19 betreffen unveränderte Felder. Die affine Funktion hat zwei verschiedene Nullstellen, somit bleibt auch $R_{16}$ unverändert.
4. Die Zeilen 19 und 22 lassen sich mit $(w_9,w_{10})$ bei festen Uhren ausgleichen. Die Determinante ist $-128(t_{10}-t_9)(t_{22}-t_{19})\ne0$.
5. Die Zeile 2 lässt sich mit $w_{11}$ ausgleichen, denn ihr Koeffizient ist $-8(t_{11}-t_2)\ne0$. Die Zeilen 0 und 1 bleiben unverändert.

Die veränderten Uhren bei 7, 8 und an den Enden kommen in keiner vorgeschriebenen $F$-Zeile vor. Alle Änderungen hängen stetig von $\xi$ ab, auch $t_8=X_8/w_8$ nahe dem positiven Ausgangsgewicht. Daher bleiben für hinreichend kleines $|\xi|$ alle strikten Zeit- und Gewichtsschranken erfüllt.

## Die zusätzliche Zeile bei 18

Für $\theta=(t_{18}-t_{19})/(t_{22}-t_{19})$ und $\lambda=10^{-11}-89\theta/8$ setze

$$
B=t_{21}-t_{18}+\theta\frac{19969}{256}(t_{21}-t_{22})+2\lambda(t_{21}-t_{15}),\qquad
D=-9m(u-t_{18})-m\lambda(u-t_{15})+hg.
$$

Um die Änderung von $R_{18}$ zu bestimmen, bilde die affine Funktion

$$
L(v)=\sum_{j=7}^{10}a_jw_j(t_j-v)+w_{21}(t_{21}-v)-9mr(u-v)+hH(T-v)
$$

mit $a=(1,-9,16,-8)$ und der mittleren Enduhr $T$. Aus den unveränderten Resten bei 19 und 22 folgen $\Delta L(t_{19})=0$ und $\Delta L(t_{22})=(89/8)w_7\Delta t_7-(19969/256)(t_{21}-t_{22})\xi$. Ferner gilt nach Zeile 15 die Beziehung $w_7\Delta t_7=2(t_{21}-t_{15})\xi-m(u-t_{15})\Delta r$. Interpolation bei 18 und Einsetzen der dortigen Kopplung $c_{18,7}=1-10^{-11}$ liefern

$$
\Delta R_{18}=-B\xi-D\Delta r=-\frac{BM+DG_{21}}{M}\,\xi.
$$

Der Zähler ist die Determinante der beiden reduzierten Gleichungen. Bei von null getrennter Determinante verletzt jede dieser Änderungen mit $\xi\ne0$ die Zeile 18. Damit wird weder eine zweite vollständige stationäre Lösung konstruiert noch bewiesen, dass ausschliesslich diese Zusatzgleichung die Freiheit beseitigen könnte.

## Sechs rationale Vergleiche

[Der Prüfer](kegel.py) setzt an den I1.13-Vergleichsfeldern für $D_{\rm Quelle}=1941$, $a=0$, $W=2049$ und Versatz $1/3$ an. Er verwendet je Familie $\xi=\pm10^{-7}$. Die Felder sind Näherungswerte. Der Test prüft die **Änderungen** sämtlicher geforderter Reste exakt mit Brüchen, einschliesslich der separat vorausberechneten Änderung bei 18. In allen zwölf Vergleichen gilt $6{,}40<\Delta R_{18}/\xi<6{,}42$. Diese Zahlen sind Stichproben. Die lokale Freiheit im Teilsystem folgt aus der Konstruktion.

Ausführung im entpackten Ordner mit Python 3.12 und Standardbibliothek

~~~sh
python3 -IBS kegel.py
~~~
