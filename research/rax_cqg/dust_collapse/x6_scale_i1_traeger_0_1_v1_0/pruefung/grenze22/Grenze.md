# I1.22 · Welche Last erzeugt eine Hamiltonsche Übertragung auf 01?

Am Arbeitspunkt $t_0=0$, $t_1=1$ hat der vorhandene Beitrag auf 01 mit $w=w_1=1/8$ und $c_{01}=1$ die Form

$$
 S_{01}=-w\tau^2/2,\qquad \tau=t_1-t_0.
$$

Wir verwenden die [Vorzeichen von I1.21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/strom21/Strom.md). Die beiden Uhrableitungen sind am Arbeitspunkt $(+w,-w)$. Auch wenn beide Uhren als Daten feststehen, kann man die zugehörigen Reaktionen ablesen. Nur nach der Summe zu fragen wäre schwächer. Im Folgenden bleiben alle anderen ursprünglichen Terme unverändert. Die neue Mechanik ist ein Modellzusatz. Ihre Energie ist in den Einheiten der Wirkung pro Uhreinheit angegeben.

## 1. Was an den beiden Uhren ankommt

Sei $S_H=\int_{t_0}^{t_1}(p^T\dot q-H)\,dt$ mit einem autonomen Hamiltonian ohne explizite Abhängigkeit von den Randdaten. Die erste Variation an einer Lösung ergibt

$$
 \delta S_H=p_1^T\delta q_1-p_0^T\delta q_0
                 +E\delta t_0-E\delta t_1,\qquad E=H(q,p).
$$

Hier sind $\delta q_i$ die Änderungen **am verschobenen Rand**. Bei partieller Integration erhält man dort zuerst $p^T(\delta q_i-\dot q\,\delta t_i)$ und zusätzlich den Integranden mal $\delta t_i$. Die inneren Terme verschwinden nach den Hamilton-Gleichungen. Die Randlasten betragen daher bei festem $q_i$ oder bei $p_i=0$ genau $(+E,-E)$. Eine gemeinsame Verschiebung der beiden Uhren löscht sie in der Summe. Zusätzliche zeitabhängige Präparations- oder Messglieder müsste man mitvariieren.

Für $H=(p^Tp+q^TVq)/2$ mit konstantem symmetrischem $V>0$ ist der Integrand auf Lösungen $\tfrac12\,d(q^Tp)/dt$. Beim Tausch mit $p_0=p_1=0$ verschwindet der Wirkungswert unabhängig von $E$. Die Randlast bleibt. Bei einem vollständigen Tausch ist die Abbildung vom Anfangsimpuls auf die Endposition bei festem Anfangsort singulär. Man darf dort keine glatte, eindeutige Wirkung als Funktion zweier vorgegebener Endpositionen voraussetzen. Die obige Variation braucht keine benachbarten Lösungen mit denselben Randwerten.

Ein direkter Test verwendet die Lagrangeform mit derselben Konfigurationsbahn $Q(u)$, $u=(t-t_0)/\tau$, bei variierter Dauer. Die Bahn löst die Gleichungen bei $\tau=1$. Weil dort die Wirkung null ist, haben kinetische und potenzielle Energie je das Integral $E/2$. Auf den zeitlich gestreckten Testbahnen gilt also exakt

$$
 S_{\rm mech}[Q,\tau]=\frac E2(1/\tau-\tau).
$$

Die Ableitung nach der Dauer bei 1 ist $-E$. Der Test hält die Bahnform fest und löst das Randwertproblem für andere Dauern nicht neu.

## 2. Zusatz, Nullpunkt und tatsächlicher Ausgleich

**Additive Mechanik.** Bei Grundenergie null und nichtnegativem glattem $H$ erzeugt jede nichtstationäre autonome Übertragung im Inneren des Phasenraums $E>0$. Bei $H=0$ läge ein Minimum vor und das Hamiltonsche Vektorfeld wäre null. Für diese Aussage setzen wir eindeutige Dynamik voraus. Schon $J_0$ ändert sich. Ein fester Energiepegel für alle Wörter verbirgt die Wortwahl in den Randlasten, lässt aber die gemeinsame Last bestehen.

Auch beliebig viele autonome Zusatzglieder mit $E_{ij}\ge0$ auf vorwärts gerichteten Relationen der vorhandenen endlichen Ordnung können diese Last nicht ausgleichen. Für jeden vergangenheitsabgeschlossenen Teil $I$ gilt bei unveränderten alten Feldern

$$
 \sum_{i\in I}\Delta J_i
 =\sum_{i\in I,\ j\notin I} E_{ij}\ge0 .
$$

Innere Randlasten heben sich paarweise auf. Bei $I=\{0\}$ ist die rechte Seite mindestens $E_{01}$. Bei tolerierter Reaktion $|\Delta J_0|\le\eta$ folgt $E_{01}\le\eta$. Sollen alle Reaktionen unverändert bleiben, so liefert für jede Kante der Schnitt nach ihrem Anfang in einer topologischen Ordnung $E_{ij}=0$. Ein positiver Zustrom von einem **neuen** früheren Anschluss zu 0 und ein Abstrom von 1 zu einem neuen späteren Anschluss könnten die beiden Lasten ausgleichen. Dann treten die Randlasten an den neuen Anschlüssen auf.

**Energiebezug.** Ersetzt man $H$ durch $H-C$ für ein festes $C$, bleiben die Bahnen gleich. Die Wirkung erhält $+C\tau$, die Lasten sinken auf $\pm(E-C)$. Für eine reine Festenergiefamilie genügt $C=E$. Bei ursprünglich auf null normiertem Grundzustand kostet das einen negativen Grundwert $-E$. Bei festgehaltenem ursprünglichem Uhrmodell ist $C\tau$ ein echter Gegenbeitrag. Bezieht man zugleich die Vergleichsreaktionen auf denselben neuen Nullpunkt, bleibt die Differenz zum Vergleich unverändert. Auch die verkürzte Wirkung $\int p^T dq$ bei festem $E$ enthält gegenüber $S_H$ gerade $+E\tau$. Sie beantwortet eine andere Variationsfrage.

Für eine beschränkte Familie mit Energieinfimum $E_-$ und Supremum $E_+$ gilt scharf

$$
 \inf_C\sup_E |E-C|=(E_+-E_-)/2 .
$$

Die Dreiecksungleichung für die beiden Grenzwerte liefert die Untergrenze und ihre Mitte erreicht sie. Bei einem Leerlauf mit Energie null und aktiven Wörtern mit Energie $E$ bleiben mindestens $E/2$. Fordert man weiter $H-C\ge0$ auch im Grundzustand, bleiben mindestens $E$. Bei einer quadratischen Präparation mit gemeinsamem Amplitudenfaktor von $1-\rho$ bis $1+\rho$, $0\le\rho\le1$, ergibt sich ohne Leerlauf der optimale Rest $2\rho E$ für die Nennenergie $E$.

**Steuerung.** Ein explizit zeitabhängiges $H=h(t,t_0,t_1)H_0$ durchläuft bei autonomem $H_0$ dessen Bahn bis zur effektiven Dauer $\Theta=\int_{t_0}^{t_1} h\,dt$. Bei festen Randpositionen ergibt die vollständige Variation $-E_0\delta\Theta$ mit $E_0=H_0$ auf der Bahn. Zusätzlich zu den beiden Randwerten von $h$ steht der Term $-E_0\int\delta h\,dt$ aus der Parameterabhängigkeit. Für $h=g((t-t_0)/\tau)$ und $\int_0^1g=1$ ist $\Theta=\tau$. Auch ein an beiden Rändern verschwindendes Profil ändert daran nichts. Bei $h=g((t-t_0)/\tau)/\tau$ ist $\Theta=1$ für jede Dauer. Das setzt Zugriff der Steuerung auf die variierte Dauer voraus. Ein fest einprogrammiertes $\tau_{\rm nom}=1$ im Nenner leistet dies nicht. Eine im externen Labor fest terminierte Funktion $h(t)$ mit Nullwerten an beiden Rändern kann ebenfalls die dortigen Lasten löschen. Sie hat dann an diesen Stellen keine reguläre kinetische Hesse-Matrix. Diese Steuerungen belegen keinen autonomen Ausgleich einschliesslich der Steuerapparatur.

## 3. Ersatz auf 01 mit positiver Ruheenergie

Entfernt man $S_{01}$ und setzt an seiner Stelle $S_{\rm neu}=S_{\rm mech}-B\tau$ ein, sind die Bedingungen bei $\tau=1$ und verschwindender mechanischer Wirkung

$$
 -B=-w/2,\qquad E+B=w .
$$

Sie bestimmen $B=E=w/2=1/16$ eindeutig. Der positive Ruheterm und die aktive Mechanik teilen sich die bereits vorhandene Last. Bei $B=w/2$ stimmt auch die Gewichtsableitung $-1/2$, sofern $\partial_w S_{\rm mech}=0$ an der Lösung gilt. Das trifft etwa bei explizit gewichtsunabhängiger Mechanik und einmaliger Kalibrierung auf das Nenngewicht zu. Ebenso genügt $L_{\rm mech}=wL_*$ mit gewichtsunabhängigem $L_*$ und $\int L_*dt=0$. Eine Skalierung $H=wH_*$ bei festem kanonischem Impuls ist hiervon verschieden. Weitere alte Felder dürfen keine zusätzlichen expliziten Ableitungen erzeugen. Bei $p_0=p_1=0$ verschwinden die mechanischen Randterme auch bei beweglichen Endpositionen.

Für den quadratischen Tausch aus Abschnitt 1 findet man auf den dortigen Testbahnen

$$
 S_{\rm neu}-S_{01}
 =\frac{w}{4\tau}(\tau-1)^2(2\tau+1).
$$

Die Übereinstimmung betrifft Wert und erste Variation am Arbeitspunkt. Eine Gleichheit der Wirkungsfunktionen oder die Stabilität der erweiterten Lösung folgt daraus nicht. Ein Leerlauf mit $E=0$ würde bei unverändertem $B$ die Sollreaktion verfehlen. Ein eigens präpariertes Leerwort auf demselben Energiepegel vermeidet diese Abweichung.

## 4. Scharfe Schranke für lineare Übertragung mit Federn

Für die folgende unabhängige Vergleichsklasse gelten Einheitsmassen, $H=(p^Tp+q^TVq)/2$, $V$ reell symmetrisch positiv definit und $V_{ij}\le0$ für $i\ne j$. Beliebig viele Hilfskoordinaten sind gestattet. Nur die Senderpositionen $x$ sind zu Beginn ausgelenkt. Alle Impulse sind null. Nach Dauer $\tau$ sollen disjunkte Empfängerpositionen jede Senderauslenkung in der vereinbarten Reihenfolge exakt wiedergeben. Bei gleicher Orientierung gilt

$$
 \boxed{E\ \ge\ \frac{13\pi^2}{4\tau^2}\,\|x\|_2^2}.
$$

**Beweis.** Betrachte $x$ als Vektor im Gesamtraum mit Nullen ausserhalb des Senders. Der Positionsoperator $C=\cos(\tau\sqrt V)$ hat Norm höchstens eins. Die verlangten Empfangskoordinaten schöpfen bereits die ganze Norm aus. Deshalb ist $Cx$ ausserhalb des Empfängers null. In der orthogonalen spektralen Zerlegung von $x$ kommen nur Frequenzen $k\pi/\tau$ mit positivem ganzem $k$ vor, da jeder andere Term die Norm strikt senken würde. Es gilt $x^TCx=0$ wegen der disjunkten Träger. Also entfallen je $\|x\|^2/2$ auf gerade und ungerade $k$.

In jeder Zusammenhangskomponente der Kanten $V_{ij}<0$ mit einem Sender liegt auch sein zugeordneter Empfänger, da $C$ blockweise wirkt. Die niedrigste Frequenz der Komponente besitzt einen strikt positiven Eigenvektor $v$. Tatsächlich kann man einen Minimierer des Rayleigh-Quotienten komponentenweise durch seinen Betrag ersetzen, ohne den Quotienten zu erhöhen. Eine Nullstelle des so erhaltenen Eigenvektors würde durch die Eigenwertgleichung alle Nachbarn und damit die ganze Komponente zum Verschwinden zwingen. Für eine einzelne Senderbasisrichtung $e_i$ mit Ziel $e_j$ gilt somit

$$
 0<v_j=v^TCe_i=\cos(\tau\omega_{\min})\,v_i.
$$

Da $e_i$ den Grundmodus anregt, ist der Kosinus $+1$ und $\omega_{\min}\ge2\pi/\tau$. Der kleinste mögliche ungerade Index ist dann 3. Einsetzen der beiden Normhälften in $E=x^TVx/2$ ergibt die Schranke.

Darf der Empfänger alle Vorzeichen umkehren, bleibt die Normzerlegung gültig, mit kleinstem ungeradem Index 1 und geradem Index 2. Der Faktor sinkt auf $5\pi^2/4$. Diese schwächere Schranke braucht keine Vorzeichenannahme an $V_{ij}$.

Beide Grenzen sind scharf. Für jedes Zeichen wähle ein unabhängiges Paar mit Tauschmatrix $P$, Projektoren $P_\pm=(I\pm P)/2$ und

$$
 V=(\pi/\tau)^2(m^2P_++n^2P_-).
$$

Bei $(m,n)=(2,3)$ ist $C=P$, bei $(1,2)$ ist $C=-P$. Die Sinusanteile verschwinden. Auslenkung $A$ allein am Sender kostet $(m^2+n^2)\pi^2 A^2/(4\tau^2)$.

## 5. Folgerung für 19 Vorzeichen

Die [Mindestzahl aus I1.21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/Genauigkeit.md) ist $K=510\,554>2^{18}$ bei exakter Seiteninformation. Betrachte beliebige $K$ verschiedene Wörter in 19 Positionen mit festen Beträgen $A_i>0$ und wählbaren Vorzeichen. Für **jede** Position gibt es zwei Wörter, die sich nur dort unterscheiden. Sonst gäbe es nach Weglassen der Position immer noch $K$ verschiedene Wörter in 18 Positionen. Die Differenzen dieser Paare erzeugen alle Senderbasisrichtungen. Der Beweis aus Abschnitt 4 gilt somit schon für die exakte lineare Übertragung nur dieser Wörter.

Bei einem beliebigen additiven Auslesefehler von höchstens $r$ pro Empfängerposition und geforderter eindeutiger Worterkennung ist $A_i>r$ notwendig. Andernfalls können die beiden Wörter mit demselben Messwert eintreffen. Die Bedingung genügt auch durch Auslesen der Vorzeichen. Bei positiver Orientierung folgt für jedes Wort

$$
 E>\frac{247\pi^2}{4\tau^2}r^2 .
$$

Bei rein additiver Übertragung mit der Schranke $\eta$ aus Abschnitt 2 muss also $\eta>247\pi^2r^2/(4\tau^2)$ sein. Für den Ersatz mit $E=1/16$ und $\tau=1$ sind ausschliesslich $r<1/(2\pi\sqrt{247})$ möglich. Die Paarlösung mit gleichen Amplituden erreicht jede solche Toleranz. Bei umgekehrter Orientierung ersetzt man 247 durch 95.

| Orientierung | Faktor vor $r^2/\tau^2$ | Grenzamplitude bei $E=1/16$ und $\tau=1$ |
|---|---:|---:|
| Gleich | $(609{,}448071,609{,}448072)$ | $(0{,}01012678,0{,}01012679)$ |
| Umgekehrt | $(234{,}403104,234{,}403105)$ | $(0{,}01632895,0{,}01632896)$ |

Die Intervalle schliessen die jeweiligen exakten Zahlen ein. Die Schranke setzt eine feste Massennormierung und die beschriebene Abbildung von Positionen voraus. Sie betrifft weder nichtlineare Kopierer noch beliebige andere Kodierungen. Sie veranschlagt keine Kosten für Präparation, Messung oder Rückstellung. Ohne vorgegebene Störmarge folgt aus der Bitzahl allein keine positive universelle Energielücke.

## Nachrechnung

Im Hauptordner genügt `python3 -IBS grenze22/grenze.py`. Das [Programm](grenze.py) prüft die Wirkungsidentität als Polynom, die beiden Projektorzerlegungen, die Zahlen der Last- und Amplitudenschranken und die Alphabetgrösse relativ zu 18 und 19 Bit. Für $\pi$ verwendet es rationale alternierende Reihen für $16\arctan(1/5)-4\arctan(1/239)$. Die Winkelidentität folgt aus gleichen positiven Real- und Imaginärteilen von $(5+i)^4(239-i)$ und $0<4\arctan(1/5)-\arctan(1/239)<1$. Die Variation, der Schnittbeweis und der allgemeine Spektralsatz sind analytische Schritte. Die Mindestzahl selbst stammt aus dem mitgelieferten Vorgänger.
