# I1.34 · Zwei bewegte Geber und die Reaktion der Uhren

**Ergebnis.** Eine bei 0 geladene Quelle kann auf einer vorbereiteten Bahn die benötigte Energie an zwei Lasten abgeben. Dabei laufen die Geberachsen tatsächlich von 0 nach 1. Die Energie bleibt erhalten, doch die alten Reaktionen an 1 und 2 fehlen. Dieser Ausschluss gilt für einen ganzen Typ geschlossener Ersatzmodelle. Die Herkunft der Anfangsladung und die physikalische Steuerung der Dosierung bleiben offen.

## 1. Welche Energie soll übertragen werden?

Der Vergleich gilt im Modus L der offenen Variante A von [I1.29](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/x6_scale_i1_29_v1_0/pruefung/a29/Herleitung.md). Die zwei Hilfsuhren stehen in den jeweiligen Bandmitten. Die Gewichte $u=w_1,w=w_2,b=w_3$ betragen am Prüfpunkt je $1/8$. Setze

$$
A=t_1-t_0=1,\quad Y=t_2-t_1=L=1+1/65536,\quad B=1+L,\quad T=t_3-t_2.
$$

Wir ersetzen ausschliesslich $I_{alt}=-(uA^2+wY^2+bT^2)/2$. Alle anderen Beiträge bleiben gleich. Für die Sollreaktionen ergeben sich die beiden benötigten Zuwächse $R_1=wL-u=1/524288$, $R_2=bT-wL$ und ihre Summe $R=bT-u$. Der Zwischenbetrag $wL$ fällt heraus.

Wir präparieren zusätzlich zu $u$ die Kapazität $F=0{,}020831257942$. Der erste Geber liefert $d_1=R_1$. Erst bei 2 kommt die lokale Schalterwahl zur 44-Bit-Nachricht aus I1.26. Der dortige Schätzer $y$ der Ausgangssumme $A_3$ bestimmt mit $S=2^{21}$ die zweite Abgabe

$$
d_2=u\left[19/6-B-1+\frac{y+1-19/6-(9-B)/8}{S+1}\right]-d_1 .
$$

Die bei 0 verwendeten Angaben sind $1941\le D\le1942{,}75$ und $|a|\le1{,}5\cdot10^{-9}$. Der Prüfer kontrolliert erneut die Extremwerte der beiden Prognosepolynome über die Vorzeichen ihrer Ableitungen und die Codierschranken. Es gilt $0{,}020831252179<R<F$, $0<d_2<F-d_1$ und

$$
|d_1+d_2-R|<\frac{u\,10^{-11}}{S+1}<5{,}961\cdot10^{-19}.
$$

Die tatsächliche Dauer T ist allein Kontrollgrösse. Die vorberechneten Polynomkoeffizienten und die bereits gewählte Verbindung zu 3 sind Voraussetzungen. Die 44 Bit dienen hier ausschliesslich der Prognose.

## 2. Ein reguläres mechanisches Modell

Die drei Zeiger $q_1,q_2,q_3$ kopieren nacheinander eine beliebige Einheitsrichtung $q_0$. Alle Zeiger ausser dem Sender und beide skalaren Geberachsen $r_1,r_2$ starten bei null und in Ruhe. Der Sender ruht ebenfalls. Ein gemeinsamer Takt $z$ startet bei null mit Geschwindigkeit 1, Masse $u$ und Lagrange-Randterm $-u\dot z$. Der Sender hat Masse $u$. Die erste Zielmasse ist $m=\mu u$ mit $\mu=969969/2786752$. Die folgenden zwei Hübe besitzen jeweils eine Ziel- und eine Gebermasse von je $m/2$. Alle Kinetiken haben die Form Masse mal Geschwindigkeitsquadrat durch zwei.

Für $h(x)=10x^3-15x^4+6x^5$ auf $[0,1]$, aussen konstant 0 bzw. 1, betragen Geber- und Lastpotenziale zusammen

$$
V_{G+L}=F+\sum_{j=1}^2 d_j\,[h(|q_{j+1}|^2)-h(r_j^2)] .
$$

Die Anfangsladungen sind $d_1$ und $F-d_1$. Jede Geberhöhe sinkt um $d_jh(r_j^2)$, jede Lasthöhe steigt um $d_jh(|q_{j+1}|^2)$. Diese Aufteilung ist Teil des gewählten Geräts. Eine Energiegewinnung aus der Staubwirkung wird nicht behauptet.

Die zweite Dosis lässt sich als $d_2=(F-d_1)h(\sigma)$ darstellen. Das lokale Steuerregister $\sigma$ mit positiver Masse $u$ tritt bei 2 in Ruhe und mit entsprechend gewählter Position ein. Vor dem dritten Hub sind beide zugehörigen Ladefunktionen und ihre Gradienten null. Am Eintritt sind Energie, Impuls und Wirkungsbeitrag dieses neuen Registers daher null. Seine Berechnung, Präparation und Genauigkeit werden als Eingang vorausgesetzt. Es handelt sich um einen autonomen Ablauf zwischen den Eingängen. Das Register ist keine Herleitung der Zweigwahl.

**Kopplung.** Die drei Hübe beginnen bei den festen Taktwerten $0,1,B$. In jedem Hub ist $x$ die Differenz zwischen z und seinem Startwert. Verwende $f=f(x)$, $v=f'$, $a_z=f''$, die Stufe und den Abschneider $\chi$ aus I1.22 im mitgelieferten Modul `ref/ref/ref/ref/traeger.py`. Mit der dortigen Stufe $b_0$ setze

$$
W=b_0(32x-1)-b_0(32x-30),\qquad J=2f h'(f^2).
$$

W ist während der Bewegung eins und ausserhalb des Hubfensters null. Die Fenster überlappen sich nicht. Im Hub i seien $g=2q_{i-1}/(1+|q_{i-1}|^2)$, $e_q=q_i-fg$, $e_r=r_{i-1}-f$ und $d=d_{i-1}$. Im ersten Hub entfällt der Geberterm, $d=0$. Mit den jeweiligen Massen $m_q,m_r$ und $k=48$ definieren wir

$$
U_i=W\left[-\frac{mv^2}{2}
+\chi(|e_q|^2)\left((-m_q a_z-dJ)g\cdot e_q+\frac{m_q k^2}2|e_q|^2\right)
+\chi(e_r^2)\left((-m_r a_z+dJ)e_r+\frac{m_r k^2}2e_r^2\right)\right].
$$

Das Gesamtpotenzial beträgt $u/2+V_{G+L}+\sum_i U_i$. Alle Kräfte sind beschränkt durch die Abschneider, die beschränkten Ableitungen von g und die konstant fortgesetzte Ladefunktion. Für $v_* =32/21$, $a_* =v_*(32/7)(5/2)$ gelten $|v|\le v_*$, $|a_z|\le a_*$ und $|J|\le15/4$. Quadratische Ergänzung der beiden Fehlerterme liefert am Nenngewicht die globale untere Schranke

$$
V\ge u/2-mv_*^2/2-2(ma_*/2+15F/4)^2/(mk^2)>0{,}0078.
$$

Im ersten Hub gilt die Schranke ebenfalls, da die einzige Masse m ist und d entfällt. Die Potenziale sind mindestens zweimal stetig differenzierbar. Die Gleichungen besitzen für die gewählten Eingänge eindeutige Lösungen.

## 3. Bewegung und Rückwirkung

Auf der Sollbahn läuft $z=t-t_0$, der jeweilige Zeiger folgt $q_i=fq_0$, der bewegte Geber $r_{i-1}=f$. Am Ende bleiben alle betroffenen Achsen in Ruhe. Der frühere Zeiger ist ein Einheitsvektor. Deshalb ist $g=q_0$ und $Dg^Tg=0$. Die Rückkraft auf den vorherigen Zeiger verschwindet. Der Gradient nach $\sigma$ ist null, da beide Ladefunktionen gleich sind und die linearen Fehlerterme auf der Bahn verschwinden. Bei einer Störung ist diese Entkopplung nicht garantiert. Beispielsweise entsteht nach dem dritten Hub bei ungleichen Ladefunktionen die Kraft $-d_2'(\sigma)[h(|q_3|^2)-h(r_2^2)]$.

Am Ziel ergibt die Summe der Gradienten $(dJ-m_q a_z-dJ)q_0=-m_q a_z q_0$. Beim Geber ist sie $-dJ-m_r a_z+dJ=-m_r a_z$. Der Taktgradient verschwindet wegen

$$
-mv a_z+(m_q a_z+dJ)v+(m_r a_z-dJ)v=0.
$$

In den Schaltfenstern sind $v,a_z,J$ und die Fehler null. Der Geber verliert potenzielle Leistung $dJv$ und die Last gewinnt sie. Die Bewegungsleistungen $m_r v a_z$ und $m_q v a_z$ ergeben zusammen $mv a_z$, das durch den Wechselwirkungsterm $-mv^2/2$ ausgeglichen wird. Die Leistungsaussage umfasst somit auch die Beschleunigung. Am Anfang und Ende ist die Kopplung abgeschaltet.

| Schnitt | Takt und Grundhöhe | Gespeicherte Last | Geberrest |
|---|---:|---:|---:|
| 0 und 1 | $u$ | 0 | $F$ |
| 2 | $u$ | $d_1$ | $F-d_1$ |
| 3 | $u$ | $d_1+d_2$ | $F-d_1-d_2$ |

Die volle Energie ist jederzeit $u+F$. Das frühere Lastpotenzial bleibt erhalten und wird nicht noch einmal entnommen. Der mechanische Taktimpuls ist u, der kanonische null. Alle internen Hubimpulse kehren auf null zurück. Es handelt sich um gerätefeste innere Achsen. Eine bewegliche Halterung fehlt. Die Lasten werden geladen, ohne eine weitere Nutzarbeit an einem externen Verbraucher zu unterstellen. Ein späterer Stopp müsste $u/2$ Bewegungsenergie und den Taktimpuls aufnehmen. Ein erneuter Zyklus müsste zusätzlich die Lasten entladen und die Anzeigen reversibel zurückstellen. Die Lastverteilung wird nicht als geschlossener Kreisprozess ausgegeben.

## 4. Prüfung der Wirkung und allgemeiner Ausschluss

Der Grundterm $u/2$ ist fest ausgewiesen. Die vollständige Lagrangefunktion auf der Bahn ist $-(u+F)+mv^2$ im Hub und $-(u+F)$ in Ruhe. Wegen $m\int_0^1v^2\,dx=u/2$ erhält man für vollständig durchlaufene Hübe

$$
I_{neu}=3u/2-(u+F)(A+Y+T).
$$

Die Taktfenster liegen fest. Die inneren Schnitte können in ihren Ruhezonen variiert werden. Die Massenskala folgt u. F bleibt als vorab geladene Kapazität fest. Eine Änderung der Dosierung einschliesslich einer Änderung von $d_1=wL-u$ hat auf der Sollbahn keine erste Wirkungsantwort, weil Geber- und Lastterm sich aufheben. Dies gilt für kleine Variationen innerhalb der zulässigen Kapazität. Erst nach unabhängiger Variation der Uhren und Gewichte setzen wir die Nennwerte ein.

| Grösse | Differenz neu minus alt |
|---|---|
| Wirkung | $u[(L-1)^2+(T-1)^2]/2-F(B+T)$ |
| Uhrantworten 0, 1, 2, 3 | $(F,-R_1,-R_2,R-F)$ |
| Gewichtsantworten u, w, b | $(1-L-T,L^2/2,T^2/2)$ |
| Vorratsableitung | $-B-T$ |
| Zweite Ableitungen nach $t_1,t_2$ jeweils | $u+w,w+b$ |

Der Wirkungsunterschied liegt strikt zwischen −0,064229856902 und −0,064229856900. Als Funktion von T ist seine Ableitung $R-F<0$. Es genügen die beiden äusseren Schranken. Die unveränderten übrigen Terme haben keine Differenz. Insbesondere verfehlt die neue Reaktion an 2 die frühere um mehr als 0,020829. Eine Auswertung an den alten Lösungen beweist keine Existenz einer neuen stationären Gesamtlösung.

**Unabhängig von der Konstruktion.** Für jeden autonomen mechanischen Ersatz ausschliesslich dieser drei Paare, bei dem die gesamte Energie H über beide inneren Schnitte gleich bleibt, sich die kanonischen Impulsbeiträge dort aufheben und keine weiteren expliziten Uhrterme auftreten, lauten die inneren Beiträge $H-H=0$. Dies folgt direkt aus dem zeitlichen Randterm $-H\,\delta t$ am Ende und $+H\,\delta t$ am Beginn. Der alte Beitrag ist dagegen $(R_1,R_2)$, beide positiv. Selbst eine perfekte Dosierung kann die beiden Reaktionen innerhalb dieser Klasse nicht retten. Eine konstante Verschiebung der Energie ändert an dieser Differenz nichts. Veränderte übrige Kanäle, zusätzliche Randterme oder externe Zuflüsse erfordern eigene Bilanzen.

## 5. Nachrechnung

Im entpackten Prüfpaket mit Python 3.12 `python3 -IBS verify.py` ausführen. `a34/test.py` prüft beide Referenzsysteme, die Dosierschranken und 242 diskrete Kontrollen, die linearen Variationen des Potenzials, 387 Profilpunkte sowie die Wirkung mit exakten Brüchen. Die Bahn ist analytisch eingesetzt. Eine unabhängige numerische Integration oder experimentelle Replikation liegt nicht vor. **P3 HOLD.**
