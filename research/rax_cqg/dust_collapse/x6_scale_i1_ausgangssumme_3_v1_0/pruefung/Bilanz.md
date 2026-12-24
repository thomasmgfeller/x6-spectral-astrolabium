# I1.20 · Was eine Erhaltungsbedingung bei der Geburt von 3 leisten kann

## Die Ausgangssumme ist mit der Uhr gekoppelt

Die strikte Vergangenheit von 3 ist $P_-=\{0,1,2\}$. Der Schnitt nach der Geburt ist $P_+=P_-\cup\{3\}$. In beiden Zweigen gelten $t_0=0$, $t_1=1$, $t_2=b=2+32/S$ und $S=2^{21}$. Schreibe $z=t_3=19/6+Z/S$, $-32\le Z\le34$. Die signierten Beiträge der offenen Variante A sind $f_{ij}=c_{ij}w_j(t_j-t_i)$ für alle vergleichbaren Paare. Die Reaktion ist Ausgang minus Eingang. Es gilt $w_3=1/8$ und die Kopplungen nach 3 lauten $16,-9,1$. Daher

$$
E_3=\sum_{i\prec3}f_{i3}=z+(9-b)/8,\qquad
A_3=\sum_{j\succ3}f_{3j}=E_3+Z-(W-2048).
$$

Bei bekanntem $W$ ist das eine Bijektion mit Steigung $S+1$ in $z$. Kennt man einen unabhängig festgelegten Wert für $A_3$, ergibt sich daraus genau eine Uhr. Die Reaktionsgleichung allein liefert für jedes versuchsweise gesetzte $z$ den zugehörigen Sollwert. Die Realisierung durch die vollständige Ordnung ist gesondert zu prüfen. Die Summe ist keine nachgewiesene positive Energie oder Materiemenge.

## Schärfung der Untergrenze aus I1.19

Für diesen Abschnitt genügt der [allgemeine Endbereich von I1.19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/grenze19/Schranken.md) mit $\bar T\le17$, beliebig vielen offenen Enden und beliebigen Vorgängeridealen. Wir verwenden L mit $1941\le D\le1942{,}75$, $|a|\le1{,}5\cdot10^{-9}$ und $W=2049$. Die Plus-Multiplikatoren bei 3 aus I1.19 liefern $J_3<-3{,}78$. Damit ist $A_3<0{,}26$. Weder $J_3=0$ noch die Bedingung $J_0+J_1+J_2+J_3=0$ ist möglich. Die zweite würde $J_3\ge-3{,}678$ verlangen.

Die Minus-Multiplikatoren D25 und D26 wurden in I1.19 für $D=1941$ und den Modus U zertifiziert. In ihrem Beweis hängen die eingeschlossenen Stammuhren bereits vom ganzen Quellenbereich ab. Einzig der explizite Term $-\lambda_2 j_2$ im rechten Grenzwert muss für die zusätzliche L-Strecke erweitert werden. Er steigt mit D. Für die in I1.19 nach oben gerundeten Zahlen $b_*,A_*$ gilt mit $H=2^{-20}$

$$
A_3\ge\inf E_3-b_*-17H A_*+\lambda_2[j_2(1942{,}75)-j_2(1941)].
$$

[bilanz.py](bilanz.py) prüft die rationale Verschiebung. Damit ist $A_3>0{,}14055$ in N25 und $A_3>0{,}07919$ in N26. Diese etwas schwächeren gerundeten Werte sind für die folgenden Schlüsse ausreichend. Der vollständige Prüflauf berechnet auch die sechs Schrankenvektoren von I1.19 erneut.

## Was ändert sich bei einer anderen Gewichtung?

Nach dem [Schnittgesetz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/ref/Schnitt.md) ist für einen Faktor $p$ am Ausgangsort $L_p(P)=\sum_{i\in P,j\notin P,i\prec j}p(t_i)f_{ij}$. Die genau drei Beiträge nach 3 fallen beim Schnittwechsel weg. Hinzu kommt $p(z)A_3$. Eine **zusätzlich** geforderte Erhaltung $L_p(P_+)=L_p(P_-)$ verlangt deshalb

$$
8p(z)A_3=16z\,p(0)-9(z-1)p(1)+(z-b)p(b).
$$

Die richtige Bilanz mit dem Stellerbeitrag und der Änderung der Gewichtung ist dagegen eine Identität. Für $p=1$ erhält man zum Beispiel $L_1(P_+)-L_1(P_-)=J_3$. Das unveränderte Moment wäre eine zusätzliche Forderung. Die tatsächlichen Schnittwerte sind beim Ereignis 3 noch nicht messbar.

Sei $p$ nichtnegativ mit $p(z)>0$. Normiere für den Vergleich durch $p(z)$ auf eins.

- Für nichtwachsende Faktoren folgt $A_3\ge E_3>4$ durch Summation der drei Eingänge mit absteigenden Faktoren. Die ersten beiden Partialsummen sind positiv.
- Ist $p(0)=0$ und $p$ konvex, so ist $p(b)\le[(z-b)p(1)+(b-1)]/(z-1)$. Der Koeffizient von $p(1)$ nach Einsetzen ist negativ. Folglich $A_3\le(z-b)(b-1)/[8(z-1)]<0{,}06731$. Die Schranke bei festem z ist scharf für $p(t)=\max(0,t-1)/(z-1)$.
- Ist $p(0)=0$ und $p$ konkav, dann $p(b)\le b\,p(1)$ und $p(1)\ge1/z$. Es folgt $8A_3\le[(z-b)b-9(z-1)]p(1)<0$.

Keine dieser Klassen erreicht die nötige Ausgangssumme. Die Aussagen gelten auch für eine je Zweig neu gewählte Funktion innerhalb der Klasse. Bei $p(z)=0$ entfällt die Ausgangssumme aus dieser Momentengleichung. Eine zusätzliche Regel könnte dann allenfalls über die Auswahl einer Nullstelle von p wirken.

## Existenz, Eindeutigkeit und nachträgliche Wahl

Ein beliebiges festes nichtnegatives nichtfallendes $p$ mit $p(z)>0$ hat für $A_3\ge0$ bei festem W höchstens eine Lösung dieser Zusatzgleichung. Steigt z von $z_1$ zu $z_2$, so wächst $p(z)A_3$ mindestens um $p(z_1)(S+1)(z_2-z_1)$. Der gewichtete Eingang wächst höchstens um $17p(z_1)(z_2-z_1)/8$. Damit kann eine solche gemeinsame Gewichtung ohne Schalterinformation die [getrennten Bereiche der zwei Zweige](Versatz.md) nicht treffen.

Die Nullpunktannahme im konvexen Vergleich ist wesentlich. Für jede einzeln bekannte Lösung mit $0<A_3<E_3$ ist das affine Gewicht $p(t)=\rho+t$ bei

$$
\rho=\frac{zA_3-[b(z-b)-9(z-1)]/8}{E_3-A_3}>0
$$

eine exakte Darstellung als erhaltenes Moment. Wer $\rho$ aus dem gesuchten Ergebnis bestimmt, hat dieses somit in der Gewichtung untergebracht. Die [Sekantenprüfung](schranke20/Sekanten.md) entscheidet unabhängig von der Form des vorgeschlagenen Gesetzes, ob ein einziger früher Wert bei unbekanntem $a$ mit zwei vollständigen Lösungen vereinbar wäre.
