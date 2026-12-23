# I1.18 · Zwei unabhängige Grenzen der direkten Vorschrift

Die erste Grenze prüft nur den Kontrast unter der ursprünglichen Paarregel. Die zweite prüft nur die frühe Uhrenwahl, lässt die Endanschlüsse und selbst die Gewichtssumme frei. Die beiden Bedingungen sind getrennt wichtig. [grenze.py](grenze.py) rechnet beide nach.

## 1. Der Schalterkontrast verfehlt mindestens einen Zweig

Schreibe $E_s=\Delta_s-r_s$. Hier bezeichnet $\Delta_s$ den exakten [Referenzkontrast](Projektion.md) zur Paarregel und $r_s=(j_2-P_{15})/2$ den [direkten Schalterkontrast](Wachstum.md). Für jede in L, B oder U zugelassene Vorbereitung mit beiden möglichen Vorzeichen gilt

$$
\max_{s\in\{-1,+1\}} |E_s| > 0{,}00250.
$$

Es ist für den Beweis nicht nötig, $M=1/8$ oder $t_3=19/6$ zu fordern. Die Aussage betrifft einen Versuch, die beiden Kontraste für dieselben vorbereiteten Parameter D und a schon durch die direkte Regel festzulegen. Selbst unabhängig pro Zweig innerhalb der geprüften Grenzen variierende Stellwerte W ändern den Ausschluss nicht.

**Beweis.** Nach [I1.17](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Symmetrie.md) gilt $\partial_D\Delta_s>0{,}000215$, während $|\partial_Dr_s|<0{,}000041$. Beide Fehler steigen somit streng mit D. Sie fallen streng in a und W, da der Schalterkontrast keine dieser beiden Angaben benutzt. Die Hilfsstellen der Tabelle dienen ausschliesslich der Prüfung. Sie gehen in die Regel nicht ein.

| Modus | Trennstelle D | Obergrenze für E₋ an der Stelle | Untergrenze für E₊ an der Stelle |
|---|---:|---:|---:|
| L | 1945,184 | −0,002523259 | +0,002524435 |
| B | 1908,65 | −0,002510232 | +0,002515732 |
| U | 1941,002 | −0,031676662 | entfällt |

Die obere Grenze verwendet $a=-1{,}5\cdot10^{-9}, W=2048{,}99$, die untere Grenze die entgegengesetzten Randwerte. Die [geprüften Polynome](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md) schliessen jedes Einzelgewicht mit Fehler unter $6\cdot10^{-20}$ ein. Links von der Trennstelle und an ihr genügt jeweils der Minuszweig, rechts davon der Pluszweig. In U liegt die Trennstelle schon am rechten Rand. Einzelne Übereinstimmungen auf nur einem Zweig bleiben möglich. In der zusätzlichen Rasterprobe werden die 24 direkten Aufträge vor dem ersten der 216 Referenzläufe erzeugt. Die 108 Zweigpaare bestätigen die Schranke unabhängig von der Intervallauswertung.

## 2. Vier frühe Reaktionen erzwingen eine Zeitschranke

Wir lassen die ursprünglichen Stammereignisse, sechs Sonderkopplungen, die gewählten Zeitäste und die Sollreaktionen bestehen. Die ursprünglichen Enden dürfen durch beliebig viele unvergleichbare, offene Enden mit beliebigen Vorgängeridealen im Stamm, positiven Gewichten und Gesamtgewicht $H=2^{-20}$ ersetzt werden. Enduhren sind nichtnegativ, bei nichtleerer Vergangenheit folgt dies bereits aus der strikten Ordnung. Die übrigen freien Gewichte im Stamm dürfen sich ändern. Die vier Nullgewichte bleiben null. Schreibe

$$
S=2^{21},\qquad Z=S(t_3-19/6)\in[-32,34],\qquad
\bar T=\sum_k w_k t_k/H
$$

mit Summe über die offenen Enden. Dann gilt

$$
6{,}9+4Z < 185H\bar T.
$$

Wenn jedes Ende die Schalterstelle 2 in seiner Vergangenheit enthält, gilt sogar

$$
6{,}9+4Z < H(149\bar T-27).
$$

Insbesondere erfordert $Z=0$ eine gewichtete mittlere Enduhr über 39 000, mit der zweiten Annahme über 48 558. Umgekehrt impliziert bereits $\bar T\le250$ die notwendige Bedingung $Z<-1{,}7$. Die Zahl 250 ist ein Beispiel für eine zusätzliche Schranke, keine neue Modellkonstante. Die Zeitgrössen sind in Modelleinheiten angegeben.

**Beweis.** Verwende die Zeilen 0 bis 3 mit den ganzzahligen Gewichten $\lambda=(11,9,5,4)$. Diese Linearkombination wurde für den Nachweis gesucht. Sie ist keine Änderung des Reaktionsgesetzes. Die Beiträge zwischen den vier frühen Ereignissen belaufen sich auf

$$
L_0=\frac18\sum_{0\le i<j\le3}(\lambda_i-\lambda_j)c_{ij}(t_j-t_i).
$$

Mit der Sollreaktion $j_3=Z-(W-2048)$ bleibt nach Abzug der inneren Flüsse der Bedarf $K+4Z$. Hier ist

$$
K=\sum_{i=0}^{2}\lambda_i j_i-4(W-2048)-L_0.
$$

Da die frühen Vorgaben affin in D sind, genügen je Modus die Endpunkte. Mit dem ungünstigsten Stellwert und dem gesamten Z-Intervall folgt $K>6{,}92649$ in N25 und $K>7{,}22911$ in N26. Jeder weitere feste oder freie Nichtnullort j im Stamm hat einen nichtpositiven Koeffizienten $\sum_{i=0}^3\lambda_i c_{ij}(t_j-t_i)$ vor seinem Gewicht. Das wird über die ganzen Bereiche mit den [rationalen Uhrenintervallen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/monoton.py) geprüft. Die Uhren an 7 bis 10 sind hierfür unerheblich, weil die Koeffizienten von 0 bis 3 dorthin verschwinden. Nur die Enden können den positiven Restbedarf decken.

Für jedes Vorgängerideal V eines Endes mit Uhr T berechne $c_i(V)$ aus den Schichtzahlen. Der Beitrag pro Gewicht ist $uT+v$ mit

$$
u=\sum_{i=0}^3\lambda_i c_i(V),\qquad v=-\sum_{i=0}^3\lambda_i c_i(V)t_i.
$$

Der Prüfer erzeugt alle 452 bzw. 488 Ideale einschliesslich des leeren. Für jedes V ist $t_{\min}$ das Maximum von null und den bekannten unteren Uhrgrenzen in V. Die endliche Rechnung ergibt $u\le185$ und $v+(u-185)t_{\min}\le0$. Für $2\in V$ ergeben sich $u\le149$ und $v+(u-149)t_{\min}\le-27$. Wegen $T\ge t_{\min}$ gelten die entsprechenden oberen Schranken auch an der tatsächlichen Enduhr. Multiplikation mit den positiven Endgewichten und Summation liefern die Behauptungen.

Die Schranke lokalisiert eine Schwäche der Wahl $t_3=19/6$. Sie besagt nichts über den nötigen Endzeitbereich bei einer anders erzeugten Uhr mit deutlich negativem Z. Auch folgt aus ihr keine bestimmte Verteilung der Geschwistergewichte.

~~~sh
python3 -IBS grenze.py
~~~
