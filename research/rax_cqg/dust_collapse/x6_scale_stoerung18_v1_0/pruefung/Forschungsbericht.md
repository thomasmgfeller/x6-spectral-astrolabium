# Ein Kraftstoss an Speicheradresse 18

**X6-SCALE · Forschungsbericht · 19. Dezember 2026 · Interne Prüfung**

Kann der Reaktionsspeicher zwei neue Ereignisse aufnehmen, wenn jemand zwischen den beiden Einträgen gegen die Adresse 18 stösst? Dabei darf keine frühere Uhr ausweichen. Jede alte Gleichung muss auch während der Störung erfüllt bleiben.

## Ergebnis

**Ja, wenn das Gerät den gefährdeten Anschluss bereits vor dem Stoss entkoppelt.** Eine zweite Koordinate trägt während einer vorbereiteten Haltestufe die Feldreaktion. Die exponierte Adresse kann sich bewegen. Anschliessend kehrt sie exakt zur Sollbewegung zurück. Ein zusätzlicher Puffer behält die Abweichung und ihre Energie.

**Der bisherige Speicher allein scheitert.** Nach einer Verschiebung um $1/1000$ bleibt in einer bestimmten Kombination seiner Zeitgleichungen ein Fehler von $1/32\,000$ oder $1/16\,000$. Das hängt von der ersten Last ab. Ein später einsetzender Regler kann die bereits verletzte Gleichung nicht rückwirkend erfüllen.

| Versuchsfrage | Antwort der Rechnung |
|:--|:--|
| Kraft nur an Adresse 18 während des Halts | Exakter Ausgleich bei unveränderten früheren Feldern |
| Neuer Stoss während der Übergabe | Ein idealer Einzelstoss verletzt die Zeitgleichungen |
| Unbekannte Stärke und unbekanntes Vorzeichen | Im Haltefenster genügt die Impulsgrenze aus Abschnitt 05 |
| Grundenergie der Zusatzmechanik | $292/25$ statt bisher $73/25$, dimensionslos |
| Störenergie beim Testimpuls $1/128$ | $1/2048$ verbleibt im Puffer |

## Worin der Fortschritt liegt

Das neue Gerät braucht während der Korrektur keine externe Regelarbeit. Die Störquelle selbst kann Energie zuführen. Der Entwurf benötigt einen geschützten zweiten Datenträger, einen Puffer und eine zusätzliche Haltestufe. Die Kraft trifft eine zeitweilig von der direkten Feldreaktion getrennte Adresse. Ein direkter Stoss auf den Kern verletzt den Schutz.

Die Konstruktion erweitert den [Reaktionsspeicher aus #582](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/582). Die beiden Geburtslasten und die Wahl der neuen Vorgänger bleiben Eingaben. Der Nachweis ist bedingt und gilt für eine eigens definierte Mechanik. **P3 bleibt auf HOLD.**

# 01 · Weshalb Nachregeln zu spät kommt

In diesem Bericht bezeichnet 18 die Datenadresse zum Ereignis 18. Die mechanische Zeit $\tau$ und die Feldzeiten $t_i$ sind verschiedene Grössen. Punkte bezeichnen Ableitungen nach $\tau$. Die alten Feldzeiten sollen während des ganzen Prozesses fest bleiben.

## Die Testvariation

Das neue Ziel $z_1$ hat die Gewichtsgleichung $F_1=0$ mit
$$
F_1=19+\sum_{i\prec z_1} b_{i,z_1}(t_{z_1}-t_i)^2,
\qquad f_1=-\tfrac12\nabla_t F_1 .
$$
Für null bis drei Zwischenorte gilt $b=1,-9,16,-8$, sonst null. Insbesondere ist $f_{1,18}=t_{z_1}-t_{18}$. Wähle als virtuelle Änderung $D$ die Komponenten $Dt_{18}=1$, $Dt_{15}=-f_{1,18}/f_{1,15}$ und sonst null. Der Nenner ist im Vorgänger nachweislich positiv. Es folgt $DF_1=0$ und $Df_{1,18}=-1$.

Im alten Gerät ist $x=u_{18}$. Am Ende des ersten Eintrags steht seine Federaufhängung bei $X_{18}=\eta_1 f_{1,18}$. Die Leseschaltung arbeitet im Innern ihres konstanten Bereichs. Daher gilt $DX_{18}=-\eta_1$. Bei $x\mapsto x+\varepsilon$ ändern sich die beiden Federenergien zusammen um $2\varepsilon^2$. Für die Kombination der Zeitzeilen folgt exakt
$$
\Delta(DU)=-2\varepsilon DX_{18}=2\eta_1\varepsilon .
$$
Jede Korrektur des neuen Gewichts multipliziert hier $DF_1=0$. Damit kann sie gerade diesen Fehler nicht beheben.

## Grenze für einen zusätzlichen Regler

Hat der Regler im Störmoment denselben inneren Zustand und ändert sich seine Zeitreaktion bei einer Änderung von $x$ nicht unmittelbar, bleibt der Fehler bestehen. Auch ein Geschwindigkeitsfehler $v$ liefert bei endlicher Beschleunigung und ohne unmittelbare Gegenreaktion den Anfangsterm $2\eta_1v\,\Delta\tau$, sofern die übrigen Geschwindigkeiten zunächst gleich bleiben.

Für ein zusätzliches glattes Potential $C$ wäre $C_{xD}=-2\eta_1$ notwendig. Ist das Zusatzglied am Sollpunkt in beiden Richtungen entspannt, verlangt seine positiv semidefinite Hesse-Matrix
$$
C_{xx}C_{DD}\ \ge\ 4\eta_1^2 .
$$
Soll ausserdem die quadratische Störarbeit unverändert bleiben, ist $C_{xx}=0$. Beides ist unmöglich. Der folgende Aufbau ändert die Steifigkeit und ist vorgespannt.

# 02 · Das geänderte Gerät

Die mechanische Schalterstellung $s$ bewegt sich mit Anfangsgeschwindigkeit eins. Eine neue Haltestufe lässt den Schalter weiterlaufen, während der erste Eintrag ruht. Die Pufferbewegung des Vorgängers und die zweite Geburt beginnen jeweils eine Einheit später.

| Stellung | Vorgang | Verfügbare Wahl |
|:--|:--|:--|
| $0$ bis $1$ | Erste Geburt und Einlesen | $\eta_1$ |
| $1$ bis $2$ | Halten und Störung aufnehmen | Erste Wahl intern gespeichert |
| $2$ bis $3$ | Abweichung an den neuen Puffer übergeben | Erste Wahl intern gespeichert |
| $3$ bis $4$ | Zweite Geburt | $\eta_2$ kommt erst jetzt hinzu |

## Alte und neue Variablen

In der alten Mechanik ersetzt der geschützte Kern $c$ die Datenkomponente an 18. Die anderen Registereinträge heissen $u_\perp$. Die äusserlich zugängliche Komponente bleibt $x$. Hinzu kommt die Pufferadresse $b$. Gegenüber dem bisherigen Gerät gibt es also zwei zusätzliche skalare Freiheitsgrade.

Benutze das Polynom $g(v)=35v^4-84v^5+70v^6-20v^7$. Es ist vor null konstant null, nach eins konstant eins. Setze $G=g(s)$ und $H=g(s-2)$. Die Koordinaten $y,d$ lassen sich aus $x,b,c,s$ rekonstruieren. Die Kopplung lautet
$$
x=Hc+(1-H)^2 y-Hd,\qquad b=Hy+(1-H)d .
$$
Die Determinante in $y,d$ ist $(1-H)^3+H^2\ge1/8$. Das folgt für $H\le1/2$ aus dem ersten und sonst aus dem zweiten Summanden. Es liegt keine singuläre Zwangsbedingung vor. Während der Haltestufe ist $x=y$, $b=d$. Ab $s=3$ ist $x=c-d$, $b=y$.

## Mechanische Annahme

Mit $G'=dG/ds$ verwende
$$
\nu=\dot y-(1-G)\dot c-G'c\dot s,\qquad
\Phi(y)=2\max(|y|-1,0)^4 .
$$
Die Wand lässt den Bereich $|y|\le1$ kraftfrei. Der Term $\nu$ definiert eine Geschwindigkeitskopplung. Die zugehörige Differentialform hat die äussere Ableitung $2G'\,ds\wedge dc$. Während der ersten Rampe lässt sie sich im Allgemeinen nicht als Geschwindigkeit einer einzelnen frei verschobenen Masse interpretieren.

# 03 · Die vollständige Zusatzwirkung

Schreibe $m=1/64$. Für die Mechanik aus Register.md, Abschnitte 2 bis 6, schreiben wir
$$
T(c)=\tfrac12\dot s^2+\tfrac m2(\dot c^2+\|\dot u_\perp\|^2),\qquad
W=\tfrac12\sum_i w_iF_i,\qquad B=\tfrac12\sum_i h_i\widehat\eta_i F_i .
$$
Dabei steht $B$ hier für einen Skalar. Die Werte $\widehat\eta_i$ stammen aus der Rücklesung oder beim Kontakt aus dem aktuellen Eingang. $M(c)$ bezeichnet die Summe der beiden bisherigen Federenergien und den Schaltervorrat. Der Vektor $u$ enthält jetzt $c$. Mit der vollständigen Aufhängung $X_F$ des Vorgängers gilt
$$
M(c)=\|X_F-u\|^2+\|u\|^2+V(s).
$$
Die Profile von $M,B$ werden bis $s=1$ unverändert benutzt, bis $s=2$ beim ersten Endwert gehalten und danach mit Argument $s-1$ fortgeführt. Die mechanische Geschwindigkeit $\dot s$ wird in $T$ auch während des Halts voll gezählt. Die alte Rücklesung benötigt nur die beiden Zielkomponenten und den alten Puffer. Sie liest weder $x$ noch $b$.

## Festes Gesetz für alle zugelassenen Eingaben

Der alte S1-Sektor bleibt bestehen. Für seine Ergänzung setzen wir $L'=T'-U'$ mit
$$
T'=4T(c)+\tfrac{4m}{2}(\nu^2+\dot d^2),\qquad
U'=W+4M(c)+3B+2d^2+\Phi(y).
$$
Das Gesetz ist zeitunabhängig. Der Faktor vier ist eine hinreichende Konstruktionswahl. Eine minimale Kostenforderung ist damit nicht gelöst. Die Zusatzkraft während des Tests hat virtuelle Arbeit $p(\tau)\,\delta x$. Für den Regelvorgang selbst gibt es keine äussere Steuerkraft.

## Alle Zeitzeilen, auch während der Bewegung

Die neuen Gewichte bleiben unabhängige Variablen, daher gilt weiterhin $\partial_{w_i}U'=F_i/2$. Erst nach der Variation setzen wir $F_i=0$ ein. Auf der Kernbahn folgt aus der Orthogonalität der Registerrichtungen in #582 für jede virtuelle Zeitvariation $\delta_t$ die Identität $\delta_t M(c)=-\delta_t B$. Die neuen Geschwindigkeiten und die Wand enthalten keine Feldzeit. Folglich gilt
$$
\delta_t U'=\delta_t W-4\delta_t B+3\delta_t B
=\tfrac12\sum_i(w_i-h_i\widehat\eta_i)\,\delta_t F_i=0 .
$$
Das gilt einzeln für Rand 2, alte Uhren und beide neuen Ziele, wenn sie aktiv sind. Die alten Gewichte und Quellenimpulse fehlen im Zusatz. Der Term $3B$ ist notwendig, obwohl sein Wert auf der Bahn null ist.

# 04 · Die Bewegung im Störfenster

Die Anfangsdaten lauten $s=0,\dot s=1$ und null für alle Registerlagen und ihre Geschwindigkeiten. Die Eingänge werden wie bisher erst bei Kontakt gewählt. Setze $c_1=\eta_1 f_{1,18}/2$. Die rationalen Schranken der 52 Ausgangsboxen ergeben $0<c_1<1/400$ für beide Laststärken.

## Vor der Störung

Im ersten Abschnitt erfüllt $c=Gc_1$ die bisherige Bewegung. Setze $y=c$, $d=0$. Dann ist $\nu=G\dot c-G'c\dot s=0$ und $\Phi=0$. Alle ersten Variationen des zusätzlichen quadratischen Geschwindigkeitsterms verschwinden auf diesem Abschnitt, ebenso die Zeitableitung seiner Impulsbeiträge. Die übrigen mechanischen Gleichungen sind die vierfachen früheren Gleichungen, weil die Geräteableitungen von $B$ einen Faktor $F_i$ tragen. Somit folgt $\ddot s=0$ und $s=\tau$.

## Kraft an nur einer Adresse

Während $1\le s\le2$ bleibt der Kern im ersten Gleichgewicht. Nun sind $\nu=\dot y$ und $\delta x=\delta y$. Die Testkraft braucht keine Gegenkraft an $c$. Aus der Variation folgt
$$
\tfrac1{16}\ddot y+\Phi'(y)=p(\tau),\qquad
\tfrac1{16}\ddot d+4d=0 .
$$
Somit bleibt $d=0$. Die Kraft tritt weder in der Schaltergleichung noch in der Kerngleichung auf. Wir erlauben einen stückweise stetigen Puls im Fenster oder einen einzelnen idealen Impuls als Grenzfall. Der nachfolgende Betrieb benötigt keine weitere äussere Kraft.

## Übergabe und zweite Geburt

Ab $s=2$ bleiben $y,d$ in diesen Koordinaten mechanisch getrennt. Der Kern durchläuft die frühere Pufferstufe mit $c=(1-H)c_1$. Damit ergibt sich direkt
$$
x-c=(1-H)^2(y-c_1),\qquad b=Hy .
$$
Wegen $H(3)=1$ und $H'(3)=0$ stimmen bei $s=3$ sowohl Lage als auch Geschwindigkeit der exponierten Adresse exakt mit dem Kern überein. Für alle späteren Zeiten gilt $x=c$, $b=y$. Dies gilt auch bei Wandkontakt und während der zweiten Geburt.

Die Abweichung wird mechanisch umgeleitet. Ein Teil der Leistung des Geräts besteht darin, die exponierte Adresse rechtzeitig von der Feldkopplung zu trennen. Selbst ohne Störung enthält der neue Puffer am Ende $c_1$. Er trägt also eine zusätzliche Kopie der ersten Information.

# 05 · Was die Abschirmung kostet

Die Energie des Vorgängers lag bei $73/25$. Mit festgehaltenen alten Feldern, den beiden Gewichtsgleichungen und $d=0$ gilt hier
$$
\mathcal E'=4\cdot\tfrac{73}{25}+E_y,\qquad
E_y=\dot y^2/32+\Phi(y)\quad(s\ge1).
$$
Vor $s=1$ ist der entsprechende Energieterm $\nu^2/32+\Phi(y)=0$. Die Grundenergie beträgt $292/25=11{,}68$. Der Mehrbedarf ist $219/25=8{,}76$. Die Werte sind dimensionslos. Der Erzeugung der kausalen Ordnung wird keine mechanische Energie zugeschrieben.

## Eine gleichmässige Betriebsgrenze

Für $J=\int |p(\tau)|\,d\tau$ folgt aus $\dot E_y=p\dot y$ und $|\dot y|\le\sqrt{32E_y}$ die Schranke $\sqrt{E_y}\le\sqrt8 J$. Am Nullpunkt kann man zunächst $\sqrt{E_y+\delta}$ verwenden und $\delta$ gegen null schicken. Bei einem isolierten Stoss aus Ruhe gilt $\Delta\dot y=16P$ und $E_y=8P^2$. Für $J\le1/2$ oder $|P|\le1/2$ folgt stets $E_y\le2$, also $|y|\le2$. Dies ist eine hinreichende Auslegungsgrenze.

## Auch als vorgespanntes Zusatzglied

Vergleiche auf demselben, um den Halt verlängerten Profil mit $T(x),W+M(x)$. Die Kinetik des Unterschieds ist positiv definit im geprüften Bereich. Mit $a=(1-H)^2$ gilt
$$
\dot x=r\dot c+a\nu-H\dot d+\rho\dot s,\qquad r=H+a(1-G),
$$
$$
\rho=aG'c+H'[c-2(1-H)y-d].
$$
Aus der gewichteten Cauchy-Ungleichung genügt für $T'-T(x)>0$ bei von null verschiedener Geschwindigkeit
$$
\frac{r^2+a^2+H^2}{4}+\frac{\rho^2}{192}<1 .
$$
Denn $2[T'-T(x)]$ enthält $3\dot s^2+4m(\dot c^2+\nu^2+\dot d^2)-m\dot x^2$ und weitere positive Quadrate. Es gilt $r\le1$, $a^2+H^2\le1$. Die Rampen überlappen sich nicht. Bei der Übergabe ist $|c|\le1/400$, $d=0$. Somit bleibt $|\rho|\le(35/16)(4+1/400)$ und die linke Seite unter $0{,}900$. Die Gesamtkinetik ist durch ihre Quadratform schon ohne diese Schranke positiv definit.

# 06 · Reserve und Gegenproben

## Positives Energieniveau, negative Zusatzsteifigkeit

Setze $e=x-c$ und $X=X_{F,18}$. Auf der Bahn beträgt die Ergänzung des Potentials gegenüber dem bisherigen Gerät mit gleicher Haltestufe
$$
\Delta U=3M(c)+2e(X-2c)-2e^2+\Phi(y).
$$
Der Vorgänger liefert $M(c)\ge(121/50)[1-(35/16)^2/128]>2{,}329$. Diese Grenze folgt aus der maximalen Geschwindigkeit der beiden orthogonalen Richtungen und der konstanten Summe aus kinetischer Registerenergie und $M$.

Während Halt und Übergabe ist $|X-2c|\le2A$, $|e|\le |y|+A$ mit $A=1/400$. Für $0\le z\le2$ steigt $z^2-\max(z-1,0)^4$ bis höchstens drei. Einsetzen ergibt $\Delta U\ge3M(c)-6-16A-6A^2>0{,}94$. Davor und danach ist $e=0$. Die strikten Schranken gelten auch in einer Umgebung der geprüften Bahnen.

Im freien Bereich der Haltestufe gilt trotzdem $\partial_x^2\Delta U=-4$. Das Zusatzglied kompensiert die alte Feder vollständig. Der Gesamtkanal hat hier Steifigkeit null. Eine positive Energiereserve allein beweist keine eigenständige stabile Zusatzfeder.

## Gegenprobe mit einem Stoss ausserhalb des Fensters

Starte ungestört und stosse erst bei $s=5/2$ mit Impuls $P$ auf $x$. In den unabhängigen Koordinaten erhält $c$ den Impuls $HP$, also $\Delta\dot c=16HP$. Für die Testvariation aus Abschnitt 01 gilt $DX=-\eta_1(1-\chi)$, wobei $\chi=H+H''/256$. Die übrigen Registergeschwindigkeiten ausser $c$ bleiben im Kern stetig. Eine Änderung von $\dot s$ trägt in erster Ordnung nichts bei, da die Richtungen und deren virtuelle Ableitungen orthogonal sind.

Für den Fehler $R_D=DU'$ bei festgehaltenen Uhren folgt mit $H=\chi=1/2$ und kleinem $\ell>0$
$$
R_D(\tau_0+\ell)=128\eta_1H(1-\chi)P\ell+O(\ell^2)
=32\eta_1P\ell+O(\ell^2).
$$
Die Gewichtskorrektur verschwindet auf $D$. Der Ausdruck ist ein Widerspruch zur geforderten exakten Fortsetzung. Er beschreibt keine bereits gelöste neue Bahn mit beweglichen Uhren.

# 07 · Zwei nachrechenbare Versuche

## Ein glatter Testpuls

Wähle $p=P g'(s-1)$ im Halt und sonst null mit $P=1/128$. Bis $s=3$ bleibt $|y|\le A+32|P|<1$. Es gilt $\dot y=16P g(s-1)$ im Halt. Wegen $\int_0^1 g(v)\,dv=1/2$ ist ab $s=2$ bis zum Ende der Übergabe $y-c_1=16P(s-3/2)$.

| Schalter $s$ | Fehler $x-c$ | Pufferänderung gegenüber dem ungestörten Lauf |
|:--|--:|--:|
| $1$ | $0$ | $0$ |
| $2$ | $1/16$ | $0$ |
| $5/2$ | $1/32$ | $1/16$ |
| $3$ | $0$ | $3/16$ |

Bei $s=3$ ist der Puffer noch in Bewegung. Er enthält die gesamte Störenergie $1/2048$ und erreicht später höchstens $|b|=9/8$. Die Wand reflektiert die Bewegung verlustfrei. Der Puffer ist belegt. Der angegebene Impuls ist der verallgemeinerte mechanische Impuls am Anschluss.

## Derselbe Lagefehler wie in der Vorarbeit

Für $y=c_1+\varepsilon g(s-1)$ mit $\varepsilon=1/1000$ genügt im Halt $p=\varepsilon g''(s-1)/16$. Am Ende sind allein $x$ um $\varepsilon$ verschoben und sämtliche Geschwindigkeiten wieder auf ihren Sollwerten. Die Nettoarbeit ist null, weil die Störquelle ihre zwischenzeitliche Arbeit zurücknimmt. Beim ursprünglichen federnden Anschluss hätte die gleiche Auslenkung $2\varepsilon^2$ gekostet. **Der Umbau ändert die mechanische Antwort.**

## Warum eine dauerhafte Verbindung anders reagiert

Setzt man stattdessen $x=c+e$ mit einer Zusatzmasse $1/16$ für $e$ und Energie $2e^2$, so trifft ein einzelner Stoss auf $x$ beide Koordinaten. Beide Geschwindigkeiten springen um $16P$. Die Energie steigt um $16P^2$, die Anfangssteigung des Zeitfehlers ist $128\eta_1P$. Nur ein Kräftepaar mit Gegenimpuls am Kern schützt diesen einfacheren Aufbau. Die Haltestufe beseitigt genau diese Voraussetzung.

# 08 · Wann lässt sich ein Stoss abschirmen?

Der Unterschied zwischen Halten und Übergabe führt zu einem Test, der sich ohne Zeitintegration auf andere Entwürfe anwenden lässt.

## Notwendige Bedingung am Kontakt

Sei $q$ der Vektor der unabhängigen mechanischen Koordinaten und $\mathsf M(q)$ eine reguläre positiv definite Massenmatrix. Die zu schützende Kombination der Feldgleichungen sei nach Elimination der zulässigen algebraischen Freiheitsgrade eine stetig differenzierbare Funktion $\mathcal R(q,\tau)=0$ ohne Geschwindigkeitsabhängigkeit. Der Stoss greife mit virtueller Arbeit $P\,\delta x(q)$ an. Es gebe keine unmittelbaren weiteren Impulse oder Zwangsreaktionen.

Wegen der Stetigkeit der Positionen und der Impulsbilanz gilt
$$
\dot q_+-\dot q_-=P\,\mathsf M^{-1}\nabla_q x .
$$
Bei einer exakten Fortsetzung verschwindet die Zeitableitung von $\mathcal R$ auf beiden Seiten. Die explizite Zeitableitung fällt beim Subtrahieren heraus. Für jeden von null verschiedenen Impuls ist deshalb notwendig
$$
\mathcal K_x=(\nabla_q\mathcal R)^{\mathsf T}\mathsf M^{-1}\nabla_q x=0 .
$$
Ein verschwindender Wert allein reicht nicht. Nachfolgende Kopplungen können die Bewegung später noch in eine verbotene Richtung lenken. Im Haltefenster sichert erst die anschliessende Trennung der Gleichungen den gesamten Verlauf.

## Folgerung für beliebige Störorte

Spannen die Gradienten der einzeln zu schützenden Anschlüsse den gesamten mechanischen Raum auf, dann erzwingt die Bedingung an jedem Anschluss $\nabla_q\mathcal R=0$. Denn die inverse Massenmatrix ist bijektiv. Sobald sich die Zeitreaktion in wenigstens einer mechanischen Richtung ändert, scheitert der Schutz gegen die ganze Familie solcher Einzelstösse. Dieser Schluss setzt die genannte Rangbedingung voraus.

## Auswertung am Gerät

Im Haltefenster gilt $\mathcal K_x=0$. Für einen direkten Stoss an $c$ wäre dort jedoch $\mathcal K_c=128\eta_1$, also $2$ oder $4$. Während der Übergabe ergibt sich am exponierten Anschluss $\mathcal K_x=128\eta_1H(1-\chi)$. Setze $v=s-2$, $z=v(1-v)$. Dann gilt $H'=140z^3$ und $\chi'=140z(256z^2-30z+6)/256$. Die quadratische Klammer ist wegen negativer Diskriminante positiv. Beide Profile steigen also im Innern streng von null auf eins. Damit ist $\mathcal K_x$ im **gesamten offenen Übergabeintervall** positiv. Der Einzelfall aus Abschnitt 06 ist damit Teil einer durchgehenden Ausschlusszone für ideale Einzelstösse auf der ungestörten Bahn.

# 09 · Aussagekraft und nächste Prüfung

## Gültigkeitsbereich

Die vier zugelassenen zweiten Anschlüsse sind die Ergänzungen von Ereignis 3 um jeweils eines der Kinder 4, 5 oder 6 sowie um alle drei gemeinsam. Die beiden Laststärken je Kontakt sind $1/64$ und $1/32$. Zusammen mit 52 eingeschlossenen Ausgangszuständen ergeben sich $52\cdot4\cdot4=832$ übernommene Kombinationen. Der neue Beweis gilt durch gemeinsame Schranken für diese Fälle. Es wurden keine 832 unabhängigen Experimente ausgeführt.

Die Rechnung schützt die früheren Felder auch während der Korrektur. Die direkte Kopplung trägt jetzt $c$. Ein Fehler im geschützten Kern, in der Steuermechanik oder an einem anderen Ort ist nicht abgedeckt. Die Lagen der Speicherachsen sind mechanische Variablen, keine gemessenen Raumzeitkoordinaten.

## Reproduktion

Das beiliegende Paket enthält die unveränderte Vorarbeit [#582](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/582) mit Register.md, der [Kompensationsrechnung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/581) und der [Schnittstellenprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/580). Im entpackten Ordner startet «python3 -IBS verify.py» den vollständigen Offline-Lauf.

| Kontrolle | Umfang |
|:--|:--|
| Rationale Gebietsgrenzen | Energie, Kinetik, Vorlast und Anschlussdaten |
| Koordinaten und Umkehrung | 520 Proben mit rationalen Zahlen |
| Mechanik in $s,c,x,b$ | 288 Variationen einschliesslich vier Wandzuständen |
| Reaktion auf Impulse | 49 Massenmatrizen und 98 Einheitsimpulse |
| Negativkontrolle | Ausgelassene Störkraft wird erkannt |

Die zusätzliche Variationsrechnung benutzt rationale Testwerte für den Kern. Sie prüft die Mechanik in den äusseren Koordinaten. Den allgemeinen Nachweis liefern die Gleichungen in diesem Bericht zusammen mit den Annahmen des Vorgängers. Eine externe Replikation und eine vollständige formale Prüfung stehen aus.

## Nächste Entscheidung

Gibt es eine andere Übergabe, bei der $\mathcal K_x$ während der ganzen Umschaltung null bleibt und die geschützten Gleichungen auch danach gelten? Der Kern darf dafür keine Information über den Zeitpunkt der Störung erhalten. Eine Rückstellung mit vollständiger Energiebilanz bleibt eine eigene Aufgabe. Die autonome Wahl der Geburtslasten und eine physikalische Ableitung der Zusatzmechanik aus S1 bleiben offen.
