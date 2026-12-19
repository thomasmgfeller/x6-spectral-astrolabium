# Zwei aufeinanderfolgende Geburten mit festgehaltener Vergangenheit

Wir übernehmen aus #581 die Gewichtsgleichung $F=0$ und die
partiellen Reaktionen. Dieser Anhang prüft zuerst die Geometrie und danach eine kinetische Vergleichsrechnung. Die gemeinsame Stationarität aller Zeilen einschliesslich der alten Uhren wird in Register.md mit einem erweiterten Potential bewiesen. Für die unveränderte Wirkung gilt weiterhin der Ausschluss aus #581.

## 1 · Welche Vergangenheit braucht die zweite Geburt?

Der erste neue Ort $z_1$ sieht genau
$S=J^-[18]=\{0,1,2,15,16,17,18,20\}$. Für den nächsten Ort $z_2$
verlangen wir $z_1\prec z_2$. Seine Vergangenheit ist
$S\cup X\cup\{z_1\}$, wobei $S\cup X$ ein Ideal der alten Ordnung ist.
Die Wahl des Anschlusses muss vor der zweiten Last feststehen.
Der Vergleich prüft alle Möglichkeiten mit höchstens zwei zusätzlichen
alten Orten sowie eine gesonderte, symmetrische Ergänzung.

Für $i\in S$ liegt nun auch $z_1$ zwischen $i$ und $z_2$. Das verschiebt
den Schichtindex um eins. Mit $d=t_{z_2}-t_{z_1}$ und
$y_i=t_{z_1}-t_i$ gilt

$$
\begin{aligned}
F_2(d)&=Ad^2+2Bd+C,\\
b_i&=\beta(|\{j\in S\cup X:i\prec j\}|+\mathbf1_{i\in S}),\\
A&=1+\sum_{i\in S\cup X} b_i,\quad
B=\sum_{i\in S\cup X} b_i y_i,\quad
C=19+\sum_{i\in S\cup X} b_i y_i^2.
\end{aligned}
$$

Die Eins in $A$ kommt vom neuen Link $z_1\prec z_2$. In allen
52 Zeitboxen liegt $t_{z_1}$ über den alten Vorgängerzeiten der
unten verwendeten Varianten. Die zulässige Lösung benötigt $d>0$.

| Weitere alte Orte $X$ | $A$ | Strikt positive Wurzeln | Ursprüngliche S2-Rollen erneut eindeutig |
|:--|--:|--:|:--|
| Keine | 32 | 0 | Ja |
| 3 | 33 | 0 | Ja |
| 19 | 17 | 0 | Ja |
| 22 | −15 | 1 | Nein |
| 3 und einer aus 4, 5, 6 | 24 | 1 | Ja |
| 3 und 19 | 18 | 0 | Ja |
| 3 und 22 | −14 | 1 | Nein |
| 19 und 22 | −30 | 1 | Nein |
| 3, 4, 5 und 6 | 27 | 1 | Ja |

Bei alleiniger Wiederverwendung der alten Vergangenheit gilt
$B>9{,}67$ und $C>5{,}94$. Keine Wahl des positiven zweiten Gewichts
und keine rein mechanische Übernahme der Reaktionen erzeugt dann
eine Zeitwurzel. Bei $X=\{19\}$ ist $B$ negativ und $B^2-AC<0$.
Die übrigen Ausschlüsse folgen direkt aus positiven Koeffizienten.
In allen erfolgreichen Fällen hat $AC<0$ genau eine positive
Nullstelle zur Folge.

Eine einzige Ergänzung über 22 ermöglicht die zweite Uhr, gibt der
Sonde aber einen weiteren direkten Anschluss. Mit erneut eindeutigen
S2-Rollen sind daher mindestens zwei zusätzliche alte Orte nötig.
Die Wahl $X=\{3,4\}$ ist ein vorgegebener Anschluss. Vorherige Daten der
drei Kinder 4, 5 und 6 liefern keine eindeutige Wahl zwischen ihnen.
Wer diese Auswahl vermeiden will, kann alle drei Kinder mitsamt 3
einbeziehen. Das ist ein weiterer vorgegebener Anschluss.

## 2 · Zwei Lastvektoren

Für jeden Schritt $j$ enthält $f_j$ die partiellen Reaktionen für
Einheitsgewicht. Am Vorgänger $i$ steht
$b_{i,z_j}(t_{z_j}-t_i)$, am jeweiligen Ziel die negative Summe aller
Vorgängerbeiträge. Die erste Liste wird um Nulleinträge für neu
hinzukommende Kanäle erweitert. Die Adresse von $z_1$ ist in beiden
Listen aktiv. Eine gleichzeitige Vorzeichenumkehr beider Listen ändert
die Skalarprodukte $G_{jk}=f_j^\top f_k$ nicht.

Für $X=\{3,4\}$ schliesst die Rechnung die folgenden Bereiche ein.

| Grösse | Untergrenze | Obergrenze |
|:--|--:|--:|
| $t_{z_1}-t_{18}$ | 0,156787635824 | 0,156787635825 |
| $t_{z_2}-t_{z_1}$ | 1,429889884155 | 1,429890018169 |
| $G_{11}$ | 2 028,267501669800 | 2 028,267501669802 |
| $G_{22}$ | 6 020,743756449431 | 6 020,744523665320 |
| $G_{12}$ | −1 590,797700759838 | −1 590,797629712874 |

Die Zahlen sind gemeinsame äussere Grenzen über 22 S1- und 30
A7-Boxen. Sie folgen aus den Archivzeiten und beiden sukzessive
bestimmten Zeitwurzeln. Die alten Eingangszeiten sind Werte
stationärer Lösungen. Ihre eigene vorwärtsgerichtete Erzeugung ist offen.

## 3 · Getrennte Lastwahl und ein mitgeführter Zustand

Betrachte als eigene Modellannahme einen verlustfreien Empfänger mit
Einheitsträgheiten. Er liest am Ort $z_j$ die benötigten kopierten
Vorgängerwerte und aktualisiert ausschliesslich seinen aktuellen
Zustand. Er überträgt $p'=p+u_j f_j$, wobei $u_j$ die aktuelle Last
ist. Die Summe der Impulse bleibt erhalten. Für $H(p)=p^\top p/2$
und das Vorratsguthaben $V$ ist

$$
W_j=H(p')-H(p),\qquad V'=V-W_j.
$$

Dann bleibt $H+V$ exakt erhalten. Dies bilanziert den angenommenen
Impulswechsel. Kosten für Aufbau, Messung, Transport, Steuerung,
Schalten und Löschen sind hier nicht angesetzt. Eine vorgeschriebene
irreversible Ausgabe $c_j\ge0$ würde das Guthaben zusätzlich um
$c_j$ verringern und müsste etwa in einer Wärmebilanz auftauchen. Bei
Mindestreserve null und ohne Zwischenkosten ist die kleinste vorab
genügende Ladung das Maximum von $H(p_k)-H(p_0)+\sum_{j\le k}c_j$
über alle zulässigen Lastfolgen und alle Präfixe einschliesslich des
leeren. Die Bedingung ist notwendig und hinreichend, da der Ausdruck
genau die aufgelaufene Abbuchung ist.

Für $p_0=0$ und $u_1,u_2\in\{1/64,1/32\}$ gilt

$$
H(p_2)=\tfrac12 u_1^2 G_{11}+u_1u_2G_{12}+\tfrac12 u_2^2G_{22}.
$$

Über die vier Lastfolgen liegt der grösste Bedarf zwischen
2,41065084 und 2,41065126. Er tritt zuerst bei der kleinen und danach
bei der grossen Last auf. Für die umgekehrte Reihenfolge liegt die
zweite Arbeit zwischen −0,04180262 und −0,04180248. Ein vorab
bereitgestellter Vorrat von 2,411 genügt im angegebenen
verlustfreien Modell für beide unabhängigen Entscheidungen. Die
Grenze ist keine Aussage über einen Apparat mit zusätzlichen
Zwischenspeichern oder Schaltverlusten.

### Warum die getrennten Abrechnungen nicht genügen

Sind nur zwei voneinander getrennte, lastabhängige Beiträge
$A_i+B_j$ zulässig, ist ihre gemischte Differenz null. Die vier
tatsächlichen Endarbeiten $W_{ij}$ haben dagegen

$$
\chi=W_{11}-W_{10}-W_{01}+W_{00}
=(u_1^{(1)}-u_1^{(0)})(u_2^{(1)}-u_2^{(0)})G_{12}.
$$

Die beste maximale absolute Abweichung ist genau $|\chi|/4$.
Die untere Schranke folgt aus der Dreiecksungleichung. Subtraktion
von $(-1)^{i+j}\chi/4$ von den vier Zielwerten liefert eine Matrix
mit verschwindender gemischter Differenz und damit eine Darstellung
als Zeilen- plus Spaltenterm. Die Schranke ist scharf für beliebige
reelle Einzelbeiträge. Hier liegt sie zwischen 0,09709458 und
0,09709459. Der Einwand betrifft eine getrennte Abrechnung auf
denselben gemeinsamen Endzustand ohne Rest- oder Ausgleichskanal.
Bei $z_1\prec z_2$ darf der Empfänger den Zustand nach $z_1$ mitführen
und damit den Kreuzterm tatsächlich berücksichtigen.

## 4 · Reproduktion

`python3 -IBS kette.py PFAD_ZU_QUELLEN` erwartet im angegebenen
Verzeichnis Modell.json, Zeugen.json und versuch.py sowie im
übergeordneten Verzeichnis Zentren_neu.json. Der zweite Pfad kann
über die Option `--zentren` überschrieben werden. Die Funktion
`run(quellen, zentren=None)` liefert die eingeschlossenen Grössen.
`arbeit.py` prüft mit der resultierenden Datenstruktur das normierte
verlustfreie Beispiel. Die Funktionsschnittstelle ist `run(kette)`.

Für eine Vorgängerdifferenz mit Zentrum $y_i$ und Fehler $e_i$ ist
der Fehler des Quadrats höchstens $e_i(2|y_i|+e_i)$. Das Programm
summiert die einzelnen Schranken mit den absoluten Koeffizienten.
Der Test klammert die Wurzeln über strikte Vorzeichen an zwei
rationalen Stellen. Für jedes Produkt mit Zentren $a,b$ und
Fehlern $r,s$ gilt die Fehlerschranke $|a|s+|b|r+rs$. Die Rechnung
erfolgt mit ganzen Zahlen und rationalen Brüchen. Die Dezimalausgaben
sind nach aussen gerundet.
