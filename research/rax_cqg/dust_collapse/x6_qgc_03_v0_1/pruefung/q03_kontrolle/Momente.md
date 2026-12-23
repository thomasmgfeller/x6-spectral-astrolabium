# X6-QGC-03 · Gegenrechnung aus den vier Klickmustern

Der Aufruf `python3 -IBS momente.py` benötigt nur Python 3.12. Die Rechnung verwendet 70 Dezimalstellen, keine Eingabedateien und keinen Import aus der Hauptrechnung. Alle Zahlen beschreiben ein Entwurfsszenario.

## Verteilung je Stellung

Im offenen Fall O beträgt der Kontrast −0,95. Für H und V bleibt eine Hälfte ganz und die andere zu 1 % erhalten. Mit 3 % Verwechslung sind die Signalmassen beim positiven Analysevorzeichen vor Transmission und Gesamtrate

| Maske | Ausgang 0 | Ausgang 1 |
|---|---:|---:|
| O | 0,025 | 0,975 |
| H | 0,48515 | 0,01985 |
| V | 0,01985 | 0,48515 |

Bei negativem Vorzeichen werden die Spalten **vor** der Transmission vertauscht. Die Massen werden mit $Q T_0$ und $Q T_0/2$ multipliziert, wobei $Q=121{,}11982504336015/20000$. Für die resultierenden Wahrscheinlichkeiten $s_0,s_1$ und unabhängige Hintergrundprozesse sind die Nichtklickränder $A=(1-s_0)e^{-0{,}00002}$ und $B=(1-s_1)e^{-0{,}00004}$. Die Wahrscheinlichkeit für zwei stille Ausgänge ist $F=(1-s_0-s_1)e^{-0{,}00006}$, da höchstens ein Signal vorliegt. Damit ist die Verteilung für leer, nur 0, nur 1 und doppelt

$$
p=(F,B-F,A-F,1-A-B+F).
$$

Für das Klickmuster $(u,v)$ ist der Wert $y=z(u-v)-k(u+v)$. Das Analysevorzeichen wird für O und V umgekehrt und ergibt $z$. Nur bei O gilt $k=1{,}5$, sonst 0. Damit bleiben leere und doppelte Klickmuster im Nenner. Bei O hat ein Doppelklick den Wert −3.

## Fester Plan

Jede der drei Masken hat vier Stellungen je Vorzeichen, jede Stellung erhält $n l_m$ zulässige B−. Es gelten $l=(5,4,4)$, $\lambda=0{,}4$, $t=0{,}70$, $d=0{,}000006$ und $f=1+\lambda y/l_m>0$. Für unabhängige Beobachtungen in den festgelegten Zellen und $E=e^{-8n\lambda d}\prod f$ ist das inverse Moment pro Replikat

$$
\log M=8\lambda t d+4\sum_{m,\pm} l_m\log\left(\sum_j p_{m,\pm,j} f_{m,\pm,j}^{-t}\right).
$$

Daraus folgt $\Pr(E<500)\le 500^t M^n$. Für $T_0=0{,}2$ beträgt $\log M=-0{,}000277419424722$. Der kleinste ganzzahlige Wert für die Schranke von 5 % ist $n=26480$. Direkt davor beträgt die Schranke 0,05000845 und direkt dort 0,04999458. Aufgerundet auf 27000 ergeben sich 2 808 000 zulässige B− und höchstens 0,043278521834. Der mittlere Wert von $\log E$ beträgt 15,18671010. Das Runden der drei nichtleeren Zellen auf ganze Anzahlen und Ergänzen der leeren Zelle liefert separat 15,15481188.

| Kriterium bei festem Plan und $T_1/T_0=0{,}5$ | Schwelle $T_0$ |
|---|---:|
| Mittlerer linearer Kontrast nach Abzug von $d$ wird positiv | 0,055534228372 |
| Mittleres $\log E$ wird positiv | 0,077420001153 |
| $\log M$ wird negativ | 0,099408121752 |
| Mittleres $\log E$ erreicht $\log 500$ | 0,127581402036 |
| Obere Schranke bei $n=27000$ erreicht 0,05 | 0,198061297003 |

Der mittlere lineare Kontrast ist $\sum_{m,\pm}\mathbb E[y]/2-d$. Er und das mittlere $\log E$ sind affin in $T_0$. Die Zellmomente sind positiv und affin. Ihre gewichtete logarithmische Summe ist konkav und hat bei 0 bereits negative Ableitung. Das liefert Eindeutigkeit der beiden durch Bisektion bestimmten Momentschwellen.

Die letzte Schwelle betrifft die hinreichende Schranke im unabhängigen Modell. Eine exakte Verteilung der Teststärke, eine experimentelle Abnahme, die Gültigkeit des optischen Nullmodells und eine globale Optimierung der Planparameter sind hier nicht geprüft.
