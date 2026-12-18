# Autonomie 7 · Welche Daten erreichen die beiden Gewichte?

## Kausale Eingaben

Im veröffentlichten Modell sind die strikten Vergangenheiten in N25 und N26 dieselben Ketten. Es gilt

$$D_{16}=\{0,1,2,15\},\qquad D_{19}=D_{16}\cup\{16\},\qquad 0\prec1\prec2\prec15\prec16\prec19.$$

Als maximale modellinterne Eingabe betrachten wir die geerbte Ordnung, die darauf festgelegten Kopplungen und alle Zeiten und Gewichte in $D_j$. Zur lokalen Auswertung der Zeitgleichung dürfen auch die eingehenden Kopplungen am Ziel bekannt sein. Die Gewichte in $D_{16}$ sind $(1/8,1/8,1/8,0)$. Alle 76 Tabellenzeilen liefern mit $s=2^{21}$

$$t_2=2+k/s,\qquad t_{15}=3+k/s+(2p_{15}+p_{17}+p_{20}+p_{22})/K.$$

Der Wert von $t_{15}$ enthält eine Kombination der globalen Vorgaben. Daraus folgen weder die einzelnen Impulse noch ihre Differenz $p_{20}-p_{17}$. Anfangs bekannte Grössen dürfen hinzutreten, wenn sie kausal zugänglich gemacht wurden. Ob und wie dies geschieht, ist eine Modellannahme. So ist $k$ aus $t_2$ berechenbar. Die Reihe ist bei $|k|>6$ zwingend H. Bei überlappenden Tabellenzeilen liefern gleiche $k,K,p$ in H und G dieselben Zeiten bis 16. Eine Identifikation der Reihe aus $t_{17}$ und von $d$ aus $t_{20}-t_{17}$ wie in Autonomie 6 am Ereignis 21 scheitert hier an der Lage der Ereignisse. 3, 17, 20 und 22 sind sowohl zu 16 als auch zu 19 unvergleichbar. 18 folgt auf 16 und ist zu 19 unvergleichbar. Ein erst an 3 gewähltes $W$ erreicht keines der beiden Ereignisse.

Bei 19 darf das tatsächlich früher bereitgestellte $w_{16}$ benutzt werden. Eine nachträgliche Entnahme aus einer Gesamtlösung beweist keine kausale Erzeugung. Die Zeilen $F_{16}=F_{19}=0$ haben im geprüften Bereich je eine zulässige Zeitwurzel. Sie enthalten keine Gewichte. Auch die jeweilige eigene Zeit liefert daher keine zusätzliche Unterscheidung bei gleichen Vorgängerzeiten.

## Reaktionen

Für $i\in D$ ist die interne Reaktion $J_i^D$ aus den Feldern der vergangenen Kette berechenbar. Dagegen gilt in der ganzen Lösung

$$J_i-J_i^D=\sum_{j\notin D,\ i\prec j} c_{ij}w_j(t_j-t_i).$$

Insbesondere ist $J_{15}^{D_{16}}=0$ und $J_{15}^{D_{19}}=(1-10^{-11})w_{16}(t_{16}-t_{15})$. Das vorgeschriebene $J_{15}=p_{15}$ gehört zur gesamten Bilanz. Eine Ersetzung durch die Reaktion der abgeschlossenen Kette würde die Randbedingung ändern. Entsprechend gilt $J_{16}=0$ in der ganzen Lösung, während $J_{16}^{D_{19}}=-w_{16}G_{16}$. Das Wissen um die volle Reaktion eines Ereignisses ist keine Konsequenz seiner frühen Lage.

## Warum die inneren Nullreaktionen am abgeschnittenen Präfix scheitern

Schreibe $F_j(x)=A_jx^2-2B_jx+C_j$ und $G_j=A_jt_j-B_j$. Aus $F_j(t_j)=0$ folgt $2t_jG_j=A_jt_j^2-C_j$. Die eingehenden Kopplungen liefern mit $b=t_2$ und $\epsilon=10^{-11}$

$$A_{16}=-\epsilon,\quad C_{16}=35-9b^2+(1-\epsilon)t_{15}^2>0,$$
$$A_{19}=0,\quad C_{19}=11+16b^2-9t_{15}^2+t_{16}^2>0.$$

Es genügen $1{,}999<b<2{,}001$, $2{,}999<t_{15}<3{,}001$ und $t_{16}>t_{15}$. Somit sind $G_{16},G_{19}<0$. In der abgeschlossenen Vergangenheit $D_j\cup\{j\}$ fehlt jeder Nachfolger von $j$. Es folgt $J_j^{D_j\cup\{j\}}=-w_jG_j>0$. Auch nach Hinzunahme von 19 bleibt

$$J_{16}^{D_{19}\cup\{19\}}=w_{19}(t_{19}-t_{16})-w_{16}G_{16}>0.$$

Die Forderung einer verschwindenden inneren Reaktion an 16 würde auf dieser Kette sogar ein negatives $w_{19}$ verlangen. Am H-Anker ist zusätzlich $p_{15}=0$ und $J_{15}^{D_{19}}>0$. Die vollständigen inneren Gleichungen lassen sich also nicht unverändert auf jedem isolierten Präfix durchsetzen. Ein offener Schnitt braucht gerade keine verschwindende Reaktion. Die Rechnung schliesst weitere Randterme oder andere lokale Gesetze nicht aus.

## Eindeutigkeit und Auswahl

Fixiere getrennt für N25 und N26 den H-Anker $k=32$, $W=2048$, $K=s$, $p=(0,-10^{-14},10^{-14},0)$. Damit lassen wir sogar die ganze gemeinsame Vorgabe und die Ordnung als Information zu. Sei $E=0$ das offene System ohne die drei Anfangsreaktionsvorgaben. Autonomie 6 §4 belegt, dass $(E,w_{16},w_{19},J_i)$ für jedes $i=0,1,2$ an beiden Ankern eine invertierbare Ableitung hat. Alle Ungleichungen sind strikt. Der Umkehrsatz liefert damit ein offenes Gebiet realisierbarer Gewichtspaare auch bei festem einzelnen $J_i$.

- An 16 sind alle Daten in $D_{16}$ konstant, während $w_{16}$ variieren kann.
- An 19 darf sogar $w_{16}$ exakt festgehalten werden. Dann sind auch alle Daten in $D_{19}$ konstant und $w_{19}$ kann weiter variieren.

Damit gibt es für die untersuchte offene Lösungsmenge keine eindeutige Bestimmung aus den jeweiligen Vorgängerdaten. Diese Aussage erfasst alle daraus berechneten internen Reaktionen. Sie schliesst ein zusätzliches Gesetz zur Auswahl einer Teilmenge nicht aus. Eine Änderung der stationären Lösungen ist kein Nachweis eines physikalischen Signals in die Vergangenheit.

## Zusatzkontrolle mit mehr Vorgaben

Der beigefügte Prüfer erweitert die Rangprüfung aus Autonomie 6. Am selben Anker sind auch $(E,w_a,J_i,J_j)$ für $a\in\{16,19\}$ und alle verschiedenen $i,j\in\{0,1,2\}$ lokal invertierbar. Daher legen zwei vorab angenommene Komponenten des stationären Tripels allein selbst bei festem $q,N$ das Gewicht an 16 lokal noch nicht fest. Mit zwei solchen Komponenten und $w_{16}$ wird hingegen die Lösung nahe dem jeweiligen Anker lokal eindeutig, ebenso bei Vorgabe des gesamten Tripels. Das zeigt weder globale Eindeutigkeit noch eine physikalische Verfügbarkeit der Reaktionen. Für beliebige neu eingeführte Zustandsvariablen gilt die Aussage über die Zahl der Komponenten nicht.

Die Prüfung benutzt die Ankerboxen mit Radius $10^{-28}$. Bei jeder der 20 Matrizen $A$ wird mit einem rationalen Näherungsinversen $B$ und den absoluten Hessensummen $H$ kontrolliert, dass $\max_i(\sum_j|(I-BA)_{ij}|+10^{-28}(|B|H)_i)<0{,}00616$. Damit sind die tatsächlichen Ableitungen in den ganzen Würfeln invertierbar. Die Existenz der Basispunkte wird durch den mitgelieferten Ankerprüfer bestätigt.

Aufruf nach dem Entpacken des inneren Archivs

```sh
python3 -I -B -S koordinaten.py X6_Anfangsreaktionen
```

Quellen sind Autonomie 6, Nachweis §§1–4 und 6, sowie das darin enthaltene Originalpaket mit Modell.json, Anker.json und Nachweis §§1–3 und 5.
