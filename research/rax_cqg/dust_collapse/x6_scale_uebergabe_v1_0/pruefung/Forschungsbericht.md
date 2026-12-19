# Durchgehender Schutz an Adresse 18

**X6-SCALE · Speicheradresse 18 · 19. Dezember 2026 · Interne Modellprüfung**

## Ergebnis

**Ja, für die früheren Feldgleichungen während der ganzen bisher untersuchten Übergabe.** Der Kern kann die erste Information weitergeben und die zweite Geburt pünktlich beginnen, ohne den Störzeitpunkt zu erfahren. Die exponierte Adresse darf dabei vorübergehend von ihrer Sollbahn abweichen.

**Nein, für die exakte Rückkehr an einem bis zuletzt störbaren Endtermin.** Selbst ein beliebig kurzer Abstand zwischen Stoss und Termin genügt für einen Restfehler. Dieser Ausschluss folgt aus der positiven mechanischen Trägheit.

| Anforderung | Befund |
|:--|:--|
| Frühere Felder für alle Trefferzeiten von 1 bis 3 schützen | Möglich mit eigener Hilfsuhr und zusätzlichen Speichervariablen |
| Bei Stellung 3 sicher wieder synchron sein | Unmöglich unter den Voraussetzungen in Abschnitt 02 |
| Bei Stellung 4 wieder synchron sein | Möglich in Variante A für eine begrenzte Störfolge bis einschliesslich 3 |
| Rückkehr durch den Stoss selbst auslösen | Möglich in Variante B für einen einzelnen Stoss, mit variabler Dauer |
| Beliebig viele weitere Treffer bis zum Ende der Reparatur | Kein allgemeiner Schutz nachgewiesen |

## Konsequenz für X6

Für die nächste Prüfung ist **Variante A** der zweckmässigere Ausgangspunkt. Sie verträgt mehrere Stösse und liefert eine feste Frist. Variante B beantwortet zusätzlich die Frage, ob die Störung selbst eine Korrektur in Gang setzen kann.

Die Störung trifft nur den exponierten Anschluss. Beide Konstruktionen setzen eine Erweiterung der Mechanik voraus. Sie ändern den Verlauf der zweiten Geburt bei gleichem Beginn und Ende. Der Puffer bleibt belegt. **P3 bleibt auf HOLD.**

# 01 · Was genau geschützt wird

Der [Reaktionsspeicher aus #582](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/582) hält auf seiner Sollbahn die älteren Uhren und Gewichte fest. Die [Störungsprüfung aus #585](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/585) schützte den exponierten Anschluss $x$ während des Halts. Bei der anschliessenden Übergabe traf ein Stoss auch den Kern $c$.

## Drei getrennte Anforderungen

1. **Feldgleichungen.** Alle früheren Feldwerte und ihre Gleichungen einschliesslich der Randreaktion an 2 bleiben während des ganzen Prozesses erhalten. Die neuen Zielgleichungen gelten bei aktivem Kontakt.
2. **Kernbewegung.** Bei gleichen Geburtsdaten verlaufen der mechanische Schalter $s$ und das vollständige Kernregister genauso wie im ungestörten Gerät derselben Variante.
3. **Rückkehr.** Ab einem ausgewiesenen Zeitpunkt gelten wieder $x=c$ und $\dot x=\dot c$. Die Speicher dürfen Spuren der Störung behalten.

Alle 52 Ausgangsboxen erfüllen $0<c_1<1/400$ für beide Laststärken $1/64$ und $1/32$. Dabei ist $c_1$ die Kernlage nach dem ersten Schreiben.

Die mechanische Zeit $\tau$ unterscheidet sich von den Feldzeiten $t_i$. Auf der nachgewiesenen Bahn gilt $s=\tau$. Der Störzeitpunkt ist kein Eingangsparameter des Geräts.

| Stellung $s$ | Kernvorgang | Zulässige Störung an $x$ |
|:--|:--|:--|
| $0$ bis $1$ | Erste Geburt und Schreiben der Kopie | Erst ab $1$ |
| $1$ bis $2$ | Halten | Ja |
| $2$ bis $3$ | Übergabe der ersten Information an den internen Puffer | Ja, bis einschliesslich $3$ |
| $3$ bis $4$ | Zweite Geburt | Nach $3$ keine weitere Kraft im Nachweis |

## Der entscheidende Vergleich

Im alten Aufbau war für eine Kombination der Zeitzeilen die Empfindlichkeit $\mathcal K_x=128\eta_1 H(1-\chi)>0$ im Bereich $2<s<3$. In der Mitte ergab sich $1/2$ oder $1$. Hier ist die Empfindlichkeit bei jedem zulässigen Treffer **null**. Während der eigentlichen Übergabe bewegt sich eine Kopie des ersten Eintrags mit einer eigenen mechanischen Uhr. Der Kern selbst überträgt weiterhin die echte erste Wahl.

# 02 · Grenze jedes festen Endtermins

## Satz

Sei $T$ ein fester mechanischer Termin. Die Lage $q$ sei stetig, $x(q)$ eine glatte, wirksame Adresse mit $dx\ne0$ am Endpunkt. Die reguläre Kinetik sei quadratisch mit positiv definiter Massenmatrix $\mathsf M(q)$. Die Bewegung nach dem Stoss habe lokal gleichmässig beschränkte Beschleunigungen. Es gebe keinen weiteren unmittelbaren Gegenimpuls und keine impulsive Zwangsreaktion.

Ein fester Impuls $P\ne0$ mit virtueller Arbeit $P\,\delta x$ sei noch bei $T-\varepsilon$ für beliebig kleine $\varepsilon>0$ zugelassen. Der geforderte Endwert des Kerns sei für dasselbe $P$ unabhängig vom Trefferzeitpunkt.

**Dann kann nicht für alle diese Treffer $x(T)=c(T)$ gelten.** Bereits die Endlage scheitert.

## Beweis

Beim Stoss gilt
$$
\Delta\dot q=P\,\mathsf M^{-1}\nabla x,\qquad
\Delta\dot x=P\,\alpha,\qquad \alpha=(\nabla x)^{\mathsf T}\mathsf M^{-1}\nabla x>0.
$$
Vergleiche den gestörten Lauf mit dem bis zum Treffer identischen ungestörten Lauf. Integration über die kurze Restzeit liefert
$$
x_{\varepsilon}(T)-x_0(T)=P\,\alpha(T)\varepsilon+o(\varepsilon),
\qquad
\dot x_{\varepsilon}(T)-\dot x_0(T)=P\,\alpha(T)+o(1).
$$
Ein gemeinsamer Endwert für alle Treffer müsste im Grenzwert $x_0(T)$ sein. Für hinreichend kleine positive Restzeit widerspricht der erste Term dieser Gleichheit. Damit ist der Satz bewiesen.

## Was offen bleibt

Ein nachlaufendes Gerät darf die Korrektur später abschliessen. Eine singuläre Führung, ein zusätzlicher Gegenimpuls oder ein am Termin unwirksamer Anschluss verändern die Voraussetzungen. Der Satz betrifft keine allgemeine Unmöglichkeit kausaler Dynamik. Er betrifft die bewegliche Adresse mit einer bis zuletzt zugelassenen Störung.

# 03 · Eine Uhr, die mitreagieren darf

Der Kern benutzt seinen eigenen Schalter $s$. Daneben läuft ein zweiter mechanischer Zeiger $r$. Beide starten bei null mit Geschwindigkeit eins. Nur der zweite Zeiger darf vom Stoss abgebremst oder beschleunigt werden.

## Zwei invertierbare Übertragungen

Das Rampenprofil ist $g(v)=35v^4-84v^5+70v^6-20v^7$, vor null konstant null, nach eins konstant eins. Benutze
$$
G=g(s),\qquad H=g(s-2),\qquad h=g(r-2),\qquad k=g(s-3).
$$
Beim ersten Schreiben übernimmt $y$ eine Kopie des Kernwerts. Die Grössen $d,e$ beginnen in Ruhe bei null. Die Kopie $\xi$ wird erst bei der zweiten Geburt beschrieben. Der Anschluss $x$ und zwei Pufferpositionen $b_1,b_2$ sind
$$
a=(1-h)y-hd,\qquad b_1=hy+(1-h)d,
$$
$$
x=(1-L)(a+k\xi)+L(c-e),\qquad b_2=La+(1-L)e .
$$
Die Grösse $a$ ist die bewegte Zwischenposition. In Variante A gilt $L=k$. In Variante B wird $L$ von einem eigenen Schieber bestimmt.

Halte $s,c,r,\xi$ und gegebenenfalls den Schieber fest. Die Abbildung von $(y,d,e)$ nach $(x,b_1,b_2)$ hat Determinante
$$
[(1-h)^2+h^2]\,[(1-L)^2+L^2]\ge 1/4.
$$
Beide Darstellungen sind reguläre Koordinaten desselben Geräts. Eine Kraft am Anschluss verrichtet die virtuelle Arbeit $p\,\delta x$. Alle dabei entstehenden Kräfte auf die beweglichen Teile werden mitgerechnet.

## Die ungestörte Übergabe

Mit $c_1=\eta_1 f_{1,18}/2$ gilt nach dem ersten Schreiben $y=c_1$ und $d=e=0$. Ungestört ist $r=s$. Im Übergang folgen somit $x=(1-H)c_1=c$ und $b_1=Hc_1$. Die exponierte Adresse trägt den richtigen zeitabhängigen Wert. Die zusätzliche Kopie ist dafür wesentlich. Für das Kriterium aus #585 gilt bei jedem zugelassenen Treffer $\mathcal K_x=(\nabla\mathcal R)^{\mathsf T}\mathsf M^{-1}\nabla x=0$. Hier bezeichnet $\mathcal R$ die dort gewählte Kombination der Zeitgleichungen. Abschnitt 06 zeigt, weshalb der Schutz danach erhalten bleibt.

# 04 · Die erweiterte Mechanik

## Bezug zur Vorarbeit

Es gelten die Definitionen aus Register.md in #582 und den Abschnitten 02 bis 04 in #585. $T(c)$ ist die ursprüngliche Kinetik des Kernregisters mit Schalter, $M(c)$ die Summe seiner Federenergien und des Vorrats. Mit $F_i$ als Gewichtsgleichungen, $f_i=-\nabla_tF_i/2$ und den Rücklesewerten $\widehat\eta_i$ gilt
$$
W=\tfrac12\sum w_iF_i,\quad B=\tfrac12\sum h_i\widehat\eta_i F_i,\quad
T_K=4T(c),\quad U_K=W+4M(c)+3B .
$$
Die $h_i$ sind die Gewichtsprofile des Kerns. Der Hilfszeiger $r$ hat darauf keinen Einfluss. Für die letzte Stufe gilt die Änderung in Abschnitt 05.

## Neue Terme vor jeder Variation

Setze $\mu=1/16$, $I=4$ und
$$
\nu=\dot y-(1-G)\dot c-G'c\dot s,\qquad
\omega=\dot\xi-k'\widehat C\,\dot s,\qquad
\Phi(y)=32\max(|y|-1/2,0)^4 .
$$
Striche bedeuten die Ableitung nach dem jeweiligen Profilargument. Im Term $k'\widehat C$ wird vor dem zweiten Kontakt kein zweiter Wert abgefragt. Der gesamte Term ist bis dahin null. Die enger gesetzte Wand begrenzt die Auslenkung.

Mit $V_0=\Phi(y)+2d^2$ lautet die Lagrangefunktion $T-U$ mit
$$
T=T_K+\tfrac I2\dot r^2+
\tfrac\mu2[D(\nu^2+\dot d^2)+\dot e^2+\omega^2]+T_z ,
$$
$$
U=U_K+V_0/D+2e^2 .
$$
Für Variante A ist $D=1$, $T_z=0$. Variante B hat einen eigenen Schieber $z$ mit $T_z=\dot z^2/2$ und $D=D(z)>0$. Alle Hilfskoordinaten ausser $r$ starten bei null mit Geschwindigkeit null. Die Kinetik ist eine positiv definite Summe von Quadraten in unabhängigen Geschwindigkeitseingängen. Die Eingaben der Geburten kommen erst beim jeweiligen Kontakt hinzu.

# 05 · Die zweite Geburt bleibt möglich

Die zweite Wahl muss auch dann verarbeitet werden, wenn die Korrektur noch läuft. Dazu bekommt das Gerät die zusätzliche Kopie $\xi$. Der Kontakt beginnt wie bisher bei $s=3$ und endet bei $s=4$.

## Geändertes Profil, gleiche Endwerte

Mit $v=s-3$ und $k=g(v)$ verwende **nur für diese Geburt**
$$
\sigma=k^2,\qquad \chi_2=\sigma+\sigma''/256,\qquad
q_2=\sigma+\sigma''/128,\qquad h_2=\chi_2q_2 .
$$
Ersetze das bisherige Bewegungsprofil in der Sollkurve, Aufhängung, Vorratsenergie und Rücklesung konsistent durch $\sigma$. Insbesondere stehen in Register.md, Abschnitt 6, jetzt $\ell_2(p)/\sigma$, $p-\sigma\widehat\eta_2 f_2$ und auf der Bahn $\lambda=(1-\sigma)\eta_1$. Die Schaltfunktion $\gamma$ und die beiden Lesebereiche bleiben gleich. Bei $\gamma=0$ entfällt die Division.

Im Innern ist $q_2'>0$. Eine exakte Zerlegung lautet
$$
q_2'=\tfrac{35}{8}v^5(1-v)\sum_{i=0}^7 A_i v^i(1-v)^{7-i},
$$
mit $A=(735,588,1148,339,403,94,18,3)$. Es folgt $\chi_2'=(\sigma'+q_2')/2>0$. Die ersten drei Ableitungen von $\sigma$ verschwinden an den Enden. Aus $\sigma''/64=4(\chi_2-\sigma)$ und $E_*'=R^2(2q_2-1)\chi_2'$ für $R=11/5$ folgen die Kerngleichung und die nichtnegative Vorratsenergie wie in #582.

## Lokale zweite Kopie

Nach Kontakt sei $\widehat C=(\widehat\eta_1 f_{1,18}+\widehat\eta_2 f_{2,18})/2$. Auf der Sollbahn ist dies der konstante Wert $C$. Wenn ab dem Kontakt keine weitere Kraft wirkt, bleibt der Impuls $\mu\omega$ null. Integration gibt $\xi=kC$. Damit ist $k\xi=\sigma C=c$. Für $e=0$ folgt nach Kontakt exakt
$$
x-c=(1-L)a .
$$
Die zweite Last wird zur vorgesehenen Zeit vom Kern übernommen, selbst wenn der exponierte Anschluss noch eine Abweichung zeigt.

# 06 · Weshalb die alten Felder geschützt sind

## Vor dem Treffer

Für $0\le s\le1$ setze $c=Gc_1$, $y=c$, $d=e=\xi=0$ und $r=s=\tau$. Damit verschwindet $\nu=G\dot c-G'c\dot s$. Die Wand ist inaktiv, $\omega=0$. Alle Beiträge dieser Quadrate zu den ersten Variationen und die Zeitableitungen ihrer Impulse sind null. In Variante B ruht der Schieber zunächst bei $z=0$.

## Am Anschluss

Ab $s=1$ gilt $\nu=\dot y$. Bei jeder für A zugelassenen Kraft sowie unmittelbar vor dem einzigen Treffer in B gilt $k=k'=0$, $L=0$ und $\delta L=0$. Somit
$$
\delta x=(1-h)\delta y-h\delta d-h'(y+d)\delta r .
$$
Während der Übergabe kann der Zeiger $r$ einen Anteil der Kraft übernehmen. Es fehlt jeder Anteil auf $s,c,e,\xi$ und die übrigen Registerachsen. Die ungestörte Reserve $e$ bleibt wegen $\mu\ddot e+4e=0$ in Ruhe. Die Bewegungen von $y,d,r$ und gegebenenfalls $z$ sind ab dem Halt unabhängig vom Kern. Eine spätere Änderung von $L$ erzeugt ohne äussere Kraft keine weitere Arbeit an $x$.

## Feldvariation und Fortsetzung

Wegen $\mu\omega=0$ und $d(\mu\omega)/d\tau=0$ verschwinden auch die über $\widehat C$ laufenden Zusatzterme, einschliesslich der Schalterreaktion. Die übrigen neuen Terme enthalten keine Feldzeiten. Variiere zuerst die Gewichte. Es gilt $\partial_{w_i}U=F_i/2$. Erst danach setze $F_i=0$.

Die Orthogonalität der Registerrichtungen aus #582 liefert auf der Kernbahn $\delta_t M=-\delta_t B$ auch für das neue Profil. Deshalb
$$
\delta_t U=\delta_t W-\delta_t B
=\tfrac12\sum_i(w_i-h_i\widehat\eta_i)\,\delta_t F_i=0 .
$$
Für $w_i=h_i\widehat\eta_i$ gilt dies für jede einzelne Zeitzeile. Die alte Schaltergleichung ergibt weiter $\ddot s=0$. Gleiche Geburtsdaten führen damit auf dieselbe konstruierte Kernbahn. Die Hilfsgrössen dürfen den Trefferzeitpunkt speichern. Die Kernvariablen brauchen ihn nie.

# 07 · A · Feste Rückkehr trotz mehrerer Stösse

Wähle $L=k=g(s-3)$ und $D=1$. Erlaube stückweise stetige Kräfte $p$ und endlich viele Einzelimpulse $P_j$ an $x$, alle innerhalb des geschlossenen Intervalls $1\le s\le3$. Einschliesslich beider Randzeitpunkte gelte
$$
J=\int |p|\,d\tau+\sum_j|P_j|\le1/2 .
$$
Der Schalter kennt weder Zahl, Stärke, Vorzeichen noch Zeitpunkt der Treffer. Die Konstruktion setzt voraus, dass ab dem Ende des angegebenen Fensters keine weitere Störung eintrifft.

## Belastung des zweiten Zeigers

Zwischen den Einzelstössen lauten die Gleichungen
$$
\mu\ddot y+\Phi'(y)=(1-h)p,\qquad
\mu\ddot d+4d=-hp,\qquad I\ddot r=-h'(y+d)p .
$$
Für einen Impuls werden die rechten Koeffizienten mit $P_j$ multipliziert und als Impulssprünge verwendet. Für $E=\mu(\dot y^2+\dot d^2)/2+V_0$ gilt
$$
\dot E=p[(1-h)\dot y-h\dot d],\qquad
\sqrt E\le\sqrt8\,J .
$$
Die Energieschranke folgt mit $(1-h)^2+h^2\le1$ und Integration der Ableitung von $\sqrt{E+\epsilon}$ im Grenzwert $\epsilon\downarrow0$. Bei einem Stoss steigt $\sqrt E$ um höchstens $\sqrt8\,|P_j|$ nach der Dreiecksungleichung für den Vektor aus skalierter Geschwindigkeit und $\sqrt{V_0}$.

Daher bleiben $E\le2$, $|y|\le1$ und $|d|\le1$. Mit $|h'|\le35/16$ gilt $|\dot r-1|\le35/64$. Die eigene Uhr kann auf $29/64$ ihrer Anfangsgeschwindigkeit absinken. Eine fremde Taktquelle wird hier nicht gebraucht.

## Abschluss bei Stellung 4

Bei $s=4$ gelten $L=1$, $L'=0$ und $e=\dot e=0$. Deshalb stimmen Anschluss und Kern in Lage und Geschwindigkeit überein. Dies bleibt ohne weitere Kraft dauerhaft so. Die Störung ist in die Hilfsbewegung übertragen, die zweite Geburt ist abgeschlossen.

# 08 · B · Die Störung löst die Rückkehr aus

Für einen einzelnen idealen Impuls $0<|P|\le1/2$ zu unbekannter Zeit $1\le s_0\le3$ kann auf die vorgeplante Rückschaltung verzichtet werden. Setze $L=g(z)$ und gib dem zusätzlichen Schieber die Masse eins. Seine Kopplung sei
$$
D(z)=1+z-\int_0^{z-1}g(v)\,dv,\qquad z>-1/2 .
$$
Auf $0\le z\le1$ gilt $D=1+z$. Ab $z=2$ ist $D=5/2$. Das Gesetz ist auch links des Startpunkts definiert. Es gibt keinen Anschlag bei null.

## Jede zulässige Trefferposition setzt den Schieber in Bewegung

Vor dem einzigen Treffer gilt $y=c_1$, $d=z=0$, $r=s$ und $h=g(s_0-2)$. Die Impulse springen um
$$
(\Delta p_y,\Delta p_d,\Delta p_r)=P(1-h,-h,-h'c_1).
$$
$p_z$ bleibt zunächst null. Danach ist der Ausdruck
$$
H_0=\frac{p_y^2+p_d^2}{2\mu}+V_0
=8P^2[(1-h)^2+h^2]\in[4P^2,8P^2]
$$
konstant, denn die zugehörige Hamiltonfunktion lautet $p_z^2/2+H_0/D(z)$. Sie enthält die Variablen von $y,d$ allein über $H_0$. Für die Bewegung folgt
$$
\ddot z=H_0D'/D^2,\qquad
\dot z^2/2=H_0(1-1/D).
$$
Damit steigt $z$ bei jedem solchen Treffer an. Bei $z=1$ wird $x=c-e=c$ mit gleicher Geschwindigkeit. Die Umschaltung bleibt abgeschlossen, auch wenn die zweite Geburt erst später erfolgt.

## Kein Treffer und kein Rücksetzen

Ohne Stoss bleibt der Schieber bei null. Die beiden Kopien geben trotzdem die richtige Sollbahn wieder. Nach einer Auslösung trägt der Schieber ab $z=2$ die Energie $3H_0/5$ und läuft frei weiter. Der Rest $2H_0/5$ bleibt in den beiden anderen Bewegungen. Die Trägheit ist begrenzt, der Schieberweg unbeschränkt. Eine Wiederverwendung dieses Geräts wurde nicht gezeigt.

# 09 · Wartezeit und Energiebilanz

## Der Preis der Selbstauslösung

In Variante B erhält man die Zeit vom Treffer bis zur abgeschlossenen Umschaltung durch Integration bis $z=1$,
$$
\Delta\tau_B=\int_0^1\sqrt{\frac{1+z}{2H_0 z}}\,dz
=\frac{\sqrt2+\log(1+\sqrt2)}{\sqrt{2H_0}} .
$$
Die Dauer wächst wie $1/|P|$. Ein kleinerer Stoss bewegt den Schieber langsamer. Das ist eine Eigenschaft dieser Konstruktion. Über andere Regler folgt daraus keine allgemeine untere Schranke.

| Betrag des Impulses | Am Beginn oder Ende der Übergabe | In der Mitte |
|:--|--:|--:|
| $1/128$ | $73{,}459$ | $103{,}886$ |
| $1/16$ | $9{,}182$ | $12{,}986$ |
| $1/2$ | $1{,}148$ | $1{,}623$ |

Alle Zeiten sind dimensionslos und gerundet. Bei $P=0$ besteht von Anfang an Gleichlauf. Es gibt dann keinen Umschaltvorgang. Variante A beendet die Umschaltung bei $s=4$, also eine bis drei Zeiteinheiten nach einem Treffer im zulässigen Fenster.

## Woher die Energie kommt

Die Grundenergie beider Varianten beträgt $292/25+I/2=342/25=13{,}68$. Gegenüber #585 kommen zwei Einheiten für den frei laufenden Zeiger hinzu. Der Schieber in B startet ohne kinetische Energie. Bei einem Einzelstoss von der ungestörten Bahn aus ist die gesamte Arbeit
$$
\mathcal W=-P h'c_1+\frac{P^2(h'c_1)^2}{2I}+H_0 .
$$
Die ersten beiden Terme sind die Änderung der Energie des Zeigers. Der lineare Term kann die Gesamtarbeit negativ machen, wenn die Quelle die bewegte Adresse abbremst. $H_0$ bleibt für jeden echten Einzelstoss positiv.

Bei einer Kraftfolge in A ist die Änderung der mechanischen Energie $E+I(\dot r^2-1)/2$. Zwischen Impulsen beträgt die Leistung $p\dot x$. Es gibt keinen zusätzlichen äusseren Reglerantrieb. Die Erzeugung der kausalen Ordnung selbst wird wie in der Vorarbeit energetisch nicht bewertet.

# 10 · Prüfung der zusätzlichen Mechanik

Gegenüber #585 hat Variante A drei weitere skalare Freiheitsgrade $r,e,\xi$. Bei B kommt $z$ hinzu. Als verschärfte Kontrolle vergleichen wir die Energie mit der ursprünglichen Mechanik $T(x),W+M(x)$ aus #582 bei **gleichem** Halt und geändertem letzten Profil.

## Zusatzkinetik

Es genügt, den Abzug $m_0\dot x^2$ mit $m_0=1/64$ in der doppelten kinetischen Differenz zu kontrollieren. Für $s\ge1$ sind $\dot c,\dot y,\dot d,\dot e,\omega,\dot s,\dot r$ und in B $\dot z$ unabhängige Geschwindigkeitseingänge. Schreibe $B_*=c-e-a-k\xi$. Auf der Bahn gelten $|B_*|\le401/400$, $|C|\le11/10$. Die erste Schranke benutzt $|a|\le1$ sowie $c=k\xi$ ab der zweiten Geburt.

In $\dot x$ stehen vor $\dot c,\dot y,\dot d,\dot e,\omega$ die Koeffizienten $L,(1-L)(1-h),-(1-L)h,-L,(1-L)k$. Die Summe der Quadrate ist höchstens zwei. Die Koeffizienten der übrigen Geschwindigkeiten sind
$$
\rho_r=-(1-L)h'(y+d),\quad
\rho_s=(1-L)k'(\xi+k\widehat C)+L_s B_*,\quad
\rho_z=L_z B_* .
$$
Für A ist $|B_*|\le1$ während $L_s\ne0$. Für B ist $L_s=0$. Somit $|\rho_s|\le7$, $|\rho_r|\le35/8$ und $|\rho_z|\le (35/16)(401/400)$. Die gewichtete Cauchy-Ungleichung liefert als hinreichende obere Grenze
$$
\tfrac12+\frac{(35/8)^2}{256}+\frac{49}{192}
+\frac{[(35/16)(401/400)]^2}{64}<0{,}906<1.
$$
Hier stehen vor $\dot s^2,\dot r^2,\dot z^2$ die Reserven $3,4,1$ und vor den fünf ersten Quadraten mindestens $4m_0$. Vor dem Halt gilt die einfachere Rechnung aus #585 mit $x=y$. Damit ist die kinetische Ergänzung auf den geprüften Bahnen positiv definit.

## Potential

Mit $j=x-c$ und $X=X_{F,18}$ gilt $\Delta U\ge3M(c)+2j(X-2c)-2j^2$. Aus $|g''|\le8$, $|\sigma''|<26$ und $|\sigma'|\le35/8$ folgt $|X-2c|\le26R/256$ und $M(c)\ge(R^2/2)[1-(35/8)^2/128]$. Somit $\Delta U>3{,}71$ bei $|j|\le401/400$. Die Aussage betrifft das Energieniveau. Eine überall positive Zusatzsteifigkeit folgt daraus nicht.

# 11 · Gegenproben und Reproduktion

## Zwei Treffer, die den Unterschied zeigen

**Treffer genau bei 3.** Bei $P=1/128$ gilt $h=1$, $h'=0$. Die Geschwindigkeit von $x$ springt um $16P=1/8$, die des Kerns bleibt unverändert. Die zusätzliche Zeitreaktion bleibt null. In A gilt für $0\le v=s-3\le1$ sogar $x-c=2P[1-g(v)]\sin(8v)$. Das folgt aus $\ddot d+64d=0$ und $\dot d(3+)=-16P$. Erst mit dem abgeschlossenen Umschalten ist die Rückkehr dauerhaft garantiert.

**Zusätzlicher Treffer bei $L=1/2$.** Die virtuelle Arbeit enthält jetzt $P L\,\delta c$. Die Kerngeschwindigkeit springt auf der freien mechanischen Vergleichsbahn um $16LP=1/16$ für den gleichen Impuls. Der Kern erfährt die Störung. Das widerlegt eine Ausweitung des Schutzes auf beliebige Folgetreffer bei direkter Rückkopplung. Die Rechnung behauptet keine neue Lösung mit unveränderten Feldzeiten.

## Was überprüft wurde

Das [Ausgangspaket #585](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/585) liegt unverändert bei. Darin befindet sich #582 mit Register.md. Der neue Prüfer startet im entpackten Ordner mit «python3 -IBS verify.py».

| Prüfung | Umfang |
|:--|:--|
| Zweite Geburt | 57 rationale Profilstellen, 171 Transformationsproben |
| Äussere Koordinaten | 510 Variationszeilen an 60 Zuständen |
| Impulsbilanz | 68 Sprünge mit beiden Vorzeichen |
| Zeit bis zum Umschalten | 15 rationale Einschliessungen |
| Negativkontrollen | Weglassen der äusseren Kraft oder des Zeigerimpulses wird erkannt |

Die 832 übernommenen Kombinationen beruhen auf 52 Zustandsboxen, vier Anschlüssen und vier Lastpaaren. Die neuen Kontrollen nutzen rationale Testzustände. Den kontinuierlichen Nachweis liefern die Gleichungen unter den Modellannahmen. Eine externe Replikation und eine vollständige Lean-Prüfung stehen aus.

**Nächste Frage.** Kann der belastete Puffer seine Energie und die gespeicherte Information an einen benannten weiteren Freiheitsgrad übergeben, sodass die Adresse für einen neuen Stoss bereit ist? Eine geschlossene Energiebilanz und eine endliche Betriebsreserve sind dafür entscheidend.
