# I1.22 · Was kann Ereignis 1 von Ereignis 0 lesen?

**Auf der ersten Verbindung steht im unveränderten Staubmodell kein variabler Wert für den Quellenanteil $a$ zur Verfügung.** Das gilt selbst für alle virtuellen Ableitungen des bis dahin gebildeten Staubterms. Erlaubt man andere, früh festgelegte quadratische Kopplungen, bleibt bei gleichen Reaktionen eine einzige Richtung im Dreieck 0, 1, 2. Schon die Erhaltung einer gemischten Uhrableitung auf 01 schliesst auch sie aus.

Wir verwenden die [beiden Zweige mit vorgegebenen Hilfsuhren](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/Feste_Uhren.md) von I1.20, Modus L, $1941\le D\le1942{,}75$, $|a|\le1{,}5\cdot10^{-9}$, $W=2049$. Die Stellung $s$ ist bis zur Wahl bei 2 frei. Die [Übermittlung eines Tupels](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/herkunft21/Herkunft.md) aus I1.6 ist eine mögliche Zusatzvorschrift. Zuerst betrachten wir allein die Felder der stationären Rechnung.

## 1. Eingang und Ausgang bei der Geburt

Mit $S=2^{21}$ und $b=2+32/S$ sind die ersten drei Uhren $0,1,b$, die ersten vier Gewichte $1/8$. Die [Kausalordnung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/wege21/Wege.md) gibt 1 genau einen Vorgänger, 0. Bei gegebener Ordnung enthält der Staubterm pro Ereignis eine Uhr $t_j$ und ein Gewicht $w_j$. Jede Relation liefert die aus diesen Feldern berechnete Zahl $f_{ij}=c_{ij}w_j(t_j-t_i)$. Kein separater Speicher auf 01 tritt in den Gleichungen auf.

Setze $F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2$. Bis einschliesslich 1 lauten die beiden Zielbeiträge in der [Vorzeichenwahl der offenen Variante A](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/ref/bilanz/bilanz.md)

$$
I_0=-19w_0/2,\qquad I_1=-w_1[19+(t_1-t_0)^2]/2 .
$$

Bei den vorgegebenen Feldern gilt

| Grösse | Wert |
|---|---:|
| $I_0,\ I_1$ | $-19/16,\ -5/4$ |
| $f_{01}$ | $1/8$ |
| $\partial_{t_0}I_1,\ \partial_{t_1}I_1$ | $1/8,\ -1/8$ |
| $\partial_{w_0}I_1,\ \partial_{w_1}I_1$ | $0,\ -10$ |
| $\partial_{t_0}\partial_{t_1}I_1$ | $1/8$ |

Diese Werte sind aus den festgelegten oder bereits entstandenen Feldern berechenbar. Eine physische Messvorschrift folgt daraus nicht. Die ganze Funktion $I_0+I_1$ ist unabhängig von $a$. Auch der Beitrag von 2 enthält ausser den virtuellen Argumenten nur feste Koeffizienten,

$$
I_2=-w_2[19-9(t_2-t_0)^2+(t_2-t_1)^2]/2 .
$$

Somit stimmen bei gleichem $D,s$ für alle $a$ sogar sämtliche virtuellen Antworten dieses Anfangsstücks überein. Die Schaltervorgaben $j_0,j_1,j_2$ ändern daran nichts. Jede allein daraus berechnete Meldung ist konstant in $a$. Auch ein Zufallsverfahren mit derselben, von $a$ unabhängigen Eingabeverteilung hat in allen Fällen dieselbe Ausgabeverteilung.

Die Reaktion $J_i=\sum_{i\prec j}f_{ij}-\sum_{k\prec i}f_{ki}$ bezieht spätere Ziele ein. Kennt 1 den Sollwert $j_1=3{,}465$, kann es eine nötige gesamte Ausgangssumme $j_1+1/8=3{,}590$ angeben. Welches spätere Ziel welchen Anteil beiträgt, ist damit offen. Auch der direkte Beitrag $f_{12}=(b-1)/8$ ist bereits durch die Vorgaben fest. Vollständige Antworten der ganzen gelösten Ordnung können weitere Informationen enthalten, stehen dem neugeborenen Ort aber nicht zur Verfügung.

## 2. Welche Variationen bleiben zu prüfen?

Die [ursprünglichen Modellbedingungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md), die [Quellenzeilen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_schnittbilanzen_v1_0/pruefung/ref/impuls/impuls.md) und die [Elimination der Hilfsimpulse](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/pruefung/gesamt/rand.md) werden durch folgende Wirkung wiedergegeben. Wir lassen feldunabhängige Terme bei fester Ordnung weg. Für $Z_q=\{15,17,20,22\}$, $u_i=t_i-\tau_i$ und $K=2S$ setze

$$
I_Q=-\sum_{i\in Z_q}\pi_i u_i+
\frac{\sum_i\pi_i^2+(\sum_i\pi_i)^2}{2K},
\qquad
I=-\tfrac12\sum_j w_jF_j
-\tfrac S2[(t_3-19/6)^2+(t_7-7)^2]+(W-2048)t_3+I_Q .
$$

In $I_Q$ laufen alle Summen nur über die vier Quellen. Vor dem Einsetzen der Präparation entstehen die Gleichungen

$$
\partial_{\pi_i}I=-u_i+(\pi_i+\sum_k\pi_k)/K=0,\qquad
\partial_{t_i}I=J_i-\pi_i=0\quad (i\in Z_q).
$$

Daher ist $\pi=K(u-\mathbf 1\sum u_i/5)$ eindeutig. Der eliminierte Quellterm lautet $-K[\sum u_i^2-(\sum u_i)^2/5]/2$. Setzt man $\pi=p=(0,(a-r)/2,(a+r)/2,-a)$ mit $r=D/10^{17}$ ein, erhält man $u=p/K$ und

$$
I_Q=-(3a^2+r^2)/(4K).
$$

Der Wert in dieser Normierung trennt $a$ und $-a$ nicht. Der Vektor der Quellimpulse unterscheidet beide Fälle für $a\ne0$. Keiner dieser Impulse gehört zu 0 oder 1. Die gemeinsame Präparation bei 0 ist eine zusätzliche Vorgabe. Das in [I1.11](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/pruefung/leser/leser.md) erwähnte optionale Skalarfeld koppelt bei fester Ordnung nicht direkt an Uhren und Gewichte. Eine Vorbereitung dieses Feldes mit $a$ und ein Übergang zu einer Staubausgabe erfordern eine eigene Regel. Die Rechnung hier umfasst den Staubsektor.

Für einen differenzierbaren Zusatz $B$ mit weiteren Variablen, die ihre eigenen Bedingungen erfüllen, lässt sich die Erhaltung **eines vorgegebenen Feldpunkts** genau testen. Bei unverändert vorgeschriebenen Gesamtreaktionen und Präparationswerten müssen dort folgende partielle Ableitungen verschwinden. Diese Bedingungen genügen für die alten Zeilen.

| Ableitung des Zusatzes | Erforderliche Stellen |
|---|---|
| $\partial_{t_i}B$ | Alle Stammorte ausser 8, 9, 10. Auch die festgehaltenen Anfangsuhren 0, 1, 2 zählen wegen der vorgeschriebenen Randreaktionen. |
| $\partial_{w_i}B$ | $4,5,6,11,12,13,14,16,18,19,21,23$ und in N26 zusätzlich 24. |
| $\partial_{\pi_i}B$ | Alle vier Quellen, bei unabhängiger Variation vor Einsetzen von $\pi=p$. |

Denn $\partial_{w_i}I=-F_i/2$. An 1 ist das Gewicht fest und $F_1=20$ zulässig. Die Forderung nach unveränderter Gewichtsantwort dort ist ein stärkerer Test. An 3 und 7 gelten die Stellerzeilen $J_3-S(t_3-19/6)+(W-2048)=0$ und $J_7-S(t_7-7)=0$. Die offenen Ausgänge 8, 9, 10 und die drei Enden unterliegen keiner Nullforderung an ihre Lasten. Wer diese Lasten ebenfalls erhalten will, muss die entsprechenden Ableitungen des Zusatzes mitprüfen. Die beiden Hilfsuhren bleiben vorgeschrieben. Die Bedingungen am alten Feldpunkt allein schliessen zusätzliche Lösungen der erweiterten Gleichungen nicht aus.

## 3. Strenger Test für früh geänderte Kopplungen

Erlaube als Gegenprobe Änderungen allein der sechs quadratischen Kopplungen unter 0, 1, 2, 3. Sei $d_{ij}=\Delta c_{ij}/8$ bei der Variation feldunabhängig. Die von 0 und 1 ausgehenden Koeffizienten dürfen von der Präparation abhängen, müssen aber vor $s$ feststehen. Der Wert $d_{23}$ darf je Zweig verschieden sein. Insbesondere gibt es sieben zu prüfende Koeffizienten für die zwei möglichen Fortsetzungen. Alle alten Felder und Reaktionen sollen für beide Fortsetzungen erhalten bleiben. Dies ist eine Einschränkung an die Wahlzeit der Koeffizienten. Die [allgemeineren additiven Flüsse aus I1.21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_quelleninformation_0_3_v1_0/pruefung/strom21/Strom.md) unterliegen ihr nicht.

Die zwei Uhren $z_-,z_+$ an 3 sind bei gleichem $D,a$ verschieden. Aus den [Grenzen für $A_3$](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_ausgangssumme_3_v1_0/pruefung/lokal20/Feste_Uhren.md) folgt $z_--z_+>0{,}0655/(S+1)>3{,}12\cdot10^{-8}$. Für $z=z_s$ verlangen die ersten drei Uhrzeilen

$$
\begin{aligned}
0&=d_{01}+b d_{02}+z d_{03},\\
0&=-d_{01}+(b-1)d_{12}+(z-1)d_{13},\\
0&=-b d_{02}-(b-1)d_{12}+(z-b)d_{23,s}.
\end{aligned}
$$

Die vierte Zeile folgt durch Summation. Subtraktion zwischen den Zweigen ergibt $d_{03}=d_{13}=0$. Dann folgt $d_{23,s}=0$ für beide Stellungen. Tatsächlich hat die Matrix der sechs Bedingungen nach Streichen der Spalte 01 den Determinantenbetrag $b(b-1)(z_--z_+)^2(z_--b)(z_+-b)>0$. Genau eine Richtung bleibt mit $x=d_{01}$,

$$
d_{02}=-x/b,\qquad d_{12}=x/(b-1).
$$

**Keiner der drei Eingangsbeiträge von 3 lässt sich so ändern.** Bei 1 könnte ein zusätzlich festgelegtes $x$ den Wert $f_{01}=1/8+x$ verändern. Die Kopplung wäre dann selbst ein neuer Informationsträger. Wer 3 Zugang zu den früheren veränderten Koeffizienten gibt, stellt ebenfalls zusätzliche Daten bereit.

Für virtuelle Uhren $v_0,v_1,v_2$ und die festen Gewichte ergibt das Einsetzen der verbleibenden Richtung

$$
\Delta I(v)=-\frac{x}{2b(b-1)}[b(v_1-v_0)-(v_2-v_0)]^2.
$$

Bei $v=(0,1,b)$ verschwinden die Änderung der Gesamtwirkung und alle ihre ersten Uhrableitungen. Die Zielterme bei 1 und 2 ändern sich einzeln um $-x/2,+x/2$. Bei vorab unabhängig variierten Gewichten ändern sich ihre Gewichtsableitungen um $-4x,+4x$. Die gemischte Krümmung $\partial_{v_0}\partial_{v_1}\Delta I$ ist genau $x$. **Die Erhaltung schon einer dieser lokalen Grössen schliesst die restliche Richtung aus.** Der Satz erfasst weder allgemeine Zusatzfelder noch frei veränderte äussere Beiträge.

## Nachrechnung

Im entpackten Hauptordner `python3 -IBS bestand22/bestand.py` starten. Der [Prüfer](bestand.py) bildet die Wirkung als Polynom, differenziert zuerst nach den unabhängigen Variablen und vergleicht dann alle 12 bzw. 13 Gewichtszeilen und 21 bzw. 22 Uhrzeilen symbolisch mit dem [Gleichungsgenerator](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9eea9740743f8f593f7500af603c11d044238fa6/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/lokal19/lokal.py). Die Ersetzung $X_j=w_jt_j$ für 8, 9, 10 erfolgt erst nach der Variation. Die Prüfung der Quellterme, des Minors und der quadratischen Restform verwendet exakte Brüche. Die Trennung der Lösungszweige stützt sich auf die eingebetteten Schranken von I1.20. **P3 bleibt auf HOLD.**
