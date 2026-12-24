# I1.20 · Lokale Näherung und Fehlerzertifikat

Der Rechner [frueh.py](frueh.py) nutzt die Lösungen des [Versuchs mit vorgegebenen Hilfsuhren](Feste_Uhren.md) in einer kompakten Formel. Im Modus L, $W=2049$ und $1941\le D\le1942{,}75$ sind die beiden zentralen Halbversätze $\delta_-=8{,}96\cdot10^{-12}$ und $\delta_+=5{,}05\cdot10^{-12}$ fest vereinbart. Sie gelten jeweils für das gesamte Intervall. Die Formel setzt die globalen Gleichungen und diese Wahl voraus. Ihre lokale Auswertung ist keine Herleitung eines neuen Erhaltungsgesetzes.

Aus der frühen Vorgabe $j_2$ und s erhält man

$$
D=1941+\frac{j_2-0{,}3585245-0{,}0298695s}{0{,}00635995+0{,}00004045s},\qquad
x=(D-1941{,}875)/0{,}875,\qquad u=a/(1{,}5\cdot10^{-9}).
$$

Die beiden Zeilen in `C` enthalten ganzzahlige Koeffizienten zur Basis $1,x,u,x^2,xu,u^2$. Das Skalarprodukt, geteilt durch $10^{15}$, ist $\widehat A_3$. Die zugehörige Uhr wird ohne weitere Anpassung aus der Reaktionszeile berechnet.

$$
\widehat t_3=19/6+\frac{\widehat A_3+1-19/6-(9-t_2)/8}{S+1}.
$$

## Zertifikat

Für den zentralen Versatz setzen wir den dritten normierten Parameter auf null. Verwende das affine Zentrum aus dem Kontraktionsbeweis und **eine** Iteration $\Phi(0,p)$ für die Korrektur. Diese ist exakt quadratisch oder von kleinerem Grad in den Parametern. Der Abstand vom Fixpunkt ist in der gewichteten Maximumsnorm höchstens q, da der Fixpunkt zur Einheitsbox gehört. Der letzte Index n bezeichnet die Korrektur zu $Z+3$. Der Rest in $A_3$ ist höchstens $(1+1/S)q r_n$. Die Rundung der sechs Koeffizienten kostet insgesamt höchstens $3\cdot10^{-15}$. [fest.py](fest.py) konstruiert das Polynom aus den Gleichungen erneut und prüft beide Fehler zusammen rational.

| Eingabe | N25, Fehler in $A_3$ | N26, Fehler in $A_3$ |
|---|---:|---:|
| Zusätzliches a bekannt | $<9{,}225\cdot10^{-12}$ | $<9{,}623\cdot10^{-12}$ |
| a unbekannt, Rechnung bei $u=0$ | $<4{,}85000\cdot10^{-6}$ | $<5{,}10557\cdot10^{-6}$ |

In der zweiten Zeile wird die obere Ableitungsschranke für u aus [Feste_Uhren.md](Feste_Uhren.md) zum Rechenfehler addiert. Die Ausgabe bei $u=0$ setzt keine Kenntnis des tatsächlichen a voraus. Der Fehler in der Uhr ist jeweils durch Division durch $S+1$ begrenzt. Die direkt geprüften 882 Vergleichspunkte testen die Implementierung ergänzend zur kontinuierlichen Schranke.

Im entpackten Verzeichnis mit `python3 -IBS lokal20/frueh.py -1 0.328655` starten. Mit zusätzlicher Mitteilung kann etwa `python3 -IBS lokal20/frueh.py -1 0.328655 1.5e-9` verwendet werden. Dezimalpunkte sind Eingabeformat. Für das Zertifikat zählt der ausgegebene Bruch. Die Dezimalanzeige ist gerundet.
