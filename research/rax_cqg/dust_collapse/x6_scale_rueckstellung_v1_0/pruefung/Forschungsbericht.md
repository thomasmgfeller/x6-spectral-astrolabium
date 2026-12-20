# Ein zweiter Einsatz für Adresse 18

**X6-SCALE · CST-DUST · 20. Dezember 2026 · Fassung 1.0**

**Die Adresse lässt sich erneut belasten.** Im erweiterten mechanischen Modell kann der Arbeitsspeicher nach der ersten Störfolge seinen vollständigen Zustand an ein Archiv übergeben. Danach trifft eine zweite, unabhängig gewählte Störfolge dieselbe Adresse. Die früheren Feldgleichungen und die konstruierte Kernbewegung bleiben in beiden Fenstern erhalten.

## Wie viel Speicher braucht die Rückstellung?

Für die erste Störfolge sind **drei Paare aus Lage und Impuls notwendig und ausreichend**, wenn der Ablauf glatt und reversibel ist, der Endtermin feststeht und der übrige Zustand vollständig vorgegeben ist. Ein einzelner mechanischer Freiheitsgrad reicht unter diesen Voraussetzungen auch bei sehr kleinen Stössen nicht aus.

Die Konstruktion verwendet die schon vorhandene Kopie $\xi$ und zwei zusätzliche Achsen. Der neue Zeiger kostet zwei Einheiten Anfangsenergie. Die Grundenergie steigt von **13,68 auf 15,68** in den mechanischen Einheiten des Modells.

| Stellung des Schalters | Was geschieht an Adresse 18? |
|:---|:---|
| 1 bis 3 | Erste Störfolge während Halt und Übergabe |
| 4 | Adresse und Kern laufen wieder synchron |
| 5 | Der erste Zustand liegt im Archiv. Die Arbeitsachsen sind vorbereitet. |
| 6 bis 8 | Zweite Störfolge am selben äusseren Anschluss |
| 9 | Lage und Geschwindigkeit stimmen wieder mit dem Kern überein. |

## Was am Ende belegt bleibt

Das Archiv enthält die erste Störspur. Die zweite bleibt in den Arbeitsachsen. Beide können je sechs unabhängige Zustandsgrössen tragen. Eine vollständige Rückstellung nach beiden Folgen würde unter denselben Bedingungen insgesamt sechs Speicherpaare erfordern.

**P3 bleibt auf HOLD.** Gezeigt ist ein Existenzfall für zwei Belastungen bei zwei bereits festgelegten Geburten. Weitere Geburten, Dauerbetrieb und eine physikalische Realisierung sind offen.

# Zwei Störfolgen am selben Anschluss

Im [Vorgänger #586](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/586) kehrte die äussere Adresse $x$ bei $s=4$ auf die Bahn der Kernadresse $c$ zurück. Die Variablen $y,d,r$ konnten sich danach weiterhin von ihren ungestörten Werten unterscheiden. Der neue Versuch prüft, ob diese Unterschiede vor dem nächsten Einsatz aus dem Arbeitsregister entfernt werden können.

## Belastungsvertrag

Wir übernehmen Variante A und den bei der zweiten Geburt geänderten Verlauf. Die mechanische Zeit $\tau$ ist unabhängig von den X6-Feldzeiten. Auf der konstruierten Bahn ist $s=\tau$. Am Anschluss wirkt ausschliesslich die virtuelle Arbeit $p\,\delta x$, bei einem Einzelstoss $P_j\,\delta x$. Für jedes der beiden geschlossenen Fenster gilt separat

$$
I_1=[1,3],\qquad I_2=[6,8],\qquad
J_i=\int_{I_i}|p|\,d\tau+\sum_{s_j\in I_i}|P_j|\le \tfrac12 .
$$

Stückweise stetige Kräfte und endlich viele Stösse sind zulässig. Die Impulse dürfen beide Vorzeichen haben. Das Gerät erhält keine Liste ihrer Zeitpunkte. Ausserhalb der Fenster bleibt der Anschluss kraftfrei.

## Drei überprüfbare Anforderungen

1. Die alte Feldlösung einschliesslich der Randreaktion an 2 und die Kernbahn bleiben bei denselben Geburtsdaten erhalten.
2. Bei 5 sind die drei Arbeitslagen und ihre Geschwindigkeiten unabhängig von der ersten Störfolge. Der zweite Verlauf hängt bei gleichen Geburtsdaten nur von der zweiten Störfolge ab.
3. Bei 9 gelten $x=c$ und $\dot x=\dot c$. Ein offenes Archiv und ein erneut belasteter Arbeitsblock sind erlaubt.

**Warum die Pausen wichtig sind.** Bei 4 ist $x=c-e$. Ein zusätzlicher direkter Stoss enthält dann $P\,\delta c$. Im freien mechanischen Vergleich springt $\dot c$ um $16P$. Auch die feste Rückkehr bei 9 braucht einen störungsfreien Nachlauf. Der Ausschlusssatz aus #586 für bis zum Endtermin zugelassene Treffer bleibt bestehen.

# Die Kopie passt in den freien Bereich

Die [Grundkonstruktion #582](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/582) liefert 52 Zeitboxen, vier zulässige zweite Anschlüsse und je zwei Lastwerte $\eta_1,\eta_2\in\{1/64,1/32\}$. Für jede der 832 Kombinationen werden die beiden positiven Zeitabstände $a_1=t_{z_1}-t_{18}$ und $a_2=t_{z_2}-t_{z_1}$ aus den archivierten Ausgangsdaten neu eingeschlossen.

## Vorzeichen an Ereignis 18

Beim ersten Ziel ist 18 ein direkter Vorgänger. Beim zweiten liegt genau $z_1$ dazwischen. Die Koeffizienten der beiden Schichten sind $1$ und $-9$. Die Last pro Gewicht am Vorgänger ist der jeweilige Koeffizient mal Zeitabstand. Für die Kernlage nach der ersten und nach der zweiten Geburt folgt

$$
c_1=\frac{\eta_1 a_1}{2},\qquad
C=\frac{\eta_1 a_1-9\eta_2(a_1+a_2)}{2}.
$$

| Grösse | Gemeinsame Untergrenze | Gemeinsame Obergrenze |
|:---|---:|---:|
| $c_1$ | 0,001224903404 | 0,002449806810 |
| $C$ | −0,221901641688 | −0,077783407202 |

Die Intervalle sind nach aussen gerundet. Für jeden Schritt steht bei Abstand $v$ die quadratische Gewichtsgleichung $A v^2+2B v+C_0=0$ mit $AC_0<0$. Der Prüfer schliesst die positive Nullstelle durch entgegengesetzte Vorzeichen an den Intervallenden ein. Er kontrolliert dazu die Schichtzahlen direkt in der Ordnung.

## Ein zusätzliches Potential ohne erste Reaktion

Wir verwenden die Rampe $g(v)=35v^4-84v^5+70v^6-20v^7$ auf $[0,1]$, links konstant null und rechts konstant eins. Mit $k=g(s-3)$ trägt die vorhandene Kopie $\xi=kC$ ab Kontakt und vorher null. Die zusätzliche Wand

$$
\Phi(\xi)=32\max(|\xi|-1/2,0)^4
$$

bleibt samt Ableitung null, denn $|C|<9/40$. Die Kopie bleibt somit bis 4 ungestört und die erste Geburtswahl erfordert keine Daten der zweiten.

# Die erweiterte Wirkung

Sei $\mathcal L_A$ die Lagrangefunktion aus #586, Variante A. Mit $\mu=1/16$ und $I=4$ ergänzen wir eine Federachse $D$ und einen freien Zeiger $R$. Anfangs sind $D=\dot D=R=0$ und $\dot R=1$. Vor der Umformung der Koordinaten gilt für den gesamten Verlauf

$$
\mathcal L_{\mathrm{neu}}=\mathcal L_A+\frac{\mu}{2}\dot D^2
+\frac I2\dot R^2-2D^2-\Phi(\xi).
$$

In $\mathcal L_A$ bleibt der Schreibterm $\mu(\dot\xi-k'\widehat C\dot s)^2/2$ unverändert. Er fragt den zweiten Eingang erst ab dem Kontakt ab. Die neue Wand ist bis 4 flach. Die beiden neuen Achsen sind bis dahin vom Kern getrennt.

## Bewegungen ab Stellung 4

Schreibe $Z=(y,d,r)$ und $F=(Y,D,R)$ mit $Y=\xi$. In diesen Rechenkoordinaten gilt für den Hilfsteil ab 4

$$
\mathcal L_{\mathrm{H}}=L_0(Z)+L_0(F)+\tfrac{\mu}{2}\dot e^2-2e^2,
$$
$$
L_0(q)=\tfrac12\dot q^{\mathsf T}M\dot q-V(q),\qquad
M=\mathrm{diag}(\mu,\mu,I),\qquad V(q)=\Phi(q_1)+2q_2^2 .
$$

Bei 4 ist $F=(C,0,4)$ mit $\dot F=(0,0,1)$. Der erste Zustand $Z$ darf belastet sein. Die Reserve $e$ bleibt bei null.

## Rückwirkung auf die X6-Felder

Bis 4 verschwinden die zusätzlichen Feldableitungen. Der Nachweis aus #586 mit $\partial_{w_i}U=F_i/2$ und der Zeitvariation $\frac12\sum_i(w_i-h_i\widehat\eta_i)\,\delta_t F_i=0$ gilt weiter. Hier sind $F_i$ die Gewichtsgleichungen und $h_i$ die Gewichtsprofile. Ab 4 enthalten die beiden Hilfssysteme keine Feldzeiten oder Gewichte. Die Kopplung über den Schalter und die virtuelle Arbeit am Anschluss werden auf den folgenden Seiten getrennt geprüft.

# Der Austausch bei laufendem Schalter

Wir legen drei physische Arbeitsachsen $W$ und drei Archivachsen $A$ fest. Die Drehung wird allein über die mechanische Stellung ausgelöst. Für $u=g(s-4)$ setze

$$
a=\frac{1-u^2}{1+u^2},\qquad b=\frac{2u}{1+u^2},\qquad
W=aZ+bF,\quad A=-bZ+aF .
$$

Wegen $a^2+b^2=1$ ist der Austausch invertierbar. Bei 4 ist $(W,A)=(Z,F)$, bei 5 ist $(W,A)=(F,-Z)$. Da $u'$ an beiden Enden null ist, gilt derselbe Tausch für die Geschwindigkeiten und die zugehörigen Hilfsimpulse. Das Archiv übernimmt den **bis 5 weiterentwickelten** ersten Zustand. Die freien Archivachsen tragen ab dann die negativen Lagen und Impulse des ersten Blocks. Rückwärtsintegration liefert den Zustand bei 4.

## Die Schalterreaktion mitrechnen

In den physischen Achsen steht mit $\Omega=2u'\dot s/(1+u^2)$ und $\|v\|_M^2=v^{\mathsf T}Mv$ der Ausdruck

$$
T_{WA}=\tfrac12\|\dot W-\Omega A\|_M^2
       +\tfrac12\|\dot A+\Omega W\|_M^2 ,
$$
$$
U_{WA}=V(aW-bA)+V(bW+aA) .
$$

Das sind alle Terme der umgeschriebenen Wirkung für dieses Paar von Registern. Die Zusatzterme mit $\Omega$ sind wesentlich. Das Potential folgt der inversen Transformation, auch wenn die nichtlineare Wand aktiv ist. Die Gesamtkinetik bleibt positiv definit, weil die Geschwindigkeitsabbildung zusammen mit $\dot s$ invertierbar ist.

Für den Euler-Lagrange-Ausdruck $\mathcal E=d(\partial_{\dot q}L)/d\tau-\partial_q L$ folgt durch die Kettenregel bei festgehaltenem $W,A$

$$
\mathcal E_s^{\mathrm{neu}}=\mathcal E_s^{\mathrm{alt}}
 +(\partial_s Z)^{\mathsf T}\mathcal E_Z
 +(\partial_s F)^{\mathsf T}\mathcal E_F .
$$

Im kraftfreien Tausch verschwinden beide Zusatzbeiträge auf den Hilfsgleichungen. Hier läuft der Schalter weiter mit $\dot s=1$. Der gedrehte dritte Arbeitswert muss während des Tauschs selbst keine monotone Uhr sein.

# Der zweite Anschluss

Für $s\ge5$ bezeichnen $Y,D,R$ die drei Arbeitsachsen. Das Archiv ist abgetrennt. Wir wählen

$$
\alpha=g(s-5)-g(s-8),\qquad h=g(R-7),\qquad \beta=1/4,
$$
$$
x=(1-\alpha)(c-e)+\alpha(Y-\beta hD).
$$

Beim Öffnen gilt $Y=C=c$ und $D=e=0$. Im ganzen zweiten Fenster stehen $\alpha=1$ und $\alpha'=0$. Bei 9 gilt wieder $\alpha=\alpha'=0$. Auch bei einem Treffer genau bei 8 sind die Arbeitsachsen allein exponiert.

## Eine reguläre mechanische Adresse

Während des Tauschs bei $4\le s\le5$ bleibt $x=c-e$. Damit die beiden übrigen Pufferkoordinaten aus #586 auch für verzögertes $r$ anschliessen, setze $H=u+(1-u)g(W_3-2)$ und

$$
b_1=H W_1+(1-H)W_2,\quad b_2=(1-H)W_1-H W_2.
$$

Danach gelte $b_1=(1-\alpha)Y+\alpha e$ und $b_2=-D$. Beide Darstellungen treffen bei 5 mit passenden ersten Ableitungen zusammen. Die Beträge der massgeblichen Determinanten sind $H^2+(1-H)^2$ und $\alpha^2+(1-\alpha)^2$, jeweils mindestens $1/2$.

## Was ein weiterer Stoss bewirkt

Im zweiten Fenster ist $\delta x=\delta Y-\beta h\,\delta D-\beta h'D\,\delta R$. Dadurch erhält der Kern keinen Anteil des Impulses. Für die Arbeitsachsen gilt

$$
\mu\ddot Y+\Phi'(Y)=p,\quad
\mu\ddot D+4D=-\beta hp,\quad I\ddot R=-\beta h'Dp .
$$

Bei einem Stoss multipliziert man die drei Kraftkoeffizienten mit $P$ und erhält die Impulssprünge. Beispielsweise springt $\dot Y$ um $16P$, während das volle Archiv unverändert weiterläuft. Bei zwei weiteren Stössen wird auch der Zeiger wirksam. Setze $P=1/16$ bei $7+1/4$ und $7/16$ eine Viertelperiode $\pi/16$ später. Vor dem zweiten Stoss ist $D=-289/131072$. Dadurch springt $\dot R$ um rund $+0{,}00012738$. Der Tausch ist im freien System eine Koordinatentransformation. Seine operative Bedeutung entsteht durch die festgelegte Ankopplung des äusseren Anschlusses an die frischen Arbeitsachsen.


# Energie und endliche Reserve

Für den zweiten Arbeitsblock sei $E=\mu(\dot Y^2+\dot D^2)/2+\Phi(Y)+2D^2$. Zu Beginn des zweiten Fensters ist $E=0$. Zwischen Stössen gilt $\dot E=p(\dot Y-\beta h\dot D)$. Die Cauchy-Ungleichung ergibt durch Integration für $\sqrt{E+\epsilon}$ und den Grenzübergang $\epsilon\downarrow0$

$$
\sqrt E\le\sqrt{8(1+\beta^2)}\,J_2,\qquad E\le17/8 .
$$

Bei Sprüngen folgt dieselbe Schranke durch die Dreiecksungleichung für die skalierten Geschwindigkeiten zusammen mit der Wurzel der potentiellen Energie. Aus den beiden Potentialtermen und $|h'|\le35/16$ erhält man

$$
|Y|\le1{,}01,\quad |D|\le1{,}04,\quad
|\dot R-1|\le\frac{\beta(35/16)\,1{,}04}{8}=\frac{91}{1280}.
$$

## Vollständige mechanische Bilanz

Für die erste Störfolge gilt aus #586 $E_1\le2$ ohne Zeiger sowie $29/64\le\dot r\le99/64$. Die ungestörte Zeigerenergie ist je 2. Mit $\mathcal W_i$ als Arbeit der äusseren Kräfte im Fenster $i$ gilt ab 5

$$
E_A=E_1+2\dot r^2=2+\mathcal W_1,\quad
E_W=E+2\dot R^2=2+\mathcal W_2 .
$$
$$
E_{\mathrm{ges}}=292/25+E_A+E_W=392/25+\mathcal W_1+\mathcal W_2 .
$$

Jede Arbeit umfasst $\int p\dot x\,d\tau$ und die Summe der Stossarbeiten $P_j(\dot x^-+\dot x^+)/2$. Der Tausch erhält die Gesamtenergie, weil die Umformung autonom ist und die Geschwindigkeiten homogen linear eingehen. Die unveränderte alte Feldenergie bildet den Nullpunkt.

Das Archiv enthält zwischen $841/2048$ und $13897/2048$ Energieeinheiten. Die Gesamtenergie bleibt zwischen 13,816 und 22,886, nach aussen gerundet. Die Arbeit kann negativ sein. Bei $s=2{,}5$ bremst $P=1/65536$ die bewegte Adresse ab. Mit $z=35c_1/16$ ist die Stossarbeit $-Pz+(4+z^2/8)P^2<0$ für alle 832 Fälle. Die Erzeugung der kausalen Ordnung hat hier weiterhin keinen angesetzten Energiepreis.

# Wie viel Information bleibt zurück?

**Satz zur vollständigen Rückstellung.** Fixiere die Geburtsdaten und den Endtermin. Nach dem ersten Fenster entwickle sich das vollständige mechanische System durch einen differenzierbaren Fluss mit differenzierbarer Umkehrung. Sind nach der Rückstellung alle Zustände ausser dem Archiv vorgegeben und unabhängig vom Störverlauf, so benötigt das Archiv mindestens sechs reelle Zustandskomponenten. Bei regulären skalaren mechanischen Freiheitsgraden sind das drei Paare aus Lage und Impuls.

## Beweis durch sechs Stösse

Linearisiere um die ungestörte erste Bahn. Ein kleiner Stoss zur Zeit $t$ ergibt bei $3^+$ mit $v=3-t$, $h=g(t-2)$ und $h'=g'(t-2)$ die Spalte in der Reihenfolge $(y,p_y,d,p_d,r,p_r)$

$$
\left(16v(1-h),\,1-h,\,-2h\sin(8v),\,-h\cos(8v),
       -c_1vh'/4,\,-c_1h'\right)^{\mathsf T}.
$$

Die ersten beiden Komponenten folgen aus der freien Bewegung innerhalb der flachen Wand, die nächsten beiden aus der Frequenz 8 und die letzten aus der Trägheit 4. Wähle sechs feste Trefferzeiten

$$
1,\quad 2,\quad 3-\pi/4,\quad 3-\pi/8,\quad 3-\pi/16,\quad 3 .
$$

Hier bezeichnet $p_q$ den kanonischen Impuls zur Koordinate $q$. Die ersten zwei Spalten liefern den Betrag 16 im ersten Block. Die letzten beiden Spalten übernehmen die Federrichtung und ihren Impuls. Bei den übrigen zwei späten Stössen ist der Sinus null. Nach Entwicklung über diese Zeilen bleibt der Zeigerblock. Mit $K=\pi g(1-\pi/16)g'(1-\pi/4)g'(1-\pi/8)$ gilt

$$
|\det J_1^{\mathrm{lin}}|=Kc_1^2>0 .
$$

Kleine vorzeichenbehaftete Impulsänderungen liegen im Budget. Der Umkehrsatz liefert eine offene sechsdimensionale Menge. Eine reversible Weiterentwicklung erhält diesen Rang. Sind alle Nichtarchivwerte fest, muss der ganze Rang ins Archiv passen. Die Konstruktion erreicht die Schranke bei 5. Gespeichert wird der mechanische Zustand. Verschiedene Kraftgeschichten können denselben Zustand haben.

# Die zweite Folge benötigt eigenen Platz

Auf der ungestörten zweiten Bahn ist $D=0$. Der erste Stoss ändert daher zunächst die Zeigergeschwindigkeit nicht. Um die volle Zahl der erreichbaren Zustände zu bestimmen, genügt eine zulässige Bahn mit einer kleinen Vorbelastung.

## Ein fester Vorstoss und sechs variable Stösse

Setze bei $7+1/8$ einen festen Vorstoss $P_0=1/128$. Auf der Referenzbahn bleibt $R=s$, und danach schwingt die Feder mit

$$
D(t)=-2\beta P_0g(1/8)\sin(8(t-7-1/8)).
$$

Bis 8 gilt $|Y|\le9/40+7/64<1/2$. Benutze die sechs Zeiten des ersten Nachweises, jeweils um fünf Einheiten verschoben. Die beiden frühen Variationen verändern nur $Y,p_Y$. Die vier späteren Variationen haben für $v=8-t$ die Feder- und Zeigeranteile

$$
\left(-2\beta h\sin(8v),-\beta h\cos(8v),
      -\beta h'D(t)v/4,-\beta h'D(t)\right)^{\mathsf T}.
$$

Bei den beiden Zeiten $8-\pi/4$ und $8-\pi/8$ sind die Federlagen $D_0$ und $-D_0$, wobei $D_0=-2\beta P_0g(1/8)\sin(7)\ne0$. Der Betrag der zweiten Determinante ist daher $K\beta^4 D_0^2>0$. Die Intervallrechnung liefert

| Abbildung | Einschliessung des Determinantenbetrags |
|:---|:---|
| Erster Versuch, alle zugelassenen $c_1$ | $[5{,}8125\cdot10^{-6},\,2{,}3251\cdot10^{-5}]$ |
| Zweiter Versuch mit festem Vorstoss | $[3{,}87948\cdot10^{-12},\,3{,}87949\cdot10^{-12}]$ |

Beide Intervalle schliessen null aus. Eine gut konditionierte Messung folgt daraus nicht.

## Konsequenz bei 9

Die erste Folge verändert nur das Archiv, die zweite nur die neuen Arbeitsachsen. Beide freien Nachläufe sind invertierbar. Der gemeinsame Rang beträgt daher **zwölf**. Wer jetzt alle übrigen Achsen auf feste Sollwerte bringen will, braucht insgesamt wenigstens sechs Speicherpaare. Diese Aussage bindet das angegebene Protokoll bei vollständiger reversibler Rückstellung ohne weiteren Ausgang.

# Kontrolle der mechanischen Ergänzung

Die Positivität der Gesamtkinetik folgt bereits aus dem invertierbaren Variablenwechsel. Zusätzlich prüfen wir wie in #586, ob die kinetische und die potentielle Energie die jeweiligen Vergleichswerte des ursprünglichen Geräts aus #582 mit denselben Profilen übersteigen.

## Kinetischer Spielraum

Bis 4 sind die neuen Terme positiv oder null und die frühere Schranke gilt. Im Tausch ist $x=c-e$. Nach dem Tausch hat $\dot x$ vor $\dot c,\dot e,\dot Y,\dot D$ die Koeffizienten $1-\alpha,-(1-\alpha),\alpha,-\alpha\beta h$. Die übrigen Koeffizienten lauten

$$
\rho_s=\alpha'(Y-\beta hD-c+e),\qquad
\rho_R=-\alpha\beta h'D .
$$

Mit $e=0$ und $|C|<9/40$ ist die Klammer betragsmässig höchstens $1{,}01+1{,}04/4+9/40=1{,}495$. Wie in #586 wird der Abzug $m_0\dot x^2$ in der doppelten kinetischen Differenz abgeschätzt, $m_0=1/64$. Für die vier ersten Geschwindigkeiten sind die Reserven $3m_0,4m_0,4m_0,4m_0$. Ihr Beitrag zum Cauchy-Faktor ist

$$
\tfrac7{12}(1-\alpha)^2+\tfrac{1+\beta^2}{4}\alpha^2\le\tfrac7{12}.
$$

Für Schalter und Zeiger sind die Reserven 3 und 4. Insgesamt ergibt sich

$$
\frac7{12}+\frac{[(35/16)(3/2)]^2}{192}
 +\frac{[(35/16)\beta(26/25)]^2}{256}<0{,}641<1 .
$$

## Potentieller Spielraum

Nach 4 gilt in der Kernaufhängung $X_{F,18}=2c$ und die Feder- und Vorratsenergie beträgt $121/50$. Für $j=x-c$ folgt $\Delta U\ge3(121/50)-2j^2\ge2{,}76$. Die Abschätzung gilt auf den zugelassenen Bahnen. Sie beweist weder globale Konvexität noch eine positive Steifigkeit in jeder Richtung.

# Acht Stösse bis zur Budgetgrenze

Der ergänzende Rechenversuch verwendet die Mittelpunkte der Einschliessungen der ersten S1-Box mit $N=25$, $X=\{3,4\}$ und beiden Eingängen $1/64$. Die Stösse haben je Betrag $1/8$. Jede Folge schöpft ihr Budget von $1/2$ vollständig aus. Beide nichtlinearen Wände werden erreicht.

<!--VERSUCH-->

| Fenster | Stosszeiten und Vorzeichen | Grösster abgetasteter Betrag von $x-c$ |
|:---|:---|---:|
| Erstes | 1,25 (+), 2,25 (−), 2,75 (+), 3 (+) | 0,74799 |
| Zweites | 6,125 (−), 7,25 (+), 7,625 (+), 8 (−) | 0,95349 |

Bei 4 und 9 ist die Lageabweichung null. Im Archiv bleiben rund 0,55120 und im Arbeitsblock 0,11874 Einheiten über der jeweiligen Ausgangsenergie. Die mechanische Gesamtenergie beträgt am Ende rund **16,34994**.

## Gegenlauf ohne erste Störfolge

Bei identischer zweiter Belastung stimmt der zweite Verlauf an allen Abtastpunkten mit dem Gegenlauf überein. Der Prüfer vergleicht auch den umgekehrten Fall und den ungestörten Lauf. Bei Verdopplung von 1’024 auf 2’048 Schritte je Zeiteinheit bleibt der grösste Unterschied der tabellierten Zustandsgrössen unter $10^{-7}$. Die Energiedifferenz zur geleisteten Arbeit bleibt im feineren Lauf unter $10^{-8}$. Das sind numerische Kontrollen. Die exakte Rückkehr folgt aus der Anschlussgleichung.

# Prüfstand und Geltungsbereich

## Welche Aussagen sind abgesichert?

| Prüfung | Ergebnis und Methode |
|:---|:---|
| Daten der Geburten | 832 Kombinationen aus den alten Zeitboxen neu eingeschlossen |
| Untergrenze für das Archiv | Zwei analytische Rangnachweise und zwei unabhängige Auswertungswege derselben Determinanten mit rationalen Intervallen |
| Gleichungen nach 4 | 82 lokale rationale Zustände mit je neun Variationszeilen, einschliesslich Schalter und Kernadresse |
| Impulse am Anschluss | 68 rationale Sprungproben mit Kontrolle der virtuellen Arbeit |
| Gegenproben | Drei absichtliche Fehler der Mechanik und zwei gezielt rangdefiziente Zeitlisten werden erkannt |
| Durchgehender Lauf | Vier Belastungsmuster, 513 gespeicherte Stellen, ergänzender Schrittweitenvergleich |

Die lokalen Zustände testen auch die Wand und bereits bewegte Hilfsachsen. Sie sind keine 82 integrierten Historien. Die Eingangsboxen, die Existenz der Kernbahn und die lokale Auslesekonvention stammen aus den Vorarbeiten. Der vollständige Standardlauf des Vorarchivs gehört zur Reproduktion.

## Grenzen und nächste Frage

Die Rechnung setzt frei wählbare mechanische Kopplungen, einen vorbereiteten Zeiger und störungsfreie Umschaltzeiten voraus. Die Zeiger dürfen weiterlaufen. Begrenzt sind Speicherzahl und Energie im Versuch. Eine Begrenzung aller Wege bei unbegrenzter Laufzeit ist damit nicht gezeigt. Die Wahl der Ordnung und die Identifikation mechanischer Zeit mit einer physikalischen Eigenzeit bleiben offen.

**Nächster entscheidender Test.** Kann ein lokaler, auslaufender mechanischer Kanal den vollständigen Archivzustand und seine vorzeichenrichtige Energiedifferenz übernehmen, während die Arbeitsachsen rechtzeitig wieder bereitstehen? Dabei muss der aufnehmende Kanal selbst in der Bilanz erscheinen. Ein blosses Löschen des Archivs wäre mit der nachgewiesenen Ranguntergrenze unvereinbar.

## Reproduktion

Das Prüfarchiv enthält die Quellen, sechs Datendateien und das unveränderte [Vorarchiv auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/4ede16ba98599eff77a4659baa485afd4068809e/research/rax_cqg/dust_collapse/x6_scale_uebergabe_v1_0). Nach Entpacken im Paketordner mit Python 3.12 «python3 -IBS verify.py» ausführen. Eine externe Replikation und eine vollständige Lean-Prüfung liegen nicht vor.

