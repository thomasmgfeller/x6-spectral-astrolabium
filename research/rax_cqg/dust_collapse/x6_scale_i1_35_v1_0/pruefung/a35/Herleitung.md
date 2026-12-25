# I1.35 · Wann muss die Wirkung geändert werden?

**Entscheidung.** Die festen Randwerte der stationären Referenz bleiben konsistent. Wir behalten diese Referenz unverändert bei. Sollen die Gewichte 3 und 15 dagegen ohne Zwang unabhängig stationär sein, muss die lineare Gewichtsabhängigkeit oder der Variationsraum geändert werden. Eine kubische Erweiterung erfüllt eine genau eingegrenzte statische Forderung. Sie liefert keine autonome Wachstumsdynamik.

## 1. Die Kriterien nach den drei Gegenproben

| Frage | Bedingung und Ergebnis | Folgerung |
|---|---|---|
| I1.32 | Ein gemeinsames Budget und die Minimierung bei gegebenen Uhren wählen die Aufteilung. Das dynamische Budget belastet die Antwort bei 2. | Ein Randminimum darf nicht als freie Stationarität ausgegeben werden. |
| I1.33 | Die erste direkte Uhrkopplung 2 → 15 verschwindet. Die längere Kopplung 2 → 16 ist vorhanden. In den stationären Gewichten ist der Zweig unterscheidbar. | Daraus folgt noch kein vorwärts übertragener, bei der Geburt verfügbarer Wert. |
| I1.34 | Selbst eine interne Umlagerung mit korrekter Gesamtenergie lässt in der betrachteten geschlossenen Klasse die inneren Uhrreaktionen fehlen. | Ein Austausch der drei Paarterme allein reicht unter diesen Randbedingungen nicht aus. |

Deshalb prüfen wir eine kleinere, entscheidbare Frage. Lassen sich **beide** Gewichte bei ihrem bisherigen Wert unabhängig variieren, ohne andere erste Ableitungen oder den Wirkungswert am Referenzpunkt zu verändern? Zusätzlich verlangen wir dieselbe Regel für vertauschte Rollen. Es geht um die negative Staubwirkung wie in I1.28. Eine Extremwahl der gesamten Wirkung wird nicht vorausgesetzt.

## 2. Der unveränderte Term

Setze $U=1/8$, $x=w_3/U$, $y=w_{15}/U$, $a=D(t_3)$ und $d=D(t_{15})$. Hier bezeichnet $a$ nur den Dichtewert. Die beiden Eingangsspalten geben

$$
D(t)=19+16(t-t_0)^2-9(t-t_1)^2+(t-t_2)^2,\qquad
I_0=-\frac U2(ax+dy).
$$

Die übrigen Beiträge bleiben unverändert. An ausgehenden Paaren zählt jeweils das Zielgewicht. Die Quelle an 15 und die Uhrbindung an 3 weisen bereits unterschiedliche Rollen zu. Die betrachtete Symmetrie bezieht sich ausschliesslich auf den Ersatz der beiden Spalten. In den acht Eingabebereichen gilt $a>d>19$ und $(a-d)/2>4{,}99$. Die unabhängigen Ableitungen nach den Gewichten sind $-a/2,-d/2$. Keine verschwindet. Auch ein Zusatz, dessen gesamte erste Variation einschliesslich beider Gewichtsrichtungen verschwindet, kann das nicht beheben.

## 3. Ein Gegenmodell mit kleinstem Polynomgrad

Auf der Geraden $(x,y)=(r,1-r)$ sind verschiedene Endwerte $-Ud/2$ und $-Ua/2$ zu erhalten. An beiden Enden soll die Ableitung null sein. Die Ableitung eines Polynoms zweiten Grades ist linear. Verschwindet sie bei 0 und 1, ist das Polynom konstant. Grad drei ist somit notwendig **für diese vier Randbedingungen**. Für einen einzigen ausgezeichneten Endpunkt folgt diese Schranke nicht. Nach Normierung auf die Werte 0 und 1 liefert der Koeffizientenvergleich eindeutig

$$
h(r)=3r^2-2r^3,\quad h'(r)=6r(1-r),\quad h(1-r)=1-h(r).
$$

Ein erster, vollständig getrennter Versuch $I_S=-U[ah(x)+dh(y)]/2$ erhält die Werte und macht alle vier Ecken stationär. Bei $(1,0)$ ist aber die Krümmung in $y$ gleich $-3Ud<0$. Am Punkt $(1,1)$ ist die Wirkung sogar um $Ud/2$ kleiner. Diese Gegenprobe trennt freie Stationarität von der gewünschten Auswahl. Allgemeiner kann eine additive Funktion, die beide alten Einzelwerte je Spalte bei 0 und 1 erhält, das doppelt besetzte Eck als besseren Wert im Quadrat nicht ausschliessen.

Nun projizieren wir auf die Austauschrichtung und bestrafen eine Abweichung der Summe. Das ist eine **neu eingeführte gemeinsame Wechselwirkung**. Wir wählen exemplarisch 19 als positiven Skalenwert aus der Normierung. Jede feste positive Zahl erfüllt denselben statischen Zweck. Die Grösse ist nicht dynamisch hergeleitet.

$$
p=\frac{1+x-y}{2},\qquad
I_P=\frac U2\big[19(x+y-1)^2-d-(a-d)h(p)\big].
$$

Unter gleichzeitigem Tausch von $(x,a)$ und $(y,d)$ bleibt der Ausdruck gleich. Bei $(1,0)$ und $(0,1)$ stimmen die Wirkungswerte für beliebige Uhren mit den jeweiligen alten Werten überein. Die Ableitungen nach beiden Gewichten verschwinden dort selbst bei freier Variation. Alle reinen Uhrableitungen stimmen an diesen Ecken mit dem alten Term überein. Für festes U bleiben die bisherigen Reaktionen der restlichen Variablen erhalten. Das gilt auf der ursprünglichen Lösung, ohne eine neue Bestimmung aller Uhren. Die vertauschte Ecke ist deswegen keine zweite Lösung des Gesamtsystems.

Im Quadrat $0\le x,y\le1$ gilt $0\le p\le1$ und

$$
I_P-I_P(1,0)=\frac U2\left[19(x+y-1)^2+(a-d)(1-p)^2(1+2p)\right].
$$

Genau bei $(1,0)$ ist die Differenz null. Für feste Uhren ist dies das eindeutige globale Minimum auf dem Quadrat. Ausserhalb des Quadrats ist der kubische Term sogar bei nichtnegativen Gewichten nach unten unbeschränkt. Für $x=0$ und wachsendes $y$ dominiert der Term $-U(a-d)y^3/8$. An der gewünschten Ecke sind die Eigenwerte des Gewichtsblocks in $(x,y)$ gleich $38U=4{,}75$ und $3U(a-d)/2>1{,}87$. Bei der vertauschten Ecke wechselt der zweite sein Vorzeichen. Dies ist keine Stabilitätsprüfung des gesamten dynamischen Systems.

## 4. Welche Forderungen der Ersatz verfehlt

* Bei $x=y=1/2$ ist die gemischte Ableitung nach $x$ und $d$ gleich $3U/8$. Die Variation bei 3 benötigt im Allgemeinen Daten von 15. Beide Orte sind unvergleichbar. Die Regel ist ein gemeinsames statisches Modell, keine Entscheidung aus der jeweiligen strikten Vergangenheit.
* Die Referenzskala U ist fest. Setzt man stattdessen $U=w_2$ und hält die physischen Zielgewichte bei der Variation fest, ergibt sich bei $(1,0)$ nach der Kettenregel $(I_P-x I_{P,x}-y I_{P,y})/U=-a/2$. Das ist genau die Zusatzantwort aus I1.32. Die ursprünglichen Zielspalten hatten diese Abhängigkeit nicht.
* Da der reine Uhrblock am Referenzpunkt unverändert bleibt, ist die gemischte Uhrableitung auf 2 → 15 weiterhin null. Der neue Term baut weder einen gerichteten Kanal noch eine Energiequelle. Er kompensiert auch keine der in I1.34 bestimmten Uhrabweichungen.

Das Gegenmodell wird **nicht** als Ersatz in die Referenz eingesetzt. Es zeigt, welche begrenzte Reparatur möglich ist und welchen Preis sie hat. Nachgewiesen ist eine Unvereinbarkeit der ursprünglichen linearen Spalten mit den zusätzlichen freien Gleichungen. Eine zwingende allgemeine Revision aller X6-Modelle folgt daraus nicht. Für eine autonome Deutung fehlen weiterhin eine kausale Auswahl und eine dynamische Bilanz, die die ursprünglichen Reaktionen erhält. **P3 HOLD.**

## 5. Reproduktion

Die Quelldaten stammen aus [I1.31, Stand #628](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/63d6c3be45015b2f72dd3ac67db0ee3c2d52b7eb/research/rax_cqg/dust_collapse/x6_scale_i1_31_v1_0). Der Test liest die sechs archivierten N22/N23-Uhrenboxen und nutzt die beiden zertifizierten Z-Bänder aus I1.20. Er kontrolliert die Dichtegrenzen mit Brüchen und die Variationen als Polynomidentitäten. Zusätzlich prüft er achtmal vier Intervall-Ecken auf je einem Gitter mit 17 × 17 Punkten und jeweils vertauschten Rollen. Die 9 248 Gitterwerte kontrollieren die Implementierung. Die globale Aussage auf dem Quadrat folgt aus der Faktorisierung.

Im entpackten Paket führt `python3 -IBS verify.py` die Referenz und alle vier neuen Studien aus. Die Archivboxen gehören demselben Projekt an. Es liegt keine externe Replikation vor.
