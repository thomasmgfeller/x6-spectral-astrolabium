# Was misst der Rand des Staubballs?

**Ergebnis.** Am Rand ist entscheidend, welche Ereignisse zur Schicht eines Vorgängers gehören. Schon in vierdimensionaler flacher Raumzeit wächst beim getrennten Zählen beider Seiten der Fehler der zeitlichen Metrikkomponente mit der Auflösung. Das lässt sich für den unten definierten Schnitt analytisch zeigen.

Im radialen Staubballtest trifft die geglättete Schichtmessung bei der Referenzmasse 4 in **10 von 512** Streuungen die Zwei-Prozent-Toleranz. Auf denselben Daten erreicht eine zusätzliche Auswertung der Lichtkegelrichtungen mit vorgegebener Uhrnorm **440 von 512**. Bei Masse 1/4 sind es nur 45. Keine der Methoden erreicht das Ziel von 95 % in allen Fällen.

**Urteil für P3.** Randübergreifende Intervalle müssen in dieser Messung erhalten bleiben oder ihr Beitrag muss rekonstruiert werden. Eine allgemeine Randwirkung ist damit noch nicht bestimmt. Uhr und Kugelfläche stammen in diesem Versuch aus bekannten Geometrien. Die Rekonstruktion beider Grössen aus X6 bleibt offen. P3 bleibt auf HOLD.

## 1 · Was wurde geprüft?

Die Modellprüfung [#528](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/09e7346f6655ebe0564e0c0f2d2b107583173957/research/rax_cqg/dust_collapse/p3_emergente_metrik_bd_randterme_v0_1) lieferte eine endliche Signaturschranke. Hier wechseln wir die Versuchsanordnung. Wir erzeugen die Vergleichsgeometrie unabhängig von der X6-Gleichung bei Ereignis 21. Die dortige Zusatzkopplung ist nur auf bestimmten Kanten definiert. Der Reproduktionstest rechnet die Originalfälle erneut. Auf einer beliebigen Streuung wäre eine Übertragung dieser Kopplung eine neue Modellannahme.

| Versuch | Vorgegeben | Zu prüfen |
|---|---|---|
| A · Vier Dimensionen | Flacher Vergangenheitskegel, ebene Trennfläche, affine Felder | Fehler im Erwartungswert des vierdimensionalen Operators bei getrennter Zählung |
| B · Zwei radiale Dimensionen | Staub innen, Vakuum aussen, Uhr, Flächen und zweidimensionale Poisson-Dichte | Masse, Vorzeichen, Empfindlichkeit gegenüber dem Rechenrand, Streuung |
| C · Zusatzkontrolle | Dieselben Felder, zuerst mit normierter Uhr, danach mit zusätzlicher Dichtemessung | Masseninformation in zwei Lichtkegelrichtungen, zusätzlich zwei Fälle mit gleichem Radius |

Die Radialrechnung benutzt den zweidimensionalen Raum der Symmetriesphären. Sein Volumenelement enthält **keinen** Faktor $4\pi R^2$. Eine vierdimensionale Streuung mit anschliessendem Weglassen der Winkel hätte ein anderes Mass und eine andere Ordnung. Versuch A ist eine Mittelwertrechnung. Nur B und C verwenden simulierte Einzelhistorien.

Im Paket fixiert Plan.md die primäre Skala und die Kriterien vor der Rechnung. Zusatzplan.md wurde nach Sichtung der Schichtergebnisse und vor dem Lichtkegeltest erstellt. Beides sind interne Protokolle ohne externe Zeitregistrierung. Der Versuch ist offen durchgeführt, ohne Fit und ohne externe Replikation. Die Dichte und die Parameter der Referenzen sind bekannt. Der Messcode erhält keine Zielmasse.

## 2 · Vier Dimensionen und ein künstlicher Schnitt

### Definition und Aussage

Wir arbeiten mit Signatur $(-,+,+,+)$ und einem fest eingesetzten Testpunkt am Ursprung. Seine Vergangenheit in Minkowski wird bei der Zeitdistanz $A>0$ abgeschnitten. Die anderen Punkte folgen einem homogenen Poisson-Prozess der Dichte $\rho$. Es werden die linearen Felder $T,X,Y,Z$ gelesen. Die Ebene $Z=0$ ist zeitartig, der Testpunkt liegt genau auf ihr. Keine physikalische Schale ist vorhanden.

Für einen linearen retardierten Operator $B$ verwenden wir

$$
\Gamma_B(U,V)=\tfrac12[B(UV)-U\,B(V)-V\,B(U)+UV\,B(1)].
$$

Jeder Vorgänger trägt damit die Hälfte seines Operatorgewichts mal $\Delta U\,\Delta V$ bei. In der Vollrechnung zählen alle inneren Ereignisse des kausalen Intervalls. In der getrennten Rechnung zählen für denselben Vorgänger nur die Zwischenereignisse seiner Seite. Danach addieren wir die beiden Antworten am gemeinsamen Testpunkt. Alle Vorgänger gehen genau einmal ein. Bei bloss getrennter Summation **mit ursprünglichen Schichtzahlen** ist die Differenz identisch null, sogar für jede einzelne Streuung.

Für den [vierdimensionalen Benincasa–Dowker-Operator](https://arxiv.org/abs/1001.2725) sind die ersten Schichtgewichte $(1,-9,16,-8)$, alle späteren null. Optional mitteln wir über unabhängige Ausdünnung der übrigen Punkte mit Behaltewahrscheinlichkeit $\epsilon$. Der effektive Dichteparameter ist $k=\epsilon\rho$, roh gilt $\epsilon=1$. Das Poisson-Mittel der Antwort lautet

$$
E\Gamma_{UV}=\frac{2 k^{3/2}}{\sqrt6}\int d^4y\,\Delta U\,\Delta V\,K(kV_y),\qquad
K(w)=e^{-w}(1-9w+8w^2-4w^3/3).
$$

$V_y$ ist das jeweils gezählte Intervallvolumen. Die Formel folgt durch Konditionieren auf den Vorgänger und Mitteln der vier Gewichte über eine Poisson-Zahl mit Mittel $kV_y$. Roh und geglättet haben bei gleichem $k$ dasselbe Ensemblemittel. Die Varianz muss gesondert bestimmt werden.

**Bedingter Satz für diese Messung.** Sei $\lambda=\pi k A^4/24$ und sei $\Delta$ der getrennte Erwartungswert abzüglich des vollständigen. Für $\lambda\to\infty$ gilt

$$
\frac{\Delta\Gamma_{TT}}{\lambda^{3/4}}\to -0{,}2776192\ldots,\qquad
\frac{\Delta\Gamma_{ZZ}}{\lambda^{1/4}}\to +0{,}384852\ldots,
\qquad
\frac{\Delta\Gamma_{XX}}{\lambda^{3/4}}\to -0{,}1388096\ldots .
$$

Für $Y$ gilt dasselbe wie für $X$. Die nachstehenden Integrale bestimmen die Konstanten exakt. Die Dezimalzahlen sind numerische Näherungen. Die Vorzeichen und Potenzen folgen analytisch. Der vollständige Erwartungswert hat dagegen die Grenzwerte $-1,1,1,1$.

| $\lambda$ | Voll, TT | Getrennt, TT | Voll, ZZ | Getrennt, ZZ |
|---:|---:|---:|---:|---:|
| 16 | −1,7534 | −5,5266 | 1,1944 | 0,7005 |
| 64 | −1,2682 | −8,1475 | 1,0810 | 0,9984 |
| 256 | −1,1181 | −19,3498 | 1,0376 | 1,4320 |
| 4096 | −1,0272 | −143,5626 | 1,0090 | 2,9582 |
| 65536 | −1,0067 | −1138,5149 | 1,0022 | 6,0337 |

Die Divergenz bezieht sich auf eine lokale Metrikmessung am Schnitt bei fester Kegeltiefe. Sie belegt weder einen physikalischen Oberflächenstress noch eine Divergenz der gesamten Gravitationswirkung. Insbesondere darf man sie nicht mit dem [Randbeitrag zur summierten kausalen Wirkung](https://arxiv.org/abs/2501.00139) gleichsetzen. Der Beweis nutzt den scharfen äusseren Zeitabschluss und die gewählten Felder. Andere Fenster, randferne Punkte und gekrümmte vierdimensionale Übergänge erfordern eigene Tests.

### Beweis des Schnittfehlers

Nach Skalierung auf $A=1$ bezeichne $u$ den positiven Zeitabstand, $r_\parallel$ den Abstand parallel zur Ebene, $q=\sqrt{u^2-r_\parallel^2}$ und $t=|Z|/q$. Es gilt $0\le t\le1$, $0\le q\le u\le1$. Nach Winkelintegration und Zusammenfassung beider Seiten beträgt das Mass $4\pi q^2\,du\,dq\,dt$. Der volle Intervallinhalt ist $\pi q^4(1-t^2)^2/24$.

Ein Lorentz-Boost parallel zur Ebene beseitigt die tangentiale Verschiebung der Endpunkte. Ein weiterer Boost in Normalenrichtung bringt das Intervall in sein Ruhesystem. In Einheiten der Intervall-Eigenzeit liegt die Ebene dort zur Zeitdistanz $s$ um $ts$ vom Mittelpunkt des räumlichen Querschnitts entfernt. Der Radius des Querschnitts lautet $b=\min(s,1-s)$. Der abgeschnittene Teil ist eine Kugelkappe. Der verbleibende Anteil ist

$$
F(t)=1-8\int_0^{1/(1+t)}(b-ts)^2(2b+ts)\,ds
=1-\frac{(1-t)^2(1+2t)}{2(1+t)^2}.
$$

Die Ebene halbiert ein Intervall mit beiden Endpunkten auf der Ebene. Für $t\to1$ verschwindet der verlorene Anteil quadratisch. Setze $D=8\pi(24/\pi)^{3/2}/\sqrt6$ und

$$
I_{pm}(F)=\int_0^1\!\int_0^1 q^p t^m K(\lambda q^4(1-t^2)^2 F(t))\,dq\,dt .
$$

Nach Integration über $u$ sind die drei Komponenten, jeweils geteilt durch $D\lambda^{3/2}$,

$$
TT=(I_{20}-I_{50})/3,\quad
ZZ=I_{42}-I_{52},\quad
XX=I_{20}/6-I_{40}/2+I_{50}/3.
$$

Für die Vollrechnung ersetzt man $F$ durch 1. Für $p=2,4$ und $a=(p+1)/4$ folgt mit $w=\lambda q^4(1-t^2)^2$

$$
\lim_{\lambda\to\infty}\lambda^a[I_{pm}(F)-I_{pm}(1)]
=H_{am}=\frac{\Gamma(a)P(a)}4
\int_0^1\frac{t^m[F(t)^{-a}-1]}{(1-t^2)^{2a}}\,dt ,
$$

$$
P(a)=(1-2a)(1-a)(1-2a/3).
$$

Denn $\int_0^\infty w^{a-1}K(w)dw=\Gamma(a)P(a)$. Der Grenzübergang **in der Differenz** ist erlaubt. Wegen $F\ge1/2$ ist $|K(wF)-K(w)|$ durch eine Konstante mal $(1-t)^2 w(1+w^3)e^{-w/2}$ beschränkt. Nach der Substitution ist der verbleibende Faktor bei $t=1$ höchstens von Ordnung $(1-t)^{2-2a}$ und für $a<3/2$ integrierbar. Für $p=5$ teilt man bei $1-t=\lambda^{-1/2}$. Im schmalen Bereich genügt die Schranke $O((1-t)^2)$, ausserhalb erhält man nach Substitution höchstens ein logarithmisches Integral. Der Differenzterm ist damit $O(\lambda^{-3/2}(1+\log\lambda))$.

Die drei Konstanten sind $DH_{3/4,0}/3$, $DH_{5/4,2}$ und $DH_{3/4,0}/6$. Die Integrale in $H$ sind strikt positiv. Das Polynom hat bei $3/4$ negatives und bei $5/4$ positives Vorzeichen. Diese Aussage benötigt keine Extrapolation aus der Tabelle.

### Kontrolle der ungeteilten Rechnung

Mit $v=u^2-|\mathbf r|^2$ ergibt sich für TT und jede Raumrichtung der gemeinsame Vorfaktor $D\lambda^{3/2}/2$ vor $\int_0^1K(\lambda v^2)J(v)dv$. Mit $L_v=\log[(1+\sqrt{1-v})/\sqrt v]$ lauten die beiden Gewichte

$$
J_T=\frac{(2-v)\sqrt{1-v}-v^2L_v}{8},\qquad
J_Z=\frac{(2-5v)\sqrt{1-v}+3v^2L_v}{24}.
$$

Die konstanten, linearen und quadratischen Glieder verschwinden im Limes wegen $P(1/2)=P(1)=P(3/2)=0$. Es verbleibt $+v^2\log(v)/16$ für die Zeit und das Negative für den Raum. Die Substitution $w=\lambda v^2$ gibt für TT den Wert $D\Gamma(3/2)P'(3/2)/128=-1$. Der Rest ist $O(\lambda^{-1/2})$. Gemischte Einträge verschwinden durch Spiegelung. Der Beweis gilt für dieses endliche Fenster. Er setzt keinen allgemeinen Grenzwertsatz für unstetig abgeschnittene Testfelder voraus. Zu den Voraussetzungen im glatten Fall siehe [Belenchia, Benincasa und Dowker](https://arxiv.org/abs/1510.04656).

## 3 · Masse und Zeit an einer bekannten Stauboberfläche

### Vergleichsgeometrie und Messgrössen

Wir verwenden die [räumlich flache Oppenheimer–Snyder–Datt-Variante](https://arxiv.org/abs/1407.3577) mit $G=c=1$, ohne kosmologische Konstante. Im mitbewegten Inneren fällt druckfreier homogener Staub. Der schichtfreie Anschluss an das Schwarzschild-Vakuum ist vorgegeben. Die induzierte Metrik und die extrinsische Krümmung stimmen bei gleicher Normalenrichtung überein. Die äussere Uhr setzt die marginal gebundene Freifallzeit fort. Die Materiegrenze trägt keinen normalen Staubfluss.

Der Prüfpunkt liegt bei $T_*=5\sqrt5/6$, Anfangsradius 10. Wir setzen die Uhr dort auf null. Der aktuelle Radius ist $r=10(1-\sqrt{M}/8)^{2/3}$ und $s=\sqrt{2M/r}$. In den Koordinaten Freifallzeit $T$ und Arealradius $R$ gilt am Prüfpunkt

$$
\Gamma_{TT}=-1,\qquad \Gamma_{TR}=s,\qquad
\Gamma_{RR}=1-s^2,\qquad \det\Gamma=-1 .
$$

Die tiefgestellten Feldnamen bezeichnen hier die Argumente von $\Gamma$, also Einträge der **inversen** Metrik. Der Leser berechnet aus jeder gelieferten Fläche $\mathcal A$ den Radius $R=\sqrt{\mathcal A/(4\pi)}$. Der Vergleichswert ist die [Misner–Sharp-Masse](https://arxiv.org/abs/2005.04770)

$$
m=\frac{r}{2}(1-\Gamma_{RR}).
$$

Am Rand des schweren Falls ist $r=8{,}254818$ und $\Gamma_{RR}=0{,}030869>0$. Eine falsche Vorzeichenausgabe ist ein eigener Fehler. Aus dem Vorzeichen allein folgt kein vollständiger Nachweis einer gefangenen Fläche.

### Derselbe Rand mit vier verschiedenen Zählweisen

Die zwei vergangenen Nullkoordinaten $x,y$ liegen im Einheitsquadrat. Der Testpunkt liegt bei $(0,0)$, die materielle Oberfläche auf $x=y$, die Staubseite bei $x\le y$. Die Zwischenereignisse zu einem Punkt liegen im offenen Rechteck zwischen ihm und dem Ursprung. Die Orientierung beider Ränge gibt die kausale Ordnung vor.

| Code | Rechnung | Was sich ändert |
|---|---|---|
| 0 | Voll | Alle Vorgänger und alle Zwischenereignisse |
| 1 | Getrennt | Beide Seiten tragen bei, jede zählt nur eigene Zwischenereignisse |
| 2 | Innen | Nur die innere Hälfte, mit eigenen Schichtzahlen |
| 3 | Puffer | Äusserer Rechenrand nach $x-y=1/2$ verlegt, alle verbleibenden Intervalle neu gezählt |

Die Trennfläche bleibt in allen Varianten an derselben Stelle. Bei $M=0$ sind beide Seiten flach. Dort ist die markierte Fläche eine rein künstliche Kontrolle. In den übrigen Fällen liegt die innere Grenze des Vakuums am mitbewegten Staubrand. Das numerische Fenster greift auf eine Umgebung des Randes zu. Es modelliert keine endliche, isolierte Raumzeit.

### Messregel und Statistik

Die physische Poisson-Dichte im zweidimensionalen Quotienten ist $\rho_2=2N$ in Fenstereinheiten. Die mittlere Punktzahl im flachen Quadrat ist $N$. Die effektive Dichte ist $k_2=2L$, der Anteil $\epsilon=L/N$. Für eine strikte Intervallzahl $n$ hat der [zweidimensionale Operator](https://arxiv.org/abs/1403.1622) die rohen Gewichte $(1,-2,1)$ in der quadratischen Form bis auf den gemeinsamen Vorfaktor. Nach Mittelung über Ausdünnung ist die Auslese

$$
\widehat\Gamma(U,V)=4L\epsilon\sum_i
\left[\sum_{j=0}^2 b_j\,\Pr(\operatorname{Bin}(n_i,\epsilon)=j)\right]\Delta U_i\Delta V_i .
$$

Bei $L=N$ wird die rohe Regel ohne Division durch null eingesetzt. Die ursprüngliche Streuung bleibt zufällig. Die zusätzliche Ausdünnung wird analytisch gemittelt. Ihre Wirkung auf die Schichtzahl ist exakt binomial. Der deterministische Vergleich ist

$$
E\widehat\Gamma=4L^2\int C(x,y)\,e^{-w}(1-2w+w^2/2)\,\Delta U\,\Delta V\,dx\,dy,\quad w=2L V(x,y).
$$

Hier ist $C/2$ die Volumendichte und $V$ der nach der jeweiligen Zählregel verbleibende Intervallinhalt. Erwartungswerte der Matrixelemente ergeben die mittlere Masse durch Linearität. Die Determinante der mittleren Matrix und das Mittel der Einzeldeterminanten sind getrennt erfasst.

Für jedes $M\in\{0,1/4,1,4\}$ und $N\in\{512,4096,32768\}$ wurden 512 Streuungen generiert. Die vier Randvarianten und $L=8,32,N$ verwenden jeweils dieselben Punkte. Das sind 6’144 primäre Realisierungen mit insgesamt 80’397’988 Ereignissen vor den Schnitten. Die 73’728 Tabellenzeilen sind **keine** unabhängigen Wiederholungen. Die Referenzrechnungen benötigen keine statistische Hochrechnung aus den Schichten.

Das Ziel für positive Massen ist ein Fehler von höchstens zwei Prozent im Mittel und bei mindestens 95 % der einzelnen Realisierungen. Für $M=0$ gilt absolut 0,005. Diese Schwellen beurteilen den Leser im Versuch. Sie sind kein Freigabekriterium der Theorie.

## 4 · Was die Schichten tatsächlich messen

### Primärversuch am vollständigen Quadrat

Festgelegt waren $N=32768$, $L=32$. Die Spalte Integration enthält den Erwartungswert aus dem Kontinuumsintegral der **diskreten** Messregel. Die Streuung ist die Stichprobenstandardabweichung einer einzelnen Messung.

| Sollmasse | Integration | Stichprobenmittel | Streuung | Treffer von 512 |
|---:|---:|---:|---:|---:|
| 0 | 0,31250 | 0,26800 | 1,36318 | 2 |
| 1/4 | 0,55159 | 0,61351 | 1,61920 | 0 |
| 1 | 1,30409 | 1,39542 | 2,20834 | 4 |
| 4 | 4,31286 | 4,34688 | 4,01864 | 10 |

Im schweren Fall ist $E\widehat\Gamma_{RR}=-0{,}044931$. Gleichzeitig ist $\det(E\widehat\Gamma)=-0{,}997966$. Eine fast richtige Determinante übersieht hier das falsche Vorzeichen. In den Einzelrechnungen ist das Vorzeichen nur 237-mal richtig. Bei $L=128$ liefert die Integration $+0{,}022044$ und $m=4{,}03643$. Für diese Skala liegt kein entsprechender Hauptversuch zur Streuung vor. Sie wurde nicht als Ersatz für $L=32$ gewählt.

### Was eine höhere Dichte ändert

Für $M=4$ und $L=32$ sinkt die Streuung der Masse beim Übergang von 512 über 4096 auf 32768 nominelle Punkte von 34,44 über 11,65 auf 4,02. Der Mittelwert der Regel bleibt bei festem $L$ unverändert. Bei $L=8$ und höchstem $N$ ist die Streuung 0,49, der integrierte Mittelwert jedoch 5,46. Roh wächst die gemessene Standardabweichung von rund 11’796 auf 657’085. Ein kleines Streuintervall und ein kleiner systematischer Fehler sind getrennte Anforderungen. Diese drei Dichten beweisen kein asymptotisches Varianzgesetz.

### Randkontrolle bei unveränderter Physik

| $M$ | Voll | Getrennt | Innen | Puffer |
|---:|---:|---:|---:|---:|
| 0 | 0,3125 | 2,3152 | 3,6576 | 1,6069 |
| 1/4 | 0,5516 | 2,7081 | 3,1635 | 1,7508 |
| 1 | 1,3041 | 4,0533 | 3,1740 | 2,2726 |
| 4 | 4,3129 | 9,4856 | 4,6546 | 4,4416 |

Die Tabelle zeigt integrierte mittlere Massen bei $L=32$. Für $M=4$ ändert die getrennte Zählung den Erwartungswert um 5,17269. Die 512 gepaarten Differenzen ergeben 5,15774 mit Standardabweichung 0,79033. Der verschobene Rechenrand allein verändert das Integral um 0,12877. Der empirische Unterschied ist 0,04927 bei einer Streuung von 3,86317. Die vier Varianten gehören zur gleichen zugrunde liegenden Physik.

### Exakte Gegenprobe in zwei flachen Dimensionen

Für $M=0$ gilt im vollen Quadrat

$$
E\widehat\Gamma_{RR}=1-2/L+(1+2/L)e^{-L}.
$$

Dazu in einer der beiden Hälften $q=\max(x,y)$ und $t=\min(x,y)/q$ verwenden. Das Volumen ist $q^2 f(t)/2$, mit $f=t$ im Vollfall und $f=t-t^2/2$ bei getrennter Zählung. Für beide Hälften zusammen ergibt die Integration über $q$

$$
E\widehat\Gamma_{RR}=\frac{L^2}{2}\int_0^1(1-t)^2 e^{-Lf(t)}(1-Lf(t))\,dt .
$$

Im getrennten Fall liefert $z=f(t)$ das Gewicht $\sqrt{1-2z}$ auf $[0,1/2]$. Sein konstanter Anteil trägt asymptotisch null bei, der lineare Anteil $-z$ liefert $1/2$. Der Rest ist $O(1/L)$, wie die Taylorentwicklung auf $[0,1/4]$ und die exponentielle Schranke auf dem Rest zeigen. Die getrennt gemessene Masse geht für $r=10$ folglich gegen **2,5**, obwohl die Sollmasse genau null ist. Hier bleibt ein endlicher Fehler. Im vierdimensionalen Versuch A war er unbeschränkt.

## 5 · Lässt sich die Masse aus den Lichtkegelrichtungen lesen?

### Zusatzversuch auf denselben Punkten

Der Leser erhält nur die Vorgänger des Messpunkts mit Zeitabständen und Kugelflächen. Er nutzt keine Nullkoordinaten, keine Innenmarkierung, keine Zielmasse und keine Schwarzschild-Formel für die Geschwindigkeiten. Vorausgesetzt sind eine gemeinsame zeitartige Uhr und ein areales Skalarfeld auf beiden Seiten. Im Hauptvergleich dieser Zusatzmethode ist die Norm der Uhr vorgegeben.

Seien $v_-,v_+$ die zwei radialen Nullgeschwindigkeiten in den Koordinaten $T,R$. Der Kovektor $dR-v\,dT$ hat Norm null. Somit

$$
\Gamma_{TT}v^2-2\Gamma_{TR}v+\Gamma_{RR}=0,\qquad
\Gamma_{RR}=\Gamma_{TT}v_-v_+.
$$

Bei $\Gamma_{TT}=-1$ ergibt sich $m=r(1+v_-v_+)/2$. Die Referenzwerte $v_\pm=-s\pm1$ dienen nur zur Kontrolle. Die zwei Richtungen werden aus dem Datenrand geschätzt. Dass der Leser die Zeitnorm übernimmt, ist ein Informationsvorteil gegenüber der Schichtmessung.

Mit $h=0{,}24$ werden die kleinsten und grössten Werte von $(r-R)/\tau$ für $\tau=-T$ in den Fenstern $[h/4,h/2]$ und $[3h/4,h]$ gesucht. Für jede Richtung extrapolieren wir die beiden Extremwerte $q_1,q_2$ mit ihren tatsächlichen Zeiten linear auf null,

$$
\widehat v=\frac{\tau_2 q_1-\tau_1 q_2}{\tau_2-\tau_1}.
$$

Bei einer leeren Auswahl wäre das ein Fehlschlag. Alle Fenster waren besetzt. Die Messung verwendet den abgetasteten Rand des **vergangenen Lichtkegels**. Dieser ist eine andere Fläche als das zeitartige Weltrohr des Staubs.

| Ziel | Mittel mit Uhrnorm | Standardabweichung | Treffer mit Uhrnorm | Treffer mit gezählter Norm |
|---:|---:|---:|---:|---:|
| 0 | 0,04269 | 0,04010 | 52 | 21 |
| 1/4 | 0,28934 | 0,03504 | 45 | 24 |
| 1 | 1,03891 | 0,03844 | 194 | 100 |
| 4 | 4,03674 | 0,04653 | 440 | 440 |

Jede Spalte mit Treffern bezieht sich auf 512 Realisierungen. Im schweren Fall sind 10 Erfolge gemeinsam, 430 treten nur beim Verfahren mit den Lichtkegelrichtungen auf, kein Erfolg nur bei der Schichtmessung und 72 bei keinem der beiden. Das Vorzeichen von $\Gamma_{RR}$ ist bei der Lichtkegelprobe 486-mal richtig. Die Massenquote von 85,94 % hat ein zweiseitiges exaktes 95-%-Binomialintervall von 82,62 bis 88,83 %. Für die Schichtmessung sind es 1,95 % mit Intervall 0,94 bis 3,56 %. Diese marginalen Intervalle setzen unabhängige identisch verteilte Streuungen pro Fall voraus. Sie berücksichtigen weder Modellauswahl noch Mehrfachvergleiche oder Fehler der Referenzfelder.

**Zusätzliche Zeitnorm aus der Punktzahl.** Bei lokal konstantem metrischem Block enthält die Kegelspitze bis $h$ das Volumen $h^2/(-\Gamma_{TT})$. Dies folgt aus der Breite $(v_+-v_-)\tau$ mal der Volumendichte $1/\sqrt{-\det\Gamma}$. Als weitere Diagnose ersetzen wir die 1 in $-\Gamma_{TT}$ durch $2Nh^2/n_h$, wobei $n_h$ die Punktzahl in der Spitze ist. Bei endlichem $h$ sind Geometrievariation und Nichtlinearität des Kehrwerts relevant. Bei kleinen Massen verschlechtert sich die Präzision. Auch diese Variante setzt die Zeitwerte, die Flächen und eine bekannte Dichte voraus.

**Warum der Puffer hier ausreicht.** Innen gilt $\tau\ge(x+y)/2$. Aussen ist bei festem $y$ die Ableitung von $\tau$ nach $x$ gleich $a(x)(1-\sqrt{2M/R})/[2(1-s/w(x))]\ge1/2$, da $R\ge r a(x)$. An der Grenze gilt $\tau(y,y)\ge y$. Damit impliziert $\tau\le0{,}24$ stets $x-y\le0{,}48$. Der Schnitt bei 0,5 entfernt keinen benutzten Punkt. Die beiden Ergebnisse wurden in allen 3’072 Vergleichen auf Gleichheit geprüft. Das ist eine Folge des gewählten Puffers, keine allgemeine Unabhängigkeit von beliebigen Grenzen.

### Gleiche Fläche, zwei Massen

Die Hauptreferenzen verknüpfen bei festem Anfangsradius und festem Zeitpunkt den aktuellen Radius bereits mit der Masse. Um diese mögliche Abkürzung zu prüfen, wurden zwei neue Serien mit je 512 Streuungen bei **identischem Radius 9** erzeugt. Hier ändert sich die Vorgeschichte gegenüber der Hauptserie. Die Einsatzzeit ist in jedem Fall der lokale Uhrnullpunkt.

| Masse | Mittel | Kleinster bis grösster Messwert mit Uhrnorm | Treffer |
|---:|---:|---:|---:|
| 1/4 | 0,28736 | 0,22487 bis 0,52791 | 47/512 |
| 9/4 | 2,28695 | 2,20435 bis 2,52822 | 343/512 |

Die beobachteten Bereiche überlappen nicht. Die beiden Feldumgebungen tragen damit in diesem Versuch unterscheidbare Information über die Masse. Aus zwei getrennten Stichprobenbereichen folgt keine fehlerfreie Klassifikation künftiger Daten. Die positive Abweichung im Mittel von ungefähr 0,04 tritt bereits bei Masse null auf. Sie wurde nicht nachträglich subtrahiert.

### Bedingte Konsistenz der Zusatzmethode

Ein hinreichendes Argument für die Richtungen ist möglich, wenn die Felder exakt sind, die Nullzweige den lokalen Kegelrand bilden und die Dichte im Diagramm $(T,R)$ stetig und positiv bleibt. Unterstelle für die beiden Randquotienten $q_\pm(\tau)=v_\pm+c_\pm\tau+O(\tau^2)$ mit beschränkter erster Ableitung. Diese Annahme ist für die beiden einseitig glatten Referenzzweige am betrachteten regulären Ereignis erfüllt. Das Fenster muss innerhalb des verfügbaren Kegels liegen.

Für das äussere Maximum wähle in jedem Fenster einen Zeitpunkt mit maximalem Randquotienten. Ein einseitiges Teilintervall der Länge proportional zu $h^2$ um diesen Zeitpunkt und ein innerer Streifen der Breite proportional zu $h^2$ in der Quotientenkoordinate haben Volumen mindestens $c h^5$. Der zusätzliche Faktor $h$ kommt vom Jacobi-Faktor $\tau$ beim Wechsel von $R$ auf den Quotienten. Die Randfunktion ändert sich über diesen Streifen um höchstens $O(h^2)$. Ist er besetzt, so liegt das beobachtete Maximum auch an **seinem eigenen** Zeitpunkt höchstens $O(h^2)$ unter seinem Rand. Für das Minimum gilt die umgekehrte Abschätzung. Die Wahrscheinlichkeit, dass mindestens einer der vier Streifen leer bleibt, ist höchstens $4\exp(-c\rho_2 h^5)$, mit geeignetem $c>0$ in den gewählten Einheiten.

Da die Fenster um mindestens $h/4$ getrennt sind, sind die Extrapolationsgewichte beschränkt. Der lineare Term fällt weg. Bei $h\to0$ und $\rho_2 h^5\to\infty$ konvergieren beide extrapolierten Richtungen mit Fehler $O_{\mathrm P}(h^2)$ unter diesen Voraussetzungen. Für die Zählnorm kommt der lokale Volumenfehler hinzu. Es gibt hier keine ausgewertete endliche Konstante für $h=0{,}24$. Das Argument beweist keinen dynamischen Grenzwert und deckt keine geschätzten X6-Uhren oder verrauschten Flächen ab. Bereits ein Radiusfehler $\delta R$ kann die Quotienten um Grössenordnung $\delta R/h$ verändern.

## 6 · Rechenweg für die gekrümmte Referenz

### Gemeinsame Karte über die Grenzfläche

Mit $r$ und $s$ aus Abschnitt 3 sei $b=s/(2r)$, $w(z)=1+bz$, $a(z)=w(z)^2$, $t_b(z)=-z-bz^2-b^2z^3/3$. Die Koordinaten $x,y$ benennen die Durchgänge der zwei radialen Nullkurven durch das Weltrohr in rückwärts gemessener konformer Zeit. Die Metrik lautet $ds^2=-C\,dx\,dy+R^2 d\Omega^2$.

Innen gilt mit $z=(x+y)/2$

$$
T=t_b(z),\quad R=a(z)\big[r+(x-y)/2\big],\quad C=a(z)^2.
$$

Das ergibt $dR_b/dT=-s/w$ und $R_b(z)=r a(z)$. Aussen definieren wir $F_R=1-2M/R$ und die optische Koordinate $r_\star$ durch $dr_\star/dR=1/F_R$. Die Schwarzschild-Zeit der Oberfläche erfüllt $dt_{\mathrm{Schw}}/dT=1/F_{R_b}$, da die Fallenergie pro Ruhemasse gleich 1 ist. Ableiten der retardierten und avancierten Koordinaten längs der Oberfläche liefert die positiven Beträge

$$
A_-(z)=a(z)/(1-s/w(z)),\qquad B_+(z)=a(z)/(1+s/w(z)).
$$

Für $x\ge y$ wird $R$ aus der monotonen Gleichung

$$
r_\star(R)-r_\star(R_b(x))=\tfrac12\int_y^x B_+(z)\,dz
$$

bestimmt. Dann sind

$$
C=F_R A_-(x) B_+(y),\qquad
T=t_b(y)-\int_{R_b(y)}^R\frac{dR'}{1+\sqrt{2M/R'}}.
$$

Die äquivalente Uhr über den anderen Nullzweig ist $t_b(x)+\int_{R_b(x)}^R dR'/(1-\sqrt{2M/R'})$. Die verwendeten äusseren Punkte erfüllen $R>2M$. Bei Masse null gelten die flachen Formeln direkt. Auf $x=y$ stimmen $T,R,C$ beider Seiten überein. Aus $\partial_x R=F_R A_-(x)/2$ und $\partial_y R=-F_R B_+(y)/2$ ergeben sich am Rand die inneren ersten Ableitungen. Die freie Fallbewegung setzt die Zeitkomponente der extrinsischen Krümmung beidseits auf null. Die gemeinsame äussere Normale hat $n(R)=1$ auf beiden Seiten, womit auch der Winkelanteil übereinstimmt. Dieser Anschluss ist eine Eingabe des Versuchs.

### Intervalle und Dichte

Setze $p=\min(x,y)$. Das kausale Rechteck zum Ursprung zerfällt in die beiden Volumina

$$
V_i=\tfrac12\int_0^p du\int_u^y a((u+v)/2)^2\,dv,\qquad
V_e=\int_0^p B_+(v)\,[R(x,v)-R_b(v)]\,dv .
$$

Die zweite Formel folgt aus der radialen Ableitung nach $x$. In der Vollrechnung ist $V=V_i+V_e$. In der getrennten Auswertung zählt je nach Quelle nur die entsprechende Seite. Im Pufferfall werden nur Quellen mit $x-y\le1/2$ beibehalten. Von $V_i+V_e$ ist dann $\int_0^{(x-1/2)_+} B_+(v)[R(x,v)-R(v+1/2,v)]\,dv$ abzuziehen. Der blosse Wegfall äusserer Quellen würde diesen Teil verfehlen.

Die Simulation erzeugt Kandidaten mit Intensität $1{,}5N$ im Einheitsquadrat und akzeptiert mit Wahrscheinlichkeit $C/1{,}5$. Es gilt für alle gewählten Fälle $r>8$, $s<1$, $b<1/16$. Innen ist $C\le(17/16)^4$. Aussen gilt $F_R/F_{R_b(x)}\le\exp[(17/16)^2/16]$ durch Integration von $d\log F_R/dr_\star=2M/R^2\le1/8$. Wegen $(1+s/w(x))/(1+s/w(y))\le1$ folgt $C\le(17/16)^4\exp[(17/16)^2/16]<1{,}5$. Die Ränge der beiden Nullkoordinaten reichen für die Intervallzählung. Im Programm werden binäre Summenbäume verwendet und an kleinen Stichproben gegen unmittelbares Zählen geprüft.

### Prüfungen und Grenzen der numerischen Genauigkeit

- Vier Dimensionen. Die Rechnung über unvollständige Gammafunktionen wird bis $\lambda=16$ mit einer rational integrierten Reihe gegengeprüft, darüber mit direkter Quadratur der Kegelintegrale und der Kugelkappen. Die grösste beobachtete Differenz ist kleiner als $5\cdot10^{-7}$. Die Integralbeweise der Potenzen und Vorzeichen stehen davon getrennt.
- Radialer Test. Der Generator löst nach der Radiusdifferenz auf und benutzt die avancierte Zeitformel. Die Integration löst nach dem logarithmischen Horizontabstand und benutzt die retardierte Zeitformel. Auf 484 Kontrollpunkten weichen $T,R,C$ um weniger als $3\cdot10^{-14}$ voneinander ab. Das ist ein Implementierungsvergleich.
- Die Änderung der radialen Matrixeinträge beim Wechsel der Quadraturordnungen von 80/9 auf 128/13 bleibt unter $4\cdot10^{-10}$. Die 96 geglätteten Massenmittel der Simulation liegen höchstens 2,71 geschätzte Standardfehler von der jeweiligen Integration entfernt. Diese Zahlen sind Kontrollen, keine garantierten Fehlergrenzen.
- Die Streuungen verwenden deterministisch getrennte Abschnitte eines Pseudozufallszahlengenerators. Die 2D-Integration setzt idealisierte Poisson-Streuungen voraus. Die tatsächliche Unabhängigkeit von Zufallsquellen wurde nicht extern geprüft. Weder eine Messung in der Natur noch eine externe Replikation fand statt.

## 7 · Entscheidung für die weitere Arbeit

**Die nächste zu prüfende Grösse ist der Fehler der Flächen- und Uhrmessung.** Für eine kausale Rekonstruktion muss ein Leser aus der Ordnung, den zulässigen Materiedaten und einer unabhängigen Skaleninformation die benötigten Felder gewinnen. Die Testflächen hier sind exakt vorgegeben. Die positive Zusatzkontrolle zeigt, welche Information diese Felder enthalten, sobald sie verfügbar sind.

Vor dem Übergang zur dynamischen X6-Auswertung sind ein vorab fixierter Test mit kontrolliert verrauschten Feldern und eine unabhängige Dichte- und Fensterfolge sinnvoll. Zu prüfen bleibt auch ein vorgeschriebener dünner Schalenfall als positive Randkontrolle. Der Fall mit glattem Anschluss allein identifiziert keine Oberflächenwirkung. Die Einzelmessungen bei einem einzigen Zeitpunkt belegen keinen Radiusverlauf, keine Massenerhaltung über die Zeit und keinen Oppenheimer–Snyder-Grenzfall der X6-Dynamik.
