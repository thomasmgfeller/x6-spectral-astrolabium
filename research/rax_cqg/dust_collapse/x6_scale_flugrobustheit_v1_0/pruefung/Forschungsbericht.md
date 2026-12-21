# Synchronisieren bei unbekannter Fluggeschwindigkeit

**Ja, innerhalb eines berechenbaren Bereichs.** Ein Träger kann mit unbekannter Zeigerphase, unbekanntem Zeigertempo und unbekannter Fluggeschwindigkeit ankommen und bei der Übergabe trotzdem den richtigen Zeigerstand und das richtige Tempo liefern. Dazu braucht er einen Zeitbezug im Gerät und eine vorbereitete, zunächst ruhende Zusatzachse.

Das Ergebnis gilt für ein erweitertes mechanisches Modell. Die alte Kopplung aus [#590](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/590) hat eine Schwachstelle. Selbst ein richtig gestellter Zeiger kann den Schalter beim verspäteten Durchgang aus dem Takt bringen.

## Drei Ausführungen im Vergleich

| Ausführung | Gesicherter Bereich | Energie für den Sollzeiger |
|:--|:--|:--|
| R · bisher | Ohne Ortsversatz sind Flugtempi von $10/11$ bis $9/8$ möglich. Bei vollem Versatzbereich bleibt nur Tempo 1 gemeinsam gesichert. | Zwei mitgebrachte Einheiten |
| R+ · kürzerer Kontakt | Mindestens 87,5 bis 112,5 Prozent Flugtempo mit unabhängiger Ortsabweichung bis $1/16$ in beide Richtungen | Zwei mitgebrachte Einheiten |
| L · Laden beim Anflug | 96,875 bis 103,125 Prozent Flugtempo, engere Grenzen für Phase, Zeigertempo und Ortsabweichung | $1/16$ aus dem Flug und $31/16$ aus dem Zeiger |

R+ erfasst jede endliche reelle Zeigerlage und jedes endliche Zeigertempo, auch Stillstand und Rückwärtslauf. In L bleibt die Eingangsenergie geringer. Dafür muss sich der ankommende Zeiger schon vorwärts und nahe am Solltempo bewegen.

> Der Träger behält in R+ sein eigenes Flugtempo. Synchronisiert wird sein Zeiger relativ zum laufenden Gerät. Der Tausch leitet den alten Zeigerzustand und die gesamte mechanische Störspur in den Auslauf weiter.

## Wichtigster Vergleich

Im selben Raster erfüllen 663 von 1’089 Anflügen die bisherigen Zeitbedingungen. Bei R+ erfüllen sie alle 1’089. Die fünf zugrunde liegenden Ungleichungen sichern auch jeden Zwischenwert. Im langsamen Grenzfall mit Rückstand kehrt der alte Schalter um. R+ schliesst dort den Kontakt noch vor der Abschaltung ab.

Alle Aussagen gelten für die angegebenen Anfangsbedingungen. Ein störfester realer Aufbau und die Ableitung der Kopplung aus der X6-Ordnung bleiben offen. **P3 bleibt auf HOLD.**

# Woran sich Erfolg erkennen lässt

Der laufende Geräteschalter $s$ gibt den Zeitbezug. Für den Einsatz bei $t=5$ am Archiv A und bei $t=9,14,19,\ldots$ am Arbeitsblock W sei $u=s-t$. Die mechanische Zeit seit dem jeweiligen Bezugstermin heisst $T=\tau-t$. Auf der Sollbahn gilt $u=T$ und $\dot u=1$. Ein Punkt bezeichnet die Ableitung nach der mechanischen Zeit.

## Drei Unbekannte und eine zusätzliche Störung

Im freien Anflug haben der Flugort $z$ Masse 1 und der Zeiger $r$ Masse 4. Ihre ungestört bis $u=0$ extrapolierten Geraden sind

$$
z=cu-1/8+\varepsilon,\qquad r=4+\delta+vu,\qquad p_r=4v .
$$

Die drei gesuchten Toleranzen betreffen die reelle Zeigerlage $\delta$, das Zeigertempo $v$ und das vorwärts gerichtete Flugtempo $c>0$. Alle Tempi sind auf ihre jeweiligen Sollwerte bezogen. Der Buchstabe $c$ bezeichnet hier die Fluggeschwindigkeit. Für die bleibende Kernlage verwenden wir $C$.

Wir prüfen sowohl $\varepsilon=0$ als auch einen unabhängig unbekannten Ortsvorsprung $\varepsilon$. Ein negatives Vorzeichen bedeutet Rückstand. Bei festem Eintrittsort entspricht ein Versatz einer Zeitänderung $-\varepsilon/c$. Die Kopplung erhält keinen dieser vier Werte als Steuersignal.

## Die drei Prüfbedingungen

1. Bei $u=0$ muss der Träger den Zustand $(0,0,4,0,0,4)$ in der Reihenfolge Wandlage, Federlage, Zeiger und drei Impulse erreichen. Der Schalter läuft unverändert.
2. Der gesamte räumliche Hauptkontakt muss während der vollen Freigabe stattfinden. Die bisherige Lastspur geht auf den Träger über. Der örtliche W-Block ist bei $u=1$ wieder bereit.
3. Die Bilanz umfasst den Schalter, die Kopplungen, die Arbeit und alle auslaufenden Achsen. Der Leser muss die alten Anflugwerte und die sechs Komponenten der Lastspur trennen können.

## Warum ein Zeitbezug gebraucht wird

Bei frei verschiebbarem Anflug ersetzt eine gemeinsame Zeitverschiebung $\theta$ die Werte $(\varepsilon,\delta)$ durch $(\varepsilon+c\theta,\delta+v\theta)$. Ein alleinstehendes zeitunabhängiges System ohne weitere Referenz durchläuft dieselbe Bahn zeitversetzt. Ein auslaufender Zeiger mit Tempo eins könnte dann bei einem festen Termin nicht für beide Eingaben denselben Stand haben. Die Mechanik nutzt deshalb den vorhandenen Schalter.

# Was aus den früheren Verfahren wird

In der Vorarbeit war $c=1$ festgelegt. Bei F diente der Flug selbst als Referenz. Z korrigierte zusätzlich den Anflug mit einem Schieber. Bei unbekanntem $c$ geht in F die Sollgeschwindigkeit verloren. Bei Z reagiert der Schalter.

## F übernimmt einen Gangfehler

Auf dem Zweig mit vollständigem Durchgang durch die räumlichen Rampen fällt das Flugpotential um $3/2$. Die dadurch beschleunigte Einheitsmasse stellt über die Skalierung 2 den neuen Zeiger. Sein Tempo $h$ und sein Energiefehler sind daher

$$
h=\sqrt{c^2+3}/2,\qquad 2(h^2-1)=(c^2-1)/2,\qquad h'(1)=1/4 .
$$

Die Zeigerlage hat ebenfalls einen Fehler. Verwende im Folgenden $g(x)=35x^4-84x^5+70x^6-20x^7$ für $0\leq x\leq1$, links konstant null und rechts konstant eins. Mit $a=13/32$, $b=11/32$, $D(p)=1+g(16(p+a))$ gilt für die Stufe aus #590

$$
u_x=\frac{-a-\varepsilon}{c}+
\int_{-a}^{-b}\frac{D(p)}{\sqrt{D(p)^2+c^2-1}}\,dp,\qquad \Delta=-b-hu_x .
$$

Nach vollständigem Tausch beträgt die Abweichung bei der nächsten Bereitschaft $\Delta+h-1$. Schon bei $c=1+1/1024$ und $\varepsilon=0$ ergeben sich $\Delta\approx-0{,}00027877$ und $h\approx1{,}00024423$. Der kleine Rest von rund $-0{,}00003454$ bei $u=1$ verdeckt den Gangfehler. Ohne weitere Last ist der Lagefehler bei $u=5$ bereits rund $0{,}00094238$.

## Z kann den Schalter nicht unverändert lassen

Bei voller Ortsmaske hinterlässt die erste Rampe die Schieberlage $b_0=\varepsilon-59(c-1)/64$. Die Zahl $-59/64$ ist die Mitte der symmetrischen Kopierrampe. In der zweiten Rampe sei $H=g((32u+27)/5)$ und $\alpha=-H'b_0$ im linearen Bereich des Schiebers. Aus Flugimpuls $c$ und Energieerhaltung folgt

$$
(4+\alpha)(\dot u^2-1)+\dot b_0^2=0 .
$$

Für durchgehend $\dot u=1$ müsste $b_0$ ruhen. Seine Bewegungsgleichung fordert aber $\ddot b_0=(c-1)H'$. Bei $u=-49/64$ ist $H'=14$. Für $c=255/256$ und $257/256$ mit $\varepsilon=0$ bleiben in der alten Sollbahn exakt die Residuen $7/128$ und $-7/128$. Das widerlegt diese Fortsetzung von Z.

# R+ stellt den Zeiger vor dem Kontakt

Die zusätzliche Achse $b$ der Masse 4 startet in Ruhe bei $29/8$. Der gemeinsame Energiebezug zählt zwei Einheiten Potential im Zulauf. R und R+ verwenden dieselbe Anlaufbewegung. Angepasst werden die Orte, an denen die einzelnen Kopplungen wirken.

## Eine ruhende Achse auf die Sollbahn bringen

Für $x=4u+2$ setze auf $[0,1]$

$$
f=x^5(126-420x+540x^2-315x^3+70x^4),\quad B'=f,\quad B(-1/2)=29/8 .
$$

Links setzen wir $f=0$, rechts $f=1$. Die Symmetrie ergibt $B=4+u$ ab $u=-1/4$. Für $D=b-B$ gelte während des Anlaufs mit Ableitung nach $u$

$$
V_R=2(1-f^2)-4f'D+\frac{2(f')^2 D^2}{1-f^2}
=\frac{2(1-f^2-f'D)^2}{1-f^2}.
$$

Vorher ist $V_R=2$, nachher null. Die Fortsetzung ist zweimal stetig differenzierbar, da der quadratische Koeffizient rechts wie $(1-x)^3$ verschwindet. Auf $b=B$ gilt $\partial_b V_R=-4f'$ und $\partial_u V_R=0$. Die Energie bleibt $2f^2+2(1-f^2)=2$. Das Gerät gibt den Zeitpunkt vor und leistet auf dieser Bahn keine Antriebsarbeit.

## Ortsabhängiger Tausch

R+ verwendet $\chi=g(16z+14)-g(32z+2)$ und $j=g(16z+17/4)$. Die alte Variante R setzt im ersten Term der Maske $12$ anstelle von $14$ und verwendet $j=g(8z+5/2)$. Für beide gilt

$$
a=\frac{1-j^2}{1+j^2},\qquad h=\frac{2j}{1+j^2},\qquad
\kappa=\frac{2j'(z)}{1+j^2},\qquad \Omega=\kappa\dot z .
$$

Während des Anlaufs ist $\chi=1$. An den äusseren Maskenrändern stimmen auf der Bahn die beiden Potentiale und ihre ersten Ableitungen überein. Mit $V_{\mathrm{eff}}=\chi V_R+(1-\chi)2[1-g(4z+2)]$ ist die Lagrangefunktion der Vorzone einschliesslich des einmal gezählten Schalters

$$
L=2\dot u^2+\tfrac12\dot z^2+2(\dot r-\Omega b)^2+2(\dot b+\Omega r)^2-V_{\mathrm{eff}} .
$$

Für $R_0=4+\delta+vu$ lautet die Lösung $r=aR_0+hB$ und $b=-hR_0+aB$. Die Drehung erfolgt erst nach dem Anlauf. In den rückgedrehten Achsen ist die Bewegung dann frei. Die Kinetik ist positiv definit. Auf der Bahn gilt $p_u=4$ und $P_z=c+4\kappa(4+\delta-4v)$. Am Ende ist $r=4+u$, $b=-R_0$ und $\dot z=c$.

# Das sichere Flugfenster

Fünf Ortsbedingungen genügen. Die Maske muss bei $u=-1/2$ ganz geöffnet sein. Der Tausch beginnt frühestens bei $-1/4$ und endet spätestens bei 0. Der Hauptkontakt beginnt frühestens bei $1/16$ und endet spätestens bei $11/16$. Für $z=cu-1/8+\varepsilon$ lauten die Bedingungen in dieser Reihenfolge

$$
z(-1/2)\geq l,\quad z(-1/4)\leq a,\quad z(0)\geq b,\quad
z(1/16)\leq A,\quad z(11/16)\geq B .
$$

| Geometrie | $l$ | $a$ | $b$ | $A$ | $B$ |
|:--|--:|--:|--:|--:|--:|
| R | $-11/16$ | $-5/16$ | $-3/16$ | $0$ | $1/2$ |
| R+ | $-13/16$ | $-17/64$ | $-13/64$ | $1/32$ | $13/32$ |

Einsetzen liefert die beiden vollständigen Bereiche für diese zeitliche Trennung.

$$
\mathrm{R}\qquad \max(8c-9,-1,10-11c)\leq16\varepsilon\leq\min(4c-3,2-c).
$$

$$
\mathrm{R+}\qquad \max(32c-44,-5,34-44c)\leq64\varepsilon\leq\min(16c-9,10-4c).
$$

<!--FENSTER-->

Im Rechteck $7/8\leq c\leq9/8$ und $|\varepsilon|\leq1/16$ deckt R genau $5/8$ der Fläche ab. Die vertikalen Breiten in Einheiten von $1/16$ sind links, mittig und rechts $1/8,2,7/8$. Sie ändern sich dazwischen linear. Die Fläche beschreibt keine Erfolgswahrscheinlichkeit. Im Raster mit $33\times33$ Punkten erfüllen 663 die alten Bedingungen und alle 1’089 die neuen.

## Wie viel Spielraum bleibt

Bei $\varepsilon=0$ reichen die Bereiche von $10/11$ bis $9/8$ für R und von $17/22$ bis $11/8$ für R+. Für den ganzen Versatzbereich bleibt R bei $c=1$, R+ erlaubt $19/22\leq c\leq5/4$. Im kleineren Prüfbereich von $\pm12{,}5$ Prozent liegen die fünf kleinsten Ortsabstände bei $1/16,1/64,1/64,3/128,1/128$. Das folgt an den vier Ecken, weil jede Bedingung affin ist.

# Die Übergabe und ihre Rückwirkung

Der Hauptkontakt übernimmt die Mechanik von [#588](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/588). Für den Ortsblock $U$ und den Trägerblock $V$ gilt mit $q=(y,d,r)$ und $M=\mathrm{diag}(1/16,1/16,4)$

$$
V_0(q)=32\max(|y|-1/2,0)^4+2d^2,\qquad L_0(q)=\tfrac12\dot q^\mathsf{T}M\dot q-V_0(q).
$$

Verwende die Drehformeln mit $j=g(2z)$ in R und $j=g((32z-1)/12)$ in R+. Mit $Q=aU-hV$, $B=hU+aV$ und ihren vollständigen Zeitableitungen gilt

$$
L_K=\tfrac12\dot z^2+L_0(Q)+L_0(B),\qquad L_F=\tfrac12\dot z^2+L_0(U)+L_0(V).
$$

Der freie Teil erhält den Zusatz $\lambda(L_K-L_F)$ mit $\lambda=g(16u)-g(16u-11)$. Bei voller Freigabe bewegen sich $Q,B$ frei. Nach dem Tausch gilt $(U,V)=(B,-Q)$. Während des Schaltens verschwindet auf einer rechtzeitigen Bahn die Differenz samt ihren ersten Ableitungen. Die Zusatzachse $b$ ist dann frei.

## Wie ein langsamer Flug den Schalter umkehrt

Bei $c=7/8$ und $\varepsilon=0$ endet der alte Kontakt auf der angenommenen Sollbahn erst bei $u=5/7>11/16$. Für diesen Fall und für $\varepsilon=-1/16$ funktioniert die alte Vorzone noch. Wir integrieren deshalb den anschliessenden W0-Kontakt ohne äussere Last mit freiem Schalter ab $T=u=11/16$.

Seien $\ell=U\cdot P_V-V\cdot P_U$, $J=U^\mathsf{T}MU+V^\mathsf{T}MV$ und $D=1+\lambda(1-\lambda)\kappa^2J$. Auf der flachen Wandbahn mit ruhenden Federachsen ergibt die Legendre-Transformation

$$
H=\frac{p_u^2}{8}+\frac{(P_z-\lambda\kappa\ell)^2}{2D}
+\tfrac12\left(P_U^\mathsf{T}M^{-1}P_U+P_V^\mathsf{T}M^{-1}P_V\right).
$$

| Eingang $(c,\varepsilon)$ | $u$ bei $T=3/4$ | $\dot u$ | $z$ | Schalterenergie |
|:--|--:|--:|--:|--:|
| $(1,0)$ | 0,750000 | 1,000000 | 0,625000 | 2,000000 |
| $(7/8,0)$ | 0,749907 | 0,998150 | 0,531670 | 1,992605 |
| $(7/8,-1/16)$ | 0,721153 | −0,905399 | 0,434474 | 1,639495 |

Bei $c=7/8$ und $\varepsilon=0$ startet die Kopie erst bei $T=0{,}75009279$ und einer lokalen Zeigerlage von 4,75010676. Der geringe Zeitfehler hat damit messbare Folgen.

Im letzten Fall kehrt der Schalter bei $T\approx0{,}735083$ und $u\approx0{,}729465$ um. Die Kopierstellung $3/4$ wird im Prüfintervall verfehlt. Der Energiefehler bleibt unter $10^{-8}$. Aus der Verletzung einer Zeitgrenze allein folgt kein Scheitern jedes anderen Flugs.

# L lädt die Zusatzachse beim Anflug

Für die zweite Konstruktion verzichten wir auf den anfänglichen Energievorrat. Die Zusatzachse bleibt erforderlich und beginnt wieder bei $b=29/8$ in Ruhe. Wir lassen den Flug und den Zeiger je eine räumliche Potentialstufe hinauflaufen und setzen die gespeicherte Energie anschliessend in den Sollzeiger um.

## Welche Eingaben zugelassen sind

$$
31/32\leq c\leq33/32,\qquad 127/128\leq v\leq129/128,\qquad
|\delta|,|\varepsilon|\leq1/64 .
$$

Wir übernehmen die Kinetik, die Drehung und den Hauptkontakt von R+. Die neue Maske und die beiden Stufen lauten

$$
\chi_L=g(16z+21)-g(32z+2),\quad
U_z=\tfrac1{16}g(16z+15),\quad U_r=\tfrac{31}{16}g(64(r-3)).
$$

Das gesamte neue Potential der Vorzone ist $V_L=\chi_L(U_z+U_r)V_R/2$. Vor beiden Stufen ist es null. Bei voller Maske und $u\leq-1/2$ beträgt es $U_z+U_r$. Beide Stufen sind nachher gesättigt. Dann entsteht genau das Anlaufpotential $V_R$. Bei der anschliessenden Drehung ist $V_R$ identisch null.

## Was die beiden Stufen bewirken

Die Bewegungsgleichungen auf den Stufen sind $\ddot z=-g'(16z+15)$ und $\ddot r=-31g'(64(r-3))$. Sie hängen weder voneinander noch vom Schalter ab. Aus den beiden Einzelenergien ergeben sich die verbleibenden Geschwindigkeiten

$$
w=\sqrt{c^2-1/8},\qquad \nu=\sqrt{v^2-31/32}.
$$

Der Flug erreicht $z=-15/16$ bei $t_z=(-13/16-\varepsilon)/c$. Der Zeiger erreicht $r=3$ bei $t_r=(-1-\delta)/v$. Die Durchgangsdauern sind

$$
I_z(c)=\tfrac1{16}\int_0^1\frac{dx}{\sqrt{c^2-g(x)/8}},\qquad
I_r(v)=\tfrac1{64}\int_0^1\frac{dx}{\sqrt{v^2-31g(x)/32}} .
$$

Ab den Stufenenden gilt $z=wu-1/8+\eta$ und vor der Drehung $r=4+d+\nu u$. Die beiden Achsenabschnitte folgen direkt aus den Orten $-7/8$ und $3+1/64$.

$$
\eta=-3/4-w(t_z+I_z),\qquad d=-63/64-\nu(t_r+I_r).
$$

Die Drehung von R+ verwendet jetzt $R_0=4+d+\nu u$. Damit trägt der Träger bei $u=0$ wieder den Zeiger $(4,4)$ in Lage und Impuls. Der Speicher trägt $(-4-d,-4\nu)$.

# Warum die Ladung rechtzeitig endet

Die folgenden Abschätzungen gelten für alle Kombinationen des angegebenen Bereichs von L. Sie benötigen keine Auswahl passender Paare aus Flugtempo und Zeigerphase.

## Freier Anflug und volle Maske

Es gilt $w>0{,}9019$, $1/8<\nu<7/32$ und $c-w<0{,}067$. Für den frühesten Eintritt des Zeigers ist $z\geq-(130/127)(33/32)-1/8-1/64>-5/4$. Die Maske ist damit ganz geöffnet, bevor die erste Stufe Kraft ausübt.

$$
-130/127\leq t_r\leq-42/43,\qquad -53/62\leq t_z\leq-17/22 .
$$

Mit $I_r\leq1/(64\nu)$ ist die Zeigerstufe vor $-0{,}85$ abgeschlossen. Aus $I_z\leq1/(16w)$ folgt das Ende der Flugstufe vor $-0{,}70$. Damit stehen vor dem Anlauf bei $-1/2$ zwei Einheiten zur Verfügung. Der Zeiger läuft bis zur Drehung weiter vorwärts. Eine frühe Ladung während des alten Lastfensters koppelt bei konstantem $V_R=2$ ausschliesslich an den ankommenden Träger.

## Genug Strecke für die beiden Drehungen

Ab dem Eintritt in die Flugstufe liegt das Tempo zwischen $w$ und $c$. Bis $u=0$ summiert sich der Wegverlust deshalb höchstens zu $(c-w)|t_z|$. Damit gilt

$$
-0{,}073<\varepsilon-0{,}067\cdot0{,}855\leq\eta\leq\varepsilon\leq1/64.
$$

Bei $u=-1/2$ liegt $z$ noch über $-5/4$. Bei $-1/4$ gilt $z<-17/64$, bei 0 bereits $z>-13/64$. Während des Anlaufs bleibt die Maske vollständig geöffnet. Die beiden Kontakte sind zeitlich getrennt. Für die zweite Drehung und den Leser folgt

$$
\frac1{16}<\frac{5/32-\eta}{w}<\frac{17/32-\eta}{w}<\frac{11}{16},
\qquad u_*=\frac{3/4-\eta}{w}<1 .
$$

## Zahlenbeispiel ohne Anfangsfehler

Für $c=v=1$ und $\delta=\varepsilon=0$ bleibt $w\approx0{,}935414$ und $\nu\approx0{,}176777$. Die beiden Stufen sind bei $u\approx-0{,}747883$ vollständig geladen. Der Hauptkontakt dauert von 0,220939 bis 0,621830. Der Leser wird bei 0,855684 erreicht. Die Zusatzachse enthält im Auslauf noch $1/16$ kinetische Energie.

# Wo die Energie bleibt

Die Störung wirkt am Anschluss $x$ über Kräfte $p$ und Stösse $P_i$. Wir übernehmen die Fenster und das Impulsbudget aus #588. Die Arbeit ist vorzeichenbehaftet.

$$
\int |p|\,d\tau+\sum_i|P_i|\leq1/2,\qquad
\mathcal W=\int p\dot x\,d\tau+\sum_i P_i(\dot x_i^-+\dot x_i^+)/2 .
$$

Der belastete Block hat vor der Übergabe Energie $2+\mathcal W$. Während der vollständigen Drehung zählt die Energie in den freien Rechenachsen $Q,B$ einschliesslich $w^2/2$ für den Flug. Die physischen Geschwindigkeiten allein würden die Kopplung übersehen. Die Zusatzachse verlässt das Gerät mit $p_b=-4\nu$.

| Anteil pro Träger | R+ | L |
|:--|--:|--:|
| Flug am Eingang | $c^2/2$ | $c^2/2$ |
| Zeiger am Eingang | $2v^2$ | $2v^2$ |
| Anfänglicher Vorrat | $2$ | $0$ |
| Flug am Ausgang | $c^2/2$ | $c^2/2-1/16$ |
| Auslaufende Lastspur | $2+\mathcal W$ | $2+\mathcal W$ |
| Auslaufende Zusatzachse | $2v^2$ | $2v^2-31/16$ |

Die Korrektur erhält die Summe. Für beide Varianten ist $E_{\mathrm{aus}}=E_{\mathrm{ein}}+\mathcal W$. Bei gleichbleibendem Flugtempo und einem anfangs stillstehenden Zeiger muss eine andere Quelle mindestens zwei Einheiten liefern, sofern alle anderen Teile unverändert bleiben und die Zusatzenergie am Ende nicht negativ sein darf. Selbst der ganze Flug bei $c=1$ brächte nur eine halbe Einheit.

## Gerät und beliebig viele vorbereitete Träger

Sei $R_i=2$ in R+ und $R_i=0$ in L. Mit der bisherigen Grundenergie des Geräts und allen auslaufenden Trägern gilt für jede vorab endliche Folge erfolgreicher Übergaben

$$
E_{\mathrm{ges}}=\frac{392}{25}+
\sum_{i=1}^N\left(\frac{c_i^2}{2}+2v_i^2+R_i+\mathcal W_i\right).
$$

Die zwei Schaltereinheiten sind im Grundwert bereits enthalten. Im Auslauf wird die transportierte Energie an einer festen Messfläche einmal gezählt. Bei fehlender Synchronisierung muss eine Änderung der lokalen Energie einschliesslich des Schalters zusätzlich erfasst werden.

> Die Systemgrenze endet am freien Auslauf. Die Vorbereitung, ein realer Leser mit Rückwirkung, das Einsammeln, Löschen und erneute Laden der Träger sind offene Vorgänge. Eine energieneutrale Wiederverwendung desselben Trägers folgt daraus nicht.

# Was der Leser zurückgewinnt

Am Ort $z=5/8$ misst der ideale Leser die Schalterstellung $u_*$, das freie Flugtempo $w$, die Zusatzlage $b_*$ und deren Impuls $p_b$. Die Daten reichen zur eindeutigen Rückrechnung. Zwischen der Trennung und dem Leser läuft die Zusatzachse weiter.

$$
\eta=3/4-wu_*,\qquad \nu=-p_b/4,\qquad d=-b_*-4-\nu u_* .
$$

In R+ ist direkt $(c,\varepsilon,\delta,v)=(w,\eta,d,\nu)$. In L muss man die Verzögerung durch beide Stufen rückgängig machen. Die positiven Wurzeln folgen aus den zugelassenen Eingangsrichtungen.

$$
c=\sqrt{w^2+1/8},\qquad v=\sqrt{\nu^2+31/32},
$$

$$
\varepsilon=c\left(\frac{\eta+3/4}{w}+I_z(c)\right)-13/16,\qquad
\delta=v\left(\frac{d+63/64}{\nu}+I_r(v)\right)-1 .
$$

Die innere Spur wird mit dem freien Fluss $\Phi$ des Blocks aus den übrigen drei Lagen und drei Impulsen bestimmt. Für den belasteten Zustand bei $u=0$ gilt

$$
(q_0,p_0)=\Phi_{-u_*}(-V_*,-P_*).
$$

Das bestimmt den mechanischen Endzustand der Belastung. Verschiedene Kraftverläufe können denselben Zustand hinterlassen. Der gesamte zeitliche Verlauf der Kraft ist daher im Allgemeinen nicht auslesbar.

## Wo die Messung empfindlich ist

Die beiden Anflüge $(c,\varepsilon)=(15/16,3/64)$ und $(17/16,-3/64)$ erreichen den Leser in R+ beide bei $u_*=3/4$. Ohne Flugtempo ist der Ortsversatz nicht eindeutig.

Für R+ mit $|v|\leq5/4$ im geprüften Rechteck sei jeder der vier Messfehler im Betrag höchstens $\rho=1/4096$. Mit $u_*\leq13/14$ folgt einschliesslich der Produktfehler

$$
|\Delta\varepsilon|\leq(9/8+13/14+\rho)\rho<1/1900,\qquad
|\Delta\delta|\leq(1+5/4+(13/14+\rho)/4)\rho<1/1600.
$$

In L wächst der Einfluss eines Fehlers der Hilfslage auf die zurückgerechnete Phase bei sonst exakten Werten um den Faktor $v/\nu$. Dieser erreicht am unteren Rand fast 8. Die Aussagen betreffen die Auswertung. Ein Defekt der Kopplung während des Anflugs wäre gesondert zu prüfen.

# Fünf auslaufende Paare sind minimal

Die Frage nach der Informationsbilanz ist hier eine Frage nach unterscheidbaren mechanischen Zuständen. Für die offene Familie aus [#587](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/587) hat die Störspur sechs unabhängig veränderliche Komponenten. Die Geburtsdaten bleiben fest. Wir vergleichen alle Zustände zu einem festen Zeitpunkt nach der Störung und dem Tausch. Abweichende Lesezeiten werden hierzu durch freie Entwicklung ausgeglichen.

## Erhalt der Eingabedaten

Bei festem Bezugstermin ist der Beitrag von Flug und Zeiger zur symplektischen Form

$$
\mathrm d\varepsilon\wedge\mathrm dc+4\,\mathrm d\delta\wedge\mathrm dv .
$$

Nach dem Anflug lautet er $\mathrm d\eta\wedge\mathrm dw+4\,\mathrm dd\wedge\mathrm d\nu$, wobei $d$ die verschobene Zeigerlage in L bezeichnet. In R+ ist die Gleichheit unmittelbar. In L folgt sie aus

$$
\partial_\varepsilon\eta=w/c,\quad \partial_c w=c/w,\quad
\partial_\delta d=\nu/v,\quad \partial_v\nu=v/\nu.
$$

Die zweimalige Vorzeichenumkehr von Lage und Impuls ändert das Flächenelement nicht. Die restlichen drei Paare tragen die Störspur über Spiegelung und freien Hamilton-Fluss.

## Warum vier Paare nicht ausreichen

Sei $D$ die Dimension der Eingabefamilie, $k$ die Nullität ihrer eingeschränkten symplektischen Form und $m$ die Zahl aller veränderlichen Ausgangspaare. Bei regulärem Hamilton-Fluss und sonst festen Enddaten hat der Bildtangentialraum $T$ die Dimension $D$. Aus $k=\dim(T\cap T^\omega)\leq 2m-D$ folgt $2m\geq D+k$.

| Eingabefamilie mit Störspur | $D$ | Rang | $k$ | Minimum |
|:--|--:|--:|--:|--:|
| $\delta,v,c$ bei festem $\varepsilon$ | 9 | 8 | 1 | 5 Paare |
| $\delta,v,c,\varepsilon$ | 10 | 10 | 0 | 5 Paare |

Die Untergrenze setzt voraus, dass weder der übrige Geräteendzustand noch ein zusätzliches Protokoll Eingabewerte behalten. Beide Varianten erreichen die Grenze mit drei Spurpaaren, dem Flugpaar und einem Zusatzpaar. Für unabhängige Übergaben mit festem Geräteende addieren sich die Dimensionen. Schon die $9^4=6\,561$ diskreten Eingaben je Variante verlangen mindestens 13 Bit bei fester Wortlänge, noch ohne Lastspur. Für kontinuierliche Daten ist das keine endliche Bitgrenze.

# Vier Übergaben ohne lokales Zurücksetzen

In R+ beginnt der Hauptkontakt bei $(5/32-\varepsilon)/c$ und endet bei $(17/32-\varepsilon)/c$. Im geprüften Rechteck liegt der früheste Eintritt bei $1/12$, der späteste Austritt bei $19/28$. Bis zum Abschalten bei $11/16$ verbleibt also mindestens $1/112$ Zeiteinheit. Der Leser wird zwischen $11/18$ und $13/14$ erreicht.

## Ein neuer Träger für jedes Fenster

Nach der Trennung bleibt lokal der freie Zustand $(0,0,4+u,0,0,4)$. Am Archiv endet damit die Aufgabe. Für W schreibt der alte Mechanismus aus #588 zwischen $u=3/4$ und 1 die Kernlage $C$ in die erste Arbeitsachse. Der entkoppelte Träger darf zu diesem Zeitpunkt noch zum Leser unterwegs sein. Der neue Startzustand bei $u=1$ ist

$$
(C,0,5,0,0,4).
$$

Die Tabelle zeigt einen fortlaufenden Rechenversuch ab $s=5$. Jeder Arbeitsblock übernimmt die sechs ungerundeten Werte der letzten Kopie. Die vier frischen Träger kommen abwechselnd langsam und schnell an. Die Zeiten in der ersten Spalte sind die Bezugstermine der Übergaben.

| $t$ und Last | $c$ | $\varepsilon$ | $v$ | Eingang | Arbeit | Ausgang |
|:--|--:|--:|--:|--:|--:|--:|
| 9 · W+ | 0,875 | $-1/16$ | 0 | 2,382813 | 0,118742 | 2,501555 |
| 14 · W4 | 1,125 | $1/16$ | −0,5 | 3,132813 | −0,003513 | 3,129299 |
| 19 · W− | 0,875 | $1/16$ | 1,25 | 5,507813 | −0,001488 | 5,506325 |
| 24 · W0 | 1,125 | $-1/16$ | 0,75 | 3,757813 | 0 | 3,757813 |

Die zugehörigen Phasen sind $1/32,1/64,-1/32,-1/64$. Die Summen aus den ungerundeten Werten ergeben

$$
14{,}78125000+0{,}11374106=14{,}89499106 .
$$

Die lokale Energie bleibt 2. Der gemeinsame Bilanzfehler liegt unter $10^{-9}$, die grösste Abweichung vom Bereitschaftszustand nach jeder Kopie unter $10^{-10}$. W4 umfasst vier bremsende Stösse mit Gesamtimpuls null. Deren negative Arbeit bleibt in beiden neuen Varianten erhalten.

## Reichweite der Wiederholung

Die exakte Rückkehr zum Startzustand erlaubt durch Induktion jede endliche Zahl solcher Übergaben mit frischen Trägern im Modell. Rechnerisch fortgesetzt wurden vier. Ein fehlerhafter Zeiger würde bis zum nächsten Tausch weiterlaufen. Ein vollständiger neuer Tausch gibt diesen Rest an die nächste Spur ab. Eine allgemeine Dämpfung von Gerätefehlern ist damit nicht bewiesen.

# Nachrechnung und offene Grenze

Das Prüfpaket enthält das [Originalarchiv von #590 auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/2560f8c4db0ae2957c205986053986267cf9713c/research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0). Der folgende Befehl prüft im entpackten Ordner die Prüfsummen, die Vorarbeiten und zwölf neu erzeugte Ergebnisdateien. Python 3.12 mit Standardbibliothek genügt.

~~~sh
python3 -IBS verify.py
~~~

| Prüfung | Ergebnis und Reichweite |
|:--|:--|
| Ortsbedingungen | Fünf affine Bedingungen, vier Ecken und 1’089 Rasterpunkte. Die Ungleichungen sichern auch die Zwischenwerte. |
| Erste Variation | 1’048 Zustände für R und R+ und 298 für L. Insgesamt 5’384 Bewegungsgleichungen und ebenso viele Impulse sowie 1’346 Energien mit rationaler Arithmetik. Sieben Gegenproben für R, R+ und L. |
| Alter Kontakt | W0 mit $C=-0{,}1103383616705$. Drei Eingaben und 16 kanonische Variablen auf der Abschaltrampe. Bei 16’384 und 32’768 Schritten je Einheit betragen die Endwertdifferenzen weniger als $10^{-8}$. |
| Ladung | Fünf Anflüge mit 32’768 und 65’536 Schritten je Einheit. Im feineren Lauf unter $5\cdot10^{-12}$ Abweichung bei Endlagen, Tempi und abgetasteter Energie. Gegenrechnung über eingeschlossene Stufenintegrale. |
| Leser | 18 eingeschlossene Integrale für das Leseraster und je 6’561 Rückrechnungen. Abweichung der vier Eingangswerte in der numerischen Rundreise unter $10^{-12}$. |
| Hauptkontakt | 35 Einzelkontakte in R+, 21 in L und vier aufeinanderfolgende W-Kontakte in R+. Je 10’240 Schritte pro Einheit im Kontakt, 5’120 beim freien Nachlauf und Rücklesen. Fehler der sechs gelesenen Spurwerte unter $10^{-10}$. |

Die beiden langsamen Fehlkontakte wurden zusätzlich durch komplexe Ableitung der Lagrangefunktion bei $T=89/128$ geprüft. Der Fehler für Impulse und Kräfte blieb unter $10^{-8}$. Die lokalen Variationen prüfen auch Zwischenzustände ausserhalb einzelner Flugbahnen. Die Kontaktrechnung startet separat mit den analytischen Daten bei $u=0$. Der ganze X6-Kern wird dabei auf seiner bisherigen Bahn geführt. Die numerischen Fehlerangaben sind Stichproben und keine Intervallschranken für sämtliche Lösungen.

## Nächster Belastungstest

Gegenüber R verdoppelt R+ den maximalen räumlichen Drehgradienten der Vorzone und erhöht denjenigen des Hauptkontakts um ein Drittel. Für beliebige endliche Zeigerlagen und Tempi besteht keine gemeinsame technische Kraftgrenze. Als Nächstes sind Fehler in Lage und Impuls der ruhenden Zusatzachse sowie ein fehlerhafter Schalter unter begrenzten Kräften bis zur nächsten Übergabe zu verfolgen. Eine unabhängige Replikation steht aus. **P3 bleibt auf HOLD.**
