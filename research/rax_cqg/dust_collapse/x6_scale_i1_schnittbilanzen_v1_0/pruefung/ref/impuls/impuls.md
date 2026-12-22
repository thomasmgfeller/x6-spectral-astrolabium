# Was ist bei a = 0 tatsächlich null?

Im Staubsektor der offenen Variante A von [I1.12](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/pruefung/kanal.md) hat jeder der untersuchten Anschlüsse schon bei $a=0$ eine endliche Randlast. Der Zusatzimpuls verändert sie. Die Rechnung betrachtet stationäre Lösungen, keine zeitliche Folge von Stössen.

## Quellen und Rand

Die vier Quellen mit $K=2^{22}$ haben

$$
p_{15}=0,\quad p_{17}=(a-D/10^{17})/2,\quad p_{20}=(a+D/10^{17})/2,\quad p_{22}=-a.
$$

Die Summe ist immer null. Die stationären Gleichungen liefern $J_Z=p$ und $t_Z=\tau+p/K$. Der Eingang $a=J_{17}+J_{20}=-J_{22}$ regelt einen ausgeglichenen Anteil. Die Differenz $J_{20}-J_{17}=D/10^{17}$ bleibt positiv. Bei $a=0$ heben sich die zwei Beiträge in ihrer Summe exakt auf, bei beiden Zweigwerten $s=\pm1$. Ihre Uhrendifferenz bleibt $D/(10^{17}K)>0$. Der Schalter s steht in der Anfangsreaktion $J_2=\mu+s\delta$ und bestimmt die Kinderzahl $(3+s)/2$. Eine aus $a$ erzeugte Zufallsfluktuation ist in diesen Gleichungen nicht spezifiziert.

An einem maximalen Ende ohne Steller und ohne zusätzliches Randgerät ist bei fester Ordnung

$$
\Pi_j=\partial_{t_j}\mathcal I=J_j=h\sum_i c_i^j(t_i-t_j),\qquad h=2^{-21}.
$$

Die partielle Ableitung hält die übrigen Felder fest. Dieses Ende ist offen. An Steller und Quellen dagegen verschwinden die vollständigen inneren Zeilen, etwa $\partial_{t_3}\mathcal I=J_3-S(t_3-19/6)+(W-2048)=0$ und $\partial_{t_{17}}\mathcal I=J_{17}-\pi_{17}=0$. Das verlangt dort keine verschwindende Staubreaktion. Bei 19 gilt tatsächlich $J_{19}=0$, obwohl $w_{19}>0$ ist.

## Direkte Nullprobe

Setze $m=L$, $D=1941$, $W=2049$, $a=u=0$, wobei $t_A=T+u$ und $t_B=T-u$. In der Tabelle gilt für jede Zahl $k$ die Einschliessung $[k,k+1]\cdot10^{-15}$, auch für die negative Zahl. Die Eingaben stimmen bis auf den durch N bestimmten Zweig überein.

| Anschluss | $t_3$ | $w_{19}$ | $\Pi_A$ | $\Pi_B$ |
|---|---:|---:|---:|---:|
| N25, D1 | 3166665323138474 | 6670968906454 | 95664517606 | 95664517606 |
| N26, D1 | 3166665284525263 | 6535910802105 | 13210766694 | 13210766694 |
| N26, D2 | 3166665284433032 | 6535910783579 | 13210766700 | −104574240824 |

In D1 tragen beide Enden die ursprünglichen Eltern. Hier gilt exakt $\Pi_A-\Pi_B=-2hu\sum_i c_i^A$. Bei $u=0$ verschwindet diese Differenz für **alle** a. Die Summe ist der Impuls des ungeteilten Endes. In D2 hat B nur 23 und 24 als direkte Eltern. Dort ist bereits für $a=u=0$ auch die Differenz von null verschieden.

## Reaktion auf eine Änderung des Zusatzimpulses

Alle drei Modi L, B und U werden über ihre vollen Intervalle für D, $|a|\le1{,}5\cdot10^{-9}$, $|W-2049|\le0{,}01$ und $|u|\le1/128$ geprüft. Die Ableitung verändert nur a unter den Eingaben. Die mittlere Endzeit T und die inneren Felder folgen der stationären Lösung. Bei festgehaltenen beiden Endzeiten mit angepasstem D erhielte man eine andere Ableitung.

| Zweig | Last pro Ende | $d\Pi_j/da$ |
|---|---:|---:|
| N25 D1, A und B | $(9{,}53,9{,}68)\cdot10^{-5}$ | $(−0{,}002233,−0{,}002220)$ |
| N26 D1, A und B sowie D2, A | $(1{,}317,1{,}331)\cdot10^{-5}$ | $(−0{,}000187,−0{,}000185)$ |
| N26 D2, B | $(−1{,}059,−1{,}041)\cdot10^{-4}$ | $(0{,}002315,0{,}002329)$ |

Auf allen neun Quadern gilt $3{,}16666523<t_3<3{,}16666534$, $0{,}00630<w_{19}<0{,}00704$, $0{,}00154<dt_3/da<0{,}001624$, $0{,}2196<dw_{19}/da<0{,}2237$ und $-174<dT/da<-97$. Die Zahlen sind dimensionslos und hängen von der Normierung ab. Der Mittelwertsatz gibt

$$
|\Pi_j(a)-\Pi_j(0)|\le0{,}002329\,|a|<3{,}5\cdot10^{-12}.
$$

Bei $a\ne0$ sind weder die Last noch ihre Änderung gleich a. Eine Deutung als kleine Störung eines bereits vorhandenen Zustands ist mit diesen Rechnungen vereinbar. Die Annahme eines physikalisch ruhenden Vakuums und einer schichtweisen Verstärkung erfordert zusätzliche Dynamik.

## Reproduktion

[impuls.py](impuls.py) mit `python3 -IBS impuls.py` starten. Das unveränderte, entpackte Archiv wird über die Datei `ref/ref/SHA256SUMS` im [I1.13-Archiv](../../../X6_SCALE_I1_13_Pruefpaket.zip) geprüft. Der Aufbau nutzt dieselben zentrierten Gleichungen wie I1.12. Die normierte Relativzeit ergänzt die Stammreaktionen um $h(c_i^A-c_i^B)u$. Die rationale Kontrolle der Kontraktion $q<0{,}06$ und der strikten Zulässigkeit erfasst den ganzen jeweiligen Quader. Für die Steigungen wird die differenzierte Fixpunktgleichung $y=\Phi_x y+\Phi_a$ mit komponentenweisen Fehlerschranken gelöst, einschliesslich der Abhängigkeit des affinen Ursprungs. Die Kontrollpunkte verwenden den nachträglich eingeschlossenen Fixpunktfehler aus dem Residuum geteilt durch $1-q$ in der gewichteten Maximumsnorm. Anschliessend berechnet der Prüfer alle vorgeschriebenen F- und J-Zeilen und die vier Zeitmarken direkt mit beiden Enden neu. Die Restintervalle enthalten null und liegen betragsmässig unter $10^{-30}$. Die Existenz exakter Lösungen folgt aus der Kontraktion.
