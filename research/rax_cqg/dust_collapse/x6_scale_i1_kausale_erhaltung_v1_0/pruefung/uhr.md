# I1.10 · Kann Ereignis 3 seine Uhr aus den lokalen Quellen bestimmen?

Die Antwort hängt von der übermittelten Information und der zugelassenen Fortsetzung ab. Im [I1.6-Vorwärtslauf](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/vorwaerts.md) erhält 3 die vollständigen Angaben $(m,D,a,s,W)$. Mit der festgelegten Paarregel und dem aus dem Gesamtmodell berechneten Polynom lässt sich die stationäre Uhr auf weniger als $1{,}71\cdot10^{-24}$ genau setzen. Aus der Bilanz der ersten vier Ereignisse allein folgt dieser Wert nicht. Bereits eine Änderung der späteren Endverknüpfung kann die stationäre Uhr um mehr als $3{,}83\cdot10^{-11}$ verschieben, während alle fünf Angaben gleich bleiben.

## 1. Die fehlende Grösse in der Bilanz

Wir verwenden die [Gleichungen aus I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md). Die strikte Vergangenheit von 3 ist $0,1,2$. Dort sind die Zeiten $0,1,t_2=2+32/S$ fest, mit $S=2^{21}$. Die Gewichte von 0 bis 3 betragen je $1/8$. Für $f_{ij}=c_{ij}w_j(t_j-t_i)$ lautet die Reaktion $J_i=\sum_{j\succ i}f_{ij}-\sum_{h\prec i}f_{hi}$. Die Summe der vier Reaktionen ergibt die exakte Bilanz für $P=\{0,1,2,3\}$

$$
J_0+J_1+J_2+S(t_3-19/6)-(W-2048)=\sum_{i\in P,\ j\notin P,\ i\prec j} f_{ij}.
$$

Alle inneren Terme heben sich auf. Die rechte Seite hängt von späteren Feldern ab. Das gilt auch für jede nichttriviale lineare Kombination der vier Zeilen mit lokal gewählten Koeffizienten. Bei festgehaltenen Uhren bilden die Spalten der Gewichte von 6, 18, 21 und 13 in dieser Reihenfolge eine untere Dreiecksmatrix. Ihre Diagonale lautet

$$
-8(t_6-t_0),\quad -8(t_{18}-t_1),\quad -8(t_{21}-t_2),\quad -8(t_{13}-t_3).
$$

Jeder Faktor ist von null verschieden. Das gilt auch bei bekanntem $w_{16}$ und $w_{19}$. Für die vier lokalen Zeilen allein lassen sich daher kleine Änderungen von $t_3$ durch diese vier Gewichte ausgleichen. Die übrigen Gleichungen des Gesamtmodells sind dabei noch offen.

**Ein abgeschnittener Anfang.** Würde man alle ausgehenden Beiträge am Anfang weglassen, ergäbe sich $J_0=(1-9t_2+16t_3)/8>(1+7t_2)/8$. Dies übersteigt jeden vorgegebenen Wert von $J_0$ um mehr als $2{,}062$. Schon die erste Zeile schliesst Stationarität dieses Anfangs aus.

**Die Uhrengleichung.** Schreibe $B_3=\sum_{j\succ3} f_{3j}$. Die eingehenden Koeffizienten $16,-9,1$ liefern

$$
t_3=t_{\rm leer}+\frac{B_3}{S+1},\qquad
t_{\rm leer}=\frac{S\cdot19/6+W-2048-(9-t_2)/8}{S+1}.
$$

Für die exakte I1.6-Lösung $t_3^*$ gelten auf allen sechs Eingabequadern

$$
2{,}55\cdot10^{-8}<t_3^*-t_{\rm leer}<1{,}16\cdot10^{-7},
\qquad 0{,}335<S t_3^*-6\,640\,978<0{,}545.
$$

Die Wahl $B_3=0$ scheitert durchgehend. Auch der Abstand zu jedem ganzzahligen Vielfachen von $1/S$ ist grösser als $0{,}335/S$. Das Modell setzt hier keine solche Quantisierung voraus. Der Test prüft nur diese mögliche Taktregel.

**Ein zusätzlicher Betrag bei 2.** Bei bekanntem $W$ könnte 2 aus dem I1.6-Polynom $P$ den Betrag $\widehat B_3=(S+1)(P-t_{\rm leer})$ bilden und an 3 senden. Die lokale Division und Addition ergeben dann wieder $P$. Gegenüber dem exakten Wert $B_3^*$ ist bei exakter Rechnung am Empfänger die Bedingung

$$
|B_3^{\rm gesendet}-B_3^*|\le (S+1)\cdot10^{-22}=2{,}097153\cdot10^{-16}
$$

notwendig und hinreichend für die Uhrentoleranz aus I1.9. Bei Rundung auf die nächste Gitterzahl sind **16 dezimale oder 52 binäre Nachkommastellen** ausreichend. Ein halber Gitterschritt plus $(S+1)\cdot1{,}71\cdot10^{-24}$ bleibt innerhalb der Grenze. Mit einer Stelle weniger überschreitet schon der halbe Gitterschritt die Grenze. Der exakte Betrag durchläuft bei Variation von $a$ allein ein Intervall der Länge über $(S+1)\cdot4{,}62\cdot10^{-12}$, das somit einen Mittelpunkt zwischen zwei Gitterzahlen enthält. Auch jedes gröbere Gitter derselben Basis scheitert dort. Dies betrifft das direkte Runden des Betrags. Seine Berechnung setzt dieselbe Modellinformation wie die frühe Uhrvorgabe voraus.

**Vertauschen von Geburten.** 3 und 15 haben dieselbe strikte Vergangenheit und sind unvergleichbar. Bei festen Feldern kommt die Änderung der Bilanz beim Hinzufügen beider Orte aus der Summe ihrer einzelnen Reaktionen. Es gibt keinen gemeinsamen Kantenterm zwischen ihnen. Beide Reihenfolgen ergeben deshalb für jedes $t_3$ dasselbe Resultat. Dasselbe Argument gilt für benachbarte unvergleichbare Geburten. Eine zusätzliche Regel, die einen bestimmten Wert festlegt, folgt aus der Vertauschbarkeit additiver Beiträge allein nicht.

## 2. Welche Eingaben wirken?

Die nächste Tabelle betrifft die exakte stationäre Lösung auf der fest gewählten I1.6-Ordnung. Alle Ableitungsgrenzen gelten streng, jeweils bei festen übrigen Eingaben. $D$ wird in den Einheiten von I1.6 verwendet, also $D=10^6 d$.

| Eingabe | Modus | Untere Grenze | Obere Grenze |
|---|---|---:|---:|
| $\partial_D t_3^*$ | L | $-4{,}179\cdot10^{-9}$ | $-4{,}126\cdot10^{-9}$ |
| $\partial_D t_3^*$ | B | $-1{,}727\cdot10^{-10}$ | $-1{,}692\cdot10^{-10}$ |
| $\partial_D t_3^*$ | U | $-2{,}970\cdot10^{-7}$ | $-2{,}931\cdot10^{-7}$ |
| $\partial_a t_3^*$ | alle | $0{,}001541$ | $0{,}001624$ |
| $\partial_W t_3^*$ | alle | $4{,}7753\cdot10^{-7}$ | $4{,}7758\cdot10^{-7}$ |

Eine Änderung von $a$ zwischen seinen Rändern verschiebt die Uhr um mehr als $4{,}62\cdot10^{-12}$, obwohl alle Schalterausgaben gleich bleiben. In U ändert die Variation von $D$ allein zwischen den beiden Rändern die Uhr um mehr als $7{,}32\cdot10^{-10}$. Auch dort bleiben die Schalterausgaben unverändert. Bei gleichen $m,D,a,W$ liegt $t_3^*(s=-1)-t_3^*(s=+1)$ zwischen $3{,}85\cdot10^{-8}$ und $3{,}92\cdot10^{-8}$. Die Schalterausgaben machen $s$ am Vorzeichen von $J_2-P_{15}$ erkennbar.

Auch der Modus kann bei gleichen übrigen Eingaben entscheidend sein. Für $D=1941{,}001$, $a=0$ und $W=2049$ übersteigt die Uhr in L jene in U um mehr als $2{,}89\cdot10^{-10}$ und jene in U die in B um mehr als $2{,}33\cdot10^{-8}$. Beide Aussagen gelten für jedes $s$. Die modusspezifischen Schalterdaten dürfen sich in diesem Vergleich unterscheiden.

Für die Ableitungen löst der Prüfer die differenzierte Fixpunktgleichung mit der rationalen Einschliessung aus I1.4. Er addiert die Steigung des affinen Ursprungs bei $D$. Für die Grenzen von $t_3^*-t_{\rm leer}$ liegen die Extremwerte an den entsprechenden Ecken, da $\partial_W t_3^*>1/(S+1)$. Zur Bestimmung der Werte und Fehler dient die [Restabschätzung aus I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md).

## 3. Scharfe Nachrichtenzahl bei fehlender Präparation

In diesem **eingeschränkten Informationsversuch** kennt 3 den Modus, den Schalter samt exakten Ausgaben $J_0,J_1,J_2,P_{15},R$, die feste Paarregel und $W$. Die zusätzliche Übermittlung von $D,a$ aus I1.6 und die vorberechneten Beträge für 16 und 19 stehen als Eingänge an 3 hier nicht zur Verfügung. In L und B identifiziert der affine Impuls $J_2$ bei bekanntem Zweig bereits $D$. Unbekannt bleibt $a$. In U bleiben $D$ und $a$ unbekannt. Ein Sender kennt alle Eingaben und darf das Gesamtmodell auswerten. Der Empfänger soll $t_3^*$ mit absolutem Fehler höchstens $\tau=10^{-22}$ erhalten, dem Wert aus [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md).

Die Tabelle gibt die **kleinste Anzahl unterscheidbarer Nachrichten** für jeden Fall an. In Spalte drei ist $W$ fest. Spalte vier gilt einheitlich für $2048{,}99\le W\le2049{,}01$, wobei der aktuelle Wert auf beiden Seiten bekannt ist. Der Code darf von den gemeinsamen Angaben abhängen.

| Modus | Stamm | $W=2049$ | Beliebiges bekanntes $W$ | Bit bei fester Länge |
|---|---|---:|---:|---:|
| L | N25 | 23 127 602 934 | 23 127 610 542 | 35 |
| L | N26 | 24 345 113 563 | 24 345 121 445 | 35 |
| B | N25 | 23 124 722 481 | 23 124 730 087 | 35 |
| B | N26 | 24 344 702 508 | 24 344 710 390 | 35 |
| U | N25 | 3 687 806 975 644 | 3 687 807 774 256 | 42 |
| U | N26 | 3 735 632 529 130 | 3 735 633 339 661 | 42 |

**Beweis.** Bei festen gemeinsamen Angaben füllt die stetige Lösung ein Intervall aus. Seine Endpunkte folgen aus den Ableitungsvorzeichen. Eine Antwort deckt höchstens die Länge $2\tau$ ab. Für die grösste Intervallbreite $L$ über alle gemeinsamen Angaben genügt daher die Prüfung

$$
2(k-1)\tau<L<2k\tau.
$$

Die linke Ungleichung schliesst $k-1$ Antworten aus. Rechts genügen $k$ gleich lange Teilintervalle mit ihren Mittelpunkten als Antwort. Wegen der strikten Reserve lassen sich die Mittelpunkte und die Senderentscheidung mit ausreichend genauen Einschliessungen realisieren. Für die exakte Uhr ist bei stetig variierender verborgener Eingabe keine endliche Anzahl ausreichend.

Für die Rechnung seien $u,v,z$ die auf $[-1,1]$ normierten Werte von $D,a,W$ und $P$ das geprüfte Polynom der Uhr 3 mit absoluter Fehlerschranke $e$. In L und B wird $P(u,1,z)-P(u,-1,z)$ gebildet, in U der Ausdruck $P(-1,1,z)-P(1,-1,z)$. Das Maximum der Polynomdifferenz liegt in L und B bei $u=s$, für variables $z$ in allen Modi bei $z=1$. In jeder benötigten partiellen Ableitung dominiert der konstante Term die Summe der Beträge aller anderen Koeffizienten. Das Maximum der tatsächlichen Breite weicht vom Polynommaximum höchstens um $2e$ ab, auch wenn sich die Extremstelle verschiebt. Der Prüfer verwendet für jedes Feld den neu berechneten eigenen Fehler. Die Ungleichungen gelten mit diesem Zuschlag auf beiden Seiten.

**Separater Versuch.** Fehlt ausschliesslich ein frei einstellbares $W$ bei bekannten $m,D,a,s$, liefern die Ableitungsgrenzen eine Bildlänge zwischen $2^{45}\cdot2\tau$ und $2^{46}\cdot2\tau$. Die minimale feste Codelänge beträgt dann 46 Bit. Die Werte verschiedener Versuche dürfen nicht addiert werden. Im regulären I1.6-Lauf liegen die fünf Angaben bereits vor.

## 4. Gleiche fünf Eingaben, anderer Endrand

In N26 erhalten zwei unvergleichbare Ausgänge je $2^{-21}$ und dieselbe, stationär mitbestimmte Uhr. Im [Vergleich D1 aus I1.7](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md) tragen beide die Eltern 11, 13, 23, 24. Damit wirkt dieselbe Endspalte wie in I1.6. Wir ändern nur die Verknüpfung des zweiten Ausgangs und vergleichen die stationären Lösungen jeweils bei identischen $m,D,a,s,W$. Auch die festen Uhren, Gewichte und Reaktionsvorgaben vor 3 stimmen überein.

| Änderung gegenüber D1 | Vollständig geprüfte Modi | Strikte Grenzen für $t_3^{\rm neu}-t_3^{\rm D1}$ |
|---|---|---|
| D2 entfernt 11 und 13 | L, B, U | $(-9{,}40\cdot10^{-11},-9{,}18\cdot10^{-11})$ |
| D3 entfernt nur 13 | L, B | $(3{,}83\cdot10^{-11},3{,}88\cdot10^{-11})$ |

Der Prüfer vergleicht die vollständigen Ordnungen, prüft die Zulässigkeit der Fixpunktboxen und subtrahiert die beiden Uhrpolynome vor der Einschliessung. Zum Betrag der nicht konstanten Terme kommen beide Fehlergrenzen hinzu. D3 ist in U nur teilweise zulässig und wird hier ausgelassen.

Jede einzige Antwort, die D1 und D3 in L oder B zugleich treffen soll, hat in mindestens einem Fall einen Fehler über $1{,}915\cdot10^{-11}$. Somit liefert die frühe Präparation allein keine ordnungsunabhängige Uhrregel in dieser erweiterten Klasse. Dies ist ein Vergleich verschiedener stationärer Aufgaben. Aus ihm folgt kein physischer Einfluss einer späteren Entscheidung auf eine frühere Uhr.

## Nachrechnen

Im Verzeichnis dieses Dokuments prüft **python3 -IBS uhr.py** alle sechs Quader und fünf Endvergleiche mit der Python-Standardbibliothek und der beigefügten Referenz.
