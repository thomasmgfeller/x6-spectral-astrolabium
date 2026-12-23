# I1.14 · Uhr und Gewicht bei 21 aus neun früheren Ereignissen

## Aussage und Voraussetzungen

Es gelten die [offene Variante A](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md) und die Vorbereitungen aus [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md). Zur Bestimmung bei 21 genügen die Uhren auf $P_{21}=\{0,1,2,15,16,17,19,20,22\}$, die Gewichte $x=w_{16}, y=w_{19}$, die frühen Reaktionsvorgaben $j_0,j_1$ und das Signal $s=\pm1$ von 2. Die direkten Eltern sind 19 und 22. Sie dürfen diese Daten samt Rollen weitergeben. Alle Modellkonstanten und die folgenden Kopplungsbedingungen sind bekannt. Ein Modusindex, der tatsächliche Wert der Uhr 3, die spätere Endzeit und eine Tabelle für 21 sind keine Eingaben. Dass die Gewichte x und y bereits vorliegen, bleibt eine wesentliche Voraussetzung.

Wir betrachten zunächst exakte Referenzlösungen. Es gibt $m=(3+s)/2$ gleichartige Kinder mit den direkten Eltern 4, 5, 6, 21. Die beiden Enden mit Gewicht $H/2$ und $H=2^{-20}$ empfangen alle diese Kinder. Wie in [I1.13](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/lauf/Kind.md) gibt es keine weiteren Nachfolger von 21 oder der Kinder. Die beiden Endspalten stimmen **in den hier verwendeten Zeilen** mit den Referenzspalten überein. Insbesondere erhalten 21 den Koeffizienten $b$, 19 und 22 jeweils $h$, die Kinder jeweils 1 und 18 den Wert 0. Für $m=1$ ist $(b,h)=(-9,16)$, für $m=2$ ist $(b,h)=(16,-8)$. Die Paarregel ist hinreichend. Die beiden Endzeiten dürfen mit $|\eta|<1$ wie in I1.13 um ihren Mittelwert T verteilt sein. Ihr Einfluss auf diese Zeilen hängt nur von T ab.

Grundlage sind die Gleichungen mit $\epsilon=10^{-11}$ und $K_s=2^{22}$, wobei $K_s$ die Quellensteifigkeit und kein Schnittmoment ist.

$$
F_j=19+\sum_i c_{ij}(t_j-t_i)^2,\quad G_j=\sum_i c_{ij}(t_j-t_i),\quad
J_i=\sum_j c_{ij}w_j(t_j-t_i)-w_iG_i.
$$

Die Zeilensummen laufen über die strikte Vergangenheit bzw. Zukunft. Die von null verschiedenen Koeffizienten für die verwendeten F-Zeilen stehen in [ort21.py](ort21.py), gegen die vollständige Ordnung geprüft in [band.py](band.py). Für $A=\sum c_{ij}, B_0=\sum c_{ij}t_i, C_0=19+\sum c_{ij}t_i^2$ hat die Wurzel $(B_0\pm\sqrt{B_0^2-AC_0})/A$ das entsprechende Vorzeichen von $G_j$. Es gelten $G_{18}<0$, $sG_{21}>0$ und $G_{23}>0$ auf den Referenzzweigen. Siehe [Wurzelwahl der Vorstufe, Abschnitt 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/sekanten.md), [Kindgleichung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/lauf/Kind.md) und die erneute Trennung in [band.py](band.py). Die ersten beiden Uhren können aus P berechnet werden. 18 ist mit 21 unvergleichbar. Die Rechnung zu 18 ist eine Konsequenz der vorgegebenen Modellform.

## 1. Den Beitrag von 18 isolieren

Setze $\tau=39/8$ und $d=K_s(t_{20}-t_{17})/\epsilon=D_{\rm Quelle}/10^6$. Für die Quellen 17 und 20 gilt $p_j=K_s(t_j-\tau)$. Die Funktion $A_0(v)=\sum_{j\succ20}c_{20,j}w_j(t_j-v)$ ist affin. Die Zeilen 16, 17 und 20 haben bei gemeinsamen Zielen die gleichen Koeffizienten bis auf die Korrekturen bei 18. Das Ziel 22 hat Gewicht null. Dazu kommt an 16 der Term von 19. Für $v_{18}=w_{18}$ gilt daher

$$
 A_0(t_{20})=p_{20},\quad A_0(t_{17})=p_{17}+\epsilon v_{18}(t_{18}-t_{17}),
$$
$$
 0=A_0(t_{16})-\epsilon v_{18}(t_{18}-t_{16})+(t_{19}-t_{16})y-G_{16}x.
$$

Aus der Geraden durch die ersten beiden Werte folgt nach Kürzen die numerisch besser auswertbare Form

$$
 v_{18}=\frac{d\,[\tau-t_{16}+(G_{16}x-(t_{19}-t_{16})y)/K_s]}
 {(t_{17}-t_{16})(t_{18}-t_{20})}.
$$

Der Nenner ist grösser als 0,12. Die Differenz der beiden Quelluhren liegt zwischen $4{,}53\cdot10^{-21}$ und $4{,}89\cdot10^{-21}$. Beide Uhren weichen um weniger als $2^{-51}$ von 4,875 ab. In binärer Gleitkommaarithmetik mit 53 Mantissenbits runden beide auf 4,875. Die Implementierung übernimmt Brüche. Alternativ müsste die Präparation d separat übertragen werden.

## 2. Welche gemeinsame Kinduhr ist vereinbar?

Mit $z=t_3$, $a_2=t_2$, $f=t_4=t_5=t_6$ folgt aus den drei identischen linearen Zeitgleichungen

$$
 f(z)=\frac{35-9a_2^2+z^2}{2(16-9a_2+z)}.
$$

Die ersten beiden Reaktionen liefern für $U(z)=((1-9a_2+16z)/8-j_0)/8-t_{16}x$ zunächst $U=f(w_4+w_5+w_6)$ und dann

$$
 P(z)=\frac{(a_2-2-9(z-1))/8-j_1}{8}
 +2(1-1/f)U+2(t_{16}-1)x-(t_{19}-1)y-(t_{18}-1)v_{18}=0 .
$$

Wegen $f'=(z-f)/(16-9a_2+z)$ ist $P'=-9/64+(1-1/f)/2+2Uf'/f^2>0{,}14$ auf $[3{,}1666;3{,}1667]$ für die geprüften Familien. Die Referenzwurzel liegt im Inneren. Der unten erläuterte Resttest sichert auch den Vorzeichenwechsel mit den endlichen Eingabefeldern. Mit z und f berechnet man aus $F_{23}=0$ die grössere Wurzel $u$ und $g=G_{23}>19$. Alle Kinder haben gleiche Uhren und durch die gemeinsame Endreaktion auch gleiches Gewicht r. Keine dieser Hilfsgrössen wird an ein früheres Ereignis zurückgeschrieben.

## 3. Zwei Gleichungen für zwei Gewichte

Schreibe $q=w_{21}$, $X=u-t_{21}$, $k=89/8$, $\delta=19969/256$, $p_{22}=K_s(t_{22}-\tau_{22})$. Die Zeile 15 ergibt

$$
 w_7(t_7-t_{15})=\kappa+2q(t_{21}-t_{15})-mr(u-t_{15}),\qquad
 \kappa=\frac{(1-\epsilon)x(t_{16}-t_{15})-9v_{18}(t_{18}-t_{15})-9y(t_{19}-t_{15})}{8}.
$$

Für $a_j=(1,-9,16,-8)$ an $j=7,8,9,10$ bilde
$$
 L(v)=\sum_{j=7}^{10}a_jw_j(t_j-v)+q(t_{21}-v)-9mr(u-v)+hH(T-v).
$$

Die Zeilen 19 und 22 schreiben $L(t_{19})=yG_{19}$ und $L(t_{22})=p_{22}+kw_7(t_7-t_{22})-\delta q(t_{21}-t_{22})$ vor. Bei 18 ist die Summe über 7 bis 10 gleich $v_{18}G_{18}+\epsilon w_7(t_7-t_{18})$. Mit $\theta=(t_{18}-t_{19})/(t_{22}-t_{19})$ und $\lambda=\epsilon-k\theta$ setzt man $L(t_{18})=(1-\theta)L(t_{19})+\theta L(t_{22})$ ein. Eliminiere $t_7$ über die Zeile 15 und $T$ über $H(T-u)=rg$. Mit der Reaktion an 21 erhält man

$$
 Bq+Dr=-C,\qquad -G_{21}q+Mr=-bHX,\qquad M=mX+bg,
$$
$$
 B=t_{21}-t_{18}+\theta\delta(t_{21}-t_{22})+2\lambda(t_{21}-t_{15}),
$$
$$
 D=-9m(u-t_{18})-m\lambda(u-t_{15})+hg,
$$
$$
 C=v_{18}G_{18}-(1-\theta)yG_{19}-\theta p_{22}+\lambda\kappa
 +w_7[\epsilon(t_{15}-t_{18})-\theta k(t_{15}-t_{22})]+hH(u-t_{18}).
$$

Hier ist D ein Matrixeintrag. Die Präparation wurde oben als $D_{\rm Quelle}$ bezeichnet. Mit $\Delta=BM+DG_{21}$ folgt

$$
 q=\frac{DbHX-CM}{\Delta},\qquad r=\frac{G_{21}q-bHX}{M}.
$$

Die äusseren Hüllen für $\Delta$ sind $[1137{,}098;1137{,}100]$ in N25 und $[-2053{,}654;-2053{,}653]$ in N26. Es gilt $|M|>177$ bzw. $>319$. Die eindeutige Lösung stimmt bei exakten Eingaben mit jeder Referenzlösung auf diesen Ästen überein. Die bestehende Existenzprüfung der Vorstufe bleibt erforderlich. Bei der tatsächlichen Fortsetzung rechnen die Kinder mit ihren eigenen Vorgängeruhren und dem neuen q wie in I1.13.

## 4. Uniforme Fehlerrechnung

Die [Intervallprüfung](band.py) normiert die drei Eingaben aus [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md) auf den Einheitswürfel. Eine Grösse wird durch ein Polynom p und einen absoluten Fehler e dargestellt. Die Norm ist die Summe der Beträge aller Koeffizienten. Für ein Produkt mit dem Paar $(p',e')$ genügt $\|p\|e'+\|p'\|e+ee'$. Alle Produkte bleiben vollständig, die Exponenten werden vor der Multiplikation auf Übertrag geprüft. Die Fehler werden rational nach oben gerundet. Insbesondere werden gleichartige Terme im Polynom vor der Betragsbildung zusammengefasst.

- Für eine quadratische Zeitgleichung mit Referenzpolynom $u_0$ sichert $|F(u_0)|<\rho\inf_{|u-u_0|\le\rho}|2G(u)|$ bei getrenntem Vorzeichen die eindeutige Nullstelle im Intervall. Der Abstand ist höchstens $|F(u_0)|/\inf|2G|$. Zur Wurzelberechnung mit ganzzahliger Quadratwurzel kommen höchstens $2\cdot10^{-68}$ hinzu. An der Kinduhr aus I1.13 genügt $10^{-68}$.
- Bei $v_{18}$ wird der Rest der kreuzmultiplizierten Gleichung durch die Untergrenze des Nenners geteilt. Für z wird zuerst $f(z_0)$ durch den linearen Rest der Zeile 4 eingeschlossen. Die Schranke aus $|fP(z_0)|/(\inf f\inf P')$ zuzüglich der Intervallbreite nach 192 Halbierungen liegt unter $1{,}26\cdot10^{-24}$. Das volle Fehlerintervall liegt im Inneren der Suchgrenzen.
- Am alten Paar $q_0,r_0$ seien $e_1,e_2$ die Betragsgrenzen beider Matrixreste. Bei der ersten Zeile wird vor der Normbildung mit $t_{22}-t_{19}>0{,}13$ multipliziert und danach zurückgeteilt. Für q genügt $(\sup|M|e_1+\sup|D|e_2)/\inf|\Delta|+10^{-68}$. Die Hüllen der Matrix berücksichtigen auch die exakten Referenzfelder über die I1.6-Feldschranke $6\cdot10^{-20}$.
- Für den Vergleich mit dem exakten Fixpunkt wird zum Tabellenabstand der Fehler der Koordinate $N+21$ aus dem [I1.6-Zertifikat](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/zertifikat.py) addiert. Die Variablenindizes und Radien stammen aus demselben Gleichungssystem. Die Vergleichswerte dienen ausschliesslich dem Nachweis.
- Anschliessend werden mit den echten Stammuhren u und r neu eingeschlossen. Die mittlere Enduhr erfüllt für das alte Endpolynom $T_0$ die Identität $HM(T-T_0)=mXH(u-T_0)+g[qG_{21}-bH(T_0-t_{21})]$. Beide Endspalten sind identisch, daher fällt der Versatz aus allen alten Reaktionen heraus. $J_{21}$ und die Kindreaktionen verschwinden identisch. In den weiteren Zeilen werden nur die Beiträge von 21, den Kindern und den Enden ersetzt. In der Differenz an 20 und 17 ist der zusätzliche Fehler höchstens $|t_{20}-t_{17}|(9|\Delta q|+16m|\Delta r|)$. Alle übrigen F-Zeilen bleiben unverändert.

Für die beiden Schnitte gelten weiter die Abschätzungen von [I1.13](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/337e5186c926d68bd4e5e1eb37c1b53e0490eefe/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/lauf/Kind.md) mit demselben Reaktionsbudget und denselben Feldern auf U. Die Rechenfehler beschreiben ausschliesslich Modellwerte. Eine reale Auslesegenauigkeit ist damit nicht belegt.

## 5. Abgrenzung

Die [Variation im Teilsystem](Kegel.md) erklärt die Rolle von 18. Die [vollständigen Gegenbeispiele](Gegenprobe.md) betreffen verschiedene Endanschlüsse. Der [Strukturtest](strukturtest.py) prüft ferner die Spalten der älteren I1.5-Klasse. Von je 512 Wahlmengen bleiben je 18 transitiv und dann 7 bzw. 14 unter den damaligen Erhaltungsbedingungen übrig. Davon lassen je sieben die verwendeten Zeilen unverändert. Bei den sieben übrigen N26-Spalten kommt ein Beitrag von 18 zum Ende hinzu. Dies ist eine Prüfung von Koeffizienten, keine Existenzbehauptung für jede Spalte.

Die drei Fälle aus I1.13 haben die gleichen Lesereingänge bis auf y. Bei unverändertem x ist die Differenz der beiden äussersten Gewichte bei 21 grösser als $2{,}2997015390681\cdot10^{-12}$. Ein Verfahren, das y weglässt, hat daher über diese drei Fortsetzungen einen grössten absoluten Fehler über $1{,}14985076953405\cdot10^{-12}$. Das ist kein Minimalitätsbeweis für die Eingaben unter der festen Paarregel.
