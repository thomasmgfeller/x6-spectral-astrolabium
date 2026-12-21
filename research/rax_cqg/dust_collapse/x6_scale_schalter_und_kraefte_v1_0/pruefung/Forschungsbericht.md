# Wie genau muss der Schalter laufen?

**Zwei aufeinanderfolgende Übergaben lassen sich trotz gleichzeitiger Gerätefehler sichern.** Der Zeiger behält dabei einen kleinen Restfehler. Bei einem dritten Einsatz kann dieselbe Vorbereitung bereits zu einer zu frühen Abschaltung führen.

In [Studie #591](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/591) durfte der ankommende Träger Zeigerphase, Zeigertempo und Fluggeschwindigkeit unabhängig verändern. Der Geräteschalter lief exakt, die Zusatzachse kam an einer festen Startposition in Ruhe an. Jetzt dürfen auch diese beiden Achsen in Lage und Geschwindigkeit abweichen.

## Was sich im Modell garantieren lässt

| Prüfgrösse | Garantierter Bereich oder Befund |
|:--|:--|
| Vorbereitung | Schalterstand, Schaltertempo, Zusatzlage und Zusatztempo zu Beginn jeweils höchstens $1/16\,384$ vom Soll entfernt. Die zweite Zusatzachse darf unabhängig abweichen. |
| Zeitfenster | Beide räumlichen Tausche bleiben in beiden Einsätzen zeitlich getrennt und vollständig freigegeben. Der Schalter läuft ohne Rückstellung weiter. |
| Zeiger am Kopierende | Bei der tatsächlichen Schalterstellung $u=1$ liegt die Abweichung von Stand 5 unter 0,0045. Der Fehler des Zeigertempos gegen die mechanische Zeit bleibt unter 0,00113. |
| Kraftbedarf | Für die neue Geometrie reichen 42’523 normierte Einheiten je geprüfter Kraftkomponente. Bei der alten Geometrie verlangt bereits der fehlerfreie Nennflug über 85’642. |

Für den Vergleich wählen wir ein Beispiellimit von 50’000 pro Komponente. Die Schranken sind hinreichend. Die Rechnung ermittelt weder die grösstmögliche Fehlertoleranz noch die kleinste realisierbare Kraftgrenze. Die Phase ist wie bisher eine reelle Lage.

> Der entscheidende Unterschied liegt im Zeitbezug. Geht der Schalter vor, kann der Zeiger zum Schalter genau passen und gegenüber der mechanischen Zeit trotzdem falsch stehen. Eine exakte Selbstkorrektur beider Achsen ist in dieser Konstruktion ausgeschlossen.

Die Ergebnisse betreffen die mechanische Erweiterung am Arbeitsblock von Adresse 18. Die angegebenen Kräfte sind Modelleinheiten. Realer Aufbau, Messrückwirkung, Rückführung und unabhängige Replikation bleiben offen. **P3 bleibt auf HOLD.**

# Der Versuch mit vier Gerätefehlern

Die Übergaben am Arbeitsblock W liegen bei den Bezugsterminen $t=9,14,\ldots$ der bisherigen Zwei-Geburten-Konstruktion. Die mechanische Zeit relativ zu einem Termin heisst $T=\tau-t$, die laufende Schalterstellung $u=s-t$. Punkte bezeichnen Ableitungen nach $\tau$. Wir betrachten die freie Gerätephase nach der Kernbildung. Die Kernlage $C$ bleibt im bisherigen Haltezustand.

## Feste Vorbereitungstermine

Bei $T=-3/4$ vor der ersten Übergabe seien die Schalter- und Zusatzdaten

$$
u=-3/4+\sigma,\quad \dot u=1+\alpha,\qquad
b=29/8+\rho,\quad\dot b=\beta .
$$

Beide Achsen haben Masse 4. Die Impulsfehler sind daher $4\alpha$ und $4\beta$. Beim zweiten Termin ist nur der neue Träger frisch vorbereitet. Er bringt seine eigene Zusatzachse mit Fehlern $\rho_2,\beta_2$ mit. Der tatsächliche Schalterzustand wird übernommen. Es gibt keinen Eingriff zur Korrektur zwischen den Übergaben.

## Welche Träger ankommen dürfen

Der freie Anflug hat $z=cT-1/8+\varepsilon$ und $r=4+\delta+vT$. Der Flug hat Masse 1, der Zeiger Masse 4. Die Störung $\varepsilon$ ist ein Ortsvorsprung beim extrapolierten Bezugstermin. Die Varianten stammen aus #591.

| Zulauf | Flugtempo $c$ | Ortsversatz | Zeigerphase | Zeigertempo $v$ |
|:--|:--|:--|:--|:--|
| R+ | $7/8$ bis $9/8$ | $\pm1/16$ | $\pm1/32$ | $-5/4$ bis $5/4$ |
| L | $31/32$ bis $33/32$ | $\pm1/64$ | $\pm1/64$ | $127/128$ bis $129/128$ |

Eine feste Kraftgrenze verlangt bei der verwendeten Drehung einen beschränkten Zeigerbereich. Daher hat R+ hier erstmals auch feste Grenzen für $\delta$ und $v$. In L bleiben die engeren Grenzen der Ladestufen bestehen.

## Was als Erfolg zählt

Der Anlauf muss vor der ersten Drehung abgeschlossen sein. Der Hauptkontakt liegt ganz in der Freigabe $1/16\leq u\leq11/16$. Der Kopiervorgang endet bei $u=1$. Wir prüfen Zeigerstand und Tempo gegen Schalter und mechanische Zeit getrennt. Zusätzlich müssen die Kraftgrenzen, die Energieerhaltung samt äusserer Arbeit und die Umkehrbarkeit der Zustandsübertragung gelten. Die Resultate beziehen sich auf W ohne Last und mit der unten definierten glatten Last zwischen den Einsätzen.

# Der Schalter reagiert auf die Zusatzachse

Die Anlauframpe wird durch die tatsächliche Stellung $u$ ausgelöst. Im Bereich $-1/2\leq u\leq-1/4$ setzen wir $x=4u+2$ und

$$
f=x^5(126-420x+540x^2-315x^3+70x^4),\qquad B'=f,\quad B(-1/2)=29/8 .
$$

Striche bezeichnen hier Ableitungen nach $u$. Vor der Rampe ist $f=0$, dahinter $f=1$ und $B=4+u$. Mit $D=b-B$ gelten die bisherige Energie der Anlaufstufe und ihr quadratischer Koeffizient

$$
V=2(1-f^2)-4f'D+A D^2,\qquad A=\frac{2(f')^2}{1-f^2}.
$$

Links ist $V=2$, rechts $V=0$. Der scheinbar singuläre Koeffizient hat rechts den Grenzwert null. Mit $G=f''+Af/2$, $K=A/2$ und $H=A'/4$ liefern die unabhängigen Variationen von $2\dot u^2+2\dot b^2-V$ die Gleichungen

$$
\ddot u=G D-H D^2,\qquad \ddot b=f'-K D.
$$

Die Schalterkraft verschwindet auf der Sollbahn. Ein Lagefehler der Zusatzachse macht sie im Allgemeinen ungleich null. Ein fest vorgegebenes Schaltertempo würde hier die Rückwirkung unterdrücken.

## Die exakte Fehlergleichung

Wir führen $p=\dot u-1$, $q=\dot b-f$ und $\ell=T-u$ ein. Das sind Geschwindigkeits- und Zeitfehler. Die kanonischen Impulse erhalten im Folgenden einen Grossbuchstaben. Solange $1+p>0$, kann man $u$ als unabhängige Variable wählen.

$$
\frac{d}{du}\begin{pmatrix}D\\p\\q\\\ell\end{pmatrix}=
\frac{1}{1+p}
\begin{pmatrix}q-fp\\GD-HD^2\\-KD-f'p\\-p\end{pmatrix}.
$$

Bis zum Rampenanfang vergehen $\Delta t=(1/4-\sigma)/(1+\alpha)$ Einheiten seit der Vorbereitung. Damit ist der Eingangsvektor $(\rho+\beta\Delta t,\alpha,\beta,\Delta t-1/4)$. Während des Anlaufs ist die Summe

$$
2(1+p)^2+2(f+q)^2+V=2(1+\alpha)^2+2\beta^2+2
$$

konstant. Bei L stammen die letzten zwei Einheiten aus dem vorherigen Abbremsen des Trägers. Sie werden dem Eingang kein zweites Mal zugeschlagen.

# Was nach der Rampe weiterläuft

Am Ende der Rampe ist $T_b=-1/4+\ell$. Bezeichne mit $D,p,q,\ell$ ab jetzt die Werte an diesem Ende. Die beiden freien Geraden für den Schalter und die beschleunigte Achse lauten

$$
u(T)=\phi+(1+p)T,\qquad B_{\mathrm{frei}}(T)=4+d+(1+q)T ,
$$

$$
\phi=-\ell-pT_b,\qquad d=D-\ell-qT_b.
$$

Die Vorzone übergibt die zweite Gerade an den Trägerzeiger. Der Hauptkontakt übergibt sie an die örtliche Zeigerachse. Solange beides vollständig geschieht, ist der Fehler bei festem mechanischem Termin $T$ gleich $d+qT$.

## Zwei verschiedene Vergleiche

Bei festem Schalterstand $u$ ergibt sich stattdessen für die Abweichung von $4+u$ und für das Tempo relativ zum Schalter

$$
e(u)=D+\frac{q-p}{1+p}(u+1/4),\qquad
\frac{dr}{du}-1=\frac{q-p}{1+p}.
$$

Mit $\alpha=\rho=\beta=0$ und reinem Zeitversatz $\sigma$ folgt exakt $\phi=d=\sigma$ und $p=q=0$. Damit ist $e(u)=0$, obwohl der Fehler am mechanischen Termin $\sigma$ beträgt. Das liefert bereits für beliebig kleine $\sigma\ne0$ ein Gegenbeispiel zur exakten absoluten Synchronisierung.

## Warum der nächste Einsatz empfindlicher ist

Nach fünf Zeiteinheiten gilt am nächsten Vorbereitungstermin

$$
\sigma_{\mathrm{neu}}=\phi+\tfrac{17}{4}p,\qquad
\alpha_{\mathrm{neu}}=p.
$$

Darin stecken die freie Weiterentwicklung und die Umrechnung auf den neuen Bezugstermin. Der Schalter wird zwischen den Anlauframpen durch die rechtzeitigen Tausche und die Kopie nicht beschleunigt. Die äussere Last greift während des vollständig geöffneten Anschlusses an.

Um die fehlerfreie Vorbereitung herum liegt die Ableitung des auslaufenden Schalterfehlers $p$ nach $\alpha$ im Intervall $[1{,}0831,1{,}1013]$. Die Ableitung nach $\rho$ liegt in $[12{,}0226,12{,}2268]$. Das sind Einschliessungen der linearen Antwort. Insbesondere kann ein Gangfehler schon bei exakt ruhenden frischen Hilfsachsen von Einsatz zu Einsatz anwachsen. Die endlichen Fehler werden separat nichtlinear geprüft.

# Ein garantierter Bereich für zwei Einsätze

Alle vier ersten Fehler und die beiden neuen Achsenfehler liegen unabhängig in $[-h,h]$ mit $h=1/16\,384$. Die Zahlen sind nach oben gerundete Betragsgrenzen. Sie stammen aus der nichtlinearen Intervallrechnung und gelten auch zwischen den Rasterpunkten.

| Grösse | Erster Einsatz | Zweiter Einsatz |
|:--|--:|--:|
| Schalterlage am Bezugstermin $\lvert\phi\rvert$ | 0,000513 | 0,006232 |
| Schaltertempo $\lvert p\rvert$ | 0,001054 | 0,002158 |
| Zeigerlage am Bezugstermin $\lvert d\rvert$ | 0,000676 | 0,006323 |
| Zeigertempo $\lvert q\rvert$ | 0,001003 | 0,001127 |
| Zeigerabweichung bei $T=1$ | 0,001679 | 0,007450 |
| Zeigerabweichung bei $u=1$ | 0,002750 | 0,004469 |
| Schalterfehler am spätesten Austritt | 0,001228 | 0,007696 |

Gegen den Schalter gemessen bleibt der relative Tempofehler $|dr/du-1|$ in beiden Einsätzen unter 0,00330. Das ist eine andere Grösse als der Fehler $|q|$ gegenüber der mechanischen Zeit. Die Anlaufkräfte bleiben unter 0,053 am Schalter und unter 40 an der Zusatzachse.

## Wie die Intervallrechnung funktioniert

Schreibe die rechte Seite der Fehlergleichung als $(M Y-e_2 H D^2)/(1+p)$ mit $Y=(D,p,q,\ell)$, Einheitsvektor $e_2$ und

$$
M=\begin{pmatrix}
0&-f&1&0\\G&0&0&0\\-K&-f'&0&0\\0&-1&0&0
\end{pmatrix}.
$$

Wir zerlegen $Y=X Y_0+Z$. Die Spalten von $X$ lösen $X'=MX$, $X(-1/2)=I$. Die letzte Spalte ist konstant. Der Rest erfüllt exakt

$$
Z'=MZ+\frac{-p MY-e_2 H D^2}{1+p},\qquad Z(-1/2)=0 .
$$

Auf 4’096 Zellen werden die linearen Spalten mit Vorzeichen eingeschlossen. Enthält eine Intervallbox $V$ den Ausdruck $X_i+[0,\Delta u]M V$ im Innern, kann die Lösung die Box nicht verlassen. Die Endwerte folgen mit dem festen Schritt $\Delta u$. Dieselbe Einschlussprüfung verwendet für $Z$ Beträge und den unteren Nenner $1-|p|$. Sämtliche Grundoperationen runden auf ein Gitter der Schrittweite $2^{-70}$ nach aussen.

Über beide Rampen bleiben $|p|<0{,}0022$, $|D|<0{,}00036$ und $|\ell|<0{,}0057$. Das bestätigt die verwendete Zeitparametrisierung. Die Rechnung schliesst den gesamten Bereich ein, ohne die kleinen Fehler durch ein rein lineares Modell zu ersetzen.

# Wann der Kontakt vollständig bleibt

Für beide Varianten verwenden wir die räumlichen Grenzen von R+ aus #591. Die Zeigerdrehung verläuft von $z=-17/64$ bis $-13/64$. Der Hauptkontakt reicht von $1/32$ bis $13/32$. Mit $g(x)=35x^4-84x^5+70x^6-20x^7$ auf $[0,1]$, links null und rechts eins, lautet die Freigabe $\lambda=g(16u)-g(16u-11)$.

## Vorzone mit eigener Energie

Bei R+ gilt $z=cT-1/8+\varepsilon$. Die Verschiebung der beiden Rampentermine gegenüber dem Soll beträgt höchstens 0,0057. Der zusätzliche Ortsfehler bleibt unter $(9/8)\,0{,}0057<1/64$. Damit genügen die Ortsreserven der Maske und des Drehbeginns aus #591. Wenn der Schalter auf null steht, gilt $|T|=|\phi/(1+p)|<0{,}0063$. Auch dann ist die erste Drehung bereits beendet.

## Vorzone mit Energie aus dem Anflug

Bei L werden wie bisher zwei Stufen von $1/16$ und $31/16$ aus Flug und Zeiger geladen. Ihre Summe multipliziert das Anlaufpotential als $(U_z+U_r)V/2$ bei voller Ortsmaske. Die Stufen enden vor $T=-0{,}70$ und $-0{,}85$. Bis dahin ist $V=2$ unabhängig von $b,u$. Der früheste Anlauf beginnt erst nach $-0{,}5057$. Nach dem Bremsen gilt

$$
z=wT-1/8+\eta,\quad w=\sqrt{c^2-1/8},\quad
0{,}9019<w\leq31/32,\quad \nu=\sqrt{v^2-31/32}.
$$

Wegen $c-w<0{,}067$ seit dem Stufeneintritt ist $\eta\geq\varepsilon-0{,}067(13/16+\varepsilon)/(31/32)>-0{,}071$. Ausserdem ist $\eta\leq1/64$. Damit liegt der Ort bei Rampenende noch unter $-17/64$ und bei $u=0$ schon über $-13/64$. Die Stufen sind während des Anlaufs gesättigt. In der Drehung ist $V$ bereits null.

## Die verbleibende Schaltreserve

In beiden Varianten beginnt der Hauptkontakt frühestens bei $T=1/12$ und endet spätestens bei $19/28$. Wegen der Monotonie genügt die Prüfung dieser beiden Zeitpunkte. Beim ersten liegt der Schalterfehler unter 0,00642, beim zweiten unter 0,00770. Damit gilt

$$
1/12-0{,}00642>1/16,\qquad 19/28+0{,}00770<11/16 .
$$

Die engere Grenze ist der Austritt. Dort stehen ohne Gerätefehler nur $1/112$ Zeiteinheit Reserve zur Verfügung.

# Der dritte Einsatz als Gegenprobe

Wir wählen dreimal denselben langsamen, verspäteten R+-Anflug mit $c=7/8$ und $\varepsilon=-1/16$. Die vier anfänglichen Gerätefehler sind alle positiv und gleich gross. Jede weitere Zusatzachse erhält denselben Lage- und Tempofehler. Der Schalter läuft mit seinem tatsächlichen Restfehler weiter.

<!--ZEITFENSTER-->

Die Grafik vergleicht den extrapolierten Schaltervorlauf $\phi+(19/28)p$ mit der verfügbaren Reserve. Die Balken zeigen die nach aussen gerundeten Grenzen der signierten Intervallrechnung. Sobald die Schwelle überschritten wird, endet die volle Freigabe vor der räumlichen Trennung.

| Gerätefehler | Erster Einsatz | Zweiter Einsatz | Dritter Einsatz |
|:--|--:|--:|--:|
| $1/16\,384$ | 0,00120 bis 0,00123 | 0,00748 bis 0,00768 | 0,01902 bis 0,01973 |
| $1/8\,192$ | 0,00240 bis 0,00247 | 0,01491 bis 0,01541 | nicht fortgesetzt |

Die freie Fortsetzung ist bis zum Beginn des Abschaltens exakt. Hinter diesem Zeitpunkt ist die Gerade nur eine Diagnose für die verfehlte Zeitbedingung. Die wirkliche Bewegung erfordert danach die gekoppelte Gleichung. Eine verfehlte Freigabe beweist für sich allein keine Schalterumkehr.

## Wie häufig trifft das im Prüfraster zu?

Für jede der beiden Fehlergrenzen variieren wir die vier Komponenten auf fünf gleichmässigen Werten. Die zweite Zusatzachse wiederholt in diesem Raster die beiden Fehler der ersten. Bei $1/16\,384$ bleiben alle 625 Kombinationen in beiden Einsätzen rechtzeitig. Bei $1/8\,192$ sind es im ersten Einsatz 625 und im zweiten noch 526. Die Rasteranteile sind keine Ausfallwahrscheinlichkeiten.

> Die Sicherheit für zwei Kontakte ist eine Aussage über alle Fehler der kleineren Box, auch bei unabhängig vorbereiteter zweiter Achse. Das Gegenbeispiel für den dritten Einsatz liegt innerhalb derselben Box.

# Was beim Abschalten wirklich geschieht

Für die direkte Gegenrechnung ändern wir nur den Schalterstand $\sigma$. Wir wählen den langsamen, verspäteten Träger, keine Last und einen anfangs richtigen örtlichen Zeiger. Die Vorzone liefert $4+T+\sigma$. Der bisherige Arbeitszeiger steht bei $9+T$. Bis zur Abschaltung ist die Bewegung bekannt. Ab $u=11/16$ integrieren wir Schalter, Flug und beide inneren Blöcke mit 16 kanonischen Variablen.

## Rückwirkung auf den Schalter

Seien $U,V$ die beiden inneren Dreierlagen, $P_U,P_V$ ihre Impulse und $M=\mathrm{diag}(1/16,1/16,4)$. Die Wandachsen liegen im flachen Bereich und die Federachsen ruhen. Mit der räumlichen Winkeldichte $\kappa$ der nächsten Seite und

$$
J=U\cdot P_V-V\cdot P_U,\qquad
D_K=1+\lambda(1-\lambda)\kappa^2(U^\mathsf{T}MU+V^\mathsf{T}MV)
$$

ergibt die vollständige Legendre-Transformation auf dieser Bahn

$$
H_K=\frac{P_u^2}{8}+\frac{(P_z-\lambda\kappa J)^2}{2D_K}
+\frac{P_U^\mathsf{T}M^{-1}P_U+P_V^\mathsf{T}M^{-1}P_V}{2}.
$$

Die Schaltergleichung lautet $\dot P_u=-\partial_u H_K$. Die Messung endet beim ersten Erreichen der Kopierstellung $3/4$ oder beim ersten Stillstand mit negativer Beschleunigung.

| Vorlauf $\sigma$ | Ereignis | Stellung $u$ | Tempo $\dot u$ |
|:--|:--|--:|--:|
| $1/112$ | Kopierbeginn | 0,750000 | 1,000000000 |
| $1/56$ | Kopierbeginn | 0,750000 | 0,999995266 |
| $1/32$ | Kopierbeginn | 0,750000 | 0,998252572 |
| $1/16$ | Kopierbeginn | 0,750000 | 0,685523944 |
| $5/64$ | Umkehr | 0,729627 | 0 |
| $1/8$ | Umkehr | 0,730033 | 0 |

Bei $5/64$ beträgt die Schalterkraft am Umkehrpunkt etwa $-386{,}53$. Für $\sigma>1/56$ endet die Vorzone erst nach der Schalterstellung null, immer noch vor $T=0$ und vor dem Hauptkontakt. Diese grossen Fehler verletzen also bereits eine frühere Sollbedingung. Die Tabelle zeigt die zusätzlich entstehende Rückwirkung. Zwei Schrittweiten bestätigen die Ereignisse und Enddaten auf besser als $10^{-8}$.

# Kürzere Wege bei gleichem Zeigertausch

Die alte Vorzone drehte zwei Lagen nahe 4 um den Nullpunkt. Dabei musste eine Achse von etwa $+4$ nach $-4$ gelangen. Wir ändern den Drehpunkt des mechanischen Kontakts auf $(4,4)$. Die Lage der Zusatzachse am Ende ändert sich dadurch physisch um 8. Ihr Impuls bleibt gleich. Die alte Information kann weiter ausgelesen werden.

## Eine zeitunabhängige Kopplung

Für eine Ortsrampe von $z_0$ bis $z_0+l$ sei $j=g((z-z_0)/l)$. Wir verwenden

$$
a=\frac{1-j^2}{1+j^2},\qquad h=\frac{2j}{1+j^2},\qquad
\kappa=\frac{2j'(z)}{1+j^2},\qquad \Omega=\kappa\dot z .
$$

Die Vorzone hat $z_0=-17/64$ und $l=1/16$. Bezeichne die freie Zeigerbahn vor dem Tausch mit $R=4+d_0+\nu T$. In R+ gilt $(d_0,\nu)=(\delta,v)$, in L sind dies die Werte nach dem Abbremsen. Für das feste Zentrum $m=0$ oder 4 folgt

$$
r=m+a(R-m)+h(B_{\mathrm{frei}}-m),\qquad
b=m-h(R-m)+a(B_{\mathrm{frei}}-m).
$$

Die beiden kinetischen Terme der Achsen lauten jetzt

$$
2[\dot r-\Omega(b-m)]^2+2[\dot b+\Omega(r-m)]^2 .
$$

Die Inverse führt auf zwei freie Achsen zurück. Das Anlaufpotential ist vor der Drehung bereits null. Die räumlichen und zeitlichen Ableitungen der Kopplung werden vollständig berücksichtigt. Ihr Einbau erfordert weder Eingangsmessung noch geregelte Krafteinspeisung. Der mechanische Aufwand für die Realisierung bleibt offen.

## Ausgang und Hauptkontakt

Beim Austritt gilt $r=B_{\mathrm{frei}}$ und $b=2m-R$. Die neue Vorzone liefert also $b=8-R$ und $P_b=-4\nu$. Der Hauptkontakt bleibt bei $z_0=1/32$, $l=3/8$ und Zentrum null. Für die freien Blöcke $Q,B$ liefert er $U=aQ+hB$, $V=-hQ+aB$ und am Ende $(U,V)=(B,-Q)$.

Beide Konstruktionen nutzen dieselbe Endenergie. Der geringere Kraftbedarf stammt aus dem kürzeren Weg der Zusatzachse. Die Verschiebung erfordert eine angepasste Auslese. Ein Leser mit der alten Formel würde die Zeigerphase um acht Einheiten verfehlen.

# Welche Kraftgrenze genügt?

Die Kopplung hängt von der Geschwindigkeit ab. Deshalb prüfen wir sowohl die kanonische Kraft $|\dot P_i|$ als auch $m_i|\ddot q_i|$ in den festen Messachsen. Ein gemeinsames Limit gilt für jede Komponente einzeln. Es ist weder eine Norm des gesamten Kraftvektors noch eine Angabe in Newton.

## Gerechnete Spitzen und garantierte Grenzen

| Versuch oder Bereich | Alte Drehung | Zentrum 4 |
|:--|--:|--:|
| Nennflug, grösstes $m_i\lvert\ddot q_i\rvert$ der Vorzone | 85’642,29 | 2’427,77 |
| Rückwärtslauf, grösstes $m_i\lvert\ddot q_i\rvert$ der Vorzone | 112’335,69 | 5’020,81 |
| Rückwärtslauf, Spitze von $\lvert\dot P_z\rvert$ | 151’029,28 | 522,59 |
| Sichere Obergrenze der Vorzone | 209’038 | 41’808 |
| Sichere Obergrenze des Hauptkontakts | 42’523 | 42’523 |

Beim Nennflug gilt $c=v=1$, $\varepsilon=\delta=0$. Das zweite Beispiel verwendet $c=9/8$, $\varepsilon=1/16$, $\delta=1/32$ und $v=-5/4$. Beide Beispiele haben eine fehlerfreie Gerätevorbereitung. Die letzten beiden Zeilen erfassen auch die zugesicherten Gerätefehler. Die Spitzenwerte einzelner Beispiele sind enger als die Hüllen für alle Eingaben.

## Wie die Schranken entstehen

Für die Drehung eines freien Paars seien $U,V$ die Lagen relativ zum Zentrum, $A_v=a\dot Q+h\dot B$, $B_v=-h\dot Q+a\dot B$ und $F_Q,F_B$ die freien Kräfte. Bei Flugtempo $w$ und Paarmasse $\mu$ gilt

$$
\dot P_U=aF_Q+hF_B+\mu w\kappa B_v,\qquad
\mu\ddot U=\dot P_U+\mu w\kappa B_v+\mu w^2(\kappa' V-\kappa^2 U).
$$

Für die Flugachse gilt $\ddot z=0$ und $\dot P_z=w\kappa'J+\kappa\dot J$. In der zentrierten Vorzone genügen für die freien Relativlagen die Grenzen 1 und für die Geschwindigkeiten $5/4$. Im Hauptkontakt verwenden wir für freie Lagen 11, Zeigertempi 2, übrige Tempi 12 sowie freie Wand- und Federkräfte 64. Daher sind $|J|\leq209$ und $|\dot J|\leq2816$.

Die Hüllen bestehen aus rationalen Funktionen. Bei positiven Nennerkoeffizienten in der Bernsteinbasis ist der Quotient eine konvexe Mischung der Koeffizientenquotienten. Rationale Intervallhalbierung und direkte Funktionswerte schliessen die Maxima ein. Für ein Limit von 50’000 genügt die neue Geometrie. Die alte scheitert schon im Nennflug. Es wird keine Kraft nachträglich abgeschnitten.

Ausserhalb der Drehungen gilt auf den Ladestufen von L wegen $\max g'=35/16$ die Kraftgrenze $35/16$ am Flug und $124\cdot35/16=271{,}25$ am Zeiger. Seine Lage ist nach der Ladung mindestens $3+1/64$ und bis Drehbeginn höchstens die ungebremste Lage $4+1/64$. Damit gilt auch hier die verwendete Relativgrenze 1. Die Ortsmasken wechseln nur dort, wo sich die jeweiligen Potentiale samt ersten Ableitungen decken.

# Vier endliche Kraftpulse

Unendlich kurze Stösse aus dem früheren W4-Versuch erfüllen keine endliche Spitzenkraftgrenze. Wir ersetzen sie für diesen Versuch durch vier glatte Pulse zwischen zwei Übergaben. Ihre Flächen und Abstände bleiben erhalten. Alle Zentren werden um $3/20$ vorgezogen, damit die Last trotz Schalterfehler vollständig im offenen Zeitfenster liegt.

## Kraft und Anschlussarbeit

Ab dem mechanischen Bezug $T=1$ nach der ersten Übergabe setzen wir $t'=T-1$. Für $|x|<1$ sei $H(x)=(1+\tanh(2x/(1-x^2)))/2$, links konstant null und rechts konstant eins. Mit Halbbreite $a=1/20$ gilt

$$
F(t')=\sum_i\frac{I_i}{a}H'\left(\frac{t'-t_i}{a}\right).
$$

| Impulsfolge | 1 | 2 | 3 | 4 |
|:--|--:|--:|--:|--:|
| Zentrum $t_i$ | 2,35 | 2,45 | 2,60 | 2,85 |
| Fläche $I_i$ | 0,18 | −0,20 | 0,07 | −0,05 |

Aus $\cosh^2 w\geq1+w^2$ folgt $0\leq H'(x)\leq1/(1+x^2)$. Damit ist die Kraftspitze genau 4, die Summe der absoluten Flächen $1/2$ und die vorzeichenbehaftete Summe null. Die Kraft wirkt nur von 2,30 bis 2,90 im freigegebenen Bereich von 1 bis 3. Währenddessen liegt der Schalterfehler unter 0,01.

Mit Wandlage $Y$, Federlage $D_W$ und Arbeitszeiger $R_W$ gilt am Anschluss $x_W=Y-g(R_W-7)D_W/4$. Wir integrieren $\mathcal W=\int F\dot x_W\,dt'$ zusammen mit den Bewegungsgleichungen.

## Warum die übrigen Kräfte begrenzt bleiben

Die Wandverschiebung ist die Faltung der entsprechenden Impulsbahn mit einer nichtnegativen Glocke der Fläche eins. Sie bleibt zwischen 0 und 0,44. Für $-9/40\leq C\leq0$ liegt die Wand damit durchgehend flach. Der Federantrieb hat absolutes Impulsbudget höchstens $1/8$. Bei Masse $1/16$ und Kreisfrequenz 8 gibt das $|D_W|\leq1/4$ und $|\dot D_W|\leq2$. Der Zeigerimpuls ändert sich höchstens um $35/512$. Damit sind auch die Hüllen für den nächsten Hauptkontakt erfüllt.

Die Portarbeit ist im Neunpunktraster für anfängliche Lage- und Tempofehler aus $\{-0{,}01,0,0{,}01\}$ stets negativ. Im Nennfall beträgt sie rund $-0{,}001214645$. Die genaue Entnahme der idealen Stösse überträgt sich nicht auf die geglättete Belastung.

# Die Energiebilanz mit fehlerhafter Uhr

Am Eingang des Trägers zählen der Flug, der ursprüngliche Zeiger, die Restbewegung der Zusatzachse und der vorbereitete Vorrat $R_i$. Für R+ ist $R_i=2$, für L ist $R_i=0$. Beim Auslauf trägt die Zusatzachse die alte Zeigerbewegung und der innere Block die Lastspur mit Energie $E_{\mathrm{Spur},i}$.

$$
E_{\mathrm{ein},i}=c_i^2/2+2v_i^2+2\beta_i^2+R_i,\qquad
E_{\mathrm{aus},i}=w_i^2/2+2\nu_i^2+E_{\mathrm{Spur},i}.
$$

Die Anfangslage der Zusatzachse beeinflusst den Verlauf. Sie kostet auf der anfänglich flachen Potentialstufe keine zusätzliche Modellenergie. Ihre Geschwindigkeitsabweichung kostet $2\beta_i^2$. Während der Drehung ist die gekoppelte Kinetik massgeblich. Beim Schreiben gilt $Y=Cg(4u-3)$, also verschwindet der relative Geschwindigkeitsanteil $\dot Y-4Cg'(4u-3)\dot u$ auch bei geändertem Schaltertempo. Die zugehörige Trägheitskraft bleibt mit $\mu=1/16$ unter 2.

## Bilanz am gemeinsamen Endtermin

Schalter und W-Zeiger tragen vor dem ersten unbelasteten Kontakt zusammen $E_{\mathrm{lok},0}=2(1+\alpha)^2+2$. Nach der letzten vollständigen Kopie ist $E_{\mathrm{lok},N}=2(1+p_N)^2+2(1+q_N)^2$. Alle übrigen ruhenden oder unveränderten Geräteanteile werden auf beiden Seiten gleich gezählt. Im Grundwert $392/25$ aus #591 sind für Schalter und Arbeitsblock bereits vier Einheiten vorgesehen. Daher addiert man auf beiden Seiten noch $392/25-4$.

$$
E_{\mathrm{lok},0}+\sum_i E_{\mathrm{ein},i}+\sum_i\mathcal W_i
=E_{\mathrm{lok},N}+\sum_i E_{\mathrm{aus},i}.
$$

Im Beispiel mit zwei langsamen R+-Trägern und allen Fehlern gleich $+1/16\,384$ ergibt sich folgende Teilbilanz ohne den konstanten Gerätesockel.

| Eingang und Arbeit | Einheiten | Ausgang | Einheiten |
|:--|--:|:--|--:|
| Schalter und W anfangs | 4,00024415 | Schalter am Ende | 2,00844646 |
| Beide Träger | 11,01562501 | W am Ende | 1,99572192 |
| Arbeit der vier Pulse | −0,00116802 | Beide Träger | 11,01053276 |
| Summe | 15,01470115 | Summe | 15,01470115 |

Die Summe ist vor der Rundung gebildet. Die Träger verlieren zusammen rund 0,00509225 Einheiten. Nur rund 0,00116802 davon gelangen über die Pulse nach aussen. Die Differenz bleibt im Gerät. Leser, Einsammeln und erneute Vorbereitung sind ausserhalb der betrachteten Systemgrenze.

# Wo die zusätzlichen Fehler gespeichert bleiben

Die auslaufenden fünf Paare aus #591 enthalten die sechs Komponenten der mechanischen Störspur, den Flug und die frühere Zeigerbewegung. Bei einem fehlerhaften Gerät gibt es vier weitere unabhängige Eingangswerte. Diese bleiben auf dem laufenden Schalter und dem örtlichen Zeiger erhalten. Sie sind für eine vollständige Rekonstruktion mit auszulesen.

## Was sich aus dem Träger ablesen lässt

Beim Durchgang durch $z=5/8$ sei $T_*$ die seit dem Bezugstermin verstrichene mechanische Zeit. Aus Flugtempo $w$, Zusatzlage $b_*$ und Impuls $P_b$ folgen im neuen Zentrum

$$
\eta=3/4-wT_*,\qquad \nu=-P_b/4,\qquad d_0=4-b_*-\nu T_* .
$$

Bei R+ ergibt das direkt $\varepsilon,v,\delta$ und $c=w$. In L verwendet man anschliessend die beiden inversen Ladestufen aus #591. Mit dem freien Blockfluss $\Phi$ und dem gemessenen Dreierpaar $(V_*,P_*)$ ist die Störspur $\Phi_{-T_*}(-V_*,-P_*)$. Sie bestimmt den mechanischen Lastzustand. Mehrere Kraftverläufe können dieselbe Spur erzeugen.

**Ein ungeprüfter Zeitstempel des Schalters genügt nicht.** Die Verwechslung von $u_*$ mit $T_*$ verfälscht etwa den Flugversatz um $-w(\phi+pT_*)$. Die Rechnung nutzt einen bekannten Beobachtungstermin oder eine unabhängig kalibrierte Zeitmessung zur Auswertung. Diese Information steuert die Bewegung nicht. Ohne sie fehlt der absolute Zeitbezug am Leser.

## Warum hier sieben Paare auftreten

Bei festem Beobachtungstermin und vollständigem Kontakt lassen sich $\phi,p$ aus dem Schalter und $d,q$ aus dem lokalen Zeiger bestimmen. Freie Rückrechnung bis $u=-1/4$, Umkehr der gekoppelten Rampe und freier Rücklauf bis $T=-3/4$ liefern die vier Gerätefehler. Die Rückrechnung ist numerisch mitgeprüft.

Für eine offene sechsdimensionale Störspur, vier unabhängige Anflugwerte und vier Gerätefehler hat die Eingangsform Rang 14. Die neuen Beiträge sind $4\,d\sigma\wedge d\alpha+4\,d\rho\wedge d\beta$. Ein regulärer Hamilton-Fluss erhält den Rang. Bei sonst festen Enddaten braucht diese Familie mindestens sieben veränderliche Lage-Impuls-Paare. Für einen einzelnen Kontakt erreichen die zwei lokalen Paare und fünf Trägerpaare das Minimum.

Bei exakt festgelegtem Schalter- und Zeigerende würden zwei weitere freie Paare an anderer Stelle benötigt. Diese Untergrenze setzt die offene Eingangsfamilie voraus. Ein einzelner festgelegter Lastversuch besitzt für sich allein keinen offenen sechsdimensionalen Lastbereich.

## Rückweg über beide Übergaben

Zuerst liefert das Gerät die Eingangsfehler des zweiten Einsatzes. Damit ist der Schalterlauf nach der ersten Rampe bekannt. Die Spur des zweiten Trägers gibt den vorherigen W-Zustand zurück. Mit bekannten Lastpulsen kann man bis zur ersten Kopie zurückrechnen und aus diesem Zeiger und dem Schalter auch die erste Vorbereitung gewinnen. Ohne Kenntnis der Last ist dieser Rückschluss im Allgemeinen mehrdeutig. Die Zeitmessung und der Lastverlauf sind bei dieser Auswertung zusätzliche Angaben.

# Nachrechnung und nächste Grenze

Das Paket enthält die [unveränderte Studie #591](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7a55a4b6e43ef1c9025499485e3887657efc63a0/research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0). Im entpackten Ordner genügt Python 3.12 mit der Standardbibliothek. Der Standardlauf prüft die SHA-256-Verzeichnisse, führt die Vorarbeiten aus und vergleicht neun neu erzeugte Dateien byteweise.

~~~sh
python3 -IBS verify.py
~~~

| Prüfung | Ergebnis und Reichweite |
|:--|:--|
| Nichtlineare Schranken | 4’096 Zellen mit ganzzahliger Rundung nach aussen. Zwei vollständige Übergaben und zwei signierte Gegenbeispiele. |
| Kraftgrenzen | Rationale Extremwertprüfung für die beiden Drehzentren und die Hauptzone. Direkte zweite Ableitung der Lagen als Gegenprobe. |
| Erste Variationen | 68 Anlaufzustände und 68 Drehzustände. 544 Bewegungsgleichungen, 544 Impulse und 136 Energien exakt geprüft. Acht gezielte Fehler erkannt. |
| Fehler und Abschaltung | 1’250 Kombinationen mit je zwei Anläufen. Neun Schalterphasen im W0-Versuch mit 16’384 und 32’768 Schritten pro Einheit. |
| Portlast | Neun Lastversuche mit zwei Schrittweiten. Energiebilanz, Kraftflächen, Rückintegration und Gittervergleich unter $10^{-12}$ Abweichung. |
| Durchlauf | Acht Folgen mit jeweils zwei Übergaben, je vier Folgen in R+ und L mit Zentrum 4. Gesamtbilanz, Rücklesen und Vergleich der beiden Gitter unter $10^{-8}$ Abweichung. |

Die Durchläufe verbinden den Anlauf mit 1’024 Schritten, die erste Drehung mit 2’048 oder 4’096 Schritten und den Hauptkontakt mit mindestens 8’192 oder 16’384 Schritten pro Einheit. Die Abbremsung in L verwendet die Energieintegrale von #591. Freie Abschnitte und die Kopie werden analytisch fortgesetzt. Die voneinander getrennten Fehlerangaben für Raster und Intervallbeweis sind im Paket dokumentiert.

## Was für einen längeren Betrieb fehlt

Eine blosse Wiederholung der präzisen Vorbereitung genügt nicht. Der nächste entscheidende Versuch ist eine Rückstellung des Schaltertempos und der Schalterphase, bei der ein auslaufender Speicher die beiden früheren Schalterwerte und die Energiedifferenz übernimmt. Ein neuer Zeitbezug, dessen Genauigkeit und dessen Vorbereitung müssten dabei explizit bilanziert werden.

Es liegt eine interne Modellprüfung vor. Eine Herleitung der Kopplungen aus der X6-Ordnung, ein Laborversuch und eine unabhängige Replikation stehen aus. **P3 bleibt auf HOLD.**

