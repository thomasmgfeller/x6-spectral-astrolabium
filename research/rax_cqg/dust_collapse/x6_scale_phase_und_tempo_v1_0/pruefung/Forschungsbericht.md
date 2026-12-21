# Zeigerstand und Tempo gemeinsam korrigieren

**Ja, im erweiterten mechanischen Modell.** Der Träger kann seine ursprüngliche Zeigerlage und sein Tempo selbständig auf die Sollwerte bringen. Wenn der Anflug pünktlich ist, genügt dafür eine räumliche Kopplung. Der Träger fliegt danach je nach Eingangsfehler schneller oder langsamer. Sein Durchgangszeitpunkt und sein Flugtempo verraten gemeinsam die beiden früheren Zeigerwerte.

## Was dafür bereitstehen muss

| Fall | Was der Träger nutzen darf | Wo die alten Werte bleiben |
|:--|:--|:--|
| F · Pünktlicher Flug | Flugenergie und eine vorhandene, freie Federachse | Durchgangszeit und Flugtempo |
| Z · Unsichere Ankunft | Zusätzlich der Geräteschalter und ein leerer Schieber | Wie F, dazu die Schieberlage für den Anflugfehler |
| R · Festes Flugtempo | Geräteschalter und eine ruhende Achse mit zwei Einheiten gespeicherter Energie | Lage und Impuls der Zusatzachse, Anflugfehler im Zeitstempel |

In F und Z gilt das Ergebnis für eine Umgebung des Solltempos. R kann im idealen Modell sogar einen stillstehenden oder rückwärts laufenden Zeiger übernehmen. Die Hilfsachse kommt in Ruhe an. Ihr Energievorrat muss vorbereitet werden.

## Ein kleiner Gangfehler hat messbare Folgen

Läuft der Zeiger mit $127/128$ des Solltempos, fehlen ihm bis zum Sollwert $255/8192$ Energieeinheiten. In F bringt der Flug diesen Betrag auf. Sein Tempo sinkt von 1 auf rund 0,96837. Bei einer zusätzlichen Phase von $-1/64$ passiert der Träger den Leser bei 0,79938 statt bei 0,75. Die Übergabe gelingt noch innerhalb des freigegebenen Zeitfensters.

> Bleiben das Flugtempo und alle anderen Energievorräte unverändert, ist diese Korrektur für einen zu langsamen Zeiger unmöglich. Ein leerer Speicher allein kann das Energiedefizit nicht decken.

Geprüft sind konstruierte mechanische Kopplungen an der bisherigen Adresse 18. Eine Ableitung aus der X6-Ordnung, eine unabhängige Replikation und ein Laborversuch stehen aus. **P3 bleibt auf HOLD.**

# Was die Korrektur leisten muss

[Studie #589](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/589) setzte ein bekanntes Zeigertempo voraus. Hier sind Lage und Impuls unabhängig unbekannt. Der Anschluss, die beiden Geburten, die Kernbahn und die zulässigen Störungen stammen aus [#588](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/588). Es werden nur die Trägervorbereitung und die Mechanik vor dem Hauptkontakt erweitert.

## Freier Zulauf und Ziel

Sei $u=s-t$ die Stellung des laufenden Geräteschalters relativ zum Einsatz bei $t=5,9,14,\ldots$ Auf der Sollbahn gilt $\dot u=1$. Punkte bezeichnen Ableitungen nach der mechanischen Zeit. Der Flugort $z$ hat Masse 1, der freie Zeiger $r$ Masse 4. Im freien Zulauf gilt

$$
z=u-1/8+\varepsilon,\qquad r=4+\delta+vu,\qquad p_r=4v .
$$

$\delta$ ist der bei freiem Weiterlauf auf $u=0$ bezogene Lagefehler. Bei bekanntem Eingangstermin $u_i$ ist er $r_i-4-vu_i$. Damit ist auch ein unbekanntes Wertepaar $(r_i,\dot r_i)$ am Eingang erfasst. Die Phase ist eine reelle Lage. Die Vorzeichen von $v$ und $\varepsilon$ bezeichnen Laufrichtung und Flugvorsprung.

Bei $u=0$ müssen $r=4$ und $\dot r=1$ gelten. Wand- und Federachse sollen wieder bei null ruhen. Nach der Korrektur gilt $z=wu-1/8+\eta$. Die Kopplungen kennen die drei Eingabewerte nicht.

| Variante | Phase | Tempo | Anflug |
|:--|:--|:--|:--|
| F | $\lvert\delta\rvert\leq1/64$ | $127/128\leq v\leq129/128$ | $\varepsilon=0$ |
| Z | wie F | wie F | $\lvert\varepsilon\rvert\leq1/16$ |
| R | endlich | endlich | $\lvert\varepsilon\rvert\leq1/16$ |

## Der alte Anschluss bleibt verbindlich

Der Raumkontakt liegt bei $0<z<1/2$. Die volle Freigabe reicht von $u=1/16$ bis $11/16$. In den freien Rechenachsen von #588 trägt der Flug die Energie $w^2/2$. Die ortsabhängige Drehung hängt vom tatsächlichen $z$ ab. Sie tauscht den inneren Block auch bei $w\ne1$, wenn der ganze Kontakt in der Freigabe liegt. Der Leser steht bei $z=5/8$.

## Zwei verschiedene Tempi

Das Eingangstempo des Zeigers heisst $v$. Die Fluggeschwindigkeit beim Anflug ist in allen drei Fällen eins. Erst nach der Korrektur kann der Flug mit einem anderen Tempo $w$ weitergehen. Ein unbekanntes anfängliches Flugtempo ist eine eigene offene Frage.

# F · Zwei räumliche Potentialstufen

Die Ausgangsgleichung der Energie lautet $1/2+2v^2=w^2/2+2$. Daher kommt für den vorwärts fliegenden Träger nur

$$
w=\sqrt{4v^2-3}
$$

in Frage. Bei $|v|\leq\sqrt{3}/2$ fehlt ohne weitere Energie bereits die Möglichkeit, nach der Korrektur vorwärts auszulaufen. Ein reeller Wert von $w$ allein garantiert noch keinen erfolgreichen Kontakt.

## Zwei Wege mit entgegengesetzter Energiedifferenz

Setze $a=13/32$, $b=11/32$, $c=3/8$ und $L=a-b=1/16$. Wir verwenden die Rampe $g(x)=35x^4-84x^5+70x^6-20x^7$ auf $[0,1]$, links konstant null und rechts konstant eins. Definiere

$$
G(p)=g((p+a)/L),\qquad J(p)=\int_{-a}^{p}G(t)\,dt,\qquad
X(p)=p+J(p),\quad Y(p)=2p-J(p).
$$

Beide Funktionen sind streng wachsend. Hinter der Rampe ist $J(p)=p+c$, da $g(x)+g(1-x)=1$ im Einheitsintervall gilt. Die räumlichen Potentiale sind eindeutig durch

$$
V_x(X(p))=\frac{1-(1+G(p))^2}{2},\qquad
V_y(Y(q))=\frac{4-(2-G(q))^2}{2}
$$

bestimmt. Ihre Argumente sind Orte. $p,q$ bezeichnen hier die inversen Ortsparameter. Die Konstruktion hat keinen externen Zeitplan.

## Bahn in den Rechenachsen

Die beiden Einheitsmassen beginnen bei $x=u$ und $y=2\delta+2vu$. Wegen $V_x'(X(p))=-G'(p)$ und $V_y'(Y(q))=G'(q)$ gilt

$$
x=X(u),\qquad y=Y(q),\qquad
\dot q=\sqrt{1+\frac{4(v^2-1)}{(2-G(q))^2}} .
$$

Die erste Masse beschleunigt von 1 auf 2, die zweite wechselt von $2v$ auf $w$. Die erste Stufe endet bei $-3/2$, die zweite bei $+3/2$. Ihre Summe verschwindet im freien Auslauf. Während des Kontakts müssen beide Potentiale mitgezählt werden.

# F · Die festen Messachsen

Damit der vorbereitete Flug den Zeiger stellen kann, müssen sich die Rollen der beiden Rechenachsen vertauschen. Die vorhandene Federachse hilft beim stetigen Übergang. Ihre freie Rechenkoordinate $e$ hat Masse $1/16$, Potential $2e^2$ und bleibt in Ruhe bei null.

## Umkehrbarer Wechsel der Achsen

Setze $\ell=(x+y)/3$, $D=x-y-c$, $H=g((16\ell+19/2)/7)$, $m=1-2H$ und $n=4H(1-H)$. Die physische Federlage $E_f$ und die Differenz $D_f$ folgen aus

$$
\binom{D_f}{E_f}=\begin{pmatrix}m&-n\\n&m\end{pmatrix}\binom{D}{e}.
$$

Mit $\bar x=z+1/8$ und $\bar y=2(r-4)$ sind die Messachsen

$$
\bar x=(3\ell+c+D_f)/2,\qquad \bar y=(3\ell-c-D_f)/2.
$$

Ihre Summe bestimmt $\ell$ und damit die ganze Matrix. Wegen $m^2+n^2=1-n+n^2\geq3/4$ ist die Abbildung überall invertierbar. Am Anfang gilt $(\bar x,\bar y)=(x,y)$, am Ende $(y+c,x-c)$. Daher folgt aus $X(u)=2u+c$ unmittelbar $r=4+u$ und $\dot r=1$.

## Die mechanische Wirkung

In den festen Messachsen setzen wir die inverse Abbildung und ihre **vollständige Zeitableitung** in

$$
L_F=\tfrac12(\dot x^2+\dot y^2)+\dot e^2/32-V_x(x)-V_y(y)-2e^2
$$

ein. Damit ist die Kinetik positiv definit. Die örtliche Maske $\chi_F=g(32(z+25/32))-g(16(z+3/16))$ mischt die freie Lagrangefunktion und $L_F$ mit den Gewichten $1-\chi_F,\chi_F$. Beide freien Enden stimmen entlang der Bahn einschliesslich erster Ableitungen überein. Die Wandachse bleibt unberührt.

Auf der Lösung gilt $\bar x=x-HD$, $\bar y=y+HD$ und $E_f=nD$. In den Messachsen bewegt sich die Feder zeitweilig. Ein Weglassen der Ableitung der Matrix verletzt die Bewegungsgleichungen. Die Korrektur in F nutzt weder den Geräteschalter noch einen zweiten laufenden Zeiger. Die pünktliche Flugbahn ist die Zeitreferenz. Später nutzt der Hauptkontakt wie bisher die Freigabe des Geräts.

# F · Flugzeit und Rückrechnung

Die zweite Masse erreicht $q=-a$ bei $u_a=(-a-\delta)/v$. Die Zeit für die Potentialstufe ist

$$
I(v)=\int_{-a}^{-b}\frac{2-G(q)}{\sqrt{(2-G(q))^2+4(v^2-1)}}\,dq,\qquad u_b=u_a+I(v).
$$

Am Stufenende ist $y=-b-c$. Danach gilt $y=-b-c+w(u-u_b)$. Sobald auch der Achsenwechsel beendet ist, folgt

$$
z=-1/8-b+w(u-u_b),\qquad \eta=-b-wu_b.
$$

Hier ist $b$ eine Wegstrecke. Sie wird erst durch Division durch $w$ zur Flugzeit. Die Bezeichnung $u_b$ gibt das Erreichen des Ortsparameters $-b$ an, auch wenn die Messachsen zu diesem Zeitpunkt noch gekoppelt sind.

## Was der Leser braucht

Am Ort $z=5/8$ misst der Leser die Schalterstellung $u_*$ und das Flugtempo $w$. Daraus erhält er die beiden Eingaben.

$$
v=\tfrac12\sqrt{w^2+3},\qquad
\delta=v\left(\frac{3/4+b}{w}+I(v)-u_*\right)-a .
$$

Die positive Wurzel verwendet die vorab festgelegte Laufrichtung des Zeigers. Bei $v=1$ ist $I=1/16$, damit $\eta=\delta$. Im Versuch aus #589 mit schon festgelegtem Tempo war ein anderer Übertragungsfaktor möglich.

## Warum der Zeitstempel allein nicht genügt

Der Zeitstempel ist nur eine reelle Messung für zwei kontinuierliche Parameter. Für jedes nahe Tempo lässt sich die Phase nach obiger Formel so wählen, dass dieselbe Ankunftszeit entsteht. Erst die Messung der Fluggeschwindigkeit löst diese Mehrdeutigkeit auf.

An einem festen Termin stimmen die eingeschränkten symplektischen Formen überein. Denn $\partial_\delta\eta=w/v$ und $dw/dv=4v/w$ liefern

$$
d\eta\wedge dw=4\,d\delta\wedge dv .
$$

Der Flug übernimmt die ganze ursprüngliche Lage-Impuls-Information. Eine nachträgliche Vereinheitlichung der Fluggeschwindigkeiten müsste ihren Verbleib erneut erklären.

# F · Ein ganzes Intervall absichern

Die Grenzwerte folgen für alle Eingaben des vereinbarten Bereichs aus Ungleichungen. Die einzelnen Rechenläufe veranschaulichen den Beweis.

## Rechtzeitiger Durchgang

Aus den beiden Randgeschwindigkeiten folgen $0{,}967<w<1{,}032$ und $0{,}967<\dot q<1{,}032$. Damit gilt

$$
|u_a+a|\leq\frac{a/128+1/64}{127/128}<0{,}019,\qquad
|I-L|<0{,}035L .
$$

Da $\eta=b(w-1)-w(u_b+b)$, folgt $|\eta|<0{,}034$. Damit liegen die Schalterstellungen für Eintritt, Austritt und Messung in der richtigen Reihenfolge.

$$
\frac1{16}<\frac{1/8-\eta}{w}<\frac{5/8-\eta}{w}<\frac{11}{16},
\qquad u_*=\frac{3/4-\eta}{w}<\frac{13}{16}.
$$

## Ein streng vorwärts laufender Träger

Auf $-5/8\leq u\leq-1/8$ gilt vor der Stufe $q=vu+\delta$. Ab $u_a$ ist $|q-u|$ höchstens $0{,}019+0{,}033(a+0{,}019-1/8)<0{,}030$. Somit ist $|Y(q)-Y(u)|<0{,}060$ und $|\ell-u|<0{,}020$. Die ganze Rampe von $\ell=-19/32$ bis $-5/32$ liegt darin.

Für $q=u$ ist $D_0=-u-c+2J(u)$ ausserhalb der Stufe gleich $|u+c|$. Im Inneren ist $D_0$ konvex, an beiden Enden $1/32$ und im Minimum nichtnegativ. Es folgt

$$
|D|\leq\max(|\ell+c|,1/32)+0{,}080.
$$

Die Ableitung von $H$ nach $\ell$ ist höchstens 5. Das Maximum von $|x-1/2|g'(x)$ liegt bei $(2x-1)^2=1/7$ und ist kleiner als 0,261. Also gilt $|H'D|\leq0{,}661$. In beiden Messachsen ist die Geschwindigkeit eine konvexe Mischung von $\dot x,\dot y$ mit Zusatz $\pm H'\dot\ell D$. Sie bleibt über $0{,}967-0{,}661(2+2\cdot129/128)/3>0{,}08$ für $\bar x,\bar y$.

Am Anfang ist $z=-3/4$, am Ende $z<-3/16$. Der Flug bleibt daher im Gebiet $\chi_F=1$, solange eine Stufe oder der Wechsel aktiv ist. Davor und danach gilt entlang der Bahn die freie Wirkung. Die obere Grenze für den Durchgang ist bewusst konservativ. Sie beweist keine maximal mögliche Fehlertoleranz.

# Z · Wenn auch die Ankunft schwankt

Eine vollständig autonome räumliche Kopplung ohne weiteren Zeitbezug kann den absoluten Sollstand bei unabhängig unbekanntem Anflug nicht garantieren. Eine gemeinsame Zeitverschiebung $\theta$ ersetzt $(\varepsilon,\delta)$ durch $(\varepsilon+\theta,\delta+v\theta)$. Die ganze Bahn wird zeitversetzt durchlaufen. Ein eindeutig bestimmter Ausgangszeiger mit Tempo eins hätte dann bei $u=0$ zwei verschiedene Lagen. Die Vorgabe verlangt für beide dieselbe.

## Ein vorbereiteter Schieber genügt

Wir nutzen den schon laufenden Schalter $u$ und einen freien Schieber $b_0$ der Masse eins. Er startet in Ruhe bei null. Vor F korrigiert ein räumlich begrenzter Kontakt den Anflug. Setze

$$
k=g(32(u+1)/5),\quad h=g(32(u+27/32)/5),\quad
\chi_0=g(32z+39)-g(32z+26).
$$

Mit $S(b_0)=b_0[1-g(16|b_0|-1)]$ seien $d=k'\chi_0\,(z+1/8-u)$ und $\alpha=-h'\chi_0 S(b_0)$. Hier bezeichnet $\chi_0$ jeweils den Wert bei $z$ und multipliziert den nachfolgenden Faktor. Für den Teil aus Schalter, Flug und Schieber gilt

$$
L_Z=2\dot u^2+\tfrac12(\dot z-\alpha\dot u)^2+
\tfrac12(\dot b_0-d\dot u)^2+\tfrac{\alpha}{2}(\dot u^2+1).
$$

Auf der Bahn $b_0=k\varepsilon$, $z=u-1/8+(1-h)\varepsilon$ sind die beiden bewegten Klammern null beim Schieber und eins beim Flug. Die Ableitungen nach $d,\alpha$ verschwinden. Die Impulse sind $(4,1,0)$, die Teilenergie beträgt $5/2$ einschliesslich der schon vorhandenen zwei Schaltereinheiten.

## Rückwirkung und räumliche Trennung

Während $-1\leq u\leq-11/16$ liegt $z$ zwischen $-19/16$ und $-13/16$. Es gilt $\chi_0=1$ und $\dot z\geq1/8$. Wegen $|h'|\leq14$ und $|S|\leq1/8$ ist $4+\alpha\geq9/4$. Die Kinetik bleibt positiv. Selbst die strengere Schalterreserve aus #587 beträgt mindestens $3-14/8=5/4$. Das übersteigt die in #589 geprüfte Reserve von $13/16$. Beim Einbau zählt nur $L_Z-2\dot u^2$, der zusätzliche Schalterimpuls ist null.

Die Maske endet bei $z=-25/32$, wo die Maske von F beginnt. Der Zeiger läuft bis dahin frei weiter. Die Korrektur setzt frühestens eine Einheit vor dem Transfer ein, am Ende des vorigen Störfensters oder später. An der Naht sind die Rampenableitungen null. Der spätere Leser erhält $\varepsilon$ unmittelbar aus der ruhenden Lage $b_0$ und liest $(\delta,v)$ wie in F.

# R · Ein ruhender Energievorrat

Soll das Flugtempo genau eins bleiben, muss bei einem zu langsamen Zeiger eine weitere Quelle Arbeit leisten. Für einen Vorrat $R_{\mathrm{ein}}$ mit nichtnegativer Endenergie und ohne Energieänderung anderer Teile gilt

$$
R_{\mathrm{aus}}=R_{\mathrm{ein}}+2v^2-2\geq0 .
$$

Bei $v=0$ sind mindestens zwei Einheiten erforderlich. Bereits bei $v=127/128$ fehlt einem leeren Schieber $255/8192$. Für ein engeres Geschwindigkeitsband ist die Schranke bei Stillstand keine Aussage über die optimale Vorbereitung.

## Wie eine ruhende Achse anläuft

Die neue freie Achse $b_R$ hat Masse 4. Sie startet bei $29/8$ mit Impuls null. Für $x=4u+2$ und $0\leq x\leq1$ sei

$$
f=x^5(126-420x+540x^2-315x^3+70x^4).
$$

Links ist $f=0$, rechts $f=1$. Setze $B'=f$, $B(-1/2)=29/8$. Die Symmetrie ergibt $B=4+u$ ab $u=-1/4$. Mit $D_R=b_R-B$ und $f'=df/du$ definieren wir innen

$$
V=2(1-f^2)-4f'D_R+\frac{2(f')^2}{1-f^2}D_R^2
=\frac{2(1-f^2-f'D_R)^2}{1-f^2}.
$$

Links wird $V$ durch 2 und rechts durch 0 fortgesetzt. Am rechten Ende verschwindet $(f')^2/(1-f^2)$ wie $(1-x)^3$. Der Übergang ist zweimal stetig differenzierbar.

## Keine versteckte Schalterarbeit

Auf $b_R=B$ gilt $\partial_{b_R}V=-4f'$ und $\partial_u V=0$. Damit ist $4\ddot b_R=4f'$ erfüllt. Die Energie der Achse bleibt $2f^2+2(1-f^2)=2$. Die Lage reagiert auf den Schalter, der Schalter erhält auf dieser Bahn keine zusätzliche Kraft.

Für räumliche Begrenzung sei $\chi=g(16(z+3/4))-g(32(z+1/16))$. Eingesetzt wird $\chi V+(1-\chi)2[1-g(4z+2)]$. Während des Anlaufs ist $\chi=1$. An seinen äusseren Übergängen stimmen beide Potentiale auf der Bahn überein. Ein gemeinsamer Energiebezug zählt die Stufe im Zulauf vollständig mit.

# R · Lage und Impuls übertragen

Nach der Beschleunigung trägt die Zusatzachse die Sollbahn $B=4+u$. Die bisherige Zeigerbahn $R_0=4+\delta+vu$ kann jedes endliche Wertepaar haben. Nun werden die beiden Achsen vollständig getauscht.

## Ortsabhängiger Tausch

Für $j=g(8(z+5/16))$ seien $a_R=(1-j^2)/(1+j^2)$, $b_T=2j/(1+j^2)$ und $\kappa=2(dj/dz)/(1+j^2)$. Die physischen Lagen und die wirksame Kinetik lauten

$$
r=a_R R_0+b_T B,\qquad b_R=-b_T R_0+a_R B ,
$$

$$
T_R=\tfrac12\dot z^2+2(\dot r-\kappa\dot z\,b_R)^2+
2(\dot b_R+\kappa\dot z\,r)^2 .
$$

Mit $z=u-1/8+\varepsilon$ beginnt der Tausch bei $u=-3/16-\varepsilon$ und endet bei $-1/16-\varepsilon$. Für $|\varepsilon|\leq1/16$ liegt der ganze Tausch nach dem Anlauf und spätestens bei null. Das Potential ist dann bereits null.

Das Einsetzen der Drehung ergibt die freie Kinetik in $R_0,B$. Die Geschwindigkeitsabbildung ist umkehrbar. Das Flugtempo bleibt eins, obwohl der kanonische Flugimpuls während der Drehung

$$
P_z=1+4\kappa(4+\delta-4v)
$$

beträgt. Der Schalterimpuls bleibt 4. Das Weglassen der geschwindigkeitsabhängigen Terme zerstört den Tausch.

## Den alten Zeiger nach der Übergabe lesen

Am Ausgang zeigt die physische Zeigerachse vor dem Hauptkontakt $4+u$ mit Tempo eins. Der frei weiterlaufende Zusatzspeicher trägt $b_R=-R_0$ und $p_{b_R}=-4v$. Am Leser gilt

$$
v=-p_{b_R}/4,\qquad \delta=-b_R-4-vu_*,\qquad \varepsilon=3/4-u_* .
$$

Diese Formeln unterscheiden auch Stillstand und Rückwärtslauf. Für beliebig grosse Eingaben können Lage, Impuls und zwischenzeitliche physische Geschwindigkeiten unbeschränkt werden. Die Konstruktion liefert keine einheitliche technische Belastungsgrenze.

# Informationsbilanz und Mindestzahl der Paare

Die Störspur ist der frühere mechanische Endzustand des belasteten Blocks. Sie hat für die offenen Eingabebereiche aus [#587](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/587) sechs unabhängige Komponenten. Verschiedene Kraftverläufe können dieselbe Spur erzeugen. Die ganze Kraftgeschichte ist aus diesem Zustand im Allgemeinen nicht rekonstruierbar.

## Warum ein Zeigertempo kein weiteres Paar kostet

Die ursprüngliche Zeigerlage und ihr Impuls bilden zusammen **ein** kanonisches Paar. Bei festem Anfangstermin gilt $dr\wedge dp_r=4\,d\delta\wedge dv$. Damit ergänzen sie die Störspur um zwei Dimensionen und erhöhen den Rang um zwei. Ein unabhängig verschobener Flug mit festem Eingangsimpuls liefert dagegen eine Nullrichtung der eingeschränkten Form.

Seien $d$ die Dimension der Eingabefamilie, $k$ die Nullität und $m$ die Zahl aller veränderlichen Ausgangspaare. Vorausgesetzt werden feste Geburtsdaten, festes Zeitintervall, regulärer Hamilton-Fluss nach der Störung und sonst vollständig vorgegebene Enddaten. Für den Bildtangentialraum $T$ gilt

$$
\ker(\omega|_T)=T\cap T^\omega,\qquad
k\leq\dim T^\omega=2m-d .
$$

| Eingabe zusammen mit der Störspur | $d$ | Rang | $k$ | Mindestens |
|:--|--:|--:|--:|--:|
| $\delta,v$ | 8 | 8 | 0 | 4 Paare |
| $\delta,v,\varepsilon$ | 9 | 8 | 1 | 5 Paare |

F und Z erreichen diese Grenzen. R erreicht die zweite Grenze ebenfalls. Hält man den Ausflug vollständig fest, muss ein anderer veränderlicher Ausgang das bisherige Zeigerpaar übernehmen. Ein veränderlicher Schalter oder ein externes Protokoll wäre mitzurechnen.

## Was nach vielen Einsätzen übrig bleibt

Bei unabhängig ansetzbaren Übergaben addieren sich für den direkten Produktfluss Dimension und Nullität. Die drei Paare der Spur, das Flugpaar und gegebenenfalls ein Zusatzpaar bleiben jeweils im Auslauf. Die Mechanik löscht keine Anfangswerte. Bei fester Wortlänge verlangen die untersuchten Raster allein für die Eingaben in F mindestens neun Bit und in Z oder R mindestens zwölf Bit, jeweils ohne Störspur. Kontinuierliche Werte sind bei endlicher Messgenauigkeit nur näherungsweise zugänglich.

# Energie der vollständigen Übergabe

Mit $\mathcal W$ als vorzeichenbehafteter Anschlussarbeit gilt im unveränderten Hauptkontakt $H_{\mathrm{Spur}}=2+\mathcal W$. Bei der Messung ist der Träger frei. Die Spannenergie im Zulauf von R wird nur einmal gezählt.

| Energieanteil | F und Z | R |
|:--|--:|--:|
| Flug am Eingang | $1/2$ | $1/2$ |
| Zeiger am Eingang | $2v^2$ | $2v^2$ |
| Vorbereiteter Vorrat | $0$ | $2$ |
| Flug am Ausgang | $(4v^2-3)/2$ | $1/2$ |
| Störspur am Ausgang | $2+\mathcal W$ | $2+\mathcal W$ |
| Zusatzachse am Ausgang | $0$ | $2v^2$ |

Die Korrektur selbst erhält die Summe. Vor der Korrektur und nach dem Kontakt verschwinden in F und Z alle neuen Wechselwirkungsterme. In F und Z ändert sich die Flugenergie um $2(v^2-1)$. In R gibt der Vorrat zwei Einheiten an den neuen Sollzeiger ab. Die frühere Zeigerenergie verlässt das Gerät auf der Zusatzachse. Für jeden Träger folgt $E_{\mathrm{aus}}-E_{\mathrm{ein}}=\mathcal W$.

## Gesamtes Gerät und alle auslaufenden Träger

Mit $R_i=0$ für F und Z sowie $R_i=2$ für R gilt am gemeinsamen Endtermin

$$
E_{\mathrm{ges}}=\frac{392}{25}+
\sum_{i=1}^{N}\left(\tfrac12+2v_i^2+R_i+\mathcal W_i\right).
$$

Die $392/25$ Einheiten des ortsfesten Geräts enthalten den laufenden Schalter. Für die Nulllast ist die gesamte Trägerenergie im Eingang und Ausgang jeweils gleich. Die Messung erfolgt im Modell ohne Rückwirkung. Nach dem Durchgang ist die abgegebene Störspur durch $(q_0,p_0)=\Phi_{-u_*}(-V_*,-P_*)$ aus den sechs inneren Messwerten und dem freien Fluss aus #588 bestimmbar. Eine pauschale Laufzeit von $3/4$ würde diese Rückrechnung verfälschen.

> Der bilanzierte Vorgang endet mit den auslaufenden Trägern. Einsammeln, Rückführung, Wiederaufladen, reale Aufzeichnung und Aufbereitung sind darin nicht enthalten. Eine verlustfreie Wiederholung mit denselben Trägern folgt daraus nicht.

# Der bremsende Vierstossversuch

Im Lastfall W4 treffen vier Stösse mit den Impulsen $0{,}18$, $-0{,}20$, $0{,}07$ und $-0{,}05$ den Arbeitsblock. Ihr Gesamtimpuls ist null. Sie entziehen nach #588 bei jeder Wiederholung zwischen 0,003513168379 und 0,003513168396 Einheiten. Die Vorzone ändert das Vorzeichen und den Betrag der Anschlussarbeit nicht. Die Zahlen sind auf sechs Nachkommastellen gerundet.

| Versuch | Eingang | Ausgang | Lesezeit |
|:--|--:|--:|--:|
| F mit $v=127/128$, $\delta=-1/64$ | 2,468872 | 2,465359 | 0,799384 |
| F mit $v=1$, $\delta=0$ | 2,500000 | 2,496487 | 0,750000 |
| F mit $v=129/128$, $\delta=1/64$ | 2,531372 | 2,527859 | 0,703818 |
| R mit $v=0$, $\varepsilon=-1/16$ | 2,500000 | 2,496487 | 0,812500 |
| R mit $v=5/4$, $\varepsilon=1/16$ | 5,625000 | 5,621487 | 0,687500 |

## Was während der ersten Korrektur passiert

<!--VERLAUF-->

Die beiden Potentialstufen gleichen sich an den Enden aus. Dazwischen kann die kinetische Energie vorübergehend höher liegen als die Eingangsenergie. Die Geschwindigkeiten der einzelnen Messachsen allein genügen während der Kopplung nicht für die Bilanz.

## Was der Vergleich mit Stillstand zeigt

Der normale Träger in F und der stillstehende Zeiger in R haben in der Tabelle dieselbe Eingangsenergie. In F stecken zwei Einheiten im laufenden Zeiger, in R in der vorbereiteten Potentialstufe. Die gleiche Ausgangsenergie beweist daher keine gleiche Vorbereitung.

# Nachrechnung und offene Grenze

Das Reproduktionspaket enthält das [unveränderte Archiv von #589](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/c4d4d24744f246cabcb0305ccb94aaa0fcd6ef74/research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0). Nach dem Entpacken im Paketordner mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

| Prüfung | Ergebnis |
|:--|:--|
| Erste Variation | 144 Zustände für F, 441 für die Flugkorrektur Z und 930 für R. Insgesamt 5’475 Bewegungsgleichungen, ebenso viele kanonische Impulse und 1’515 Energievergleiche mit rationaler Arithmetik. |
| Zeit und Auslese | 17 Integrale mit linken und rechten Summen sowie nach aussen gerundeten Quadratwurzeln eingeschlossen. Intervallbreite unter $2\cdot10^{-6}$. 289 Leseproben in F und je 2’601 in Z und R. |
| Numerische Vorzone | Fünf Bahnen in F und im räumlichen Teil von Z. Bei 8’192 Schritten pro Einheit Energieabweichung unter $10^{-10}$, Ortsfehler am Ausgang unter $10^{-12}$. |
| Hauptkontakt | Sieben Lasten auf sieben Eingaben. Bei 5’120 Schritten pro Einheit bleiben die Fehler von Ausgangsbilanz, Rücklesen und lokaler Folgebereitschaft unter $10^{-9}$. |

## Was tatsächlich nachgerechnet wurde

Die analytischen Formeln begründen die kontinuierlichen Bereiche. Die lokale Variationsprüfung setzt Lage und Geschwindigkeit unabhängig an. Die numerische Vorzone löst die Newton-Gleichungen der beiden Potentialstufen. Der anschliessende 14-dimensionale Hamilton-Lauf startet separat mit den analytischen Übergabedaten. Z und R werden vor dem Kontakt über ihre erste Variation geprüft. Die Gegenproben erkennen unter anderem die fehlende Gegenstufe, ausgelassene Kopplungsterme und eine überschrittene Flugtoleranz.

## Nächster entscheidender Test

> Wie gross darf ein Fehler in der vorbereiteten Fluggeschwindigkeit oder im leeren Schieber sein, bevor die Folgeübergabe scheitert? Dazu müssen Abweichungen von der Sollbahn durch den vollständigen Kontakt und den nächsten Einsatz verfolgt werden.

Die Arbeit zeigt Existenz auf vorbereiteten Familien. Eine robuste Einregelung bei Rauschen oder ungenauer Mechanik bleibt offen. **P3 bleibt auf HOLD.**
