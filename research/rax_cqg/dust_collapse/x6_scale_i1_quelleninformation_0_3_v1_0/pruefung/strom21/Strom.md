# I1.21 · Kann der vorhandene Beitrag von 0 nach 3 den Quellenanteil tragen?

## 1. Die strenge Lesart

Wir verwenden die [Schnittbilanz von I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/Bilanz.md) und für die Zahlen die [festen Hilfsuhren](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/Feste_Uhren.md) in L mit $1941\le D\le1942{,}75$, $W=2049$ und $|a|\le1{,}5\cdot10^{-9}$. Der Schalter $s$ bleibt bis 2 frei. Für eine Nachricht von 0 nehmen wir zugunsten des Senders an, dass 0 den Quellenanteil $a$ bereits bei der Präparation kennt. Eine Auslese der späteren Quellenereignisse 17, 20 und 22 wäre bei 3 unzulässig.

Die vier frühen Ereignisse bilden die Kette $0\prec1\prec2\prec3$. Die Ordnung enthält alle sechs vergleichbaren Paare. Davon sind nur 01, 12 und 23 direkte Nachbarschaften. Für $S=2^{21}$ sind die Uhren $0,1,b=2+32/S,z=t_3$ und die Gewichte je $1/8$. Bei unveränderter Kopplung gilt zwingend $f_{ij}=c_{ij}(t_j-t_i)/8$. In der Reihenfolge 01, 02, 03, 12, 13, 23 sind die Kopplungen $1,-9,16,1,-9,1$.

Die Beiträge auf 01, 02 und 12 sind fest. Als Funktion einer noch frei einzusetzenden Empfangsuhr $v$ lautet der vollständige Eingang bei 3

$$
\left(2v,-9(v-1)/8,(v-b)/8\right).
$$

Diese **ganze Funktion** ist unabhängig von $a$. Auch die Kenntnis ihrer Steigungen und konstanten Anteile hilft vor der Wahl von $z$ nicht. Insbesondere ist $f_{03}=2z$ eine Darstellung der einzusetzenden Uhr. Ein unabhängig vorab gelieferter Wert desselben Beitrags würde die Uhr schon festlegen.

Die Unterscheidung zwischen zwei Zeitpunkten lässt sich beziffern.

- **Bei 0 vor der Wahl von s.** Bei festem $D,a$ liegen die realisierten Ausgangssummen der zwei Zweige nach I1.20 bei den vereinbarten Hilfswerten um mehr als $0{,}2069-0{,}1414=0{,}0655$ auseinander. Wegen $\Delta A_3=(S+1)\Delta z$ unterscheiden sich die zwei realisierten $f_{03}$ um mehr als $6{,}24\cdot10^{-8}$. Kein bereits auf eine einzige Zahl festgelegter Sendeauftrag bei 0 trifft beide späteren Beiträge.
- **Bei 3 nach der Wahl von s.** Bei festem $D,s$ und gleichem Hilfsuhrenpaar liefern die zwei Randwerte von $a$ dieselben Schalterdaten. Aus den Ableitungsschranken in I1.20 folgt dennoch ein Abstand der realisierten $f_{03}$ über $9{,}24\cdot10^{-12}$. Wer die frühe Präparation auf die bisherigen Felder und Sollwerte beschränkt, erhält für beide Fälle dieselbe Eingabe.

Damit ist ein eigenständiger Träger im **unveränderten skalaren Einzelbeitrag** ausgeschlossen. Das trifft auch jede deterministische Auswertung der drei Eingangsformeln und der unveränderten frühen Daten. Eine Auswahlliste, ein zusätzlicher Zustand, eine nach $a$ variable Präparation eines Feldes oder die vorab übermittelte Zahl $a$ erweitern die Eingabe.

## 2. Was Knotensummen allein zulassen

Nun lockern wir ausdrücklich die Einzelbeiträge. Auf genau den sechs frühen Relationen dürfen signierte Zusatzwerte $g_{ij}$ auftreten. Alle anderen Beiträge bleiben gleich. Für jede der vier Stellen soll Ausgang minus Eingang des Zusatzes verschwinden. Damit bleiben auch die Sollreaktionen $j_0,j_1,j_2$ und die Reaktionsbilanz bei 3 erhalten. Die allgemeine Lösung ist mit $x=g_{01},r=g_{03},y=g_{13}$

$$
(g_{01},g_{02},g_{03},g_{12},g_{13},g_{23})
=(x,-x-r,r,x-y,y,-r-y).
$$

Die ersten drei Knoten bestimmen je eine weitere Komponente, die vierte Gleichung folgt durch Summation. Der Raum hat Dimension drei. Eine nichtnegative Zusatzströmung ist nur als Nullvektor möglich, da bereits alle Ausgänge von 0 verschwinden müssten. Auch eine Beschränkung auf die drei direkten Nachbarschaften lässt nur null zu. Bei festen Uhren, Gewichten und Kopplungen sind die sechs ursprünglichen Beiträge ohnehin einzeln festgelegt. Jede der folgenden nichttrivialen Möglichkeiten setzt eine zusätzliche Aufteilung oder ein anderes Flussgesetz voraus.

## 3. Scharfe Grenze durch Schnittmomente

Für $P_k=\{0,\ldots,k\}$ bezeichne $M_n(k)$ die **Änderung** des quellzeitgewichteten Schnittwerts durch den Zusatz bei denselben Feldern,

$$
M_n(k)=\sum_{i\le k<j\le3}t_i^n g_{ij}.
$$

Das ist die Orientierung des [ursprünglichen Schnittgesetzes](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/ref/Schnitt.md). Auf beliebigen Idealen des Gesamtmodells trifft der Schnitt die frühe Kette in einem Anfangsstück. Die Rechnung erfasst somit alle Schnittänderungen für diese Stütze. Ziel ist der Erhalt bereits vorhandener Momentwerte. Eine Forderung nach gleichen ursprünglichen Werten an zwei verschiedenen Schnitten wäre eine andere Bedingung.

Es gilt $M_0(k)=0$ für jeden Schnitt. Direktes Einsetzen ergibt

$$
M_1(0)=0,\quad M_1(1)=x,\quad M_1(2)=-br-(b-1)y,
\qquad M_2(2)=(b+1)M_1(2)+br.
$$

Daraus folgen drei genaue Grenzen.

1. Alle ersten Schnittmomente bleiben unverändert genau dann, wenn $x=0$ und $y=-br/(b-1)$. Eine reelle Richtung bleibt frei.
2. Bereits das erste und zweite Moment am **letzten Schnitt vor 3** bestimmen $r$ eindeutig. Verschwinden beide Änderungen, so sind $r=y=g_{23}=0$. Ein interner Ausgleich im Dreieck 0, 1, 2 bleibt möglich. Wird zusätzlich $M_1(1)$ erhalten, verschwindet jeder Zusatz. Bei begrenzten Änderungen gilt die scharfe Schranke $|r|\le (|M_2(2)|+(b+1)|M_1(2)|)/b$. Die entgegengesetzten Vorzeichen der zwei Momente erreichen Gleichheit.
3. Für jede zusätzliche Gewichtung $p$ ergibt sich unter $M_1(2)=0$ die Änderung $r[(b-1)p(0)-bp(1)+p(b)]/(b-1)$. Sie verschwindet bei $r\ne0$ genau für Werte von $p$, die an 0, 1 und b auf einer Geraden liegen. Insbesondere reicht jedes streng konvexe oder streng konkave zusätzliche Moment zum Ausschluss.

## 4. Lokale Weiterleitung und der Unterschied zur algebraischen Möglichkeit

Nehmen wir an, dass der variable Quellenanteil allein bei 0 vorliegt. Eine Stelle darf ihre Ausgänge nur aus unveränderten eigenen Daten und eingetroffenen Signalen bestimmen. Es gibt keine zusätzliche gemeinsame Markierung oder andere von $a$ abhängige Eingabe bei 1.

Bei Erhalt **aller ersten Momente** erhält 1 wegen $x=0$ keine variable Meldung. Da seine einzige Vorgängerstelle 0 ist, kann $y$ nicht mit $a$ wechseln. Die Gleichung $y=-br/(b-1)$ erzwingt dann auch konstantes $r$. Die verbleibende algebraische Richtung überträgt unter dieser Zusatzbedingung keine veränderliche Information von 0 nach 3. Wenn die Relaisabbildung $x\mapsto y$ einen Lipschitzfaktor $L$ besitzt, folgt allgemeiner für zwei Läufe

$$
b|\Delta r|\le |\Delta M_1(2)|+(b-1)L|\Delta M_1(1)|.
$$

Ohne eine solche Verstärkungsschranke hat eine beliebig kleine erlaubte Abweichung des früheren Moments keine allgemeine Aussagekraft für die Signalstärke.

**Bedingte Konstruktion.** Wird nur $M_1(2)=0$ gefordert, setze $\alpha=b/(b-1)$ und $\beta=1/(b-1)$. Die Stelle 0 gibt $g_{01}=-\alpha a$, $g_{02}=\beta a$, $g_{03}=a$ aus. Stelle 1 leitet ihren Zusatz an 3 weiter, Stelle 2 ebenso. Es gilt $g_{12}=0$. Beide können ihre Zusätze aus dem jeweils bei ihnen ankommenden Gesamtwert durch Abzug des bekannten Grundwerts bestimmen. Die Formeln verlangen weder eine spätere Uhr noch eine Rückmeldung von 3. Der Fall erreicht die obige Abschätzung für $L=1$. Er verändert $M_1(1)$ um $-\alpha a$ und $M_2(2)$ um $ba$. Alle Zusätze bleiben unter $3\cdot10^{-9}$ im Betrag. Die ursprünglichen Vorzeichen der sechs Gesamtbeiträge bleiben erhalten.

Damit 3 vor der Wahl von $z$ tatsächlich etwas lesen kann, muss das Zusatzmodell zum Beispiel die konstanten Anteile $h_i=-c_{i3}t_i/8+g_{i3}$ der drei affinen Eingänge separat zugänglich machen. Dann gilt schon $a=h_0$. Auch die Kombination $(9h_0+16h_1-18)/(9-16\alpha)$ liefert $a$ und löscht den gemeinsamen Uhrterm, falls er rechnerisch addiert wird. Allein das nachträgliche Auswerten der fertigen Flüsse liefert keinen zeitlichen Übertragungsvorgang. Der Prüfer kontrolliert die Weiterleitung und den Anschluss an den [Rechner aus I1.20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/Rechner.md) an 882 rationalen Kombinationen. Er weist kein materielles Trägermedium nach.

## 5. Welche Wirkungsbilanz ist damit gemeint?

Für die [Vorzeichenwahl der offenen Variante A](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/6c40c16efd59ef230d58927a851f4c76dbd49853/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/ref/bilanz/bilanz.md) betrachten wir den quadratischen Staubanteil $-\frac12\sum_{i\prec j}w_j c_{ij}(t_j-t_i)^2$. Soll ein Zusatz formal durch geänderte Kopplungen bei einem festen Feldpunkt dargestellt werden, so wäre $\Delta c_{ij}=g_{ij}/[w_j(t_j-t_i)]$ nötig. Bei den strikt geordneten frühen Uhren ist das eindeutig. Der Wert des quadratischen Anteils ändert sich dort um

$$
-\tfrac12\sum_{i<j}g_{ij}(t_j-t_i)
=\tfrac12\sum_i t_i\left(\sum_{j>i}g_{ij}-\sum_{k<i}g_{ki}\right)=0.
$$

Diese globale Gleichheit folgt bereits aus den Knotensummen. Für die einzelnen Zielstellen 1, 2, 3 lauten die Änderungen vor dem gemeinsamen Faktor $-1/2$ jedoch

$$
x,\qquad M_1(2)-x,\qquad -M_1(2).
$$

Folglich ist die Erhaltung aller lokalen Staubanteile hier äquivalent zur Erhaltung aller ersten Schnittmomente. Die weiterleitbare Konstruktion verschiebt Beiträge zwischen 1 und 2. Die algebraisch vollständig kompensierte Variante erhält alle drei lokalen Werte, braucht aber eine zusätzliche Informationsquelle bei 1.

Die Gleichheit eines Wirkungswerts an einem Feldpunkt erzwingt keine Gleichheit der Wirkungsfunktionen. Bei konstant geänderten Kopplungen liefert die gemischte zweite Ableitung nach $t_i,t_j$ genau $w_j\Delta c_{ij}$, sofern man die Uhren als unabhängige Argumente des Staubterms betrachtet. Identität als Funktion aller vier Uhren verlangt daher alle $\Delta c_{ij}=0$. Führt man stattdessen nur ein formales Summenglied $\sum g_{ij}(t_j-t_i)$ mit verschwindenden Knotensummen ein, ist dieses identisch null. Daraus allein erwächst kein beobachtbarer Träger. Keine dieser Identitäten ist eine Energie- oder Messbilanz eines neuen Geräts.

Zum Nachrechnen im entpackten Hauptverzeichnis genügt `python3 -IBS strom21/strom.py`. Die Ranganalyse und die Identitäten verwenden exakte Brüche. Die beiden Zahlenschranken für $f_{03}$ setzen die mitgelieferten Zertifikate aus I1.20 voraus.
