# Kann eine zweite gewöhnliche Geburt die erste entlasten?

**Ergebnis.** Auf den 30 zulässigen A7-Einschlüssen hat jede zeitlich
zulässige neue Gewichtsgleichung nur einfache Nullstellen. Bei jeder
solchen Nullstelle gilt $|J_z|/w_z>0{,}7095$. Schon die beiden neuen
Variationsgleichungen eines einzelnen Ortes mit positivem Gewicht
können daher nicht gemeinsam gelten. Ein weiterer gewöhnlicher Ort
hilft auch als Randpartner nicht, wenn die alten inneren
Zeitgleichungen weiterhin erfüllt sein müssen.

## Voraussetzungen und Quantoren

Die alte Ordnung ist ein Ideal der erweiterten Ordnung. Alle alten
Felder und Rollen, die vorhandenen Sonderterme, die Parameter und die
alten Pflichtgleichungen bleiben erhalten. Alte Randreaktionen dürfen
sich ändern. Für jeden neuen Punkt verwenden wir genau den Zusatz
$-w_jF_j/2$ mit

$$
F_j=19+\sum_{i\prec j}\beta(|I(i,j)|)(t_j-t_i)^2,\qquad
\beta=(1,-9,16,-8,0,\ldots).
$$

Alle Gewichte der neuen Punkte sind strikt positiv und die Zeit steigt
auf jeder Relation strikt an. Mindestens einer der neuen Punkte soll
sowohl in der Zeit als auch im Gewicht frei variierbar sein. Bei zwei
neuen Punkten darf der andere sogar in beiden Variablen am Rand
gehalten werden. Das Ergebnis betrifft die konkrete Wirkung und die
angegebenen Einschliessungen. Im ersten Teil dieser Notiz sind andere alte Zustände und drei oder mehr
neue Punkte nicht untersucht.

## 1 · Ein neuer Punkt

Sei $S$ die alte Vergangenheit von $z$. Bei $S=\varnothing$ ist $F_z=19$.
Andernfalls seien $m=\max_{i\in S}t_i$, $u=t_z-m>0$ und
$a_i=\beta(|\{j\in S:i\prec j\}|)$. Dann gilt

$$
\begin{aligned}
F_z&=Au^2+2bu+c, &
A&=\sum_i a_i,\\
b&=\sum_i a_i(m-t_i), &
c&=19+\sum_i a_i(m-t_i)^2.
\end{aligned}
$$

Aus $(Au+b)^2-AF_z=b^2-Ac=:D$ folgt an jeder Nullstelle
$|J_z|/w_z=|F'_z|/2=\sqrt D$. Die Grösse $D$ ist ein Viertel der
gewöhnlichen quadratischen Diskriminante. Die Identität gilt auch
im linearen Fall $A=0$.

Die 470 Ideale von N25 werden mit ihren 18 zulässigen Boxen kombiniert,
die 506 Ideale von N26 mit ihren zwölf. Jeder Test umfasst eine ganze
Box. Die Zahl der Kombinationen ist daher $470\cdot18+506\cdot12=14\,532$.

| Klasse | N25 | N26 |
|:--|--:|--:|
| Leere Vergangenheit | 18 | 12 |
| Linear ohne positive Nullstelle | 234 | 156 |
| Quadratisch ohne positive Nullstelle | 6’210 | 4’536 |
| Linear mit einer positiven Nullstelle | 72 | 48 |
| Quadratisch mit einer positiven Nullstelle | 1’872 | 1’284 |
| Quadratisch mit zwei positiven Nullstellen | 54 | 36 |
| Positive Nullstellen insgesamt | 2’052 | 1’404 |
| Davon mit positiver Steigung | 360 | 264 |

Die beiden letzten Zeilen zählen Wurzeln mit den jeweiligen
Eingabefällen. Sie bezeichnen keine unabhängigen Messungen.
Für alle nichtleeren Vergangenheiten gilt $|D|>0{,}39749$ und
$c\ne0$. An allen positiven Nullstellen gilt sogar
$D>0{,}50341813>0{,}7095^2$. Diese stärkere Schranke setzt die
strikte Zeitordnung voraus. Bei beliebig kleinen positiven Gewichten
folgt daraus keine gewichtsunabhängige Untergrenze für $|J_z|$.

**Rechnung.** Mit einem zeitlichen Boxradius $R=10^{-58}$ ändert sich
auch das Maximum um höchstens $R$, selbst bei einem Wechsel des
maximierenden Index. Für die am Zentrum berechneten Werte genügen

$$
e_b=2R\sum_i|a_i|,\quad
e_c=4R\sum_i |a_i|(m-t_i+R),\quad
e_D=e_b(2|b|+e_b)+|A|e_c .
$$

Alle Zeitmittelpunkte und Fehlerschranken werden mit der Gitterweite
$10^{-80}$ oder ihrem Quadrat exakt dargestellt. Bei $D>0$ und $A\ne0$
liefert $Ac<0$ eine positive Wurzel mit dem Steigungsvorzeichen von $A$.
Bei $Ac>0$ gibt es genau dann zwei positive Wurzeln, wenn $Ab<0$.
Im linearen Fall entscheidet $bc<0$. Alle benötigten Vorzeichen sind
auf der gesamten jeweiligen Box eindeutig.

## 2 · Zwei neue Punkte

Sind die beiden unvergleichbar, ändert der zweite weder die
Vergangenheit noch die Zeitgleichung des ersten. Abschnitt 1 genügt.
Sonst bezeichnen wir unabhängig von der Randrolle den früheren Punkt
mit $p$, den späteren mit $q$. Die alten Anteile ihrer Vergangenheiten
sind Ideale $S\subseteq T$. Die vollständige Vergangenheit von $q$
ist $T\cup\{p\}$.

Für $i\in T$ sei $a_i$ der Koeffizient zum früheren Punkt, ausserhalb
von $S$ auf null gesetzt. Für den späteren Punkt ist er

$$
d_i=\beta\bigl(|\{j\in T:i\prec j\}|+\mathbf1_{i\in S}\bigr).
$$

Der zusätzliche Zwischenpunkt $p$ ist wesentlich. Jede alte Pflichtzeit
$i\in T\setminus\{0,1,2,8,9,10,N-1\}$ erfordert

$$
a_iw_p(t_p-t_i)+d_iw_q(t_q-t_i)=0.
$$

Sind nicht beide Koeffizienten null, müssen sie entgegengesetzte
Vorzeichen haben. Solche Zeilen heissen hier aktiv. Für sie gilt

$$
\frac{w_q}{w_p}=r_i\frac{t_p-t_i}{t_q-t_i},\qquad
r_i=-a_i/d_i>0.
$$

Da $t_p<t_q$, ist der Bruch rechts streng fallend in $t_i$. Für zwei
aktive Zeilen $i\prec j$ muss folglich $r_i<r_j$ gelten. Die beiden
Tests sind notwendig. Ein Bestehen allein garantiert keine Lösung.

| Prüfung der geschachtelten Ideale | N25 | N26 |
|:--|--:|--:|
| Alle Paare einschliesslich $S=T$ | 49’388 | 62’046 |
| Nach dem Vorzeichentest | 294 | 298 |
| Zusätzlich nach dem Ordnungstest | 40 | 40 |

**Früherer Punkt frei.** Da $p\prec q$ ein Link ist, verlangt die
frühe Zeitgleichung an einer Wurzel von $F_p$

$$
0=-w_pF'_p/2+w_q(t_q-t_p).
$$

Sie benötigt zwingend $F'_p>0$. Auf den verbleibenden 40 Paaren je
Ordnung hat $F_p$ in keiner passenden Box eine solche strikte Wurzel.

**Späterer Punkt frei.** Bei leerem $T$ ist $F_q=19+(t_q-t_p)^2>0$.
Sonst bilden wir $A,b,c$ aus den alten Koeffizienten $d_i$ und
$m=\max_{i\in T}t_i$. Mit $u=t_q-m>0$ und $e=t_q-t_p>0$ gelten

$$
F_q=Au^2+2bu+c+e^2,\qquad F'_q/2=Au+b+e.
$$

Die gemeinsame Nullstelle erfordert nach Elimination von $e$

$$
A(A+1)u^2+2(A+1)bu+c+b^2=0.
$$

Wegen $A\in\mathbb Z$ ist der Leitkoeffizient nichtnegativ. In 990
der 1’200 Paar-Box-Kombinationen ist ausserdem der lineare Koeffizient
nichtnegativ und der konstante strikt positiv. In 180 weiteren Fällen
ist der Leitkoeffizient positiv und die Diskriminante negativ. Die
verbleibenden 30 haben leeres $T$. Damit ist eine gemeinsame Nullstelle
auch für diesen Fall ausgeschlossen.

## 3 · Welche Zusatzannahmen ändern den Schluss?

Ein positiver gemeinsamer Faktor der Wirkung oder ein Trägheitsterm,
der bei zeitlich konstanter Lösung verschwindet, behebt das Problem
einer fehlenden stationären Nullstelle nicht. Bei einem einzelnen
neuen Ort und unveränderten alten Pflichtzeilen bleiben aus der
Ordnung nur $S=\varnothing,\{0\},\{0,1\},\{0,1,2\}$. Auch der Austausch
der Konstanten 19 durch ein beliebiges positives $\mu$ erlaubt dort
keine gemeinsame Nullstelle. Für die beiden letzten Fälle ist die
Ableitung im zulässigen Bereich streng negativ beziehungsweise
streng positiv, unabhängig von $\mu$.

Ein anderer Zusatz kann die Aussage aufheben. Für $S=\{0,1\}$ und
$t_0=0, t_1=1$ sei der zusätzliche Term der Wirkung
$-m_0w_z(t_z-t_0)^2/2$. Bei $m_0=161/20$ gilt

$$
F_{\rm neu}(t)=20-2t+(m_0-8)t^2=\frac{(t-20)^2}{20}.
$$

Somit sind $t_z=20$ und jedes $0<w_z<1$ stationär für beide neuen
Variablen. Die alten Anfangsreaktionen ändern sich um $-19w_z$ und
$+19w_z$. Die Zeit 20 liegt über den zwei Vorgängern, nicht über allen
alten Ereignissen. Dies ist eine gezielt abgestimmte Änderung der
Kopplung an den festen Anfangsort. Ihre Stärke ist nicht hergeleitet.

Ein anderer möglicher Zusatz ist $-\kappa(t_z-\tau)^2/2$ ohne den
Faktor $w_z$. Er hält die bisherige Wurzel
$t_*=(\sqrt{161}-1)/8$ und erlaubt
$w_z=\kappa(t_*-\tau)/\sqrt{161}$, falls dieser Wert in $(0,1)$ liegt.
Ist $\tau$ selbst frei und unbelastet, erzwingt seine Variation
$t_z=\tau$ und die Gegenkraft verschwindet. Ein fester Anker wirkt
hier als zusätzliche Randvorgabe.

## Nachrechnung

Das Modul `doppel.py` akzeptiert `run(modell, zentren)`. Der direkte
Aufruf lautet `python3 -IBS doppel.py Modell.json Zentren_neu.json`.
Er erwartet die unveränderten Eingaben des A7-Pakets und prüft ihre
SHA-256-Werte. Die Existenz der alten Boxlösungen wird aus den
vorherigen X6-Prüfungen übernommen. Für den vorliegenden Ausschluss
werden die Ungleichungen auf den ganzen Boxen ausgewertet.

## Erweiterte Rechnung mit den älteren S1-Zuständen

Der obige Teil behandelt die 30 neueren A7-Einschlüsse. In dieser
Ausgabe verwendet zusätzlich erweiterung.stufen dieselben rationalen
Tests für die elf S1-Zustände jeder Ordnung. Die Zeiten mit Radius
$10^{-64}$ sind in den benutzten Zeitintervallen vom Radius $10^{-58}$
enthalten. Der Nachweis umfasst folglich den vollen alten Radius.
Die strikte alte Zeitordnung wird vom Prüfprogramm getrennt geprüft.

| Klasse | S1 N25 | S1 N26 |
|:--|--:|--:|
| Leer | 11 | 11 |
| Linear ohne zulässige Wurzel | 141 | 142 |
| Quadratisch ohne zulässige Wurzel | 3’795 | 4’158 |
| Linear mit einer zulässigen Wurzel | 46 | 45 |
| Quadratisch mit einer zulässigen Wurzel | 1’144 | 1’177 |
| Quadratisch mit zwei zulässigen Wurzeln | 33 | 33 |
| Strikte Wurzeln | 1’256 | 1’288 |
| Davon steigend | 220 | 242 |

Die Schranken für $D$ bleiben unverändert gültig. Die 880 zusätzlichen
Paarfälle haben 22 leere, 726 positive und 132 über die negative
Diskriminante ausgeschlossene Eliminationsfälle. Auch hier verbleibt
keine erforderliche steigende Wurzel des früheren Orts. Aus dem
vorliegenden Zwei-Orte-Argument allein folgt keine entsprechende
Behauptung für drei oder mehr Orte. Dazu siehe die separaten
Beweise in Block.md, Virial.md und Parallel.md.
