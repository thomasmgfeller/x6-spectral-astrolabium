# Zwei unabhängig wählbare Lastprofile mit einem passiven Speicher

**Ergebnis.** Ein zusätzlicher Apparat kann bei zwei vorab bekannten Lastprofilen sämtliche alten Reaktionen während des ganzen Versuchs auf dem bisherigen Wert halten. Die spätere Auswahl des Profils ist frei. Der Apparat startet in beiden Fällen im gleichen Zustand. Seine gespeicherte Energie und die lineare Antwort an 18 nach einer kleinen Lastabweichung sind messbar verschieden. Die Konstruktion verlangt ein **vorgegebenes Gewicht**, eine neue algebraisch verstellbare Uhr und einen neuen Kopplungsterm. Die Gleichung für ein frei variiertes S1-Gewicht gilt hier nicht.

## Anschluss und Vorbereitung

Der neue Ort $z$ hat die alte Vergangenheit $J^-[18]$. Wir benutzen das Potential mit umgekehrtem Vorzeichen zur dimensionslosen statischen Wirkung. Die zusätzliche alte Zeitreaktion ist deshalb $-\partial_{t_i}\Phi$. Setze

$$
u=\frac12 F_z=\frac12\left(19+\sum_{i\prec z}b_{iz}(t_z-t_i)^2\right),
\qquad \xi=t_{18}-t_{16}-d_0.
$$

Die Konstante $d_0$ ist vor der Wahl der Last auf den ursprünglichen Uhrenabstand $t_{18}^0-t_{16}^0$ eingestellt und bleibt bei der Variation fest. Die einzigen aktiven alten Orte sind $2,15,16,17,18,20$, ihre Koeffizienten in dieser Reihenfolge sind $-8,16,-9,-9,1,-9$. Der Apparat muss auf die vollständige Spalte zugreifen. Eine Kraft nur an 18 würde die übrigen alten Pflichtgleichungen verletzen.

Wir fordern für $t_z\ge t_{18}$ eine streng negative Ableitung $F'_z$, einen positiven Wert bei $t_{18}$ und den Grenzwert $-\infty$ bei wachsender Zielzeit. Das sind die separat anhand der alten Daten prüfbaren Voraussetzungen. Dann bezeichnet jedes $u\le0$ eindeutig eine zulässige Uhr $t_z>t_{18}$. Die lokale Variablenwahl $u$ ist regulär. Das $u$ ist eine Koordinate der neuen Uhr und kein zusätzliches unabhängiges Feld.

Die Zeit $\tau$ des Versuchs ist ein neuer Entwicklungsparameter. Die alte Ordnung wird dabei nicht verändert. Punkte bezeichnen Ableitungen nach $\tau$. Der Speicher hat den Zustand $(s,\dot s)$. Die beiden zulässigen Endlasten $a,b$ sind verschieden und liegen in $(0,1)$. In der Rechnung verwenden wir $1/64$ und $1/32$. Beide Zahlen sind im Gerät symmetrisch hinterlegt. Setze

$$
v=u-s,\qquad P(v,s)=\left(\frac{v^3}{a^2}-s\right)\left(\frac{v^3}{b^2}-s\right).
$$

Das Potential und die beiden Gleichungen lauten

$$
\Phi=w u+U,\qquad U=\frac12\left[v^2+s^2+(\xi+P)^2\right],
\qquad \partial_{t_z}\Phi=0,\qquad
\frac16\ddot s+\frac56\dot s+\left.\partial_s\Phi\right|_{u}=0.
$$

Die Masse und der Dämpfungskoeffizient sind positiv. Die neue Uhr besitzt in diesem Apparat keine Trägheit. Bei der Speicherableitung ist $u$ fest, daher beträgt $\partial_s v=-1$. Zu Beginn sind $s=\dot s=u=w=0$. Der Nullzustand ist der unbelastete Übergang vor der positiven Last. Eine Vorschrift $w>0$ bereits im Startzustand wäre eine andere Aufgabe.

## Zwei Lösungen für dasselbe Gerät

Wähle erst jetzt eine der beiden Amplituden. Wir nennen die gewählte $a$, die andere $b$. Für $\tau\ge0$ setzen wir

$$
r=1-e^{-\tau},\qquad w=a r,\qquad
s=-a r^3,\qquad v=-w,\qquad u=-a(r+r^3).
$$

Das vorgegebene Profil ist nur $w$. Die anderen Werte folgen aus der Uhrgleichung und der Speicherdynamik. Zum Beweis beachte man $v^3/a^2=s$ und damit $P=0$. Wegen $\xi=0$ erfüllt die Bahn

$$
\Phi_u=w+v+(\xi+P)P_v=0,\qquad
\frac16\ddot s+\frac56\dot s+s=-w .
$$

Die zweite Gleichung folgt direkt aus $\dot r=1-r$. Die Anfangswerte stimmen überein. Bei festem $s$ sind die von $v$ abhängigen Terme bis auf eine Konstante $(v+w)^2/2+(\xi+P)^2/2$. Auf der angegebenen Bahn ist $v=-w$ daher das eindeutige globale Minimum der Uhrvariation. Dort gilt auch $\Phi_{uu}=1+P_v^2>0$. Die lokale Elimination und die Eindeutigkeit der anschliessenden Differentialgleichung sichern die Lösung aus den vorgegebenen Anfangsdaten. Es wird keine spätere Endbedingung zum Auswählen einer Lösung gebraucht.

Für jeden alten Ort gilt nach der Variation

$$
\Delta J_i=-\Phi_u\,\partial_{t_i}u-(\xi+P)\,\partial_{t_i}\xi=0.
$$

Das umfasst auch die alten Randorte. Die alten Gewichts- und Impulsgleichungen bleiben erhalten. Die S1-Kraft am alten Ort $i$ beträgt vor dem Ausgleich $w b_{iz}(t_z-t_i)$, der neue Speicherterm liefert genau ihr Negatives. Das gilt ebenfalls für die zugehörige Gegenkraft am Ziel. Die Reaktion auf die Referenz $d_0$ verschwindet auf der Bahn. Eine Änderung der alten Kopplungen wird nicht benötigt.

## Arbeit und Energie

Die nichtnegative Energie des Speichers einschliesslich der elastischen Kopplung ist

$$
E=\frac{\dot s^2}{12}+U,\qquad
\dot E=-w\dot u-\frac56\dot s^2,\qquad
\frac{d}{d\tau}(E+w u)=u\dot w-\frac56\dot s^2 .
$$

Die beiden Formen unterscheiden sich um die Ableitung der Wechselwirkung. Die erste folgt aus $U_u=-w$ und der Speichergleichung bei festen alten Feldern und fester Kalibrierung. Sie gilt entlang jeder regulären Bewegung dieses Apparats. Damit ist die Zunahme von $E$ höchstens die am Eingang verrichtete Arbeit $-\int w\,du$. Diese Ungleichung ist hier mit Passivität gemeint. Das vorgegebene Gewicht ist ein äusserer Eingang mit einer Energiequelle. Die Rechnung beweist keine Passivität eines unbekannten kosmologischen Mediums.

Weil $r$ von 0 bis 1 läuft, gilt im Grenzwert

$$
-\int w\,du=a^2\int_0^1 r(1+3r^2)\,dr=\frac54a^2,
\qquad
\int_0^\infty\frac56\dot s^2\,d\tau
=\frac{15}2a^2\int_0^1 r^4(1-r)\,dr=\frac14a^2.
$$

Somit bleiben $E_\infty=a^2$, $s_\infty=-a$ und $u_\infty=-2a$. Mit dem Wechselwirkungsterm gilt $\int u\,dw=-3a^2/4$. Die Zahl ist mit der ersten Bilanz verträglich, da $wu$ am Ende $-2a^2$ beträgt.

## Reagiert das Gerät auf eine kleine Abweichung?

Wir betrachten die zusätzlichen alten Reaktionen bei kleinen Abweichungen vom gewählten Endwert und halten dabei die alten Felder für die Messung fest. Der Rest wäre durch eine Prüfhalterung aufzunehmen. Wir behaupten keinen fortgesetzten freien Gleichgewichtszustand der alten Orte für solche Abweichungen.

Setze $h=a(1-a^2/b^2)$. Am Endzustand $v=s=-a$ gilt $(P_v,P_s)=h(3,-1)=g^\top$. Dies sind Ableitungen in den Koordinaten $(v,s)$. Dort ist $\Phi=w(v+s)+[v^2+s^2+(\xi+P)^2]/2$. Für vollständig stationäre neue Variablen ist die Hesse-Matrix $I+gg^\top$ positiv definit. Die fortgesetzte Lastableitung der alten Zusatzreaktion bei 18 lautet

$$
\left.\frac{d\Delta J_{18}}{dw}\right|_{\mathrm{stationär}}
=g^\top(I+gg^\top)^{-1}(1,1)^\top=\frac{2h}{1+10h^2}\ne0 .
$$

Bei augenblicklich festem $s$ und algebraisch angepasster Uhr ergibt sich $3h/(1+9h^2)$. Die statische lineare Antwort des Speichers ist auch der Grenzwert nach einer hinreichend kleinen Laständerung. Nach Elimination der Uhr ist die zweite Ableitung in $s$ das positive Schur-Komplement der Hesse-Matrix. Die linearisierte gedämpfte Bewegung hat daher nur charakteristische Wurzeln mit negativem Realteil.

| Gewählte Amplitude | Arbeit | Verlust | Speicherenergie | Stationäre Ableitung an 18 |
|:--|--:|--:|--:|--:|
| $1/64$ | $5/16384$ | $1/16384$ | $1/4096$ | $768/32813$ |
| $1/32$ | $5/4096$ | $1/4096$ | $1/1024$ | $-96/557$ |

Das exakt kompensierte Signal an den alten Orten hat bei beiden vorgesehenen Versuchen den Wert null. Unterscheiden kann man sie anhand des Speicherzustands oder der Antwort auf eine zusätzliche Störung. Das Ausbleiben einer alten Reaktion für zwei Werte erzwingt keine verschwindende Ableitung an diesen Werten.

## Grenzen des Entwurfs

Das Gerät ist auf zwei vorab festgelegte Verläufe abgestimmt. Eine freie Wahl zwischen diesen Verläufen verlangt keine Korrelation des Anfangszustands mit der späteren Auswahl. Die Rechnung verspricht keinen Ausgleich auf einem offenen Intervall von Amplituden, bei beliebigen Profilen oder bei einer trägen Zieluhr. Sie beschreibt eine zeitlich aufgelöste gemeinsame Kopplung. Eine Kette einzeln stationärer Geburten, ein autonomer Antrieb und eine Herleitung aus der bisherigen X6-Wirkung sind damit offen.

Würde man $w$ ohne äusseren Antrieb frei variieren, entstünde zusätzlich $\Phi_w=u=0$. Beide positiven Lastversuche verletzen diese Gleichung für jedes $\tau>0$. Eine ideale Lastquelle könnte durch den Term $\lambda(w-\eta)$ mit vorgegebenem $\eta$ dargestellt werden. Dann gelten $w=\eta$ und $\lambda=-u$. Die Reaktion der Quelle und ihr Arbeitsbeitrag $-\lambda\,d\eta=u\,d\eta$ gehören zur zweiten Bilanz. Ein so fixiertes Gewicht bleibt physikalisch vorgeschrieben.

Die Datei speicherprofile.py kontrolliert die Polynomidentitäten, beide Energiebilanzen und die linearen Antworten mit rationaler Arithmetik. Der Befehl für die Einzelprüfung ist **python3 -IBS speicherprofile.py**. Die Aussagen über die alte Uhrfunktion $F_z$ gehören zur getrennten Intervallprüfung der Archive.
