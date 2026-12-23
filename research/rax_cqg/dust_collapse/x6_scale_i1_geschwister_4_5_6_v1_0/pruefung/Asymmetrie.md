# I1.17 · Wann auch die Aufteilung zwischen 4 und 5 frei bleibt

Die Gleichheit der Gewichte bei 4 und 5 folgt bei gleichen Ausgangskoeffizienten. Erlaubt man, dass einzelne Enden keines der Hauptkinder 23 und 24 empfangen, können sie zwischen 4 und 5 unterscheiden. Schon bei zwei gleich schweren Enden sind dann die gemeinsame Vorgeschichte, die exakte Gewichtssumme und sogar das Gewicht bei 6 zusammen unzureichend, um die beiden anderen Gewichte eindeutig den Ereignissen zuzuordnen.

In zwei getrennten Erweiterungen auf **fünf Enden** ergeben sich zwei kontinuierlich freie Teilungsrichtungen. Die erste lässt alle Endgewichte gleich. Die zweite hält sogar sämtliche übrigen inneren Felder fest. Diese beiden Zusatzsätze treffen keine Aussage über die Dimension bei nur zwei Enden.

## 1. Eine umgelegte Verbindung bei zwei Enden

Verwendet wird die offene Variante A mit Stamm N26, Modus L, $D=1941$, $a=0$, $s=+1$, $W=2049$ und den zugehörigen drei frühen Sollreaktionen. Die Sternwerte gehören zur [Referenz mit fester Paarregel](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md). Wie in der [Gegenprobe aus I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Sechs.md) setzen wir $t_3=t_3^*$ exakt. Die Uhren bei 4, 5 und 6 sind dann gleich $f$ mit $3{,}86926<f<3{,}86928$ und $G_4=G_5=G_6=-B$, wobei $1{,}16652<B=16-9t_2+t_3<1{,}16654$.

Die beiden maximalen, unvergleichbaren Enden haben je das Gewicht $H/2$ mit $H=2^{-20}$. B hat die direkten Eltern 13, 23, 24. Für Ende A gibt es folgende zwei Möglichkeiten. Der Buchstabe B für das zweite Ende ist in den Formeln vom Skalar $B$ zu unterscheiden.

| Direkte Eltern von A | $w_4$ ab | $w_5$ ab | $w_6$ ab |
|---|---:|---:|---:|
| 4, 6, 15, 17, 20 | 0,0342360119235384 | 0,0342391592643856 | 0,0311811062899533 |
| 5, 6, 15, 17, 20 | 0,0342391592643856 | 0,0342360119235384 | 0,0311811062899533 |

Jede Zahl ist die strikte Untergrenze eines Intervalls der Breite $10^{-16}$. Beide Lösungen haben dieselben Enduhren. Die Uhr von A liegt zwischen 11,56888043753 und 11,56888043754, die des anderen Endes zwischen 11,58356367362 und 11,58356367363.

Im ersten Fall gilt $c_{4A}=1$ und $c_{5A}=0$. Alle anderen Ausgangskoeffizienten von 4 und 5 stimmen überein. Aus $J_4=J_5=0$ folgt daher

$$
3{,}14734084719\cdot10^{-6}
<w_5-w_4=\frac{H(t_A-f)}{2B}
<3{,}14734084720\cdot10^{-6}.
$$

Die Permutation von 4 und 5 vertauscht die entsprechenden Zeit- und Reaktionszeilen und bildet die erste Ordnung samt Lösung auf die zweite ab. In der transitiven Relation entfällt nur $4\prec A$ und es kommt nur $5\prec A$ hinzu. Die Zeiten bleiben gleich, die Gewichte bei 4 und 5 wechseln die Plätze. **Alle anderen Felder, die Gesamtmasse der drei Geschwister und insbesondere $w_6$ sind in diesem Vergleich exakt identisch.** Die Summe wird hier zwischen den beiden Lösungen festgehalten. Eine Bindung an die Referenzsumme erfolgt erst in den Zusatzsätzen.

Die beiden Fortsetzungen sind bis auf die Umbenennung isomorph. Der Vergleich betrifft die konkrete Zuweisung an die beiden schon gegebenen Ereignisse, nicht zwei verschiedene ungeordnete Gewichtspaare. Ist die Unterscheidung durch eine weitere Markierung möglich, müsste deren Zuordnung zur späteren Verbindung selbst erklärt werden.

## 2. Zusatzsatz für fünf gleich schwere Enden

Die fünf Enden sind maximal und unvergleichbar. Sie haben je das Gewicht $H/5$. Die Elternmengen sind der Reihe nach

$$
\{4,15\},\quad\{5,15\},\quad\{12,23,24\},\quad
\{11,23,24\},\quad\{11,13,23,24\}.
$$

**Für jedes** $|u|\le 8\cdot10^{-6}$, $|v|\le 2\cdot10^{-6}$ gibt es bei dieser festen Ordnung eine zulässige stationäre Lösung mit

$$
w_4=w_4^*-\frac{u+v}{2},\qquad
w_5=w_5^*-\frac{u-v}{2},\qquad
w_6=w_6^*+u.
$$

Dabei sind $w_4^*=w_5^*$, $t_3=t_3^*$ und $w_i=w_i^*$ für $i=16,18,19$. Ausser den beiden Teilungsrichtungen dürfen weitere innere Felder und die fünf Enduhren mit der Lösung variieren.

Der Prüfer ergänzt die 35 vorgeschriebenen Gleichungen um die vier Bindungen an $t_3^*,w_{16}^*,w_6^*+u$ und $w_5-w_4=v$. Die Referenzsumme folgt aus der Zeile bei 0, da die Enden dort nichts beitragen, alle übrigen beteiligten Uhren gleich bleiben und $w_{16}$ bereits festliegt. Damit folgen die drei dargestellten Gewichte. Die Wahl der Bindungen ist Teil des Existenzbeweises und keine Eingabe für einen kausalen Rechner.

Die Lösungen hängen stetig von $u,v$ ab. Eine einzige zusätzliche, stetig von der Lösung abhängige reelle Meldung reicht bei gegebenen gemeinsamen Daten auch mit einem beliebigen Auswerter nicht für die exakte Auswahl aus. Entlang des Rechteckrands ist die Differenz der Meldungen an $(u,v)$ und $(-u,-v)$ stetig und wechselt nach einer halben Umrundung das Vorzeichen oder ist bereits null. An einem solchen Paar muss jede gemeinsame Vorhersage für mindestens einen Fall einen Fehler von mindestens $8\cdot10^{-6}$ in $w_6$ oder von mindestens $2\cdot10^{-6}$ in $w_5-w_4$ machen. Die Aussage gilt für diese stetige Familie und diese Art von Meldung.

## 3. Zusatzsatz bei unveränderten übrigen inneren Feldern

Hier sind die festen Elternmengen und die Anteile am Endgewicht $H$ anders gewählt.

| Ende | Direkte Eltern | Anteil |
|---|---|---:|
| $E_4$ | 4, 15 | 13/60 |
| $E_5$ | 5, 15 | 13/60 |
| $E_6$ | 6, 15 | 13/60 |
| $E'$ | 11, 23, 24 | 12/60 |
| $E''$ | 12, 23, 24 | 9/60 |

Zuerst erzeugt der Prüfer eine Ausgangslösung bei $t_3^*$ und den Referenzgewichten der drei Geschwister sowie der Ereignisse 16, 18 und 19. Die anderen inneren Felder dürfen in dieser Ausgangslösung von der ursprünglichen Referenz abweichen. Die drei Uhren $T_i^0$ der Enden $E_i$ liegen zwischen 10,34 und 10,40.

Nun gilt mit $g=13H/60$ die folgende **exakte Verschiebung** für jedes Tripel mit $\delta_4+\delta_5+\delta_6=0$ und $\max_i|\delta_i|\le 1{,}1\cdot10^{-6}$.

$$
w_i=w_i^*+\delta_i,\qquad T_i=T_i^0-\frac{B}{g}\delta_i,\qquad i=4,5,6.
$$

Alle übrigen Felder der Ausgangslösung, insbesondere alle inneren Uhren, beide weiteren Enduhren und alle Endgewichte, bleiben unverändert.

- Die Zeitgleichungen der inneren Ereignisse hängen nicht von den drei Gewichten und den offenen Enduhren ab.
- An jedem gemeinsamen Vorgänger der Geschwister ist die Änderung aus den drei Gewichten proportional zur Summe der $\delta_i$. Diese Summe ist null.
- Für jede andere Zeile ausser den drei Geschwistern sind die Koeffizienten zu $E_4,E_5,E_6$ gleich. Die drei Zeitverschiebungen summieren sich ebenfalls zu null.
- In Zeile $i$ trägt unter diesen drei Enden nur $E_i$ mit Koeffizient eins bei. Die Änderung des Ausgangs beträgt $g(T_i-T_i^0)=-B\delta_i$. Genau dies ist die Änderung des Eingangs $G_i\delta_i$. Somit bleibt die Reaktion unverändert.

Die Nebenbedingungen gelten im ganzen angegebenen Bereich. Die Geschwistergewichte liegen vor dem Verschieben zwischen 0,03 und 0,04. Jeder Vorgänger der drei Enden hat eine Uhr kleiner als 4. Selbst $10{,}34-1{,}16654\cdot1{,}1\cdot10^{-6}/g$ ist grösser als 4. Der Prüfer vergleicht zusätzlich sämtliche 35 Gleichungszeilen vor und nach der Änderung als Polynomidentitäten. Die möglichen Aufteilungen enthalten damit ein zweidimensionales Sechseck um die ursprüngliche Aufteilung.

## 4. Welche Gleichheiten sind exakt?

In den beiden Fünferkonstruktionen liegen $t_3$ und $w_{16}$ am jeweiligen Sternwert. Die 13 vorgeschriebenen Zeitgleichungen erzwingen auf den geprüften Ästen die Referenzuhren. Für diese Aussage wird bei bereits gleichen Vorgängerzeiten der zweite Faktor der Differenz

$$
(t_j-t_j^*)\sum_{i\prec j} c_{ij}(t_j+t_j^*-2t_i)=0
$$

von null getrennt. Die Zeile bei 0 liefert wie oben die Referenzsumme, die bei 1 liefert $(t_{18}-1)\Delta w_{18}+(t_{19}-1)\Delta w_{19}=0$.

Die [Differenzrechnung aus I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Sechs.md) verwendet ferner die Zeilen 16, 17 und 20. Die Endspalten erfüllen in beiden Konstruktionen die dafür nötigen Koeffizientengleichheiten. Für $\alpha=(t_{20}-t_{17})/10^{-11}$ folgt daher

$$
\big[(t_{17}-t_{16})(t_{18}-t_{20})(t_{19}-1)
-\alpha(t_{19}-t_{16})(t_{18}-1)\big]\Delta w_{18}=0.
$$

Die Schranke für die Klammer ist grösser als 0,50. Also liegen $w_{18}$ und $w_{19}$ ebenfalls exakt am Sternwert. Diese Folgerung benötigt keine Gleichheit der Ausgangsspalten von 4 und 5.

## 5. Rationale Nachrechnung

[asymmetrie.py](asymmetrie.py) baut alle Systeme jeweils aus der vollständigen transitiven Ordnung auf und vergleicht sie mit dem Austausch der Endeinträge im Referenzsystem. An 8 bis 10 steht jeweils das Produkt $w_j t_j$ als Variable. Die Endgewichte sind für jeden Versuch fest. Für jedes gebundene Referenzfeld deckt der Prüfer einen eigenen Bereich $b+10^{-76}\xi$ mit $|\xi|\le1$ ab. Die [Referenzrechnung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.py) schliesst den zugehörigen exakten Wert darin ein.

Für das quadratische Gleichungssystem $F$ und eine rationale Näherung $P$ der inversen Ableitung sei $T(h)=h-PF(y+h)$. In der gewichteten Maximumsnorm mit positiven Radien $r_i$ werden je Zeile die absoluten Koeffizienten nach Grad in $h$ summiert. Für jedes Monom zählen die beteiligten Radien als Faktoren und die normierten Hilfsparameter mit Radius eins. Aus den Summen $a_i,b_i,c_i$ der Grade 0, 1, 2 folgen die Bildschranke $m=\max_i(a_i+b_i+c_i)/r_i$ und die Ableitungsschranke $q=\max_i(b_i+2c_i)/r_i$.

| System | Gleichungen | Radien | Obere Schranke für m | Obere Schranke für q |
|---|---:|---:|---:|---:|
| Zwei Enden | 36 | $10^{-30}$ | $10^{-17}$ | $2\cdot10^{-17}$ |
| Fünf gleiche Endgewichte | 39 | $<2\cdot10^{-15}$ | 0,801 | $2{,}4\cdot10^{-6}$ |
| Ausgangslösung der Verschiebung | 39 | $10^{-30}$ | $1{,}2\cdot10^{-17}$ | $2{,}4\cdot10^{-17}$ |

Im zweiten System hängt der Mittelpunkt $y$ affin von den fünf normierten Parametern ab. Die gemeinsame Einschliessung verwendet das [Verfahren aus I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Freiheit.md). Alle Aussagen betreffen die ganze Parameterbox. Wegen $m,q<1$ gibt es jeweils einen eindeutigen Fixpunkt in der geprüften Box. Da $I-DT=P\,DF$ invertierbar ist, löst er das ursprüngliche System. Die Iterierten konvergieren gleichmässig, wodurch der ausgewählte Lösungszweig stetig ist. Zusätzlich prüft das Programm alle Nullgewichte, die strikten Gewichtsschranken und die Zeitordnung mit positiven Nennern.

Im entpackten Hauptordner mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS asymmetrie.py
~~~
