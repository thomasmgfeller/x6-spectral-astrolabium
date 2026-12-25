# I1.29 · Kann ein gemeinsamer Vorrat die Kette 0 → 1 → 2 → 3 versorgen?

**Befund.** Eine gemeinsame Bilanz gibt für beide Zweige einen zusätzlichen Bedarf zwischen 0,020831252179 und 0,020831257942 Modelleinheiten. Eine Kapazität von 0,020831257942 genügt rechnerisch, falls sich die zweite Entnahme nach der Wahl bei 2 dosieren lässt und der Rest separat erhalten bleibt. Wer den gesamten abzugebenden Betrag schon vor der Wahl festlegt, verfehlt mindestens einen Zweig. Ein ruhend mitgeführter Vorrat verschiebt zudem die ursprünglichen Uhrreaktionen. Ein autonomer Geber mit den alten Reaktionen bleibt offen.

## 1. Was wird erhalten?

Wir prüfen den Modus L der offenen Variante A für N25 und N26 mit den in I1.21 festgelegten Hilfsuhren in den Bandmitten. Dabei sind $W=2049$, $S=2^{21}$, $1941\le D\le1942{,}75$ und $|a|\le1{,}5\cdot10^{-9}$. Der Versatz der Hilfsuhren beträgt $8{,}96\cdot10^{-12}$ bzw. $5{,}05\cdot10^{-12}$. Die Wahl $s=-1$ oder $+1$ bei 2 bleibt ein Eingang. Das Gewicht von 3 und der Anschluss der Strecke 23 werden hier vorausgesetzt. I1.28 behandelt die Unterscheidbarkeit der Ziele separat.

Setze $u=w_1$, $w=w_2$, $b=w_3$ und $A=t_1-t_0$, $Y=t_2-t_1$, $T=t_3-t_2$. Am Prüfpunkt gelten

$$
u=w=b=U=1/8,\quad A=1,\quad Y=L=1+32/S,\quad t_2=B=1+L.
$$

Wir ersetzen nur die drei Paarbeiträge mit Koeffizient 1. Alle übrigen Terme, darunter 02, 03 und 13, bleiben gleich. Bei einer autonomen mechanischen Strecke mit verschwindenden kanonischen Randimpulsen ergibt die Randvariation die Uhrbeiträge $+H$ am Beginn und $-H$ am Ende. An inneren Grenzen genügen sich aufhebende Impulsterme. Die alte Teilwirkung ist $-(uA^2+wY^2+bT^2)/2$. Für die bisherigen Reaktionen braucht man der Reihe nach die Energien $u,wL,bT$. Das sind hier Anforderungen an den mechanischen Ersatz. Die stationären Lasten allein belegen keine verfügbaren Energievorräte.

| Grösse | Regel | Bedeutung |
|---|---|---|
| $R_1$ | $wL-u=1/524288$ | Zusätzlicher Eingang bei 1 aus I1.23 |
| $R_2$ | $bT-wL$ | Weiterer Eingang bei 2 aus I1.27 |
| $R$ | $R_1+R_2=bT-u$ | Zusätzliche Energie der gesamten Kette |

Der Wert $u$ aus der ursprünglichen Präparation ist bereits vorhanden. Bezieht man ihn ein, beträgt die benötigte Endenergie $u+R=bT$. Bei passiver Strecke 12 nach I1.25 erreicht nur $u$ das Ereignis 2. Dann fehlt dort schon $R$. Eine erneute Addition von $R_1$ wäre eine Doppelzählung. Ausserdem bleibt die Verschiebung der Reaktion an 1 um $-R_1$ bestehen. Bei durchgehend konstanter Energie $u$ lauten die vier Abweichungen $(0,-R_1,-R_2,R)$. Ihre Summe verschwindet, die einzelnen Reaktionen bleiben falsch.

## 2. Wie früh lässt sich die Abgabe festlegen?

Aus der Uhrzeile bei 3 folgt mit $y=A_3$ die benötigte **Nettoabgabe**

$$
r(y)=U\left[\frac{19}{6}-B-1+
\frac{y+1-19/6-(9-B)/8}{S+1}\right].
$$

Diese Formel wertet eine notwendige Bedingung aus. Das tatsächliche $t_3$ steht vor der Ankunft nicht zur Verfügung. Für eine echte Vorhersage verwenden wir ausschliesslich die im Voraus aus den vollständigen Gleichungen berechneten Polynome $H_s(x,v)$ aus I1.21. Hier sind $x=(D-1941{,}875)/0{,}875$ und $v=a/(1{,}5\cdot10^{-9})$. Unter dem dort zertifizierten Fehler $|A_{3,s}-H_s|<10^{-18}$ weicht $r(H_s)$ vom wahren Bedarf um weniger als

$$
\eta=h\,10^{-18}<5{,}961\cdot10^{-26},\qquad h=U/(S+1)
$$

ab. Diese Grenze betrifft die Auswertung im Modell. Die Koeffizienten selbst sind keine lokale Herleitung.

Für jede Koordinate übersteigt der Betrag des linearen Koeffizienten die Summe der Beträge aller übrigen abgeleiteten Koeffizienten. Die sechs Vergleiche laufen mit Brüchen. Deshalb sinken beide Polynome auf dem Quadrat $[-1,1]^2$ in $x$ und steigen in $v$. Die Differenz $H_- - H_+$ ist positiv, steigt in $x$ und sinkt in $v$. Schon das Maximum von $r(H_+)$ liegt samt Fehler unter dem Minimum von $r(H_-)$. Mit

$$
m=r(H_+(1,-1)),\qquad M=r(H_-(-1,1))
$$

folgt $m-\eta<R<M+\eta$, ebenso $0{,}020829<R_2<0{,}020830$.

**Wie gut kann ein vor der Wahl festgelegter Betrag sein?** Wir minimieren jeweils den grössten absoluten Abgabefehler über alle Präparationen und beide Zweige. Der Geber darf den Gesamtbetrag nach der Wahl nicht mehr ändern. Für zwei mögliche Bedarfe ist mindestens der halbe Abstand unvermeidlich. Der Mittelpunkt erreicht diese Grenze für zwei exakt bekannte Werte.

| Vor der Wahl zugängliche Angaben | Mitte des zertifizierten Fehlerintervalls | Gerundeter optimaler Maximalfehler |
|---|---|---:|
| Eine Konstante für alle Präparationen | $(M-m)/2$ | $2{,}88095791\cdot10^{-9}$ |
| $D,a$ exakt bekannt | $h(H_{-}-H_{+})(1,-1)/2$ | $2{,}42927712\cdot10^{-9}$ |

Für beide Zeilen liegt das Optimum im geschlossenen Intervall mit Radius $\eta$ um den **ungerundeten** Ausdruck. In der ersten Zeile liefern die zwei extremen Ecken die Untergrenze und $(m+M)/2$ als Abgabe die Obergrenze. In der zweiten Zeile vergleicht man die Zweige bei derselben Präparation. Das Maximum der Polynomdifferenz liegt bei $(1,-1)$. Die Hälfte der Summe der beiden vorhergesagten Bedarfe erreicht die Obergrenze für jede Präparation. Die Fehlerintervalle erfordern keine Monotonie der exakten Lösung. Bereits am kleinsten Zweigabstand muss mindestens eine Abweichung grösser als $2{,}42359\cdot10^{-9}$ sein.

**Bedingte Alternative.** Eine Kapazität $F=0{,}020831257942$ kann vorab feststehen. Bei 1 entnimmt man $R_1$. Nach der Wahl bei 2 berechnet man aus der 44-Bit-Nachricht von I1.26 und $s$ den Schätzwert $\widehat R=r(\widehat A_{3,s})$. Die zweite Entnahme lautet $\widehat R-R_1$. Wegen der dortigen Fehlerschranke gilt

$$
|\widehat R-R|<h\,10^{-11}<5{,}961\cdot10^{-19},\qquad
0<R_1<\widehat R<F .
$$

Am Ende stehen $u+\widehat R$ auf der Strecke und $F-\widehat R$ im Vorrat. Die Summe bleibt $u+F$. Das sind Sollwerte für eine Dosierung. Die 44 Bit dienen der Prognose von $A_3$. Ein exakter Schalterwert auf dem Kontinuum, ein Regler, seine Arbeit und die Rückwirkung eines real verstellten Schalters sind damit nicht gegeben.

## 3. Was kostet der mitgetragene Vorrat in der Wirkung?

Für den Vergleich mit I1.27 sei $P$ ein fester Profilparameter der dritten Strecke. Der offene Eingang stellt $bP$ als Gesamtenergie auf 23 her. Wir setzen $R_2(P)=bP-wL$ und $R(P)=bP-u$. Auf den vollständig durchlaufenen Profilen lautet die offene Differenz zur alten Wirkung

$$
\Delta I_{\rm offen}=\frac{u}{2}(A-1)^2+\frac{w}{2}(Y-L)^2+\frac b2(T-P)^2.
$$

Um die Vorratskosten isoliert zu sehen, betrachten wir den günstigsten Vergleichspunkt $T=P$ **erst nach der Variation**. Für jeden Einzelfall setzen wir also versuchsweise ein genau passendes Profil voraus. Das sichert keine verfügbare Wahl von $P$. Bei festem $P\ne T$ kommt der offene Fehler $b(T-P)$ an 3 und sein Gegenstück an 2 hinzu.

Wir ergänzen die reinen Ruhebeiträge eines mitgetragenen Vorrats, der auf 01 den Betrag $F$, auf 12 den Rest $F-R_1$ und auf 23 den Rest $F-R(P)$ trägt. Die Übergänge sind idealisiert ohne weitere Randterme. Dies prüft einen bestimmten Zusatz zur Wirkung, keine ausgearbeitete Kopplungsmechanik.

$$
\Delta I_F=\Delta I_{\rm offen}-FA-(F-R_1)Y-(F-R(P))T.
$$

Am Vergleichspunkt sind die ersten Variationsergebnisse

| Vorratsgesetz | $\Delta(J_0,J_1,J_2,J_3)$ | $\partial_{(u,w,b)}\Delta I$ | $\partial_P\Delta I$ |
|---|---|---|---|
| $F$ unabhängig fest | $(F,-R_1,-R_2,R-F)$ | $(-L-P,L^2,P^2)$ | $bP$ |
| $F=R(P)$ mitvariiert | $(R,-R_1,-R_2,0)$ | $(1,L^2,-PB)$ | $-bB$ |

Selbst wenn die Beträge numerisch identisch sind, unterscheiden sich die Variationen der beiden Gesetze. Alle übrigen Uhren, Gewichte, Quellimpulse und $W$ fehlen in der Differenz. Die Gewichtsableitungen sind formale Antworten der Gerätefamilie. Die stationären Gleichungen geben einige Gewichte fest vor.

**Kontrolle des Zukunftszugriffs.** Bei vollständiger Vorladung ist der Zusatz $-R(P)A-R_2(P)Y$. Wer schon vor der Variation $P=t_3-t_2$ einsetzt, addiert bei $T=P$ den Term $-bB\,(\delta t_3-\delta t_2)$. Damit würde die Vorladung bei 0 von der späteren Uhr abhängen und die Reaktionen an 2 und 3 nochmals verändern. Auch eine aus früheren Daten gesteuerte Verstellung müsste mit $\partial_P\Delta I\,\delta P$ und einer eigenen mechanischen Bilanz berücksichtigt werden.

## 4. Lässt sich der Fehler allein mit Staubkopplungen beheben?

Bei vollständig mitvariierter Vorladung fehlt am Vergleichspunkt der positive Wirkungsbetrag $G=R+LR_2$. Eine rein quadratische Reparatur $K$ aus Paaren von Uhrdifferenzen mit uhrunabhängigen Koeffizienten erfüllt $2K=\sum_i t_i K_{t_i}$. Die zur Korrektur erforderlichen Uhrableitungen geben rechts $G$. Der Wirkungsrest ist daher $-G/2$. Falls die Kopplungsänderungen auch gewichtsunabhängig sind, verlangt zusätzlich die Linearität in den Gewichten $K=\sum_j w_jK_{w_j}=G$. Dann sind bereits die Gradienten unvereinbar. Diese Erweiterung des Arguments aus I1.24 setzt die unveränderten übrigen Beiträge voraus.

Zur Gegenkontrolle stellt der Zusatz

$$
K=\frac12\left[RA^2+R_2Y^2/L\right]+\frac{G}{2}
$$

mit $R,R_2$ als Funktionen des festen $P$ Wert und erste Variation einschliesslich der Profilableitung am Prüfpunkt wieder her. Der zusätzliche statische Term verlässt die rein quadratische Klasse. Die zweite Ableitung der Gesamtdifferenz nach $t_0$ beträgt $u+R$. Eine physikalische Energiequelle folgt aus dieser algebraischen Reparatur nicht.

## 5. Reproduktion und Reichweite

Im entpackten Paket prüft `python3 -IBS a29/test.py` die beiden ursprünglichen Gleichungssysteme, sechs uniforme Ableitungsschranken, die Bedarfs- und Fehlerschranken sowie die symbolischen Variationen. Die 242 Auswertungen der 44-Bit-Regel dienen als separate Kontrollen. Die kontinuierlichen Grenzen folgen aus Koeffizienten und übernommenem Polynomzertifikat. Die Referenz `ref/` enthält I1.27 mit `a27/Herleitung.md`, `a26/test.py`, `ref/Uebergabe.md` und `ref/ref/ref/Genauigkeit.md`. Die Prüfung des übernommenen Zertifikats lässt sich im ursprünglichen I1.27-Paket mit `python3 -IBS verify.py` wiederholen.

Quellen auf dem Stand von [PR 627](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/627) sind [I1.24 zur Vorladung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/x6_scale_i1_24_v1_0/pruefung/a24/Herleitung.md) und [I1.25 zur passiven Kopie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b22ed26099e037e54458069276851a419948d55c/research/rax_cqg/dust_collapse/x6_scale_i1_25_v1_0/pruefung/a25/Herleitung.md).

Die Aussagen betreffen die drei angegebenen Teilstrecken. Vorbereitung, Umschaltung, Adressierung, Rückstellung und ein späterer Stopp sind durch die Bedarfszahl nicht abgedeckt. Eine veränderte Dynamik mit weiteren Kanälen oder Randimpulsen bleibt möglich. Keine externe Replikation. **P3 HOLD.**
