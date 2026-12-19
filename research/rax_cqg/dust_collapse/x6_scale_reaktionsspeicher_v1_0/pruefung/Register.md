# Ein einziges vorbereitetes Register für zwei Geburten

X6-SCALE · Beweisanhang zur mechanischen Erweiterung · 19. Dezember 2026

## 1 · Satz und Reichweite

Vorausgesetzt seien eine der 52 in Lastvektor.md beschriebenen Lösungen, die erste Fortsetzung mit Vergangenheit $S=J^-[18]$ sowie eine der vier in Kette.md ausgewiesenen zweiten Fortsetzungen mit
$X=\{3,i\},\ i\in\{4,5,6\}$ oder $X=\{3,4,5,6\}$. Die Gewichtsvariation an den neuen Orten bleibt frei. Bei jeder Geburt darf ein eigener lokaler Eingang zwischen $a=1/64$ und $b=1/32$ gewählt werden. Der erste Eingang hat keinen Zugriff auf die zweite Wahl oder die zweite Geometrie.

**Existenzsatz für die erweiterte Wirkung.** Es gibt ein und dasselbe zeitunabhängige mechanische Gesetz mit lastunabhängiger Präparation, das auf einer exakt angegebenen Bahn beide Einträge übernimmt. Bei jeder aktiven Geburt wird die Gewichtsgleichung erfüllt. Die Änderung sämtlicher alter Feldableitungen verschwindet, auch die an 2, und die neuen Zeitgleichungen gelten während des gesamten Anschlusses. Nach Abschluss der ersten Geburt bleiben auch ihre Uhr und ihr Gewicht fest. Die mechanische Zusatzenergie beträgt durchgehend $73/25$. Der Zustand enthält am Ende beide Entscheidungen. Es wird kein zweiter Vorrat eingeschaltet.

Die Aussage setzt zusätzliche Kopplungen, eine ideale kontaktlose Bereitstellung der Eingänge, eine mechanische Zeit und einen Beginn jeder Aufschaltung bei Gewicht null voraus. Streng positive Gewichte gelten im Innern des jeweiligen Vorgangs und danach. Die Wahl der Ordnung und der beiden Eingangswerte wird vorausgesetzt. Die Konstruktion gibt einen Existenzbeweis auf diesen Daten, keine Ableitung aus S1 allein. Insbesondere wäre die Forderung, der Apparat dürfe auch nach dem Kontakt keinen direkten Zugang zum jeweiligen Eingang bekommen, eine andere Frage.

## 2 · Felder, Lokalität und Vorrat

Schreibe $F_i$ für die Gewichtsgleichung am Ziel $z_i$,
$f_i=-\nabla_t F_i/2$ für die vollständige Last pro Gewicht. Vor der Variation werden die Zeiten unabhängig behandelt. Bei der Auswertung wähle jeweils die einzige geordnete Nullstelle. Die erste sieht $S$, die zweite $S\cup X\cup\{z_1\}$. Alle ursprünglichen Felder sind während der mechanischen Entwicklung konstant. Die Potentialkonvention ist $-\Delta\mathcal I_A$ für die variablen Feldterme. Die mechanische Energie hat keine aus S1 bestimmte SI-Einheit.

Benutze ein euklidisches Register mit zwölf Datenachsen für die möglichen aktiven Rollen $2,3,4,5,6,15,16,17,18,20,z_1,z_2$, einer Ausgleichsachse und zwei Pufferachsen. Unbenutzte Einträge sind null. Insbesondere kennt der erste Schritt nur seine eigenen aktiven Rollen. Änderungen der Reihenfolge der Datenachsen werden durch dieselbe Permutation des Registers dargestellt. Am neuen Ereignis wird auf die zu ihm gehörenden Daten seiner kausalen Vergangenheit und auf die aktuelle Uhr zugegriffen. Eine Übertragung des Registerzustands zum zweiten Ort wird als ideale verlustfreie Fortsetzung desselben Freiheitsgrads modelliert. Es gibt keinen Fernzugriff auf Daten ausserhalb der jeweiligen Vergangenheit. Das ist Lokalität am Ziel im Sinne des Projekts. Eine physische Realisierung ausschliesslich durch Wechselwirkungen je eines Links oder der Transport über einen festgelegten räumlichen Weg ist damit nicht gezeigt.

Setze
$$
j_1=\eta_1 f_1,\qquad j_{12}=\eta_1 f_1+\eta_2 f_2,\qquad
R=11/5,\qquad E_0=R^2/2=121/50.
$$
Die Einschliessungen in daten/Register.json liefern in allen Fällen
$\max(\|j_1\|^2,\|j_{12}\|^2)/2<2{,}41065126<E_0$. Daher sind die folgenden Funktionen auch in offenen Umgebungen der verwendeten Daten glatt.
$$
N(j)=\left(j/R,\sqrt{1-\|j\|^2/R^2},0,0\right),\qquad
K(x)=\left(0_{\mathrm{Daten}},0,\frac{1-y^2}{1+y^2},\frac{2y}{1+y^2}\right),\quad y=32x.
$$
Schreibe $N_1=N(j_1)$ und $N_{12}=N(j_{12})$. Die beiden Typen sind Einheitsrichtungen in festen orthogonalen Unterräumen. Der Zwischenschritt über $K$ verhindert, dass sich der Winkel zwischen $N_1$ und $N_{12}$ als unbekannte Zusatzarbeit im Schalter niederschlägt. Für das kürzere Beispiel mit $X=\{3,4\}$ wäre $R=2$ bei der Folge $(a,b)$ zu klein. Die gewählte Reserve ist ausreichend, ihre Minimalität wird nicht behauptet.

## 3 · Profil und vollständige Mechanik

Die mechanische Zeit $\tau$ ist ein Zusatzparameter. Der Schalter $s$ ist eine dynamische Koordinate. In jeder der drei Stufen benutzen wir $v=s-k$ für $k=0,1,2$ und $0\le v\le1$. Definiere
$$
g(v)=35v^4-84v^5+70v^6-20v^7,\qquad
\chi=g+g''/256,\qquad q=2\chi-g,\qquad h=\chi q .
$$
Striche bezeichnen hier die Ableitung nach $v$. Setze $g$ ausserhalb des Einheitsintervalls konstant fort. Es gilt $g'=140x^3$ mit $x=v(1-v)$ und
$$
\chi'=140x(256x^2-30x+6)/256,\qquad
q'=140x(256x^2-60x+12)/256.
$$
Die Diskriminanten sind negativ. Alle Profile gehen monoton von null auf eins, mit verschwindender erster Ableitung an den Enden. Auch $g''$ und $g'''$ verschwinden dort.

| $s$ | $P$ | $Q$ | $h_1$ | $h_2$ |
|:--|:--|:--|:--|:--|
| $[0,1]$ | $0$ | $N_1$ | $h$ | $0$ |
| $[1,2]$ | $N_1$ | $K(\eta_1)$ | $1$ | $0$ |
| $[2,3]$ | $K(\eta_1)$ | $N_{12}$ | $1$ | $h$ |

In den ersten beiden Stufen entfallen alle zweiten Feldterme, auch im Potential. Die erste Stufe wird nach links, die letzte nach rechts konstant fortgesetzt. Die folgenden Hilfsfunktionen werden für die jeweiligen Feldwerte berechnet. $u_*$ ist eine Sollkurve, $u$ eine unabhängige dynamische Koordinate.
$$
u_*=\frac R2[(1-g)P+gQ],\qquad A=R[(1-\chi)P+\chi Q],\qquad
B=A-u_*=\frac R2[(1-q)P+qQ].
$$
Definiere die gesteuerte Aufhängung durch
$$
X_{\mathrm{F}}=A-\frac{B}{4\|B\|^2}\sum_i h_i\eta_i F_i .
$$
In Stufe 1 gilt durch Kürzen überall $X_{\mathrm{F}}=\chi(R-\eta_1 F_1/(2R))N_1$, auch bei $v=0$. In Stufen 2 und 3 ist $\|B\|^2\ge R^2/8$. An den Übergängen stimmen die Funktionen und ihre ersten Ableitungen auch vor Einsetzen der Nullstellen überein. Am zweiten Eintritt wird die neue Feldvariable mit $w_2=0$ eingesetzt. Ihre eigene Variation fordert $F_2=0$. Der Anschluss ändert den Wert des Potentials bei diesem Eintritt um null.

Die skalare Profilenergie wird im Voraus allein aus der Schalterstellung berechnet, mit $z=0$ in Stufe 1 und $z=1$ in den übrigen Stufen.
$$
E_*(s)=\frac{R^2}{4}\left[q^2+g^2+z((1-q)^2+(1-g)^2)
  +(1+z)(g')^2/128\right],\qquad V(s)=E_0-E_*(s).
$$
Sie stimmt für feste Eingänge mit $\|B\|^2+\|u_*\|^2+\|u_*'\|^2/128$ überein. Insbesondere ist $V$ unabhängig von den einzulesenden Daten. Mit unverändertem alten S1-Sektor kommt folgender mechanischer Ausdruck hinzu.
$$
U=\frac12\sum_i w_iF_i+\|X_{\mathrm{F}}-u\|^2+\|u\|^2+V(s),\qquad
L=\dot s^2/2+\|\dot u\|^2/128-U .
$$
Die effektiven Massen sind $1$ und $1/64$. Das Potential ist für Variationen in einer Umgebung der Bahn definiert. Ein globales Energieminimum des ungelösten algebraischen Systems ist nicht erforderlich und wird nicht unterstellt. Das Gerät benutzt den Eingang unmittelbar im Koeffizienten von $F_i$. Gerade dieser Zusatz ist entscheidend.

## 4 · Beweis der Feldgleichungen

Präpariere $s=0$, $\dot s=1$, $u=\dot u=0$. Für zunächst festgehaltene, jeweils erst am Kontakt verfügbare Eingänge setze
$$
s=\tau,\qquad u=u_*,\qquad w_i=h_i\eta_i .
$$
Variation nach jedem aktiven $w_i$ liefert $F_i/2=0$. Erst jetzt werden die Nullstellen bei der Auswertung benutzt. Für jede virtuelle Uhrenänderung bei festem $s,u,w$ gilt
$$
d_tU=\frac12\sum_i(w_i-h_i\eta_i)d_t F_i+2B\cdot d_t A .
$$
Wegen der konstanten Norm der Richtungen und ihrer getrennten Unterräume verschwinden alle Produkte von $P,Q$ mit $d_t P,d_t Q$. Damit ist der zweite Term null. Dies gilt auch für die Ableitung nach der ersten neuen Uhr innerhalb von $F_2$ und $N_{12}$. Alle Koeffizienten der ersten Summe sind null. Alte Gewichte und Quellenimpulse kommen im Zusatz überhaupt nicht vor. Jede einzelne ältere Ableitung bleibt erhalten. Die offene Randreaktion an 2 wird also ebenfalls kompensiert.

Bei vorgegebenen Richtungen auf der Sollkurve ist die Lösung der Gewichtswerte durch die Zielzeilen eindeutig. Es gilt $f_{1,z_2}=0$, $f_{1,z_1}>6$, $f_{2,z_2}<-6$. Zuerst bestimmt die Zielzeile 2 den Koeffizienten $w_2-h_2\eta_2$ als null. Dann verschwindet an Ziel 1 auch der von $F_2$ herrührende Term. Damit bleibt $w_1=\eta_1$ nach Stufe 1. Analog gilt die Einzelgleichung vor der zweiten Geburt. Das ist keine eindeutige Wahl der Eingänge durch X6.

## 5 · Beweis der mechanischen Gleichungen und der Energiebilanz

Auf den Nullstellen ist $X_{\mathrm{F}}=A$. Die Vektorgleichung lautet
$$
\ddot u/64=2(X_{\mathrm{F}}-u)-2u.
$$
Wegen $\chi-g=g''/256$ erfüllt $u_*$ bei $\dot s=1$ diese Gleichung komponentenweise. Wegen $B'=A'-u_*'$ gilt daher
$$
E_*'=2B\cdot A'=R^2((1+z)q-z)\chi'.
$$
Somit ist $\partial_sU=2B\cdot A'+V'=0$, wobei $u$ bei der partiellen Ableitung festbleibt. Das ergibt $\ddot s=0$ und bestätigt die zuvor eingesetzte Geschwindigkeit. Die Schaltfunktion wird durch die Anfangsdaten durchlaufen. Keine äussere Kraft schreibt ihren Zeitverlauf vor.

Die erste Stufe erhöht $E_*$ monoton von null auf $E_0$. In jeder weiteren Stufe sinkt $E_*$ bis $q=1/2$ und steigt wieder auf $E_0$. Die Summenform zeigt $E_*\ge0$. Damit bleibt auch $V\ge0$ und nimmt während der Umschaltungen vorübergehend Energie zurück. Die mechanische Zusatzenergie ist
$$
\mathcal E=\frac{\dot s^2}2+\frac{\|\dot u\|^2}{128}
 +\frac12\sum_i w_i F_i+\|X_{\mathrm{F}}-u\|^2+\|u\|^2+V
=\frac12+E_0=\frac{73}{25}.
$$
Das alte Potential ist konstant und bildet den Nullpunkt der Zusatzbilanz. Wärme und Reibung sind im Modell null. Die Uhren bewegen sich in $\tau$ nicht. Die Gewichtsarbeit hat Faktor $F_i/2=0$. Auch $\partial_{\eta_i}U=0$ auf der Sollbahn durch dieselbe Orthogonalität und $F_i=0$. Beim Anschluss jeder Wahl ist der Wert des Potentials unabhängig vom neu hinzukommenden Eingang. Der Schalter behält seine kinetische Energie, auch nach $s=3$. Stoppen, mechanischer Rücktransport oder Rückstellung sind keine stillschweigenden Endbedingungen.

An $s=1,3$ ist $\dot u=0$ und $2u_{\mathrm{Daten}}$ gleich $j_1$ bzw. $j_{12}$. Die beiden Federanteile der Datenachsen tragen zusammen $\|j\|^2/2$. Auf der Ausgleichsachse bleibt $E_0-\|j\|^2/2$. Bei $s=2$ befindet sich der gesamte Federanteil im Puffer. Eine Abnahme der Datenenergie bedeutet weder einen Verlust der Gesamtenergie noch Energieerzeugung. Das Gerät speichert Reaktionswerte. Die Federenergien ergeben sich aus der **gewählten** Mechanik und sind keine unmittelbare Deutung der S1-Ableitungen als Impulse.

## 6 · Rücklesen ohne versteckte Kopie des ersten Eingangs

Die bisherige Rechnung wird zu einem einzigen Gerät mit jeweils nur vorübergehend angeschlossenem Eingang ergänzt. Schreibe für den wirklichen Zustand
$$
p=2u_{\mathrm{Daten}},\qquad \lambda=L_K(2u_{\mathrm{Puffer}}/R),\qquad
L_K(y)=(-y_1+2y_2)/64,\qquad
\ell_i(p)=p_{z_i}/f_{i,z_i}.
$$
Es gilt $L_K((3/5,4/5))=a$ und $L_K((0,1))=b$. Mit $\delta=(b-a)/4=1/256$ definiere
$$
D(r)=a+(b-a)g((r-a-\delta)/(2\delta)),\qquad \gamma=g(2v-1).
$$
Die konstante Fortsetzung von $g$ ist hier wesentlich. $D$ ist auf Umgebungen beider Codewerte konstant. Ersetze in der Aufhängung einschliesslich ihrer Richtungen alle $\eta_i$ durch folgende lokale Ausdrücke. Für $\gamma=0$ entfallen Terme mit Division durch $g$ vollständig.

1. $\widehat\eta_1=(1-\gamma)\eta_1+\gamma D(\ell_1(p)/g+\lambda)$.
2. $\widehat\eta_1=D(\ell_1(p)+\lambda)$.
3. $\widehat\eta_2=(1-\gamma)\eta_2+\gamma D(\ell_2(p)/g)$ und danach
   $\widehat\eta_1=D(\ell_1(p-g\widehat\eta_2 f_2)+\lambda)$.

Der erste Ausgang wird am Übergang bei $s=1$ unabhängig vom äusseren Wert. Die Formeln stimmen dort auch abseits der Sollkurve überein. Am zweiten Übergang ist $g=0$, daher hängt der erste Ausdruck für die alte Wahl in Stufe 3 noch gar nicht von der neuen Wahl ab. Bei $s=3$ ist auch der zweite Eingang ablösbar.

Auf der Bahn gilt in der ersten Stufe $p=g j_1$, $\lambda=0$, in der zweiten $p=(1-g)j_1$, $\lambda=g\eta_1$. In der dritten ist $p=g j_{12}$, $\lambda=(1-g)\eta_1$. Da $f_{1,z_2}=0$, gewinnt man erst $\eta_2$ und nach Subtraktion genau $\eta_1$ zurück. Das Argument gilt für jeden Wert der Komponente $f_{2,z_1}$. Alle aufgerufenen Auslesefunktionen liegen auf ihren konstanten Bereichen. Zusätzliche Kettenterme in der Variation verschwinden dort. Auch die Ableitung der Überblendung multipliziert gleiche Werte mit entgegengesetztem Vorzeichen. Somit bleibt der Beweis der Feldgleichungen und der Gesamtbilanz gültig. Kosten realer Elektronik wurden hier nicht modelliert. Das Rücklesen ist als Teil des Potentials definiert.

## 7 · Kontrollversuche und Grenzen

**Querstörung.** Am Ende der ersten Stufe verschiebe allein $u_{18}$ um ein kleines $\epsilon$. Die zwei Federenergien steigen zusammen um $2\epsilon^2$. Betrachte als virtuelle Variation $D_t t_{18}=1$, $D_t t_{15}=-f_{1,18}/f_{1,15}$, alle anderen Komponenten null, insbesondere $D_t t_{z_1}=0$. Dann ist $D_tF_1=0$ und $D_t f_{1,18}=-1$. Aus dem Potential folgt exakt
$$
D_tU=2\eta_1\epsilon .
$$
Keine Änderung des Gewichts kann diese Störung entlang der gewählten Tangente beseitigen. Auf der Sollbahn kompensiert der Apparat tatsächlich den linearen Feldterm. Abseits davon koppeln die Richtungen messbar zurück. Dies trennt die Konstruktion von einer blossen Umbenennung eines Gewichts. Zugleich widerlegt es einen offenen Bereich exakter Kompensation gegenüber beliebigen Registerstörungen bei festgehaltenen Uhren. Die Zustandstoleranz des Auslesens ist keine Toleranz der Feldgleichungen.

**Geometrischer Summand.** In S1 ist $D(C)=N-\sum_{i\prec j} b_{ij}$. Für die zwei Schritte gilt $\Delta D_i=1-\sum b_{k,z_i}$, also $19$ und $-23$ bzw. $-26$. Es handelt sich um Änderungen eines geometrischen Wirkungsterms. Eine Energie für die Wahl oder Erzeugung einer Ordnung ist in S1 nicht angegeben. Wer zusätzlich die mechanische Potentialkonvention $-g_D(19h_1+\Delta D_2 h_2)$ annimmt, muss diese Energie separat buchen. Eine mögliche, eigens abgestimmte Ergänzung wäre für $g_D>0$ ein Gegenpotential $g_D(7+19h_1+\Delta D_2h_2)$. Es bleibt auf dem ganzen Weg nichtnegativ, hat anfänglich $7g_D$ und zusammen mit dem angenommenen Geometrieterm konstant $7g_D$. Die Bilanz dieser anderen Konvention wäre daher $73/25+7g_D$. Das ist eine zusätzliche Modellvorschrift. Ohne eine vorgegebene physikalische Energie der Geometriewahl folgt keine solche Zahl aus X6.

**Prüfumfang.** Die erste Stufe entspricht Rampe.md bei $\kappa=2$, $M_s=2$ nach Division des gesamten Lagrange-Ausdrucks durch zwei. Die Vergleichsrechnung in Speicher.md verwendet ein anderes Potential und vorgeschriebene Gewichte. Sie wird nicht in die Bilanz dieses Satzes eingerechnet. In Quellen.md ist die Richtung der Gegenlast umgekehrt bezeichnet. In Lastvektor.md heisst der Vektor $f_1$ dort $g$.

register.py prüft exakte Polynomidentitäten an 29 verschiedenen rationalen Stellen je Stufe. Nach Beseitigung der Nenner beträgt der Grad höchstens 28, da höchstens vier Faktoren vom Grad sieben auftreten. Ungleichungen zwischen Prüfpunkten folgen aus den obigen Ableitungen und Quadratsummen. Die 180 Auslesetests sind ergänzende Stichproben. Der allgemeine Nachweis des Auslesens, die Vektorvariation und die Annahmen über den Anschluss sind analytisch begründet. Die Intervallschranken für die Daten folgen aus den separat geprüften Lasten und Geometrien. Eine formale Verifikation des Gesamtbeweises in einem Beweisassistenten liegt nicht vor.

## 8 · Folgerung für robuste Kopplungen

Hier kann man unabhängig von dem gewählten Profil eine Grenze beweisen. Sei der Zusatz von der Form
$$
U(t,w,y)=\tfrac12\sum_i w_i F_i(t)+H(t,y),
$$
wobei $H$ zweimal stetig differenzierbar ist und $y$ die veränderlichen Gerätegrössen bezeichnet. Fixiere die Uhren $t^0$ und eine virtuelle Zeitänderung $d$ mit $dF_i(t^0)=0$ für sämtliche aktiven Ziele. Verlange auf einer offenen Umgebung von $y^0$, dass zu **jedem** $y$ irgendwelche Gewichte $w(y)$ sämtliche betrachteten Zeitzeilen ausgleichen. Dabei darf $d$ nur diese Zeilen verwenden. Dann gilt notwendig
$$
\partial_y\big(dH(t^0,y)\big)=0 .
$$
Tatsächlich ergibt Auswerten der Zeitzeilen auf $d$ sofort $dH(t^0,y)=0$ in der ganzen Umgebung. Die Behauptung folgt durch Differenzieren nach $y$, ohne dass $w(y)$ differenzierbar sein muss. Eine nichtverschwindende gemischte Antwort in einer solchen Richtung schliesst daher einen offenen Bereich exakter Kompensation aus. Das Argument verbietet weder eine Regelung mit kurzzeitigen Abweichungen noch zulässige Störungen auf einem eingeschränkten Unterraum.

Im Beispiel ist am Ende von Stufe 1 $\partial_{u_{18}}(dH)=2\eta_1$ für die obige Tangente. Die Antwort ist damit lastabhängig und ungleich null. Auf der ungestörten Bahn verschwindet die **resultierende** Zusatzreaktion an jeder alten Uhr. Wer dort eine unverdeckte Nettolast verlangt, kann sie bei unverändert verbindlicher Zeitgleichung nicht erhalten. Eine unabhängige Messung des nominellen Gewichts ohne zusätzliche Geräteannahmen ergibt sich aus dieser Konstruktion ebenfalls nicht.

variation.py berechnet als gesonderte Kontrolle die ersten Ableitungen des Potentials mit rationalen Dualzahlen. In einer orthonormalen Basis werden die beiden Richtungen und je eine Tangente dargestellt. Die Werte $F_i=0$ behalten dabei unabhängige erste Ableitungen. Der Test umfasst 13 Koordinaten je Kombination aus drei Stufen, vier Eingangspaaren und fünf Zeitpunkten. Die 780 Tests schliessen Nullkontrollen für inaktive Adressen ein. Die vier Vorzeichenproben der Querstörung überprüfen separat die Differenzformel. Diese Kontrollrechnung ersetzt weder die Intervallschätzung noch den analytischen Nachweis.
