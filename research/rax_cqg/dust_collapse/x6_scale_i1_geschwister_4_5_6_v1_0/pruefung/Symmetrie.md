# I1.17 · Welche Rolle kann die Vorgeschichte auszeichnen?

**Die frühen Daten unterscheiden die drei Geschwister nicht.** Sollen sie bei unveränderter Summe ihre eigenen Gewichte deterministisch aus derselben kausalen Vergangenheit bestimmen, erzwingt Umbenennungskovarianz die Gleichteilung. Die feste Paarregel verlangt in fünf vollständigen Parameterbereichen immer eine andere Aufteilung. Im sechsten Bereich gibt es für jedes feste Paar $(a,W)$ genau eine Gleichteilungsstelle.

## 1. Was die Symmetrie erzwingt

Sei $C=\{4,5,6\}$. Die drei Ereignisse sind paarweise unvergleichbar. Jedes hat den direkten Vorgänger 3, die strikte Vergangenheit $\{0,1,2,3\}$ und dieselben Eingangskopplungen $(-8,16,-9,1)$. Setze

$$B=16-9t_2+t_3,\qquad f=t_4=t_5=t_6.$$

Wegen der Koeffizientensumme null folgt die gleiche Uhr $f$ aus der linearen Zeitgleichung. Es gilt $G_i=-B$ für $i\in C$ und $B>1{,}1665$ im Referenzbereich.

**Vor der Rollenzuweisung.** Alle sechs Permutationen der Geschwister lassen den Ausschnitt aus den vier Vorgängern und den drei Geschwistern unverändert. Jede Permutation fixiert die vier Vorgänger einzeln, also auch jede an ihnen angebrachte Markierung, solange alle Geschwister dieselbe Mitteilung erhalten. Für eine kovariante deterministische Ausgabe muss $w_{\pi(i)}=w_i$ gelten. Selbst bei zusätzlich bekannter Summe $M=\sum_{i\in C}w_i$ ist daher nur $w_i=M/3$ möglich. Dieselbe Aussage folgt, wenn jedes Ereignis nur seine eigene Vergangenheit sieht, denn alle drei verwurzelten Eingaben sind isomorph. Eine Rechenreihenfolge der drei unvergleichbaren Geburten ist kein Bestandteil dieser Eingaben.

**Nach der Rollenzuweisung.** Schon ein Ausschnitt mit dem zusätzlichen Ereignis 11 zeichnet das Paar 4 und 5 aus, denn beide sind seine Eltern und 6 ist es nicht. Der [Prüfer](symmetrie.py) zählt dann nur zwei Permutationen, die alle anderen Ereignisse festhalten. Beide erhalten auch die vollständige Ordnung und Kopplung der festen Paarregel. Ereignis 11 liegt ausserhalb der ursprünglichen drei Vergangenheiten. Die [Vorwärtsregel I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md) gibt die Stammrollen vor.

Für $i\in C$ gilt in einer stationären Lösung $0=J_i=A_i+B w_i$ mit $A_i=\sum_{j\succ i}c_{ij}w_j(t_j-f)$. Gleiche Ausgangskoeffizienten bei 4 und 5 ergeben deshalb direkt $w_4=w_5$, unabhängig von einer Eindeutigkeitsannahme. Bei freier Endwahl gilt genauer

$$
B(w_4-w_5)=\sum_{\ell\ \mathrm{Ende}}(c_{5\ell}-c_{4\ell})w_\ell(t_\ell-f).
$$

Die Behauptung $w_4=w_5$ erfordert dann das Verschwinden dieser Differenz. Die folgenden Zahlen gelten für die feste Paarregel.

**Wie viel Rollendaten fehlen?** Bei $w_4=w_5\ne w_6$ muss für die Verteilung eines schon bekannten Wertepaares eine der drei Stellen ausgezeichnet sein. Eine binäre Markierung an genau einer Stelle genügt. Das ergibt drei mögliche Muster. Geht es um die Übermittlung der gewählten Stelle an einen Empfänger mit drei bereits adressierbaren Plätzen, braucht er drei unterscheidbare Meldungen, bei fester binärer Länge zwei Bit. Eine an alle gleich gesendete Zahl bricht die Permutationssymmetrie auch bei beliebiger Genauigkeit nicht. Die Markierung selbst bestimmt keine Beträge. Die [zwei Fortsetzungen von I1.16](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionen_6_7_v1_0/pruefung/Sechs.md) halten die Rollen gleich und verändern dennoch das Gewicht bei 6.

Eine zufällige, symmetrisch verteilte Einzelwahl ist möglich. Ist die spätere Einzelrolle fest und die Wahl davon unabhängig, trifft eine solche Auswahl sie mit Wahrscheinlichkeit $1/3$. Ein Wachstum, das später die Anschlüsse an die gezogene Rolle anpasst, ist eine zusätzliche Regel. Die Symmetrie allein schliesst es nicht aus.

## 2. Gleichteilung im vollständigen Referenzbereich

Schreibe $x=w_4=w_5$, $y=w_6$, $\Delta=x-y$ und $p_6=y/(2x+y)$. Die Gewichte lauten

$$
x=(M+\Delta)/3,\qquad y=(M-2\Delta)/3.
$$

In allen sechs Bereichen wächst $x$ streng mit D und fällt streng mit $a$ und W. Für $y$ gilt jeweils die entgegengesetzte Richtung. Damit wächst $\Delta$ in D und fällt in $a,W$. Der Anteil $p_6$ fällt in D und wächst in $a,W$. Diese Aussagen beziehen sich jeweils auf die übrigen festgehaltenen Parameter. Es gelten die [I1.15-Grenzen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Monotonie.md) mit $|a|\le 1{,}5\cdot10^{-9}$, $|W-2049|\le0{,}01$ und den dort gewählten Zeitästen.

Die Werte in den drei rechten Spalten sind strikte äussere Grenzen. Für die letzte Spalte ist $J$ die Jacobi-Matrix von $(x,y)$ nach $(D,a)$ bei festem W.

| Modus | Stamm | $10^6\Delta$ | $10^6 p_6$ | $10^5\det J$ |
|---|---|---:|---:|---:|
| L | N25 | −76947 bis −12468 | 418224 bis 907188 | 9000 bis 9460 |
| L | N26 | −12374 bis 52915 | 1297 bis 417839 | 9680 bis 10150 |
| B | N25 | −34059 bis −1899 | 343926 bis 533844 | 466 bis 477 |
| B | N26 | 30714 bis 63717 | 1235 bis 164789 | 500 bis 512 |
| U | N25 | −61735 bis −61546 | 782203 bis 783592 | −21051 bis −20011 |
| U | N26 | 3028 bis 3220 | 311793 bis 313071 | −21322 bis −20212 |

Nur in L bei N26 kann $\Delta=0$ sein. Die beiden Extremprüfungen bei $D=1940{,}56437$ und $1940{,}56509$ ergeben selbst im ungünstigsten Fall links ein negatives und rechts ein positives Vorzeichen. Stetigkeit und strenges Wachstum in D liefern genau eine Nullstelle $D_*(a,W)$ pro Parameterpaar. Sie wächst in beiden Parametern. Für $a=0,W=2049$ gilt

$$
1940{,}56473189071875<D_*<1940{,}56473189071876.
$$

Dort lassen sich die drei Gewichte aus einer gegebenen Summe gleich aufteilen. Die Gleichteilung sagt weder die Summe noch die künftige Rolle voraus.

## 3. Zertifikat der exakten Ableitungen

Die Richtungen folgen direkt aus dem ursprünglichen kontrahierenden Operator der [I1.5-Rechnung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/differenzen.md). In normierten Parametern $u=(2D-l-h)/(h-l)$, $v=a/(1{,}5\cdot10^{-9})$, $z=100(W-2049)$ lautet die Fixpunktgleichung der Korrekturen $b=T(b,u,v,z)$. Der Prüfer rekonstruiert die Boxen, kontrolliert die Zulässigkeit und bildet aus den Monomableitungen eine Matrix $L\ge |T_b|$ mit $Lr\le q r$ für $q<0{,}057$. Hier sind $r_i$ die Radien der Korrekturen. Die Parameterradien betragen eins. Jedes Auftreten einer Variablen liefert einen Ableitungsterm.

Der invertierbare Faktor $I-T_b$ garantiert die Differenzierbarkeit des Lösungszweigs. Für jede normierte Parameterkoordinate $p$ zerlege $T_p=c+v_p$ in den konstanten Koeffizienten und einen Rest mit $|v_p|\le V$. Die Ableitung $h_p$ des Fixpunkts erfüllt $h_p=T_b h_p+T_p$. Deshalb gilt komponentenweise

$$
|h_p-c|\le d+L|h_p-c|,\qquad d=V+L|c|.
$$

Die gemeinsame Anfangsschranke $r_i\max_j(d_j/r_j)/(1-q)$ für den Fehler der Komponente i wird dreimal durch Einsetzen auf der rechten Seite mit Aufrundung auf Vielfache von $10^{-50}$ verfeinert. Hinzu kommt die exakte Ableitung des affinen Ursprungs. Die Rückskalierung erfolgt mit $2/(h-l)$, $1/(1{,}5\cdot10^{-9})$ oder 100. Über alle Bereiche gilt

$$
0{,}000215<\partial_D\Delta<0{,}07441,\qquad
\partial_a\Delta<-400,\qquad
\partial_W\Delta<-0{,}00016.
$$

Erst für die Werte an den Extrempunkten und den Vorzeichentest in L kommen die [zertifizierten I1.6-Polynome](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d2b17cd226a08bdaf5bd65070a59265d2b8a1411/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md) mit einer Fehlerhülle von $6\cdot 10^{-20}$ je Gewichtskoordinate zum Einsatz. Die Ableitungen werden nicht aus einem kleinen Funktionsfehler abgeleitet.

## 4. Zwei Beträge und die Zahl stetiger Meldungen

Angenommen, der Empfänger kennt die Rollen, den Modus, den Zweig und W. Er erhält keine weiteren Vorgängerfelder und keine von D oder $a$ abhängigen Vorgaben. Dann bestimmen $(x,y)$ die beiden Eingaben $(D,a)$ sogar eindeutig. Entlang einer Verbindungsstrecke bei festem W ist die Differenz des Gewichtspaars gleich der mit der gemittelten Jacobi-Matrix multiplizierten Eingabedifferenz. Jede mittlere Matrix liegt komponentenweise in den geprüften Ableitungsintervallen. Die Determinantenschranken in der Tabelle wurden durch Intervallrechnung für jede Matrix dieser Hülle nachgewiesen. Also kann keine solche Matrix eine von null verschiedene Differenz auf null abbilden.

Ein einzelnes stetiges reelles Signal aus $(D,a)$ kann darum bei diesem Empfänger die beiden Beträge nicht exakt ersetzen. Auf dem Rand des normierten Quadrats gibt es zwei gegenüberliegende Punkte mit derselben Meldung. Denn die Differenz der Meldungen eines Punkts und seines Gegenpunkts wechselt nach einem halben Umlauf das Vorzeichen oder hat bereits eine Nullstelle. Für die mittlere Matrix $J$ gilt in normierten Koordinaten $J_*=J\,\mathrm{diag}((h-l)/2,1{,}5\cdot10^{-9})$. Der Prüfer bestätigt in jeder Familie $1/\|J_*^{-1}\|_\infty>4{,}07\cdot10^{-9}$ mit der Zeilensummennorm. Da der Abstand der Gegenpunkte in der Maximumsnorm zwei beträgt, verfehlt jede gemeinsame Vorhersage mindestens ein Gewicht an einem der Punkte um mehr als $4{,}07\cdot10^{-9}$.

Die Übermittlung von D und $a$ selbst genügt bei bekannter vollständiger Modellregel. Die Grenze betrifft den Ersatz beider Angaben durch ein stetiges Signal. Für die reine Aufteilung bei bereits bekannter Summe und Rollen genügt die eine Zahl $\Delta$. Wie sie ohne Kenntnis der Endregel entsteht, bleibt eine eigene Frage.

## 5. Eingriff an den 216 Referenzpunkten

Der Test ersetzt die drei Gewichte durch ihren Mittelwert. Alle anderen Felder bleiben unverändert. Da alle Vorgänger die drei Beiträge nur in der Summe sehen, bleiben ihre Reaktionszeilen unverändert. Bei den Geschwistern selbst ist die Änderung der Reaktionsreste exakt $B(M/3-w_i)$. Keine weitere Zeile hängt bei festen Uhren von den drei Gewichten ab. Somit betragen die maximalen Änderungen an den exakten Lösungen $2|\Delta|/3$ beim Gewicht und $2B|\Delta|/3$ bei der Reaktion.

An den 216 rationalen Näherungen aus I1.15 prüft das Programm alle Flüsse vor und nach dem Eingriff. In 117 Fällen ist $w_6>w_4$, in 99 Fällen $w_6<w_4$. Die Gleichteilung ändert jedes Mal genau die Reaktionszeilen 4, 5 und 6. Pro Fall übersteigt der grösste Gewichtsfehler 0,00126644 und der grösste Rest 0,001477. Diese Untergrenzen gelten für die getesteten Punkte. Die Gleichteilungsstelle im kontinuierlichen L-Bereich liegt zwischen den Testwerten.

Nachrechnung im entpackten Hauptverzeichnis mit Python 3.12 und Standardbibliothek

~~~sh
python3 -IBS symmetrie.py
~~~
